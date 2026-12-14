# BR-DE-17: Rechnungsart-Code nicht vorgesehen (BT-3)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **warning**, Datei **angenommen**.

## Was in `falsch.xml` geändert ist

Der Rechnungsart-Code ist 393 (Factored invoice) statt 380.

```diff
--- richtig.xml
+++ falsch.xml
@@ -10,5 +10,5 @@
   <rsm:ExchangedDocument>
     <ram:ID>RE-2026-0042</ram:ID>
-    <ram:TypeCode>380</ram:TypeCode>
+    <ram:TypeCode>393</ram:TypeCode>
     <ram:IssueDateTime>
       <udt:DateTimeString format="102">20261201</udt:DateTimeString>
```

## So beheben

Für XRechnung einen der vorgesehenen Codes verwenden: 326, 380, 384, 389, 381, 875, 876 oder 877.

## Hinweis

Eine Warnung: KoSIT nimmt die Datei trotzdem an.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-de-17/
- English: https://rechpost.com/en/e-invoice-errors/br-de-17/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
