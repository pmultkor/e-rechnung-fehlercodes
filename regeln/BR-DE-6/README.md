# BR-DE-6: Telefonnummer des Verkäufers fehlt (BT-42)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **error**, Datei **abgelehnt**.
Außerdem gemeldet: BR-DE-27 (warning).

## Was in `falsch.xml` geändert ist

Die Telefonnummer im Kontakt des Verkäufers ist entfernt.

```diff
--- richtig.xml
+++ falsch.xml
@@ -74,7 +74,4 @@
         <ram:DefinedTradeContact>
           <ram:PersonName>Erika Beispiel</ram:PersonName>
-          <ram:TelephoneUniversalCommunication>
-            <ram:CompleteNumber>+49 30 01234567</ram:CompleteNumber>
-          </ram:TelephoneUniversalCommunication>
           <ram:EmailURIUniversalCommunication>
             <ram:URIID>rechnung@muster-haustechnik.example</ram:URIID>
```

## So beheben

Eine Telefonnummer mit mindestens drei Ziffern angeben.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-de-6/
- English: https://rechpost.com/en/e-invoice-errors/br-de-6/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
