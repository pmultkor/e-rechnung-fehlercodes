# Versionen

Alle Ergebnisse in diesem Repository stammen von dieser Kombination, geprüft am 14.12.2026:

| Werkzeug | Version | Download |
|---|---|---|
| KoSIT-Validator | 1.6.3 | https://github.com/itplr-kosit/validator/releases/download/v1.6.3/validator-1.6.3-standalone.jar |
| Konfiguration XRechnung | 3.0.2 vom 31.08.2026 | https://github.com/itplr-kosit/validator-configuration-xrechnung/releases/download/v2026-08-31/xrechnung-3.0.2-validator-configuration-2026-08-31.zip |

Die Konfiguration enthält die Regeln der EN 16931 für CII (CEN-Schematron 1.3.16) und die Regeln der XRechnung (Schematron 2.6.0).

Mit einer anderen Version können Codes, Stufen oder Ergebnisse abweichen.

## Validator starten

Java 11 oder neuer. Die ZIP-Datei der Konfiguration in einen Ordner `xrechnung-config` entpacken, dann:

```
java -jar validator-1.6.3-standalone.jar -s xrechnung-config/scenarios.xml -r xrechnung-config -D -H 127.0.0.1 -P 8080 -G
```

Danach im Wurzelverzeichnis dieses Repositorys:

```
python werkzeuge/pruefen.py http://127.0.0.1:8080
```
