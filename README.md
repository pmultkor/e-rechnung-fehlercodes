# E-Rechnung: Fehlercodes des KoSIT-Validators mit Beispielen

[![KoSIT-Prüfung](https://github.com/pmultkor/e-rechnung-fehlercodes/actions/workflows/pruefen.yml/badge.svg)](https://github.com/pmultkor/e-rechnung-fehlercodes/actions/workflows/pruefen.yml)

[English](README.en.md)

Der KoSIT-Validator meldet Fehler in einer XRechnung oder ZUGFeRD-Datei mit Codes wie `BR-DE-15` oder `BR-CO-10`. Hier steht zu jedem häufigen Code:
- eine Rechnung, die genau diesen Fehler auslöst;
- was darin anders ist als in einer gültigen Rechnung;
- wie man den Fehler behebt.

Alle Beispiele sind mit dem KoSIT-Validator geprüft. Die Versionen stehen in [VERSIONEN.md](VERSIONEN.md).

Die Regeln BR-DE-* gelten nur für XRechnung, auch für ZUGFeRD im Profil XRECHNUNG. Eine ZUGFeRD-Datei im Profil EN 16931 prüft KoSIT ohne sie.

## Aufbau

- [`beispiele/richtig.xml`](beispiele/richtig.xml) ist eine gültige XRechnung 3.0 in der Syntax CII. KoSIT nimmt sie ohne eine einzige Meldung an.
- `regeln/<CODE>/falsch.xml` ist dieselbe Rechnung mit genau einer Änderung, die den Fehler auslöst.
- `regeln/<CODE>/README.md` zeigt die Änderung als Diff, das Ergebnis von KoSIT und wie man den Fehler behebt.

Alle Firmen, Adressen und Nummern sind erfunden. Die IBAN ist eine verbreitete Muster-IBAN mit gültiger Prüfziffer: bitte nichts überweisen. Echte Rechnungen enthält dieses Repository nicht.

## Die Regeln

<!-- TABELLE -->
| Regel | Was fehlt oder falsch ist | KoSIT |
|---|---|---|
| [BR-DE-1](regeln/BR-DE-1/) | Zahlungsangaben fehlen (BG-16) | error, abgelehnt |
| [BR-DE-2](regeln/BR-DE-2/) | Kontakt des Verkäufers fehlt (BG-6) | error, abgelehnt |
| [BR-DE-6](regeln/BR-DE-6/) | Telefonnummer des Verkäufers fehlt (BT-42) | error, abgelehnt |
| [BR-DE-27](regeln/BR-DE-27/) | Telefonnummer mit weniger als drei Ziffern (BT-42) | warning, angenommen |
| [BR-DE-28](regeln/BR-DE-28/) | E-Mail-Adresse des Verkäufers ungültig (BT-43) | warning, angenommen |
| [BR-DE-15](regeln/BR-DE-15/) | Käuferreferenz fehlt (BT-10) | error, abgelehnt |
| [BR-DE-16](regeln/BR-DE-16/) | Weder USt-IdNr. noch Steuernummer des Verkäufers | error, abgelehnt |
| [BR-DE-17](regeln/BR-DE-17/) | Rechnungsart-Code nicht vorgesehen (BT-3) | warning, angenommen |
| [BR-DE-18](regeln/BR-DE-18/) | Skonto falsch formatiert (BT-20) | error, abgelehnt |
| [BR-DE-19](regeln/BR-DE-19/) | IBAN ungültig (BT-84) | warning, angenommen |
| [BR-DE-21](regeln/BR-DE-21/) | BT-24 nennt nicht XRechnung 3.0 | -, kein Szenario |
| [BR-DE-22](regeln/BR-DE-22/) | Zwei Anhänge mit gleichem Dateinamen | error, abgelehnt |
| [BR-DE-26](regeln/BR-DE-26/) | Korrigierte Rechnung ohne Bezug auf die ursprüngliche (BG-3) | warning, angenommen |
| [BR-DE-TMP-32](regeln/BR-DE-TMP-32/) | Liefer- oder Leistungsdatum fehlt | information, angenommen |
| [BR-CO-09](regeln/BR-CO-09/) | USt-IdNr. ohne Länderkennzeichen | error, abgelehnt |
| [BR-CO-10](regeln/BR-CO-10/) | Summe der Positionen stimmt nicht (BT-106) | error, abgelehnt |
| [BR-CO-14](regeln/BR-CO-14/) | Umsatzsteuer gesamt passt nicht zur Aufschlüsselung (BT-110) | error, abgelehnt |
| [BR-CO-15](regeln/BR-CO-15/) | Bruttobetrag ist nicht Netto plus Umsatzsteuer (BT-112) | error, abgelehnt |
| [BR-CO-16](regeln/BR-CO-16/) | Zahlbetrag stimmt nicht (BT-115) | error, abgelehnt |
| [BR-CO-17](regeln/BR-CO-17/) | Steuerbetrag passt nicht zu Basis und Steuersatz (BT-117) | error, abgelehnt |
| [BR-CO-26](regeln/BR-CO-26/) | Verkäufer nicht identifizierbar | error, abgelehnt |
| [BR-S-02](regeln/BR-S-02/) | Kategorie S ohne USt-IdNr. oder Steuernummer des Verkäufers | error, abgelehnt |
| [BR-S-05](regeln/BR-S-05/) | Kategorie S mit Steuersatz 0 in einer Position (BT-152) | error, abgelehnt |
| [BR-S-08](regeln/BR-S-08/) | Nettobetrag je Steuersatz stimmt nicht (BT-116) | error, abgelehnt |
| [CII-SR-465](regeln/CII-SR-465/) | Kontaktstelle doppelt angegeben (BT-41) | warning, abgelehnt |
| [PEPPOL-EN16931-R010](regeln/PEPPOL-EN16931-R010/) | Elektronische Adresse des Käufers fehlt (BT-49) | error, abgelehnt |
| [PEPPOL-EN16931-R008](regeln/PEPPOL-EN16931-R008/) | Leeres Element im XML | error, abgelehnt |
<!-- /TABELLE -->

**Stufen:**
- **error**: KoSIT lehnt die Datei ab.
- **warning**: Die Datei wird in der Regel angenommen. CII-SR-465 ist eine Ausnahme, siehe dort.
- **information**: nur ein Hinweis.

Manche Beispiele lösen neben ihrer Regel eine zweite aus, weil die beiden Regeln dieselben Werte prüfen. Das steht dann auf der Seite der Regel.

## Selbst prüfen

Mit dem eigenen KoSIT-Validator. Downloads und Startbefehl stehen in [VERSIONEN.md](VERSIONEN.md). Wenn der Validator läuft:

```
python werkzeuge/pruefen.py http://127.0.0.1:8080
```

Das Skript schickt die gültige Rechnung und alle fehlerhaften an den Validator. Es meldet, ob jede Datei genau den erwarteten Code auslöst. Es braucht nur Python 3.9 oder neuer, ohne weitere Pakete.

`werkzeuge/erzeugen.py` erzeugt die fehlerhaften Dateien neu aus `beispiele/richtig.xml`. `werkzeuge/beschreiben.py` schreibt die Regelseiten.

Ohne eigene Installation lässt sich eine Datei im Browser prüfen: [E-Rechnung-Validator von Rechpost](https://rechpost.com/e-rechnung-validator/), kostenlos und ohne Anmeldung. Er prüft mit KoSIT und Mustang und erklärt jede Meldung auf Deutsch.

## Was hier nicht steht

- Ob eine Rechnung inhaltlich stimmt und die Vorsteuer abgezogen werden darf, entscheidet kein Validator. Die Beispiele ersetzen keine steuerliche Beratung.
- Die Texte der Meldungen stehen im Prüfbericht von KoSIT. Hier stehen sie nicht noch einmal.
- ZUGFeRD-PDF (PDF/A-3) prüft KoSIT nicht. Das macht zum Beispiel Mustang.

## Verwandt

- [Codelisten für XRechnung und ZUGFeRD auf Deutsch](https://github.com/pmultkor/e-rechnung-codelisten): Rechnungsart, Zahlungsart, USt-Kategorie, Einheiten und mehr, als CSV und JSON

## Mitmachen

Fehler gefunden oder einen Code, der hier fehlt? Bitte ein Issue anlegen, am besten mit der Meldung aus dem Prüfbericht. Echte Rechnungen bitte nicht hochladen.

## Lizenz

[MIT](LICENSE). Herausgegeben von [Rechpost](https://rechpost.com/).
