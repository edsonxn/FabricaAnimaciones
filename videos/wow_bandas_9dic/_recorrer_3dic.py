# -*- coding: utf-8 -*-
"""Recorre los tiempos ABSOLUTOS del video tras el cambio de voces del 3-dic-2026 (Applio → Oliver + escenas `humano` e
`intruso`), con el mismo mapeo por palabras que `secuencia.reajustar`: cada tiempo se ancla a la palabra que tenía delante
en el timeline viejo (`_antes_oliver_3dic/timeline.json`); frase con las mismas palabras = exacto, si no, proporcional.
Recorre: atlas/_dirigir/ventanas/ventanas.json (plan, ventanas, faltan, encima), ventanas_clips.json (a, b),
efectos.py (tarjc(540.1…) y tarjc(997.5…)) y los capítulos de youtube.json. Las tomas 3D NO: `python atlas/tomas.py`
ya las ancla a las palabras del timeline nuevo (aquí solo se comparan contra el mapeo, como control).
  python _recorrer_3dic.py            muestra los cambios
  python _recorrer_3dic.py --aplicar  los escribe (los originales están en _antes_oliver_3dic/)"""
import io
import json
import os
import re
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
APLICAR = "--aplicar" in sys.argv
OLD = json.load(open("_antes_oliver_3dic/timeline.json", encoding="utf-8"))
NEW = json.load(open("timeline.json", encoding="utf-8"))


def _frases(tl):
    return [(f["key"], f) for e in tl["escenas"] for f in e["frases"]]


FO, FN = _frases(OLD), dict(_frases(NEW))


def mapear(t):
    for k, fr in FO:
        for j, w in enumerate(fr["words"]):
            if w["s"] >= t - 1e-3:
                nf = FN[k]
                if len(nf["words"]) == len(fr["words"]):
                    return round(nf["words"][j]["s"] - (w["s"] - t), 3)
                x = (w["s"] - fr["t0"]) / max(1e-3, fr["t1"] - fr["t0"])
                return round(nf["t0"] + x * (nf["t1"] - nf["t0"]) - (w["s"] - t), 3)
    return NEW["total"]


ESC_N = {e["id"]: e for e in NEW["escenas"]}
LISTA = json.load(open("atlas/tomas/_lista.json", encoding="utf-8"))
LISTA_V = json.load(open("_antes_oliver_3dic/atlas/_lista.json", encoding="utf-8"))

# ---- control: tomas.py (anclado a palabras) contra el mapeo
print("== tomas 3D: _lista.json nuevo vs mapeo del viejo (control)")
for n, (a, b) in sorted(LISTA_V.items(), key=lambda x: x[1][0]):
    na, nb = LISTA.get(n, [None, None])
    ma, mb = mapear(a), mapear(b)
    marca = "" if na is not None and abs(na - ma) < .35 and abs(nb - mb) < .35 else "   <-- REVISAR"
    print(f"  {n:22s} {a:8.2f}-{b:8.2f} -> lista {na}-{nb} · mapeo {ma:.2f}-{mb:.2f}{marca}")


# ---- ventanas
def _recorrer_ventana(v, campos=("a", "b")):
    for c in campos:
        if c in v and isinstance(v[c], (int, float)):
            v[c] = mapear(v[c])
    if "dur" in v and "a" in v and "b" in v:
        v["dur"] = round(v["b"] - v["a"], 3)
    for bt in v.get("beat", []) if isinstance(v.get("beat"), list) else []:
        if "beat_t" in bt:
            bt["beat_t"] = [mapear(x) for x in bt["beat_t"]]
    t = v.get("toma")
    if t in LISTA and "a" in v:
        if "toma_corta_en_local" in v:
            v["toma_corta_en_local"] = {t: round(v["a"] - LISTA[t][0], 3)}
        if "toma_vuelve_desde" in v:
            v["toma_vuelve_desde"] = {t: round(v["b"] - LISTA[t][0], 3)}


VJ = "atlas/_dirigir/ventanas/ventanas.json"
vj = json.load(open(VJ, encoding="utf-8"))
print("\n== ventanas.json (plan)")
for v in vj["plan"]:
    a, b = v["a"], v["b"]
    _recorrer_ventana(v)
    print(f"  {v['id']:5s} {a:8.2f}-{b:8.2f} ({b - a:4.2f}) -> {v['a']:8.2f}-{v['b']:8.2f} ({v['b'] - v['a']:4.2f})")
for clave in ("ventanas", "faltan"):
    for v in vj.get(clave, []):
        _recorrer_ventana(v)
for v in vj.get("encima", []):
    _recorrer_ventana(v, ("de", "a"))

VC = "atlas/_dirigir/ventanas/ventanas_clips.json"
vc = json.load(open(VC, encoding="utf-8"))
for v in vc["ventanas"]:
    _recorrer_ventana(v)

# ---- efectos.py: los dos tiempos absolutos
EF = "efectos.py"
ef = open(EF, encoding="utf-8").read()
print("\n== efectos.py")
for viejo in ("540.1", "997.5"):
    nuevo = f"{mapear(float(viejo)):.2f}"
    pat = f"tarjc({viejo},"
    assert ef.count(pat) == 1, pat
    ef = ef.replace(pat, f"tarjc({nuevo},")
    print(f"  tarjc({viejo}) -> tarjc({nuevo})")

# ---- youtube.json: capítulos
YJ = "youtube.json"
yj = json.load(open(YJ, encoding="utf-8"))
print("\n== capítulos de youtube.json")
lineas = []
for l in yj["descripcion"].split("\n"):
    m = re.match(r"^(\d+):(\d\d) (.*)$", l)
    if m:
        t = int(m.group(1)) * 60 + int(m.group(2))
        nt = 0 if t == 0 else mapear(t)
        if m.group(3).startswith("Los 8 jefes de las Cavernas"):   # Oliver irrumpe justo antes de los jefes
            nt = ESC_N["intruso"]["t0"]
        nt = int(nt)
        l2 = f"{nt // 60}:{nt % 60:02d} {m.group(3)}"
        print(f"  {l:45s} -> {l2}")
        l = l2
    lineas.append(l)
yj["descripcion"] = "\n".join(lineas)

if APLICAR:
    json.dump(vj, open(VJ, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(vc, open(VC, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(EF, "w", encoding="utf-8").write(ef)
    json.dump(yj, open(YJ, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("\nescrito: ventanas.json, ventanas_clips.json, efectos.py, youtube.json")
else:
    print("\n(ensayo: nada escrito; --aplicar para escribir)")
