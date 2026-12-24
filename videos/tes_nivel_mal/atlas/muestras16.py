# copia de la toma con 16 muestras para los cuadros de revisión: python muestras16.py <toma.json> <salida.json>
import json, os, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
for c in d["capas"]:
    if c["tipo"] == "pro": c["muestras"] = 16
os.makedirs(os.path.dirname(sys.argv[2]), exist_ok=True)
json.dump(d, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False)
