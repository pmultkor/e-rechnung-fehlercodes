# German e-invoices: KoSIT validator error codes with examples

[![KoSIT-Prüfung](https://github.com/pmultkor/e-rechnung-fehlercodes/actions/workflows/pruefen.yml/badge.svg)](https://github.com/pmultkor/e-rechnung-fehlercodes/actions/workflows/pruefen.yml)

[Deutsch](README.md)

The KoSIT validator reports problems in an XRechnung or ZUGFeRD file with codes such as `BR-DE-15` or `BR-CO-10`. For each common code, this repository gives:
- an invoice that triggers exactly this error;
- what differs from a valid invoice;
- how to fix it.

Every example is checked with the KoSIT validator. The versions are in [VERSIONEN.md](VERSIONEN.md).

The BR-DE-* rules apply only to XRechnung, including ZUGFeRD in the XRECHNUNG profile. KoSIT checks a ZUGFeRD file in the EN 16931 profile without them.

## Layout

- [`beispiele/richtig.xml`](beispiele/richtig.xml) is a valid XRechnung 3.0 invoice in CII syntax. KoSIT accepts it without a single message.
- `regeln/<CODE>/falsch.xml` is the same invoice with exactly one change, which triggers the error.
- `regeln/<CODE>/README.md` shows the change as a diff, the KoSIT result and the fix. These pages are in German.

All companies, addresses and numbers are made up. The IBAN is a widely used sample IBAN with a valid check digit: please do not send money to it. This repository contains no real invoices.

## Run the checks yourself

Start a KoSIT validator in daemon mode. Downloads and the command are in [VERSIONEN.md](VERSIONEN.md). Then run:

```
python werkzeuge/pruefen.py http://127.0.0.1:8080
```

The script sends the valid invoice and every broken one to the validator. It reports whether each file triggers exactly the expected code. It needs Python 3.9 or newer and no packages.

To check a single file in the browser, without installing anything: [Rechpost e-invoice validator](https://rechpost.com/en/e-invoice-validator/). It is free, needs no sign-up, runs KoSIT and Mustang, and explains every message.

## Not covered

- No validator tells you whether an invoice is correct in substance or whether input VAT is deductible. The examples are not tax advice.
- The message texts are in the KoSIT report and are not repeated here.
- KoSIT does not check the PDF/A-3 part of a ZUGFeRD file. Tools such as Mustang do.

## Related

- [XRechnung and ZUGFeRD code lists explained](https://github.com/pmultkor/e-rechnung-codelisten), as CSV and JSON

## License

[MIT](LICENSE). Published by [Rechpost](https://rechpost.com/).
