# PEPPOL-EN16931-R008: Leeres Element im XML

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **error**, Datei **abgelehnt**.

## Was in `falsch.xml` geändert ist

In Position 1 steht ein leeres `ram:SellerAssignedID`.

```diff
--- richtig.xml
+++ falsch.xml
@@ -21,4 +21,5 @@
       </ram:AssociatedDocumentLineDocument>
       <ram:SpecifiedTradeProduct>
+        <ram:SellerAssignedID />
         <ram:Name>Wartung Heizungsanlage</ram:Name>
       </ram:SpecifiedTradeProduct>
```

## So beheben

Ein Element ohne Wert weglassen, statt es leer zu schreiben.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/peppol-en16931-r008/
- English: https://rechpost.com/en/e-invoice-errors/peppol-en16931-r008/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
