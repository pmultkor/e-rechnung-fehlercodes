# BR-S-08: Nettobetrag je Steuersatz stimmt nicht (BT-116)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **error**, Datei **abgelehnt**.

## Was in `falsch.xml` geändert ist

BT-116 ist 290.00, die Positionen mit 19 % ergeben 300.00. Steuer-, Brutto- und Zahlbetrag passen zu 290.00, damit nur diese Regel anschlägt.

```diff
--- richtig.xml
+++ falsch.xml
@@ -123,7 +123,7 @@
       </ram:SpecifiedTradeSettlementPaymentMeans>
       <ram:ApplicableTradeTax>
-        <ram:CalculatedAmount>57.00</ram:CalculatedAmount>
+        <ram:CalculatedAmount>55.10</ram:CalculatedAmount>
         <ram:TypeCode>VAT</ram:TypeCode>
-        <ram:BasisAmount>300.00</ram:BasisAmount>
+        <ram:BasisAmount>290.00</ram:BasisAmount>
         <ram:CategoryCode>S</ram:CategoryCode>
         <ram:RateApplicablePercent>19</ram:RateApplicablePercent>
@@ -138,7 +138,7 @@
         <ram:LineTotalAmount>300.00</ram:LineTotalAmount>
         <ram:TaxBasisTotalAmount>300.00</ram:TaxBasisTotalAmount>
-        <ram:TaxTotalAmount currencyID="EUR">57.00</ram:TaxTotalAmount>
-        <ram:GrandTotalAmount>357.00</ram:GrandTotalAmount>
-        <ram:DuePayableAmount>357.00</ram:DuePayableAmount>
+        <ram:TaxTotalAmount currencyID="EUR">55.10</ram:TaxTotalAmount>
+        <ram:GrandTotalAmount>355.10</ram:GrandTotalAmount>
+        <ram:DuePayableAmount>355.10</ram:DuePayableAmount>
       </ram:SpecifiedTradeSettlementHeaderMonetarySummation>
     </ram:ApplicableHeaderTradeSettlement>
```

## So beheben

Die Basis je Steuersatz aus den Positionen sowie den Ab- und Zuschlägen dieses Satzes berechnen.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-s-08/
- English: https://rechpost.com/en/e-invoice-errors/br-s-08/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
