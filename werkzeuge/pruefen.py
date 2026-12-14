"""Prüft alle Beispiele gegen einen laufenden KoSIT-Validator (Daemon-Modus).

Erwartet: beispiele/richtig.xml ohne jede Meldung, und jede Datei regeln/<REGEL>/falsch.xml
meldet <REGEL>. Weitere Meldungen derselben Datei werden mit ausgegeben.

KoSIT starten (Versionen in VERSIONEN.md):
    java -jar validator-1.6.3-standalone.jar -s xrechnung-config/scenarios.xml \
         -r xrechnung-config -D -H 127.0.0.1 -P 8080 -G
Dann, aus dem Wurzelverzeichnis des Repositorys:
    python werkzeuge/pruefen.py [http://127.0.0.1:8080]
"""

from __future__ import annotations

import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Regeln, die KoSIT mit der Konfiguration XRechnung 3.0.2 selbst nicht melden kann: Die Datei passt
# zu keinem Szenario und wird ohne Regelmeldung abgelehnt (siehe regeln/BR-DE-21/README.md).
NO_SCENARIO = {"BR-DE-21"}
URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8080"
MESSAGE = re.compile(r"<rep:message\b[^>]*>", re.S)
ATTR = re.compile(r'\b(code|level)="([^"]*)"')


def validate(path: Path) -> tuple[bool, list[tuple[str, str]], bool]:
    request = urllib.request.Request(
        URL, data=path.read_bytes(), headers={"Content-Type": "application/xml"}, method="POST"
    )
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            status, body = response.status, response.read().decode("utf-8")
    except urllib.error.HTTPError as err:  # 406 = Datei abgelehnt, der Bericht steht im Body
        status, body = err.code, err.read().decode("utf-8")
    messages = []
    for tag in MESSAGE.findall(body):
        attrs = dict(ATTR.findall(tag))
        messages.append((attrs.get("code", "Schema"), attrs.get("level", "?")))
    return status == 200, sorted(set(messages)), "<rep:noScenarioMatched" in body


def main() -> int:
    failures = 0
    accepted, messages, _ = validate(ROOT / "beispiele" / "richtig.xml")
    ok = accepted and not messages
    failures += not ok
    print(f"{'OK  ' if ok else 'FEHL'} beispiele/richtig.xml: {'angenommen' if accepted else 'abgelehnt'}, {messages or 'keine Meldung'}")
    for folder in sorted(p for p in (ROOT / "regeln").iterdir() if p.is_dir()):
        rule = folder.name
        accepted, messages, no_scenario = validate(folder / "falsch.xml")
        if rule in NO_SCENARIO:
            ok = no_scenario and not accepted
            failures += not ok
            print(f"{'OK  ' if ok else 'FEHL'} {rule}: kein passendes Szenario, abgelehnt ohne Regelmeldung")
            continue
        found = [m for m in messages if m[0] == rule]
        others = [f"{i} ({f})" for i, f in messages if i != rule]
        ok = bool(found)
        failures += not ok
        flag = found[0][1] if found else "-"
        print(
            f"{'OK  ' if ok else 'FEHL'} {rule}: gemeldet als {flag}, "
            f"{'angenommen' if accepted else 'abgelehnt'}"
            + (f"; außerdem: {', '.join(others)}" if others else "")
        )
    print(f"\n{failures} Fehler")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
