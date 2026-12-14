# BR-DE-1: Zahlungsangaben fehlen (BG-16)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **error**, Datei **abgelehnt**.

## Was in `falsch.xml` geändert ist

Der Block `ram:SpecifiedTradeSettlementPaymentMeans` mit Zahlungsart und IBAN ist entfernt.

```diff
--- richtig.xml
+++ falsch.xml
@@ -116,10 +116,4 @@
     <ram:ApplicableHeaderTradeSettlement>
       <ram:InvoiceCurrencyCode>EUR</ram:InvoiceCurrencyCode>
-      <ram:SpecifiedTradeSettlementPaymentMeans>
-        <ram:TypeCode>58</ram:TypeCode>
-        <ram:PayeePartyCreditorFinancialAccount>
-          <ram:IBANID>DE02120300000000202051</ram:IBANID>
-        </ram:PayeePartyCreditorFinancialAccount>
-      </ram:SpecifiedTradeSettlementPaymentMeans>
       <ram:ApplicableTradeTax>
         <ram:CalculatedAmount>57.00</ram:CalculatedAmount>
```

## So beheben

Zahlungsart (BT-81, etwa 58 für SEPA-Überweisung) und bei Überweisung die IBAN (BT-84) in die strukturierten Rechnungsdaten aufnehmen. Eine Bankverbindung nur in der Fußzeile der PDF reicht nicht.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-de-1/
- English: https://rechpost.com/en/e-invoice-errors/br-de-1/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
