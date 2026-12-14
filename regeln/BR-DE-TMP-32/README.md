# BR-DE-TMP-32: Liefer- oder Leistungsdatum fehlt

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **information**, Datei **angenommen**.

## Was in `falsch.xml` geändert ist

`ram:ActualDeliverySupplyChainEvent` mit dem Lieferdatum ist entfernt.

```diff
--- richtig.xml
+++ falsch.xml
@@ -108,10 +108,5 @@
     </ram:ApplicableHeaderTradeAgreement>
     <ram:ApplicableHeaderTradeDelivery>
-      <ram:ActualDeliverySupplyChainEvent>
-        <ram:OccurrenceDateTime>
-          <udt:DateTimeString format="102">20261127</udt:DateTimeString>
-        </ram:OccurrenceDateTime>
-      </ram:ActualDeliverySupplyChainEvent>
-    </ram:ApplicableHeaderTradeDelivery>
+      </ram:ApplicableHeaderTradeDelivery>
     <ram:ApplicableHeaderTradeSettlement>
       <ram:InvoiceCurrencyCode>EUR</ram:InvoiceCurrencyCode>
```

## So beheben

Das Lieferdatum (BT-72) oder den Leistungszeitraum (BG-14) angeben, oder je Position einen Zeitraum (BG-26). Das gilt auch dann, wenn das Datum dem Rechnungsdatum entspricht.

## Hinweis

KoSIT meldet das nur als Information. Umsatzsteuerlich gehört der Zeitpunkt der Lieferung oder sonstigen Leistung aber grundsätzlich zu den Pflichtangaben einer Rechnung (§ 14 Abs. 4 Satz 1 Nr. 6 UStG). Ausnahmen gelten etwa für Kleinbetragsrechnungen bis 250 € (§ 33 UStDV).

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-de-tmp-32/
- English: https://rechpost.com/en/e-invoice-errors/br-de-tmp-32/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
