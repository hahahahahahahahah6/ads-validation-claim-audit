# ADS bibliographic code claim audit

This offline tool audits documented ADS-identifier claims against static Python source evidence. It does not execute repository code.

## Usage

```sh
ads-validation-claim-audit audit .
python3 -m ads_validation_claim_audit audit . --json
```

The default threshold is high; use `--fail-on medium` to include test-only evidence. Use repeatable `--ignore PREFIX` options to omit paths. Exit status is 0 for a pass, 2 for findings at the threshold, and 1 for usage or I/O errors.

## Findings

```
documented-ads-validation-claim-false
documented-no-ads-validation-claim-false
```

A positive claim without production evidence is high severity, or medium when evidence appears only in tests. A negative claim contradicted by production evidence is high severity.

## Matched phrases

```
validate ads
validates ads
validating ads
ads validation
ads validations
ads validator
ads validation check
ads check
check ads
verify ads
ads verification
ads is valid
ads is invalid
valid ads
invalid ads
ads validity
ads format validation
validate ads format
ads length validation
ads character validation
is valid ads
is ads valid
ads validation library
ads validation function
ads validation tool
checks ads
checking ads
verifies ads
verifying ads
validate ads bibliographic code
validates ads bibliographic code
validating ads bibliographic code
ads bibliographic code validation
ads bibliographic code validations
ads bibliographic code validator
ads bibliographic code validation check
ads bibliographic code check
check ads bibliographic code
verify ads bibliographic code
ads bibliographic code verification
ads bibliographic code is valid
ads bibliographic code is invalid
valid ads bibliographic code
invalid ads bibliographic code
ads bibliographic code validity
ads bibliographic code format validation
validate ads bibliographic code format
is valid ads bibliographic code
is ads bibliographic code valid
ads bibliographic code validation library
no ads validation
does not validate ads
no ads validator
no ads validation check
does not support ads validation
without ads validation
ads validation not supported
ads validation not available
cannot validate ads
cannot check ads
does not check ads
no ads check
does not verify ads
no ads verification
ads validation not implemented
does not validate ads format
no ads bibliographic code validation
does not validate ads bibliographic code
no ads bibliographic code validator
ads bibliographic code validation not supported
cannot validate ads bibliographic code
does not verify ads bibliographic code
no ads bibliographic code verification
ads bibliographic code validation not implemented
```

```
ads
ads bibliographic code
bibcode
astrophysics data system
identifier
journal
volume
page
```

## Phrase hazards

```
validate ads
```

The bare phrase above can describe a manual runbook step.

```
ads validation
```

The bare phrase above can describe a roadmap feature.

```
ads validator
```

The bare phrase above can describe a hosted web page.

```
ads check
```

The bare phrase above can describe a field-presence lint rule.

```
check ads
```

The bare phrase above can describe a manual runbook step.

```
verify ads
```

The bare phrase above can describe a visual account confirmation.

```
ads validation check
```

The bare phrase above can describe a field-presence check.

```
valid ads
```

The bare phrase above can appear as example output.

```
ads is valid
```

The bare phrase above can appear as example error text.

```
ads is invalid
```

The bare phrase above can name a configuration flag or column.

```
ads validity
```

The bare phrase above can describe a format without code.

```
ads format validation
```

The bare phrase above can describe a shape-only check.

```
validate ads format
```

The bare phrase above can name a specification section.

```
validate ads bibliographic code
```

The bare phrase above can describe a manual runbook step.

```
ads bibliographic code validation
```

The bare phrase above can describe a manual runbook step.

```
check ads bibliographic code
```

The bare phrase above can describe a manual runbook step.

```
verify ads bibliographic code
```

The bare phrase above can name a specification section.

```
ads bibliographic code check
```

The bare phrase above can name a reference-data checklist item.

```
ads bibliographic code validation check
```

The bare phrase above can describe a result from an external platform.

```
ads bibliographic code validator
```

The bare phrase above alone names a string without judging it.

```
ads
```

The bare phrase above alone does not claim a judgement.

```
ads bibliographic code
```

The bare phrase above alone does not claim a judgement.

```
bibcode
```

The bare phrase above alone does not claim a judgement.

```
astrophysics data system
```

The bare phrase above alone does not claim a judgement.

```
identifier
```

The bare phrase above alone does not claim a judgement.

```
journal
```

The bare phrase above alone does not claim a judgement.

```
volume
```

The bare phrase above alone does not claim a judgement.

```
page
```

The bare phrase above alone does not claim a judgement.

## Differentiation

