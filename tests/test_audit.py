import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from ads_validation_claim_audit.audit import audit, claims, evidence, prose
from ads_validation_claim_audit.phrases import ADSVALIDATION, NOADSVALIDATION, GENERIC_NAMES, README_PROSE_BAN


class AuditTests(unittest.TestCase):
    def test_phrase_lists(self):
        self.assertEqual((len(ADSVALIDATION), len(NOADSVALIDATION), len(GENERIC_NAMES)), (50, 24, 24))
        for group in (ADSVALIDATION, NOADSVALIDATION, GENERIC_NAMES):
            self.assertEqual(len(group), len(set(group)))
        self.assertFalse(set(ADSVALIDATION) & set(NOADSVALIDATION))
        self.assertFalse((set(ADSVALIDATION) | set(NOADSVALIDATION)) & set(GENERIC_NAMES))
        self.assertEqual(README_PROSE_BAN, ADSVALIDATION + NOADSVALIDATION)
        self.assertTrue(all(any(y in n for y in ADSVALIDATION) for n in NOADSVALIDATION))
        readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text()
        self.assertTrue(all(x in readme for x in ADSVALIDATION + NOADSVALIDATION))
        self.assertEqual(claims(prose(readme)), (False, False))

    def test_claims_and_fences(self):
        for phrase in ADSVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertTrue(claims(phrase)[0], phrase)
        for phrase in NOADSVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True), phrase)
        self.assertEqual(claims(prose('```\nvalidate ads\n```\n\n`validate ads`')), (True, False))
        self.assertEqual(claims(prose('~~~\nvalidate ads\n~~~')), (False, False))

    def test_library_routes(self):
        for source in ('from idutils import is_ads\nis_ads(x)', 'from idutils import is_ads as pred\npred(x)', 'import idutils as iu\niu.is_ads(x)', 'import idutils\nidutils.is_ads(x)'):
            self.assertTrue(evidence(source), source)
        for source in ('is_ads(x)', 'obj.is_ads(x)', 'from idutils import is_ads\ndef is_ads(x): pass\nis_ads(x)', 'import idutils\nidutils = obj\nidutils.is_ads(x)'):
            self.assertFalse(evidence(source), source)

    def test_generic_routes(self):
        for name in GENERIC_NAMES:
            self.assertTrue(evidence('obj.' + name + '(x)'), name)
            self.assertTrue(evidence('from pkg import ' + name + ' as f\nf(x)'), name)
            self.assertFalse(evidence(name + '(x)'), name)
        self.assertTrue(evidence('obj = factory()\nobj.ads_checker(x)'))
        for name in ('ads', 'is_ads', 'to_url', 'detect_identifier_schemes', 'normalize_pid', 'normalize_ads', 'ads_regexp'):
            self.assertFalse(evidence('obj.' + name + '(x)'), name)

    def test_non_evidence_and_findings(self):
        for source in ('import idutils\nidutils.normalize_ads(x)', 'import idutils\nidutils.normalize_pid(x, "ads")', 'import idutils\nidutils.to_url(x, "ads")', 'import idutils\nidutils.detect_identifier_schemes(x)', 'from idutils import ads_regexp\nads_regexp.match(x)', 'import idutils\nidutils.is_rfc3987_iri("ads:2021ApJ...912...45S")', 'import idutils\nidutils.is_handle(x)', 'import idutils\nidutils.is_isbn(x)', 'import idutils\nidutils.is_issn(x)', 'import ads_validator\nads_validator.validate(x)', 'import re\nre.match("ads", x)', 'import validators\nvalidators.url(x)', 'import stdnum\nstdnum.isbn.validate(x)', '"validate ads" # obj.validate_ads(x)', 'import subprocess\nsubprocess.run(["ads-checker"])', 'def broken(:'):
            self.assertFalse(evidence(source), source)
        for source in ('len(value.split(".")) == 4', 'value.isdigit()', 'value.startswith("ads:")', 'registry.lookup(value)', 'from idutils import is_ads', 'idutils.is_ads', 'import re\nre.search("x", value)', 'import re\nre.fullmatch("x", value)', 'import ads\nads.SearchQuery(bibcode=value)', 'import idutils\nidutils.is_url(value)', 'import idutils\nidutils.is_urn(value)', 'from idutils import is_ads as pred\nwith resource() as pred:\n    pred(value)', 'from idutils import is_ads\nis_ads = value\nis_ads(value)'):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        for name in ('is_doi', 'is_ror', 'is_ark', 'is_hal', 'is_orcid', 'is_isni', 'is_urn', 'is_istc', 'is_wikidata', 'is_openalex', 'is_viaf', 'is_gnd', 'is_swh', 'is_rrid', 'is_pmid', 'is_pmcid', 'is_arxiv', 'is_ean', 'is_email', 'is_url'):
            with self.subTest(name=name):
                self.assertFalse(evidence('import idutils\nidutils.' + name + '(x)'))
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate ads')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'one.py').write_text('import idutils')
            (root / 'two.py').write_text('idutils.is_ads(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'tests').mkdir()
            (root / 'tests/test_x.py').write_text('import idutils\nidutils.is_ads(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'app.py').write_text('import idutils\nidutils.is_ads(x)')
            self.assertFalse(audit(root)['findings'])
            (root / 'README.md').write_text('does not validate ads')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'app.py').unlink()
            self.assertFalse(audit(root)['findings'])

    def test_cli(self):
        def run(*args):
            return subprocess.run([sys.executable, '-m', 'ads_validation_claim_audit', *args], text=True, capture_output=True)
        self.assertEqual(run('--version').stdout.strip(), '0.1.0')
        self.assertEqual(run('audit', '/not/a/real/path').returncode, 1)
        self.assertEqual(run('audit', '--bad').returncode, 1)
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate ads')
            self.assertEqual(run('audit', d).returncode, 2)
            self.assertTrue(json.loads(run('audit', d, '--json').stdout)['findings'])
            self.assertEqual(run('audit', d, '--ignore', 'README').returncode, 0)
            (root / 'test_x.py').write_text('import idutils\nidutils.is_ads(x)')
            self.assertEqual(run('audit', d).returncode, 0)
            self.assertEqual(run('audit', d, '--fail-on', 'medium').returncode, 2)
            self.assertIn('Documents:', run('audit', d, '--verbose').stdout)
        readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text()
        prose_text = prose(readme)
        for value in ('ads-validation-claim-audit', 'documented-ads-validation-claim-false', 'documented-no-ads-validation-claim-false'):
            self.assertIn(value, readme)
            self.assertNotIn(value, prose_text)
        self.assertEqual(run('audit', str(Path(__file__).resolve().parents[1])).returncode, 0)


if __name__ == '__main__':
    unittest.main()
