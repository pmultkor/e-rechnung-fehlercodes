"""Erzeugt aus beispiele/richtig.xml je Regel eine fehlerhafte Datei regeln/<REGEL>/falsch.xml.

Jede Änderung ist absichtlich klein: genau eine Stelle weicht von der gültigen Rechnung ab.
Nur Python-Standardbibliothek. Aufruf aus dem Wurzelverzeichnis des Repositorys:
    python werkzeuge/erzeugen.py
"""

from __future__ import annotations

import copy
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NS = {
    "rsm": "urn:un:unece:uncefact:data:standard:CrossIndustryInvoice:100",
    "ram": "urn:un:unece:uncefact:data:standard:ReusableAggregateBusinessInformationEntity:100",
    "udt": "urn:un:unece:uncefact:data:standard:UnqualifiedDataType:100",
    "qdt": "urn:un:unece:uncefact:data:standard:QualifiedDataType:100",
}
for prefix, uri in NS.items():
    ET.register_namespace(prefix, uri)

HEADER = (
    "<!-- Synthetische Beispielrechnung, absichtlich fehlerhaft: {rule}. "
    "Firmen, Adressen und Nummern sind erfunden, die IBAN ist eine Muster-IBAN. -->\n"
)
TX = "rsm:SupplyChainTradeTransaction"
AGR = f"{TX}/ram:ApplicableHeaderTradeAgreement"
SELLER = f"{AGR}/ram:SellerTradeParty"
CONTACT = f"{SELLER}/ram:DefinedTradeContact"
SETTLE = f"{TX}/ram:ApplicableHeaderTradeSettlement"
SUM = f"{SETTLE}/ram:SpecifiedTradeSettlementHeaderMonetarySummation"
TAX = f"{SETTLE}/ram:ApplicableTradeTax"
LINE = f"{TX}/ram:IncludedSupplyChainTradeLineItem"


def q(tag: str) -> str:
    prefix, local = tag.split(":")
    return f"{{{NS[prefix]}}}{local}"


def find(root: ET.Element, path: str) -> ET.Element:
    el = root.find(path, NS)
    assert el is not None, path
    return el


def remove(root: ET.Element, path: str) -> None:
    parent_path = path.rpartition("/")[0]
    find(root, parent_path).remove(find(root, path))


def set_text(root: ET.Element, path: str, value: str) -> None:
    find(root, path).text = value


def insert_before(root: ET.Element, parent_path: str, before_tag: str, new: ET.Element) -> None:
    parent = find(root, parent_path)
    parent.insert(list(parent).index(find(parent, before_tag)), new)


def el(tag: str, text: str | None = None, **attrib: str) -> ET.Element:
    e = ET.Element(q(tag), attrib)
    e.text = text
    return e


def amounts(root: ET.Element, *, tax: str, grand: str, due: str) -> None:
    set_text(root, f"{SUM}/ram:TaxTotalAmount", tax)
    set_text(root, f"{SUM}/ram:GrandTotalAmount", grand)
    set_text(root, f"{SUM}/ram:DuePayableAmount", due)


def no_tax_id(root: ET.Element) -> None:
    """Weder USt-IdNr. noch Steuernummer; die Handelsregisternummer (BT-30) bleibt,
    damit nur die Regeln zur Steuer-ID anschlagen und nicht BR-CO-26."""
    remove(root, f"{SELLER}/ram:SpecifiedTaxRegistration")
    legal = el("ram:SpecifiedLegalOrganization")
    legal.append(el("ram:ID", "HRB 123456"))
    insert_before(root, SELLER, "ram:DefinedTradeContact", legal)


def tax_number_only(root: ET.Element) -> None:
    """Nur eine Steuernummer (BT-32), keine USt-IdNr. und keine andere Kennung des Verkäufers."""
    tax_id = find(root, f"{SELLER}/ram:SpecifiedTaxRegistration/ram:ID")
    tax_id.set("schemeID", "FC")
    tax_id.text = "12/345/67890"


def attachment(name: str, doc_id: str) -> ET.Element:
    doc = el("ram:AdditionalReferencedDocument")
    doc.append(el("ram:IssuerAssignedID", doc_id))
    doc.append(el("ram:TypeCode", "916"))
    doc.append(el("ram:Name", "Stundennachweis"))
    # Ein winziger PDF-Kopf in Base64; der Inhalt spielt für die Regel keine Rolle.
    doc.append(
        el("ram:AttachmentBinaryObject", "JVBERi0xLjQKJUJlaXNwaWVs", mimeCode="application/pdf", filename=name)
    )
    return doc


def same_attachment_name(root: ET.Element) -> None:
    agr = find(root, AGR)
    index = list(agr).index(find(agr, "ram:BuyerTradeParty")) + 1
    agr.insert(index, attachment("stundennachweis.pdf", "A-1"))
    agr.insert(index + 1, attachment("stundennachweis.pdf", "A-2"))


def skonto_with_comma(root: ET.Element) -> None:
    # Richtig wäre "#SKONTO#TAGE=7#PROZENT=2.00#" mit Punkt, danach ein Zeilenumbruch.
    set_text(root, f"{SETTLE}/ram:SpecifiedTradePaymentTerms/ram:Description", "#SKONTO#TAGE=7#PROZENT=2,00#\n")


def two_contact_names(root: ET.Element) -> None:
    insert_before(root, CONTACT, "ram:TelephoneUniversalCommunication", el("ram:DepartmentName", "Buchhaltung"))