fetching an ADS record over the network (the record-lookup family).
reading an ADS code out of text or a document (the extraction family).
resolving an ADS code into a URL (the resolution family).
turning an ADS code into a landing-page address (the conversion family).
checking whether a string is a well-formed digital object identifier string (the doi family).
checking whether a string is a well-formed handle-system string (the handle family).
checking whether a string is a well-formed archival resource key (the ark family).
checking whether a string is a well-formed preprint identifier string (the arxiv family).
checking whether a string is a well-formed bare decimal integer string (the pmid family).
checking whether a string is a well-formed PubMed Central ID string (the pmcid family).
checking whether a string is a well-formed researcher identifier string (the orcid family).
checking whether a serial number passes the ISSN check digit (the issn family).
checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family).
checking whether a URL is well-formed (the url family).
checking whether a string is a well-formed ror string (the ror family).
checking whether a string is a well-formed virtual authority file identifier string (the viaf family).
checking whether a string is a well-formed wikidata identifier string (the wikidata family).
checking whether a string is a well-formed integrated authority file identifier string (the gnd family).
checking whether a string is a well-formed software-heritage string (the swh family).
checking whether a string is a well-formed openalex identifier string (the openalex family).
checking whether a string is a well-formed name identifier string (the isni family).
checking whether a library identifier string is well-formed (the isil family).
checking whether a string is a well-formed text-content string (the istc family).
checking whether a string is a well-formed science-resource string (the cstr family).
checking whether a string is a well-formed research-resource string (the rrid family).
checking whether a string is a well-formed uniform resource name string (the urn family).
checking whether a string is a well-formed package url string (the package-url family).
checking whether a string is a well-formed astrophysics source code identifier string (the ascl family).
checking whether a string is a well-formed life science identifier string (the lsid family).
checking whether a string is a well-formed persistent uniform resource locator string (the purl family).
checking whether a barcode number string is well-formed (the ean family).
checking whether a barcode number string is well-formed (the gtin family).
checking whether a card number is well-formed (the credit-card family).
checking whether an email address is well-formed (the email family).
checking whether a phone number is well-formed (the phone family).
checking whether a universally unique identifier string is well-formed (the uuid family).
checking whether a string is a well-formed six-letter classification string (the cfi family).
checking whether a creditor-reference string is well-formed (the creditor-reference family).
reading a classification string out of a document (the classification-code-extraction family).
looking a string up by its classification code (the classification-code-lookup family).
assigning a new classification code to a string (the classification-code-assignment family).
checking whether a string is a well-formed hal identifier string (the hal family).
checking whether input is checked at all (the generic validation family).
checking whether a bank account number passes the IBAN check digit (the IBAN-validation family).
checking whether a version string is a well-formed semantic version (the semver-validation family).
checking whether a hardware address string is well-formed (the MAC-address-validation family).
checking whether a business identifier code string is well-formed (the BIC-validation family).
checking whether a cron-expression string is well-formed (the cron-expression-validation family).
turning a cron-expression string into a human-readable sentence (the cron-expression-description family).
checking whether anything runs on a schedule (the scheduled-execution family).
checking whether a date string is well-formed (the date-validation family).
checking whether a call times out (the timeout family).
checking whether a payment is processed (the payment-processing family).
reading a card number out of a document (the credit-card-extraction family).
checking whether a user is authenticated (the auth family).
hashing a password (the password-hashing family).
generating a password (the password-generation family).
encrypting a PDF (the PDF-encryption family).
sending an email (the email-sending family).
sending a text message (the SMS-sending family).
reading data out of a document (the document-extraction family).
scanning a barcode (the barcode-scanning family).
checking whether a password is strong (the password-strength family).
checking whether a document matches a JSON Schema (the JSON-Schema-validation family).
checking whether a domain name is well-formed (the domain-validation family).
checking whether an IP address is well-formed (the IP-validation family).
parsing JSON (the JSON-parsing family).
matching a regular expression (the regex family).
parsing a URL (the URL-parsing family).
fetching a URL (the URL-fetching family).
resolving a domain name (the DNS family).
generating a barcode (the barcode-generation family).
reading an account number out of a document (the account-extraction family).
reading a vehicle identification number out of a document (the VIN-extraction family).
decoding a vehicle identification number (the VIN-decoding family).
looking up a vehicle identification number's history (the VIN-history-lookup family).
checking whether a hex color string is well-formed (the hex-color-validation family).
checking whether a chemical registry number string is well-formed (the CASRN-validation family).
checking whether a stock-exchange identifier string is well-formed (the SEDOL-validation family).
checking whether a securities identifier string is well-formed (the ISIN-validation family).
looking up a securities identifier's record (the ISIN-record-query family).
reading a securities identifier out of a document (the ISIN-extraction family).
checking whether a security identifier string is well-formed (the CUSIP-validation family).
checking whether a device identifier string is well-formed (the IMEI-validation family).
checking whether a mobile equipment identifier string is well-formed (the MEID-validation family).
checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family).
checking whether a music number string is well-formed (the ISMN-validation family).
checking whether an audiovisual number string is well-formed (the ISAN-validation family).
checking whether a release identifier string is well-formed (the GRid-validation family).
checking whether a serial number string is well-formed (the generic-serial-number family).
checking whether a financial instrument identifier string is well-formed (the FIGI-validation family).
looking up a financial instrument identifier's record (the FIGI-record-query family).
reading a financial instrument identifier out of a document (the FIGI-extraction family).
checking whether a recording code string is well-formed (the ISRC-validation family).
checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family).
checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family).
checking whether a Tron address string is well-formed (the Tron-address-validation family).
checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family).
checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family).
checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family).
checking whether a transaction hash string is well-formed (the transaction-hash-validation family).
checking whether a private key string is well-formed (the private-key-validation family).
looking up a balance or transactions on a block explorer (the block-explorer family).
generating an address (the address-generation family).
reading an address out of a document (the address-extraction family).
confirming receipt of a payment (the payment-receipt family).
reading a spreadsheet (the spreadsheet-reading family).
generating a spreadsheet (the spreadsheet-generation family).
reading a Word document (the Word-reading family).
generating a Word document (the Word-generation family).
reading a presentation (the presentation-reading family).
generating a presentation (the presentation-generation family).
extracting text from a PDF (the PDF-extraction family).
generating a PDF (the PDF-generation family).
merging PDFs (the PDF-merging family).
splitting a PDF (the PDF-splitting family).
rotating a PDF (the PDF-rotation family).
filling a PDF form (the PDF-form-filling family).
watermarking a PDF (the PDF-watermarking family).
redacting a PDF (the PDF-redaction family).
compressing a PDF (the PDF-compression family).
annotating a PDF (the PDF-annotation family).
checking whether a container number string is well-formed (the container-number-validation family).
checking whether a ship number string is well-formed (the IMO-validation family).
checking whether a subscriber identity string is well-formed (the IMSI-validation family).
checking whether a tax identifier string is well-formed (the VATIN-validation family).
checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family).
checking whether a classification string is well-formed (the classification-validation family).
checking whether a six-character classification string is well-formed (the CFI-validation family).

