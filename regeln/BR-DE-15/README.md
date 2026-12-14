# BR-DE-15: Käuferreferenz fehlt (BT-10)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **error**, Datei **abgelehnt**.

## Was in `falsch.xml` geändert ist

`ram:BuyerReference` ist entfernt.

```diff
--- richtig.xml
+++ falsch.xml
@@ -69,5 +69,4 @@
     </ram:IncludedSupplyChainTradeLineItem>
     <ram:ApplicableHeaderTradeAgreement>
-      <ram:BuyerReference>04011000-12345-03</ram:BuyerReference>
       <ram:SellerTradeParty>
         <ram:Name>Muster Haustechnik GmbH</ram:Name>
```

## So beheben

Die Käuferreferenz eintragen, die der Kunde vorgibt. Bei Rechnungen an öffentliche Auftraggeber ist das in der Regel die Leitweg-ID. Gibt der Kunde keine Referenz vor, bei ihm nachfragen.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-de-15/
- English: https://rechpost.com/en/e-invoice-errors/br-de-15/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
