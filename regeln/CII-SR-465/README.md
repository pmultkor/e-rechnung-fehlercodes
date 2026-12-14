# CII-SR-465: Kontaktstelle doppelt angegeben (BT-41)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **warning**, Datei **abgelehnt**.

## Was in `falsch.xml` geändert ist

Im Kontakt des Verkäufers stehen ein Personenname und eine Abteilung.

```diff
--- richtig.xml
+++ falsch.xml
@@ -74,4 +74,5 @@
         <ram:DefinedTradeContact>
           <ram:PersonName>Erika Beispiel</ram:PersonName>
+          <ram:DepartmentName>Buchhaltung</ram:DepartmentName>
           <ram:TelephoneUniversalCommunication>
             <ram:CompleteNumber>+49 30 01234567</ram:CompleteNumber>
```

## So beheben

Entweder einen Personennamen oder eine Abteilung angeben, nicht beides. Eines von beiden muss bleiben (BR-DE-5).

## Hinweis

Die Meldung hat die Stufe warning. Trotzdem lehnt KoSIT 1.6.3 mit der Konfiguration XRechnung 3.0.2 die Datei ab: Der Prüfschritt mit den Regeln der EN 16931 gilt dann als nicht bestanden.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/cii-sr-465/
- English: https://rechpost.com/en/e-invoice-errors/cii-sr-465/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
