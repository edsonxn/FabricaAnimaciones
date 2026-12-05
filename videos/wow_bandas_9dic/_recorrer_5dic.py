# -*- coding: utf-8 -*-
"""Recorre los tiempos ABSOLUTOS del video tras el cambio a 2 voces del 5-dic-2026 (fuera `voces`, `humano` viejo, `intruso`,
relevo_1…11 y las 3 frases de votación del cierre; `humano` nuevo tras Overgear). `secuencia.reajustar` no sirve con frases
borradas, así que esto hace su trabajo con el mismo mapeo por palabras, emparejando las frases viejas con las nuevas por TEXTO:
- tiempo en una frase que sigue = su palabra en el timeline nuevo (mismo nº de palabras) o proporcional dentro de la frase;
- tiempo en una frase borrada = colapsa al inicio de la siguiente frase que sigue.
Recorre: beats.json (se quitan los beats con < 1 s dentro de escenas que siguen; se rehacen cortes y textos), ventanas.json,
ventanas_clips.json (las ventanas que quedan en 0 s se quitan), efectos.py (tarjc(582.60…), tarjc(1042.50…)) y los capítulos de
youtube.json. Las tomas 3D NO (python atlas/tomas.py las ancla solo); aquí solo se comparan como control.
Luego: python _beats_humano_5dic.py --aplicar (beats Skyborne de la escena `humano` nueva).
  python _recorrer_5dic.py            muestra los cambios
  python _recorrer_5dic.py --aplicar  los escribe (los originales están en _antes_2voces_5dic/)"""
import importlib.util
import io
import json
import os
import re
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
APLICAR = "--aplicar" in sys.argv
A = "_antes_2voces_5dic/"
OLD = json.load(open(A + "timeline.json", encoding="utf-8"))
NEW = json.load(open("timeline.json", encoding="utf-8"))


