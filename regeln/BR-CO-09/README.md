# BR-CO-09: USt-IdNr. ohne Länderkennzeichen

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **error**, Datei **abgelehnt**.

## Was in `falsch.xml` geändert ist

Die USt-IdNr. lautet `123456789` statt `DE123456789`.

```diff
--- richtig.xml
+++ falsch.xml
@@ -91,5 +91,5 @@
         </ram:URIUniversalCommunication>
         <ram:SpecifiedTaxRegistration>
-          <ram:ID schemeID="VA">DE123456789</ram:ID>
+          <ram:ID schemeID="VA">123456789</ram:ID>
         </ram:SpecifiedTaxRegistration>
       </ram:SellerTradeParty>
```

## So beheben

Die USt-IdNr. mit Länderkennzeichen schreiben. Eine Steuernummer gehört nicht in dieses Feld, sondern mit `schemeID="FC"` in BT-32.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-co-09/
- English: https://rechpost.com/en/e-invoice-errors/br-co-09/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
