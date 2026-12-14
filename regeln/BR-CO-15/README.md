# BR-CO-15: Bruttobetrag ist nicht Netto plus Umsatzsteuer (BT-112)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **error**, Datei **abgelehnt**.

## Was in `falsch.xml` geändert ist

BT-112 ist 360.00 statt 300.00 + 57.00 = 357.00.

```diff
--- richtig.xml
+++ falsch.xml
@@ -139,6 +139,6 @@
         <ram:TaxBasisTotalAmount>300.00</ram:TaxBasisTotalAmount>
         <ram:TaxTotalAmount currencyID="EUR">57.00</ram:TaxTotalAmount>
-        <ram:GrandTotalAmount>357.00</ram:GrandTotalAmount>
-        <ram:DuePayableAmount>357.00</ram:DuePayableAmount>
+        <ram:GrandTotalAmount>360.00</ram:GrandTotalAmount>
+        <ram:DuePayableAmount>360.00</ram:DuePayableAmount>
       </ram:SpecifiedTradeSettlementHeaderMonetarySummation>
     </ram:ApplicableHeaderTradeSettlement>
```

## So beheben

Den Bruttobetrag aus Nettobetrag (BT-109) und Umsatzsteuer (BT-110) berechnen.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-co-15/
- English: https://rechpost.com/en/e-invoice-errors/br-co-15/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
