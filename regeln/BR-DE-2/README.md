# BR-DE-2: Kontakt des Verkäufers fehlt (BG-6)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **error**, Datei **abgelehnt**.

## Was in `falsch.xml` geändert ist

`ram:DefinedTradeContact` des Verkäufers ist entfernt.

```diff
--- richtig.xml
+++ falsch.xml
@@ -72,13 +72,4 @@
       <ram:SellerTradeParty>
         <ram:Name>Muster Haustechnik GmbH</ram:Name>
-        <ram:DefinedTradeContact>
-          <ram:PersonName>Erika Beispiel</ram:PersonName>
-          <ram:TelephoneUniversalCommunication>
-            <ram:CompleteNumber>+49 30 01234567</ram:CompleteNumber>
-          </ram:TelephoneUniversalCommunication>
-          <ram:EmailURIUniversalCommunication>
-            <ram:URIID>rechnung@muster-haustechnik.example</ram:URIID>
-          </ram:EmailURIUniversalCommunication>
-        </ram:DefinedTradeContact>
         <ram:PostalTradeAddress>
           <ram:PostcodeCode>10115</ram:PostcodeCode>
```

## So beheben

Kontaktstelle (BT-41), Telefon (BT-42) und E-Mail (BT-43) des Verkäufers angeben.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-de-2/
- English: https://rechpost.com/en/e-invoice-errors/br-de-2/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
