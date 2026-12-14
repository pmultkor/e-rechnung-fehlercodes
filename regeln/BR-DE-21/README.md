# BR-DE-21: BT-24 nennt nicht XRechnung 3.0

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): keine Regelmeldung, Datei **abgelehnt**.

## Was in `falsch.xml` geändert ist

BT-24 trägt die Kennung von XRechnung 2.3 statt 3.0.

```diff
--- richtig.xml
+++ falsch.xml
@@ -5,5 +5,5 @@
     </ram:BusinessProcessSpecifiedDocumentContextParameter>
     <ram:GuidelineSpecifiedDocumentContextParameter>
-      <ram:ID>urn:cen.eu:en16931:2017#compliant#urn:xeinkauf.de:kosit:xrechnung_3.0</ram:ID>
+      <ram:ID>urn:cen.eu:en16931:2017#compliant#urn:xeinkauf.de:kosit:xrechnung_2.3</ram:ID>
     </ram:GuidelineSpecifiedDocumentContextParameter>
   </rsm:ExchangedDocumentContext>
```

## So beheben

Die Kennung der XRechnung-Version verwenden, nach der die Datei gebaut ist. Nur die Kennung zu ändern reicht nicht: Damit erklärt die Datei, alle Regeln dieser Version zu erfüllen.

## Hinweis

KoSIT mit der Konfiguration XRechnung 3.0.2 meldet BR-DE-21 hier nicht: Die Datei passt zu keinem Szenario und wird ohne Regelmeldung abgelehnt. Die Meldung BR-DE-21 erscheint bei Werkzeugen, die die XRechnung-Regeln auf eine Datei mit anderer Kennung anwenden.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-de-21/
- English: https://rechpost.com/en/e-invoice-errors/br-de-21/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
