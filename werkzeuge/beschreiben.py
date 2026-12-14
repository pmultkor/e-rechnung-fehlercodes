"""Schreibt regeln/<REGEL>/README.md und die Regeltabelle im README.md aus den Texten unten.

Die Ergebnisse (Stufe, angenommen/abgelehnt, weitere Meldungen) sind die von werkzeuge/pruefen.py
mit den Versionen aus VERSIONEN.md. Ändert sich dort etwas, hier nachziehen.
Aufruf aus dem Wurzelverzeichnis des Repositorys:
    python werkzeuge/beschreiben.py
"""

from __future__ import annotations

import difflib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://rechpost.com"

# rule: (Titel, was im Beispiel geändert ist, wie beheben, Stufe, angenommen?, weitere Meldungen, Hinweis)
RULES: dict[str, tuple[str, str, str, str, bool, str, str]] = {
    "BR-DE-1": (
        "Zahlungsangaben fehlen (BG-16)",
        "Der Block `ram:SpecifiedTradeSettlementPaymentMeans` mit Zahlungsart und IBAN ist entfernt.",
        "Zahlungsart (BT-81, etwa 58 für SEPA-Überweisung) und bei Überweisung die IBAN (BT-84) in die "
        "strukturierten Rechnungsdaten aufnehmen. Eine Bankverbindung nur in der Fußzeile der PDF reicht nicht.",
        "error", False, "", "",
    ),
    "BR-DE-2": (
        "Kontakt des Verkäufers fehlt (BG-6)",
        "`ram:DefinedTradeContact` des Verkäufers ist entfernt.",
        "Kontaktstelle (BT-41), Telefon (BT-42) und E-Mail (BT-43) des Verkäufers angeben.",
        "error", False, "", "",
    ),
    "BR-DE-6": (
        "Telefonnummer des Verkäufers fehlt (BT-42)",
        "Die Telefonnummer im Kontakt des Verkäufers ist entfernt.",
        "Eine Telefonnummer mit mindestens drei Ziffern angeben.",
        "error", False, "BR-DE-27 (warning)", "",
    ),
    "BR-DE-27": (
        "Telefonnummer mit weniger als drei Ziffern (BT-42)",
        "Die Telefonnummer lautet nur `+49`.",
        "Die vollständige Telefonnummer eintragen.",
        "warning", True, "", "Eine Warnung: KoSIT nimmt die Datei trotzdem an.",
    ),
    "BR-DE-28": (
        "E-Mail-Adresse des Verkäufers ungültig (BT-43)",
        "Der E-Mail-Adresse im Kontakt des Verkäufers fehlt das `@`.",
        "Eine gültige E-Mail-Adresse eintragen.",
        "warning", True, "", "Eine Warnung: KoSIT nimmt die Datei trotzdem an.",
    ),
    "BR-DE-15": (
        "Käuferreferenz fehlt (BT-10)",
        "`ram:BuyerReference` ist entfernt.",
        "Die Käuferreferenz eintragen, die der Kunde vorgibt. Bei Rechnungen an öffentliche Auftraggeber ist "
        "das in der Regel die Leitweg-ID. Gibt der Kunde keine Referenz vor, bei ihm nachfragen.",
        "error", False, "", "",
    ),
    "BR-DE-16": (
        "Weder USt-IdNr. noch Steuernummer des Verkäufers",
        "`ram:SpecifiedTaxRegistration` des Verkäufers ist entfernt. Dafür steht eine Handelsregisternummer "
        "(BT-30) drin, damit nicht zusätzlich BR-CO-26 anschlägt.",
        "USt-IdNr. (BT-31, `schemeID=\"VA\"`) oder Steuernummer (BT-32, `schemeID=\"FC\"`) angeben.",
        "error", False, "BR-S-02 (error)", "Dieselbe Datei löst auch BR-S-02 aus.",
    ),
    "BR-DE-17": (
        "Rechnungsart-Code nicht vorgesehen (BT-3)",
        "Der Rechnungsart-Code ist 393 (Factored invoice) statt 380.",
        "Für XRechnung einen der vorgesehenen Codes verwenden: 326, 380, 384, 389, 381, 875, 876 oder 877.",
        "warning", True, "", "Eine Warnung: KoSIT nimmt die Datei trotzdem an.",
    ),
    "BR-DE-18": (
        "Skonto falsch formatiert (BT-20)",
        "In den Zahlungsbedingungen steht `#SKONTO#TAGE=7#PROZENT=2,00#`, mit Dezimalkomma.",
        "Den Prozentwert mit Punkt und zwei Nachkommastellen schreiben, `#SKONTO#TAGE=7#PROZENT=2.00#`, "
        "und die Zeile mit einem Zeilenumbruch abschließen.",
        "error", False, "", "",
    ),
    "BR-DE-19": (
        "IBAN ungültig (BT-84)",
        "Die letzte Ziffer der IBAN ist geändert, die Prüfziffer stimmt nicht mehr.",
        "Die IBAN prüfen und richtig eintragen.",
        "warning", True, "",
        "Eine Warnung: KoSIT nimmt die Datei an. Banken weisen eine IBAN mit falscher Prüfziffer in der Regel "
        "schon bei der Eingabe zurück.",
    ),
    "BR-DE-21": (
        "BT-24 nennt nicht XRechnung 3.0",
        "BT-24 trägt die Kennung von XRechnung 2.3 statt 3.0.",
        "Die Kennung der XRechnung-Version verwenden, nach der die Datei gebaut ist. Nur die Kennung zu "
        "ändern reicht nicht: Damit erklärt die Datei, alle Regeln dieser Version zu erfüllen.",
        "-", False, "",
        "KoSIT mit der Konfiguration XRechnung 3.0.2 meldet BR-DE-21 hier nicht: Die Datei passt zu keinem "
        "Szenario und wird ohne Regelmeldung abgelehnt. Die Meldung BR-DE-21 erscheint bei Werkzeugen, die "
        "die XRechnung-Regeln auf eine Datei mit anderer Kennung anwenden.",
    ),
    "BR-DE-22": (
        "Zwei Anhänge mit gleichem Dateinamen",
        "Zwei Anhänge heißen beide `stundennachweis.pdf`.",
        "Jedem Anhang einen eigenen Dateinamen geben.",
        "error", False, "CII-SR-475 (warning), CII-SR-476 (warning)", "",
    ),
    "BR-DE-26": (
        "Korrigierte Rechnung ohne Bezug auf die ursprüngliche (BG-3)",
        "Rechnungsart-Code 384 (Corrected invoice), aber kein `ram:InvoiceReferencedDocument`.",
        "Die Nummer der ursprünglichen Rechnung (BT-25) angeben, möglichst mit ihrem Datum (BT-26).",
        "warning", True, "", "Eine Warnung: KoSIT nimmt die Datei trotzdem an.",
    ),
    "BR-DE-TMP-32": (
        "Liefer- oder Leistungsdatum fehlt",
        "`ram:ActualDeliverySupplyChainEvent` mit dem Lieferdatum ist entfernt.",
        "Das Lieferdatum (BT-72) oder den Leistungszeitraum (BG-14) angeben, oder je Position einen "
        "Zeitraum (BG-26). Das gilt auch dann, wenn das Datum dem Rechnungsdatum entspricht.",
        "information", True, "",
        "KoSIT meldet das nur als Information. Umsatzsteuerlich gehört der Zeitpunkt der Lieferung oder "
        "sonstigen Leistung aber grundsätzlich zu den Pflichtangaben einer Rechnung (§ 14 Abs. 4 Satz 1 Nr. 6 "
        "UStG). Ausnahmen gelten etwa für Kleinbetragsrechnungen bis 250 € (§ 33 UStDV).",
    ),
    "BR-CO-09": (
        "USt-IdNr. ohne Länderkennzeichen",
        "Die USt-IdNr. lautet `123456789` statt `DE123456789`.",
        "Die USt-IdNr. mit Länderkennzeichen schreiben. Eine Steuernummer gehört nicht in dieses Feld, "
        "sondern mit `schemeID=\"FC\"` in BT-32.",
        "error", False, "", "",
    ),
    "BR-CO-10": (
        "Summe der Positionen stimmt nicht (BT-106)",
        "BT-106 ist 310.00, die beiden Positionen ergeben 300.00.",
        "Die Summe aus den Nettobeträgen der Positionen berechnen lassen, nicht von Hand eintragen.",
        "error", False, "BR-CO-13 (error)",
        "BR-CO-13 kommt mit, weil der Nettobetrag der Rechnung (BT-109) aus BT-106 abgeleitet wird.",
    ),
    "BR-CO-14": (
        "Umsatzsteuer gesamt passt nicht zur Aufschlüsselung (BT-110)",
        "BT-110 ist 58.00, die Aufschlüsselung ergibt 57.00. Brutto- und Zahlbetrag sind angepasst, damit "
        "nur diese Regel anschlägt.",
        "Die Umsatzsteuer gesamt als Summe der Steuerbeträge je Kategorie berechnen.",
        "error", False, "", "",
    ),
    "BR-CO-15": (
        "Bruttobetrag ist nicht Netto plus Umsatzsteuer (BT-112)",
        "BT-112 ist 360.00 statt 300.00 + 57.00 = 357.00.",
        "Den Bruttobetrag aus Nettobetrag (BT-109) und Umsatzsteuer (BT-110) berechnen.",
        "error", False, "", "",
    ),
    "BR-CO-16": (
        "Zahlbetrag stimmt nicht (BT-115)",
        "BT-115 ist 350.00 statt 357.00, ohne Anzahlung und ohne Rundungsbetrag.",
        "Zahlbetrag (BT-115) = Rechnungsbetrag brutto (BT-112) − bereits gezahlter Betrag (BT-113) + "
        "Rundungsbetrag (BT-114). Ein vor der Rechnung gezahlter Betrag gehört in BT-113. Für "
        "Schlussrechnungen nach Anzahlungsrechnungen gelten zusätzliche umsatzsteuerliche Vorgaben, die "
        "BT-113 allein nicht abbildet.",
        "error", False, "", "",
    ),
    "BR-CO-17": (
        "Steuerbetrag passt nicht zu Basis und Steuersatz (BT-117)",
        "BT-117 ist 50.00, 19 % von 300.00 sind 57.00.",
        "Den Steuerbetrag je Kategorie aus Basis und Steuersatz berechnen lassen.",
        "error", False, "BR-S-09 (error)",
        "Das CEN-Schematron für CII lässt bei BR-CO-17 eine Abweichung bis 1.00 zu. Mit 56.00 statt 57.00 "
        "meldet KoSIT BR-CO-17 deshalb nicht, aber BR-S-09. Die Toleranz ist eine Eigenschaft der Prüfregel, "
        "keine Rundungsregel: Der Steuerbetrag ist Basis × Steuersatz, auf zwei Nachkommastellen gerundet.",
    ),
    "BR-CO-26": (
        "Verkäufer nicht identifizierbar",
        "Statt der USt-IdNr. steht nur die Steuernummer (BT-32) drin. Es gibt weder eine Kennung des "
        "Verkäufers (BT-29) noch eine Registernummer (BT-30).",
        "Die USt-IdNr. (BT-31) angeben, oder eine Registernummer (BT-30) oder eine Kennung des Verkäufers (BT-29).",
        "error", False, "",
        "Umsatzsteuerlich genügt die Steuernummer (§ 14 Abs. 4 Satz 1 Nr. 2 UStG). BR-CO-26 verlangt "
        "zusätzlich eine Kennung, über die der Verkäufer automatisch identifiziert werden kann.",
    ),
    "BR-S-02": (
        "Kategorie S ohne USt-IdNr. oder Steuernummer des Verkäufers",
        "Wie bei BR-DE-16: weder USt-IdNr. noch Steuernummer, dafür eine Handelsregisternummer (BT-30).",
        "USt-IdNr. (BT-31) oder Steuernummer (BT-32) angeben.",
        "error", False, "BR-DE-16 (error)", "Dieselbe Datei löst auch BR-DE-16 aus.",
    ),
    "BR-S-05": (
        "Kategorie S mit Steuersatz 0 in einer Position (BT-152)",
        "In Position 1 ist der Steuersatz 0, die Kategorie bleibt S (steuerpflichtig).",
        "Bei Kategorie S den Steuersatz angeben, der tatsächlich gilt, etwa 19 oder 7. Fällt keine Umsatzsteuer "
        "an, ist S die falsche Kategorie. Welche richtig ist, hängt vom steuerlichen Sachverhalt ab. Bei E, AE, "
        "K, G und O ist zusätzlich ein Befreiungsgrund anzugeben (BT-120 oder BT-121).",
        "error", False, "BR-S-08 (error)",
        "BR-S-08 kommt mit, weil die Position nicht mehr zur Aufschlüsselung mit 19 % passt.",
    ),
    "BR-S-08": (
        "Nettobetrag je Steuersatz stimmt nicht (BT-116)",
        "BT-116 ist 290.00, die Positionen mit 19 % ergeben 300.00. Steuer-, Brutto- und Zahlbetrag passen "
        "zu 290.00, damit nur diese Regel anschlägt.",
        "Die Basis je Steuersatz aus den Positionen sowie den Ab- und Zuschlägen dieses Satzes berechnen.",
        "error", False, "", "",
    ),
    "CII-SR-465": (
        "Kontaktstelle doppelt angegeben (BT-41)",
        "Im Kontakt des Verkäufers stehen ein Personenname und eine Abteilung.",
        "Entweder einen Personennamen oder eine Abteilung angeben, nicht beides. Eines von beiden muss bleiben "
        "(BR-DE-5).",
        "warning", False, "",
        "Die Meldung hat die Stufe warning. Trotzdem lehnt KoSIT 1.6.3 mit der Konfiguration XRechnung 3.0.2 "
        "die Datei ab: Der Prüfschritt mit den Regeln der EN 16931 gilt dann als nicht bestanden.",
    ),
    "PEPPOL-EN16931-R010": (
        "Elektronische Adresse des Käufers fehlt (BT-49)",
        "`ram:URIUniversalCommunication` des Käufers ist entfernt.",
        "Die elektronische Adresse des Käufers mit `schemeID` angeben, etwa `EM` für eine E-Mail-Adresse "
        "oder `0204` für eine Leitweg-ID.",
        "error", False, "", "",
    ),
    "PEPPOL-EN16931-R008": (
        "Leeres Element im XML",
        "In Position 1 steht ein leeres `ram:SellerAssignedID`.",
        "Ein Element ohne Wert weglassen, statt es leer zu schreiben.",
        "error", False, "", "",
    ),
}

