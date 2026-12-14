# BR-DE-18: Skonto falsch formatiert (BT-20)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **error**, Datei **abgelehnt**.

## Was in `falsch.xml` geändert ist

In den Zahlungsbedingungen steht `#SKONTO#TAGE=7#PROZENT=2,00#`, mit Dezimalkomma.

```diff
--- richtig.xml
+++ falsch.xml
@@ -130,5 +130,6 @@
       </ram:ApplicableTradeTax>
       <ram:SpecifiedTradePaymentTerms>
-        <ram:Description>Zahlbar innerhalb von 14 Tagen ohne Abzug.</ram:Description>
+        <ram:Description>#SKONTO#TAGE=7#PROZENT=2,00#
+</ram:Description>
         <ram:DueDateDateTime>
           <udt:DateTimeString format="102">20261215</udt:DateTimeString>
```

## So beheben

Den Prozentwert mit Punkt und zwei Nachkommastellen schreiben, `#SKONTO#TAGE=7#PROZENT=2.00#`, und die Zeile mit einem Zeilenumbruch abschließen.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-de-18/
- English: https://rechpost.com/en/e-invoice-errors/br-de-18/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
