# BR-DE-22: Zwei Anhänge mit gleichem Dateinamen

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **error**, Datei **abgelehnt**.
Außerdem gemeldet: CII-SR-475 (warning), CII-SR-476 (warning).

## Was in `falsch.xml` geändert ist

Zwei Anhänge heißen beide `stundennachweis.pdf`.

```diff
--- richtig.xml
+++ falsch.xml
@@ -106,4 +106,16 @@
         </ram:URIUniversalCommunication>
       </ram:BuyerTradeParty>
+      <ram:AdditionalReferencedDocument>
+        <ram:IssuerAssignedID>A-1</ram:IssuerAssignedID>
+        <ram:TypeCode>916</ram:TypeCode>
+        <ram:Name>Stundennachweis</ram:Name>
+        <ram:AttachmentBinaryObject mimeCode="application/pdf" filename="stundennachweis.pdf">JVBERi0xLjQKJUJlaXNwaWVs</ram:AttachmentBinaryObject>
+      </ram:AdditionalReferencedDocument>
+      <ram:AdditionalReferencedDocument>
+        <ram:IssuerAssignedID>A-2</ram:IssuerAssignedID>
+        <ram:TypeCode>916</ram:TypeCode>
+        <ram:Name>Stundennachweis</ram:Name>
+        <ram:AttachmentBinaryObject mimeCode="application/pdf" filename="stundennachweis.pdf">JVBERi0xLjQKJUJlaXNwaWVs</ram:AttachmentBinaryObject>
+      </ram:AdditionalReferencedDocument>
     </ram:ApplicableHeaderTradeAgreement>
     <ram:ApplicableHeaderTradeDelivery>
```

## So beheben

Jedem Anhang einen eigenen Dateinamen geben.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-de-22/
- English: https://rechpost.com/en/e-invoice-errors/br-de-22/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
