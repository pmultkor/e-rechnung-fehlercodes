# BR-CO-26: Verkäufer nicht identifizierbar

**KoSIT-Ergebnis** mit den Versionen aus [VERSIONEN.md](../../VERSIONEN.md): Stufe **error**, Datei **abgelehnt**.

## Was in `falsch.xml` geändert ist

Statt der USt-IdNr. steht nur die Steuernummer (BT-32) drin. Es gibt weder eine Kennung des Verkäufers (BT-29) noch eine Registernummer (BT-30).

```diff
--- richtig.xml
+++ falsch.xml
@@ -91,5 +91,5 @@
         </ram:URIUniversalCommunication>
         <ram:SpecifiedTaxRegistration>
-          <ram:ID schemeID="VA">DE123456789</ram:ID>
+          <ram:ID schemeID="FC">12/345/67890</ram:ID>
         </ram:SpecifiedTaxRegistration>
       </ram:SellerTradeParty>
```

## So beheben

Die USt-IdNr. (BT-31) angeben, oder eine Registernummer (BT-30) oder eine Kennung des Verkäufers (BT-29).

## Hinweis

Umsatzsteuerlich genügt die Steuernummer (§ 14 Abs. 4 Satz 1 Nr. 2 UStG). BR-CO-26 verlangt zusätzlich eine Kennung, über die der Verkäufer automatisch identifiziert werden kann.

## Mehr dazu

- Ausführliche Erklärung mit typischen Ursachen: https://rechpost.com/e-rechnung-fehler/br-co-26/
- English: https://rechpost.com/en/e-invoice-errors/br-co-26/
- Eigene Datei prüfen, kostenlos und ohne Anmeldung: https://rechpost.com/e-rechnung-validator/