FAMILY = [
    ("BR-DE", "Regeln der XRechnung (KoSIT)"),
    ("BR-CO", "Rechenregeln und Bedingungen der EN 16931"),
    ("BR-S", "Umsatzsteuerkategorie S: steuerpflichtig mit Steuersatz, also auch 7 %"),
    ("CII-SR", "Syntaxregeln der EN 16931 für CII"),
    ("PEPPOL", "Peppol-Regeln, die die XRechnung übernimmt"),
]


def diff(rule: str) -> str:
    good = (ROOT / "beispiele" / "richtig.xml").read_text(encoding="utf-8").splitlines()
    bad = (ROOT / "regeln" / rule / "falsch.xml").read_text(encoding="utf-8").splitlines()
    good = [line for line in good if not line.lstrip().startswith(("<!--", "<?xml"))]
    bad = [line for line in bad if not line.lstrip().startswith(("<!--", "<?xml"))]
    lines = difflib.unified_diff(good, bad, "richtig.xml", "falsch.xml", n=2, lineterm="")
    return "\n".join(lines)


def outcome(level: str, accepted: bool) -> str:
    verdict = "angenommen" if accepted else "abgelehnt"
    return f"Stufe **{level}**, Datei **{verdict}**" if level != "-" else f"keine Regelmeldung, Datei **{verdict}**"


