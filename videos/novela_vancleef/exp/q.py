"""corre un archivo .js dentro de wow.export: python q.py archivo.js"""
import sys, os, json; sys.path.insert(0, "nucleo/atlas3d/wowexport"); sys.stdout.reconfigure(encoding="utf-8")
from puente import js
r = js(open(sys.argv[1], encoding="utf-8").read(), 280)
print("\n".join(json.dumps(x, ensure_ascii=False) for x in r) if isinstance(r, list) else json.dumps(r, ensure_ascii=False))
