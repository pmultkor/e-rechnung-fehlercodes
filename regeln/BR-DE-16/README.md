# BR-DE-16: Weder USt-IdNr. noch Steuernummer des Verkäufers

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **error**, Datei **abgelehnt**.
Außerdem gemeldet: BR-S-02 (error).

## Was in `falsch.xml` geändert ist

`ram:SpecifiedTaxRegistration` des Verkäufers ist entfernt. Dafür steht eine Handelsregisternummer (BT-30) drin, damit nicht zusätzlich BR-CO-26 anschlägt.

```diff
--- richtig.xml
+++ falsch.xml
@@ -72,4 +72,7 @@
       <ram:SellerTradeParty>
         <ram:Name>Muster Haustechnik GmbH</ram:Name>
+        <ram:SpecifiedLegalOrganization>
+          <ram:ID>HRB 123456</ram:ID>
+        </ram:SpecifiedLegalOrganization>
         <ram:DefinedTradeContact>
           <ram:PersonName>Erika Beispiel</ram:PersonName>
@@ -90,7 +93,4 @@
           <ram:URIID schemeID="EM">rechnung@muster-haustechnik.example</ram:URIID>
         </ram:URIUniversalCommunication>
-        <ram:SpecifiedTaxRegistration>
-          <ram:ID schemeID="VA">DE123456789</ram:ID>
-        </ram:SpecifiedTaxRegistration>
       </ram:SellerTradeParty>
       <ram:BuyerTradeParty>
```

## So beheben

USt-IdNr. (BT-31, `schemeID="VA"`) oder Steuernummer (BT-32, `schemeID="FC"`) angeben.

## Hinweis

Dieselbe Datei löst auch BR-S-02 aus.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-de-16/
- English: https://rechpost.com/en/e-invoice-errors/br-de-16/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
