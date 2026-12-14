# BR-S-05: Kategorie S mit Steuersatz 0 in einer Position (BT-152)

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **error**, Datei **abgelehnt**.
Außerdem gemeldet: BR-S-08 (error).

## Was in `falsch.xml` geändert ist

In Position 1 ist der Steuersatz 0, die Kategorie bleibt S (steuerpflichtig).

```diff
--- richtig.xml
+++ falsch.xml
@@ -35,5 +35,5 @@
           <ram:TypeCode>VAT</ram:TypeCode>
           <ram:CategoryCode>S</ram:CategoryCode>
-          <ram:RateApplicablePercent>19</ram:RateApplicablePercent>
+          <ram:RateApplicablePercent>0</ram:RateApplicablePercent>
         </ram:ApplicableTradeTax>
         <ram:SpecifiedTradeSettlementLineMonetarySummation>
```

## So beheben

Bei Kategorie S den Steuersatz angeben, der tatsächlich gilt, etwa 19 oder 7. Fällt keine Umsatzsteuer an, ist S die falsche Kategorie. Welche richtig ist, hängt vom steuerlichen Sachverhalt ab. Bei E, AE, K, G und O ist zusätzlich ein Befreiungsgrund anzugeben (BT-120 oder BT-121).

## Hinweis

BR-S-08 kommt mit, weil die Position nicht mehr zur Aufschlüsselung mit 19 % passt.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-s-05/
- English: https://rechpost.com/en/e-invoice-errors/br-s-05/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
