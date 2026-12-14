# BR-DE-28: E-Mail-Adresse des Verkäufers ungültig (BT-43)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **warning**, Datei **angenommen**.

## Was in `falsch.xml` geändert ist

Der E-Mail-Adresse im Kontakt des Verkäufers fehlt das `@`.

```diff
--- richtig.xml
+++ falsch.xml
@@ -78,5 +78,5 @@
           </ram:TelephoneUniversalCommunication>
           <ram:EmailURIUniversalCommunication>
-            <ram:URIID>rechnung@muster-haustechnik.example</ram:URIID>
+            <ram:URIID>rechnung.muster-haustechnik.example</ram:URIID>
           </ram:EmailURIUniversalCommunication>
         </ram:DefinedTradeContact>
```

## So beheben

Eine gültige E-Mail-Adresse eintragen.

## Hinweis

Eine Warnung: KoSIT nimmt die Datei trotzdem an.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-de-28/
- English: https://rechpost.com/en/e-invoice-errors/br-de-28/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
