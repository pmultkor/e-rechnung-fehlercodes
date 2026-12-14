# PEPPOL-EN16931-R010: Elektronische Adresse des Käufers fehlt (BT-49)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **error**, Datei **abgelehnt**.

## Was in `falsch.xml` geändert ist

`ram:URIUniversalCommunication` des Käufers ist entfernt.

```diff
--- richtig.xml
+++ falsch.xml
@@ -102,7 +102,4 @@
           <ram:CountryID>DE</ram:CountryID>
         </ram:PostalTradeAddress>
-        <ram:URIUniversalCommunication>
-          <ram:URIID schemeID="EM">eingang@beispielamt.example</ram:URIID>
-        </ram:URIUniversalCommunication>
       </ram:BuyerTradeParty>
     </ram:ApplicableHeaderTradeAgreement>
```

## So beheben

Die elektronische Adresse des Käufers mit `schemeID` angeben, etwa `EM` für eine E-Mail-Adresse oder `0204` für eine Leitweg-ID.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/peppol-en16931-r010/
- English: https://rechpost.com/en/e-invoice-errors/peppol-en16931-r010/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
