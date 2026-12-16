# -*- coding: utf-8 -*-
"""atlas/_lista.json en el formato que lee el bloque TOMAS de efectos.py (como tes_tesoros_escondidos):
[{id, de, a, mp4}] con las tomas de tomas/_lista.json cuyo mp4 ya existe en render/."""
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(AQUI, "tomas", "_lista.json"), encoding="utf-8"))
out = []
for k, (a, b) in sorted(L.items(), key=lambda kv: kv[1][0]):
    if k.startswith("prueba"):
        continue
    mp4 = f"videos/tes_recompensas_nunca/atlas/render/{k}.mp4"
    if os.path.exists(os.path.join(AQUI, "render", k + ".mp4")):
        out.append(dict(id=k, de=round(a, 3), a=round(b, 3), mp4=mp4))
    else:
        print("sin render:", k)
json.dump(out, open(os.path.join(AQUI, "_lista.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
tot = sum(x["a"] - x["de"] for x in out)
print(f"_lista.json: {len(out)} tomas, {tot:.1f} s de Atlas")
