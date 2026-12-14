# BR-CO-16: Zahlbetrag stimmt nicht (BT-115)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **error**, Datei **abgelehnt**.

## Was in `falsch.xml` geändert ist

BT-115 ist 350.00 statt 357.00, ohne Anzahlung und ohne Rundungsbetrag.

```diff
--- richtig.xml
+++ falsch.xml
@@ -140,5 +140,5 @@
         <ram:TaxTotalAmount currencyID="EUR">57.00</ram:TaxTotalAmount>
         <ram:GrandTotalAmount>357.00</ram:GrandTotalAmount>
-        <ram:DuePayableAmount>357.00</ram:DuePayableAmount>
+        <ram:DuePayableAmount>350.00</ram:DuePayableAmount>
       </ram:SpecifiedTradeSettlementHeaderMonetarySummation>
     </ram:ApplicableHeaderTradeSettlement>
```

## So beheben

Zahlbetrag (BT-115) = Rechnungsbetrag brutto (BT-112) − bereits gezahlter Betrag (BT-113) + Rundungsbetrag (BT-114). Ein vor der Rechnung gezahlter Betrag gehört in BT-113. Für Schlussrechnungen nach Anzahlungsrechnungen gelten zusätzliche umsatzsteuerliche Vorgaben, die BT-113 allein nicht abbildet.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-co-16/
- English: https://rechpost.com/en/e-invoice-errors/br-co-16/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
