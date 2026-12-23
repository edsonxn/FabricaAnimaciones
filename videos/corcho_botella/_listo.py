"""Seguro antes del render: la voz debe ser la definitiva (sin palabras estimadas) y la línea de tiempo, posterior a ella."""
import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
p = json.load(open("voz/palabras.json", encoding="utf-8"))
mal = [k for k, v in p.items() if v.get("take") == "PROVISIONAL"]
if mal or os.path.getmtime("timeline.json") < os.path.getmtime("voz/palabras.json"):
    print("NO LISTO:", mal or "timeline.json es anterior a la voz"); sys.exit(3)
print("listo:", len(p), "frases")
