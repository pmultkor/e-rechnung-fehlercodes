# BR-DE-26: Korrigierte Rechnung ohne Bezug auf die ursprüngliche (BG-3)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **warning**, Datei **angenommen**.

## Was in `falsch.xml` geändert ist

Rechnungsart-Code 384 (Corrected invoice), aber kein `ram:InvoiceReferencedDocument`.

```diff
--- richtig.xml
+++ falsch.xml
@@ -10,5 +10,5 @@
   <rsm:ExchangedDocument>
     <ram:ID>RE-2026-0042</ram:ID>
-    <ram:TypeCode>380</ram:TypeCode>
+    <ram:TypeCode>384</ram:TypeCode>
     <ram:IssueDateTime>
       <udt:DateTimeString format="102">20261201</udt:DateTimeString>
```

## So beheben

Die Nummer der ursprünglichen Rechnung (BT-25) angeben, möglichst mit ihrem Datum (BT-26).

## Hinweis

Eine Warnung: KoSIT nimmt die Datei trotzdem an.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-de-26/
- English: https://rechpost.com/en/e-invoice-errors/br-de-26/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
