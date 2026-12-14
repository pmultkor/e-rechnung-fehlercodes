# BR-CO-17: Steuerbetrag passt nicht zu Basis und Steuersatz (BT-117)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **error**, Datei **abgelehnt**.
Außerdem gemeldet: BR-S-09 (error).

## Was in `falsch.xml` geändert ist

BT-117 ist 50.00, 19 % von 300.00 sind 57.00.

```diff
--- richtig.xml
+++ falsch.xml
@@ -123,5 +123,5 @@
       </ram:SpecifiedTradeSettlementPaymentMeans>
       <ram:ApplicableTradeTax>
-        <ram:CalculatedAmount>57.00</ram:CalculatedAmount>
+        <ram:CalculatedAmount>50.00</ram:CalculatedAmount>
         <ram:TypeCode>VAT</ram:TypeCode>
         <ram:BasisAmount>300.00</ram:BasisAmount>
@@ -138,7 +138,7 @@
         <ram:LineTotalAmount>300.00</ram:LineTotalAmount>
         <ram:TaxBasisTotalAmount>300.00</ram:TaxBasisTotalAmount>
-        <ram:TaxTotalAmount currencyID="EUR">57.00</ram:TaxTotalAmount>
-        <ram:GrandTotalAmount>357.00</ram:GrandTotalAmount>
-        <ram:DuePayableAmount>357.00</ram:DuePayableAmount>
+        <ram:TaxTotalAmount currencyID="EUR">50.00</ram:TaxTotalAmount>
+        <ram:GrandTotalAmount>350.00</ram:GrandTotalAmount>
+        <ram:DuePayableAmount>350.00</ram:DuePayableAmount>
       </ram:SpecifiedTradeSettlementHeaderMonetarySummation>
     </ram:ApplicableHeaderTradeSettlement>
```

## So beheben

Den Steuerbetrag je Kategorie aus Basis und Steuersatz berechnen lassen.

## Hinweis

Das CEN-Schematron für CII lässt bei BR-CO-17 eine Abweichung bis 1.00 zu. Mit 56.00 statt 57.00 meldet KoSIT BR-CO-17 deshalb nicht, aber BR-S-09. Die Toleranz ist eine Eigenschaft der Prüfregel, keine Rundungsregel: Der Steuerbetrag ist Basis × Steuersatz, auf zwei Nachkommastellen gerundet.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-co-17/
- English: https://rechpost.com/en/e-invoice-errors/br-co-17/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