def empty_element(root: ET.Element) -> None:
    find(root, f"{LINE}/ram:SpecifiedTradeProduct").insert(0, el("ram:SellerAssignedID", ""))


def wrong_vat_amount(root: ET.Element) -> None:
    # 50.00 statt 57.00. Eine Abweichung bis 1.00 lässt das CEN-Schematron für CII durchgehen.
    set_text(root, f"{TAX}/ram:CalculatedAmount", "50.00")
    amounts(root, tax="50.00", grand="350.00", due="350.00")


def wrong_basis(root: ET.Element) -> None:
    set_text(root, f"{TAX}/ram:BasisAmount", "290.00")
    set_text(root, f"{TAX}/ram:CalculatedAmount", "55.10")
    amounts(root, tax="55.10", grand="355.10", due="355.10")


MUTATIONS = {
    "BR-DE-1": lambda r: remove(r, f"{SETTLE}/ram:SpecifiedTradeSettlementPaymentMeans"),
    "BR-DE-2": lambda r: remove(r, CONTACT),
    "BR-DE-6": lambda r: remove(r, f"{CONTACT}/ram:TelephoneUniversalCommunication"),
    "BR-DE-27": lambda r: set_text(r, f"{CONTACT}/ram:TelephoneUniversalCommunication/ram:CompleteNumber", "+49"),
    "BR-DE-28": lambda r: set_text(
        r, f"{CONTACT}/ram:EmailURIUniversalCommunication/ram:URIID", "rechnung.muster-haustechnik.example"
    ),
    "BR-DE-15": lambda r: remove(r, f"{AGR}/ram:BuyerReference"),
    "BR-DE-16": no_tax_id,
    "BR-DE-17": lambda r: set_text(r, "rsm:ExchangedDocument/ram:TypeCode", "393"),
    "BR-DE-18": skonto_with_comma,
    "BR-DE-19": lambda r: set_text(
        r,
        f"{SETTLE}/ram:SpecifiedTradeSettlementPaymentMeans/ram:PayeePartyCreditorFinancialAccount/ram:IBANID",
        "DE02120300000000202052",
    ),
    "BR-DE-21": lambda r: set_text(
        r,
        "rsm:ExchangedDocumentContext/ram:GuidelineSpecifiedDocumentContextParameter/ram:ID",
        "urn:cen.eu:en16931:2017#compliant#urn:xeinkauf.de:kosit:xrechnung_2.3",
    ),
    "BR-DE-22": same_attachment_name,
    "BR-DE-26": lambda r: set_text(r, "rsm:ExchangedDocument/ram:TypeCode", "384"),
    "BR-DE-TMP-32": lambda r: remove(r, f"{TX}/ram:ApplicableHeaderTradeDelivery/ram:ActualDeliverySupplyChainEvent"),
    "BR-CO-09": lambda r: set_text(r, f"{SELLER}/ram:SpecifiedTaxRegistration/ram:ID", "123456789"),
    "BR-CO-10": lambda r: set_text(r, f"{SUM}/ram:LineTotalAmount", "310.00"),
    "BR-CO-14": lambda r: amounts(r, tax="58.00", grand="358.00", due="358.00"),
    "BR-CO-15": lambda r: amounts(r, tax="57.00", grand="360.00", due="360.00"),
    "BR-CO-16": lambda r: set_text(r, f"{SUM}/ram:DuePayableAmount", "350.00"),
    "BR-CO-17": wrong_vat_amount,
    "BR-CO-26": tax_number_only,
    "BR-S-02": no_tax_id,
    "BR-S-05": lambda r: set_text(
        r, f"{LINE}/ram:SpecifiedLineTradeSettlement/ram:ApplicableTradeTax/ram:RateApplicablePercent", "0"
    ),
    "BR-S-08": wrong_basis,
    "CII-SR-465": two_contact_names,
    "PEPPOL-EN16931-R010": lambda r: remove(r, f"{AGR}/ram:BuyerTradeParty/ram:URIUniversalCommunication"),
    "PEPPOL-EN16931-R008": empty_element,
}


GOOD_HEADER = (
    "<!-- Synthetische Beispielrechnung: Firmen, Adressen und Nummern sind erfunden. Die IBAN ist eine "
    "verbreitete Muster-IBAN mit gültiger Prüfziffer: bitte nichts überweisen. -->\n"
)


def write(tree: ET.ElementTree, out: Path, header: str) -> None:
    ET.indent(tree, space="  ")
    body = ET.tostring(tree.getroot(), encoding="unicode")
    out.write_text('<?xml version="1.0" encoding="UTF-8"?>\n' + header + body + "\n", encoding="utf-8", newline="\n")


def main() -> None:
    good = ROOT / "beispiele" / "richtig.xml"
    base = ET.parse(good)
    # Die gültige Rechnung in derselben Schreibweise wie die fehlerhaften, damit ein Diff nur die Änderung zeigt.
    write(copy.deepcopy(base), good, GOOD_HEADER)
    for rule, mutate in MUTATIONS.items():
        tree = copy.deepcopy(base)
        mutate(tree.getroot())
        out = ROOT / "regeln" / rule / "falsch.xml"
        out.parent.mkdir(parents=True, exist_ok=True)
        write(tree, out, HEADER.format(rule=rule))
    print(f"{len(MUTATIONS)} Dateien geschrieben")


if __name__ == "__main__":
    main()
