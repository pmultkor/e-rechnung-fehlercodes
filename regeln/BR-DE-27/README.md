# BR-DE-27: Telefonnummer mit weniger als drei Ziffern (BT-42)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **warning**, Datei **angenommen**.

## Was in `falsch.xml` geändert ist

Die Telefonnummer lautet nur `+49`.

```diff
--- richtig.xml
+++ falsch.xml
@@ -75,5 +75,5 @@
           <ram:PersonName>Erika Beispiel</ram:PersonName>
           <ram:TelephoneUniversalCommunication>
-            <ram:CompleteNumber>+49 30 01234567</ram:CompleteNumber>
+            <ram:CompleteNumber>+49</ram:CompleteNumber>
           </ram:TelephoneUniversalCommunication>
           <ram:EmailURIUniversalCommunication>
```

## So beheben

Die vollständige Telefonnummer eintragen.

## Hinweis

Eine Warnung: KoSIT nimmt die Datei trotzdem an.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-de-27/
- English: https://rechpost.com/en/e-invoice-errors/br-de-27/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