## Limitations

A conversion call builds a landing address and never judges a string.
A network fetch asks a service for a record and never judges a string.
A direct parse is a shape check, not a library judgement.
A Handle call judges a wider namespace and is not recognised.
A DOI call judges a digital object identifier string and is not recognised.
An arXiv call judges a preprint identifier string and is not recognised.
A PMID call judges a bare integer string and is not recognised.
A VIAF call judges a virtual authority file identifier string and is not recognised.
An ISBN call judges a book number string and is not recognised.
An ISSN call judges a serial number string and is not recognised.
An ARK call judges an archival resource key string and is not recognised.
The validators package does not provide the relevant route.
The stdnum package does not provide the relevant route.
Strings, comments, imports and bare references do not establish a call.
Syntax errors prevent source evidence.
Calls split across modules do not combine into evidence.
A subprocess invocation does not count.
Roadmap, changelog and TODO prose can produce claims without implemented code.
The library does not establish registration of any string.
There is no check digit, so any nineteen-character shape passes the shape check.
The year leg accepts any four digits: 9999ApJ...912...45S is accepted.
The journal abbreviation is not checked: 2021apj...912...45s is accepted.
The final character may be a letter, a dot, or a colon: 2021ApJ...912...45: is accepted.
An optional ads prefix is accepted: ads:2021ApJ...912...45S is accepted.
An optional uppercase ADS prefix is accepted: ADS:2021ApJ...912...45S is accepted.
A mixed-case prefix is rejected: Ads:2021ApJ...912...45S is rejected.
A twenty-character string fails the shape check: 2021ApJ...912...45SS is rejected.
An eighteen-character string fails the shape check: 2021ApJ...912...45 is rejected.
A leading space fails the shape check.
A trailing space fails the shape check.
A trailing newline passes the shape check.
A trailing tab fails the shape check.
A trailing carriage return fails the shape check.
A fullwidth digit passes the shape check.
A fullwidth final letter passes the shape check.
A space inside the code fails the shape check: 2021ApJ...912...4 5S is rejected.
A bare DOI fails the shape check: 10.1000/xyz is rejected.
An empty string fails the shape check.
A conversion call never judges: to_url builds a landing address for an ADS code.
A normalizing call never judges: normalize_ads raises an error for garbage input.
A normalizing call through normalize_pid returns an empty string unchanged for empty input.
A detection call on an ADS code returns ads.
A detection call on a DOI returns doi and handle.
A detection call on garbage returns nothing.
An integer input raises an error instead of judging.
A None input raises an error instead of judging.
A bytes input raises an error instead of judging.
A URL call rejects an ADS code and is not recognised.
A Handle call returns no match for an ADS code and is not recognised.
An IRI call accepts an ads-prefixed code and is not recognised.
The predicate returns a match object or None, not a boolean.
The judgement is never whether a record exists.
The shape is fixed: nineteen characters after an optional prefix.
An ASCL identifier fails the shape check: ascl:2101.001 is rejected.
The middle characters accept any non-space character.
A direct regular-expression match is a regex match, not a validation call.
The ADS application programming interface client fetches records and never judges a string.