def _mod(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _limpio(t):
    return " ".join(re.sub(r"\[[^\]]+\]", "", t).split())


GV, GN = _mod("g_viejo", "_guion_antes_2voces_5dic.py"), _mod("g_nuevo", "guion.py")
TXT_N = {}
for e in GN.ESCENAS:
    for i, f in enumerate(e["frases"]):
        TXT_N.setdefault((e["id"], _limpio(f)), f"{e['id']}_{i}")
PAR = {}   # clave vieja -> clave nueva (None = borrada)
for e in GV.ESCENAS:
    for i, f in enumerate(e["frases"]):
        PAR[f"{e['id']}_{i}"] = TXT_N.get((e["id"], _limpio(f)))
for _k in ("t_lore_0", "burla1_0", "gracias2_0", "gracias2_2"):   # 5-dic: reescritas por idioma (misma frase, otra redacción)
    PAR[_k] = _k


def _frases(tl):
    return [(f["key"], f) for e in tl["escenas"] for f in e["frases"]]


FO, FN = _frases(OLD), dict(_frases(NEW))
ESC_O = [(e["id"], e["t0"], e["t1"]) for e in OLD["escenas"]]
VIVAS = {e["id"] for e in GN.ESCENAS}


def mapear(t):
    for n, (k, fr) in enumerate(FO):
        for j, w in enumerate(fr["words"]):
            if w["s"] >= t - 1e-3:
                kn = PAR.get(k)
                if kn is None:   # frase borrada: colapsa al inicio de la siguiente que sigue
                    for k2, _ in FO[n + 1:]:
                        if PAR.get(k2):
                            return round(FN[PAR[k2]]["t0"], 3)
                    return NEW["total"]
                nf = FN[kn]
                if len(nf["words"]) == len(fr["words"]):
                    return round(nf["words"][j]["s"] - (w["s"] - t), 3)
                x = (w["s"] - fr["t0"]) / max(1e-3, fr["t1"] - fr["t0"])
                return round(nf["t0"] + x * (nf["t1"] - nf["t0"]) - (w["s"] - t), 3)
    return NEW["total"]


def vivo(a, b):
    """segundos de [a, b] que caen en escenas que siguen (timeline viejo) y el primer instante vivo."""
    tot, pri = 0.0, None
    for i, e0, e1 in ESC_O:
        if i in VIVAS:
            x0, x1 = max(a, e0), min(b, e1)
            if x1 > x0:
                tot += x1 - x0
                pri = x0 if pri is None else pri
    return tot, pri


# ---- beats
BS = json.load(open(A + "beats.json", encoding="utf-8"))
quedan, fuera = [], []
for b in BS:
    s, pri = vivo(b["t0"], b["t1"])
    if s < 1.0 and b["id"] != "scene-001":
        fuera.append(b["id"])
        continue
    quedan.append(dict(b, _t0=0.0 if b["id"] == "scene-001" else mapear(pri)))
quedan.sort(key=lambda b: b["_t0"])
# beats que el colapso de frases borradas deja en < 0,5 s: fuera (el anterior se estira)
_ini = [b["_t0"] for b in quedan] + [NEW["total"]]
_chicos = [b["id"] for b, x0, x1 in zip(quedan, _ini, _ini[1:]) if x1 - x0 < .5 and b["id"] != "scene-001"]
fuera += _chicos
quedan = [b for b in quedan if b["id"] not in _chicos]
for a, b in zip(quedan, quedan[1:]):
    a["t1"] = b["t0"] = b["_t0"]
quedan[0]["t0"], quedan[-1]["t1"] = 0.0, NEW["total"]
pal = [w for _, fr in _frases(NEW) for w in fr["words"]]
print(f"== beats: {len(BS)} -> {len(quedan)} · fuera ({len(fuera)}): {' '.join(fuera)}")
mal = [b["id"] for b in quedan if b["t1"] - b["t0"] < .5]
for b in quedan:
    b.pop("_t0")
    b["texto"] = " ".join(p["w"] for p in pal if b["t0"] - 0.13 <= p["s"] < b["t1"] - 0.13)
print("   beats < 0,5 s:", mal or "ninguno")
VB = {b["id"]: (b["t0"], b["t1"]) for b in json.load(open(A + "beats.json", encoding="utf-8"))}
for b in quedan:
    a0, a1 = VB[b["id"]]
    if abs((b["t1"] - b["t0"]) - (a1 - a0)) > 1.5:
        print(f"   {b['id']}: {a1 - a0:5.2f} s -> {b['t1'] - b['t0']:5.2f} s · {b['texto'][:70]}")

# ---- control: tomas 3D
LISTA = json.load(open("atlas/tomas/_lista.json", encoding="utf-8"))
LISTA_V = json.load(open(A + "atlas_tomas/_lista.json", encoding="utf-8")) if os.path.exists(A + "atlas_tomas/_lista.json") else {}
print("\n== tomas 3D: _lista.json actual vs mapeo del viejo (control; correr atlas/tomas.py antes)")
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


def _vacia(v, a="a", b="b"):
    return a in v and b in v and isinstance(v[a], (int, float)) and isinstance(v[b], (int, float)) and v[b] - v[a] < .3


VJ = "atlas/_dirigir/ventanas/ventanas.json"
vj = json.load(open(A + "ventanas.json", encoding="utf-8"))
print("\n== ventanas.json (plan)")
for v in vj["plan"]:
    a, b = v["a"], v["b"]
    _recorrer_ventana(v)
    print(f"  {v['id']:5s} {a:8.2f}-{b:8.2f} ({b - a:5.2f}) -> {v['a']:8.2f}-{v['b']:8.2f} ({v['b'] - v['a']:5.2f})"
          + ("   <-- VACÍA, fuera" if _vacia(v) else ""))
vj["plan"] = [v for v in vj["plan"] if not _vacia(v)]
for clave in ("ventanas", "faltan"):
    for v in vj.get(clave, []):
        _recorrer_ventana(v)
    vj[clave] = [v for v in vj.get(clave, []) if not _vacia(v)]
for v in vj.get("encima", []):
    _recorrer_ventana(v, ("de", "a"))
vj["encima"] = [v for v in vj.get("encima", []) if not _vacia(v, "de", "a")]

VC = "atlas/_dirigir/ventanas/ventanas_clips.json"
vc = json.load(open(A + "ventanas_clips.json", encoding="utf-8"))
n0 = len(vc["ventanas"])
for v in vc["ventanas"]:
    _recorrer_ventana(v)
vc["ventanas"] = [v for v in vc["ventanas"] if not _vacia(v)]
print(f"\n== ventanas_clips.json: {n0} -> {len(vc['ventanas'])}")

# ---- efectos.py: los tiempos absolutos
EF = "efectos.py"
ef = open(EF, encoding="utf-8").read()
print("\n== efectos.py")
for viejo in ("582.60", "1042.50"):
    nuevo = f"{mapear(float(viejo)):.2f}"
    pat = f"tarjc({viejo},"
    assert ef.count(pat) == 1, pat
    ef = ef.replace(pat, f"tarjc({nuevo},")
    print(f"  tarjc({viejo}) -> tarjc({nuevo})")

# ---- youtube.json: capítulos (el del Humano no lleva capítulo: es una pausa de 15 s)
YJ = "youtube.json"
yj = json.load(open(YJ, encoding="utf-8"))
print("\n== capítulos de youtube.json")
lineas = []
for l in yj["descripcion"].split("\n"):
    m = re.match(r"^(\d+):(\d\d) (.*)$", l)
    if m:
        t = int(m.group(1)) * 60 + int(m.group(2))
        nt = int(0 if t == 0 else mapear(t))
        l2 = f"{nt // 60}:{nt % 60:02d} {m.group(3)}"
        print(f"  {l:45s} -> {l2}")
        l = l2
    lineas.append(l)
yj["descripcion"] = "\n".join(lineas)

if APLICAR:
    json.dump(quedan, open("beats.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(NEW, open("timeline_beats.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(vj, open(VJ, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(vc, open(VC, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    io.open(EF, "w", encoding="utf-8", newline="\n").write(ef)
    json.dump(yj, open(YJ, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("\nescrito: beats.json, timeline_beats.json, ventanas.json, ventanas_clips.json, efectos.py, youtube.json")
else:
    print("\n(ensayo: nada escrito; --aplicar para escribir)")
