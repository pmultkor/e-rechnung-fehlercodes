# BR-DE-19: IBAN ungültig (BT-84)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **warning**, Datei **angenommen**.

## Was in `falsch.xml` geändert ist

Die letzte Ziffer der IBAN ist geändert, die Prüfziffer stimmt nicht mehr.

```diff
--- richtig.xml
+++ falsch.xml
@@ -119,5 +119,5 @@
         <ram:TypeCode>58</ram:TypeCode>
         <ram:PayeePartyCreditorFinancialAccount>
-          <ram:IBANID>DE02120300000000202051</ram:IBANID>
+          <ram:IBANID>DE02120300000000202052</ram:IBANID>
         </ram:PayeePartyCreditorFinancialAccount>
       </ram:SpecifiedTradeSettlementPaymentMeans>
```

## So beheben

Die IBAN prüfen und richtig eintragen.

## Hinweis

Eine Warnung: KoSIT nimmt die Datei an. Banken weisen eine IBAN mit falscher Prüfziffer in der Regel schon bei der Eingabe zurück.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-de-19/
- English: https://rechpost.com/en/e-invoice-errors/br-de-19/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
