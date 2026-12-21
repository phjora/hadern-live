"""Kurznamen der Teams: Hallen-Teams ohne Altersklasse im Namen (19.12.2026, U17 als „Erste“ gemeldet)."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R)); import tracker as t

cfg = json.loads((R / "config.json").read_text(encoding="utf-8"))
FAELLE = [
    # Teamname beim BFV, Wettbewerb, erwarteter Kurzname
    ("TSV Großhadern", "Meisterschaften, Kreisliga München", "Erste"),
    ("TSV Großhadern", "Freundschaftsspiele, FS/H/K-FS/M/1", "Erste"),
    ("TSV Großhadern", "", "Erste"),
    ("TSV Großhadern", "HKM München VR5 U17", "U17"),       # Hallen-Team der U17
    ("TSV Großhadern 2", "HKM München VR3 U12", "U12 2"),
    ("TSV Großhadern 2", "Meisterschaften, 113 Kreisklasse 3", "Zweite"),
    ("TSV Großhadern U10", "HKM München VR9 U11", "U10"),   # Name nennt die Altersklasse: Name gewinnt
    ("TSV Großhadern U12 2", "FS/DJ/K-FS/M/1", "U12 2"),
    ("(SG) Großhadern/Sentilo-B./BSC Sendling U19", "Meisterschaften, U19 Kreisklasse", "U19"),
    ("TSV Großhadern", "Pokal U23", "Erste"),               # keine Jugend-Altersklasse
]
fehler = 0
for name, wettbewerb, soll in FAELLE:
    ist = t.team_label(name, cfg, wettbewerb)
    ok = ist == soll
    fehler += not ok
    print(f"{'ok    ' if ok else 'FEHLER'} {name!r} / {wettbewerb!r} -> {ist!r}" + ("" if ok else f" (erwartet {soll!r})"))
assert fehler == 0, f"{fehler} Kurznamen falsch"
print("OK")
