# BR-CO-14: Umsatzsteuer gesamt passt nicht zur Aufschlüsselung (BT-110)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **error**, Datei **abgelehnt**.

## Was in `falsch.xml` geändert ist

BT-110 ist 58.00, die Aufschlüsselung ergibt 57.00. Brutto- und Zahlbetrag sind angepasst, damit nur diese Regel anschlägt.

```diff
--- richtig.xml
+++ falsch.xml
@@ -138,7 +138,7 @@
         <ram:LineTotalAmount>300.00</ram:LineTotalAmount>
         <ram:TaxBasisTotalAmount>300.00</ram:TaxBasisTotalAmount>
-        <ram:TaxTotalAmount currencyID="EUR">57.00</ram:TaxTotalAmount>
-        <ram:GrandTotalAmount>357.00</ram:GrandTotalAmount>
-        <ram:DuePayableAmount>357.00</ram:DuePayableAmount>
+        <ram:TaxTotalAmount currencyID="EUR">58.00</ram:TaxTotalAmount>
+        <ram:GrandTotalAmount>358.00</ram:GrandTotalAmount>
+        <ram:DuePayableAmount>358.00</ram:DuePayableAmount>
       </ram:SpecifiedTradeSettlementHeaderMonetarySummation>
     </ram:ApplicableHeaderTradeSettlement>
```

## So beheben

Die Umsatzsteuer gesamt als Summe der Steuerbeträge je Kategorie berechnen.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-co-14/
- English: https://rechpost.com/en/e-invoice-errors/br-co-14/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