def rule_readme(rule: str) -> str:
    title, change, fix, level, accepted, others, note = RULES[rule]
    slug = rule.lower()
    parts = [
        f"# {rule}: {title}",
        "",
        f"**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): {outcome(level, accepted)}.",
    ]
    if others:
        parts.append(f"Außerdem gemeldet: {others}.")
    parts += ["", "## Was in `falsch.xml` geändert ist", "", change, "", "```diff", diff(rule), "```", ""]
    parts += ["## So beheben", "", fix, ""]
    if note:
        parts += ["## Hinweis", "", note, ""]
    parts += [
        "## Mehr dazu",
        "",
        f"- Ausführliche Erklärung mit typischen Ursachen: {SITE}/e-rechnung-fehler/{slug}/",
        f"- English: {SITE}/en/e-invoice-errors/{slug}/",
        f"- Eigene Datei prüfen, kostenlos und ohne Anmeldung: {SITE}/e-rechnung-validator/",
        "",
    ]
    return "\n".join(parts)


def table() -> str:
    rows = ["| Regel | Was fehlt oder falsch ist | KoSIT |", "|---|---|---|"]
    for prefix, _ in FAMILY:
        for rule, (title, *_rest) in RULES.items():
            if rule.startswith(prefix):
                level, accepted = RULES[rule][3], RULES[rule][4]
                verdict = ("angenommen" if accepted else "abgelehnt") if level != "-" else "kein Szenario"
                rows.append(f"| [{rule}](regeln/{rule}/) | {title} | {level}, {verdict} |")
    return "\n".join(rows)


def main() -> None:
    for rule in RULES:
        (ROOT / "regeln" / rule / "README.md").write_text(rule_readme(rule), encoding="utf-8", newline="\n")
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    start, end = "<!-- TABELLE -->", "<!-- /TABELLE -->"
    head, rest = text.split(start, 1)
    tail = rest.split(end, 1)[1]
    readme.write_text(f"{head}{start}\n{table()}\n{end}{tail}", encoding="utf-8", newline="\n")
    print(f"{len(RULES)} Regelseiten und die Tabelle geschrieben")


if __name__ == "__main__":
    main()
