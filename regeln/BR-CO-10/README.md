# BR-CO-10: Summe der Positionen stimmt nicht (BT-106)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **error**, Datei **abgelehnt**.
Außerdem gemeldet: BR-CO-13 (error).

## Was in `falsch.xml` geändert ist

BT-106 ist 310.00, die beiden Positionen ergeben 300.00.

```diff
--- richtig.xml
+++ falsch.xml
@@ -136,5 +136,5 @@
       </ram:SpecifiedTradePaymentTerms>
       <ram:SpecifiedTradeSettlementHeaderMonetarySummation>
-        <ram:LineTotalAmount>300.00</ram:LineTotalAmount>
+        <ram:LineTotalAmount>310.00</ram:LineTotalAmount>
         <ram:TaxBasisTotalAmount>300.00</ram:TaxBasisTotalAmount>
         <ram:TaxTotalAmount currencyID="EUR">57.00</ram:TaxTotalAmount>
```

## So beheben

Die Summe aus den Nettobeträgen der Positionen berechnen lassen, nicht von Hand eintragen.

## Hinweis

BR-CO-13 kommt mit, weil der Nettobetrag der Rechnung (BT-109) aus BT-106 abgeleitet wird.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-co-10/
- English: https://rechpost.com/en/e-invoice-errors/br-co-10/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
