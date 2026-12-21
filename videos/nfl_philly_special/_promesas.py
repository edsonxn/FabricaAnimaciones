# -*- coding: utf-8 -*-
"""PROMESAS VISUALES (R33/R34/R35) de nfl_philly_special — copiado de fo_armas_nunca (20-dic-2026):
  - promesas.md: PROMESAS EXPLÍCITAS (cada frase donde la voz describe o manda ver algo concreto: personaje, lugar, objeto,
    suceso, número) con el segundo EXACTO del fragmento, el beat (clip scene-NNN), lo que la capa enseña en ese momento y el
    veredicto mirado a mano (VISTO) + la tabla frase por frase.
  - previews/promesas_NN.jpg: el cuadro real (clip + capa de efectos) de cada promesa explícita en su segundo (12 por hoja).
  - escenas.md + previews/escenas_NN.jpg: los SUCESOS que la voz cuenta (R35) con tres cuadros seguidos (t, t+1, t+2) para
    ver si hay movimiento, y cuánto cambia el cuadro (dif. media de píxeles).
    python _promesas.py            (desde la carpeta del video)   ·   python _promesas.py --md   (solo los .md, sin cuadros)
Ventanas de las tomas Atlas (sesión vinculada): lo que cae dentro sale «pendiente toma Tn»."""
import os
import sys

import cv2
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
sys.path.insert(0, AQUI)   # el efectos.py del video, no nucleo/efectos.py

import json  # noqa: E402

import secuencia_fx as SF  # noqa: E402

capa = SF.cargar()
S = capa.S
tl = json.load(open("timeline.json", encoding="utf-8"))
FRASES = [(f["key"], f["t0"], f["t1"], f["texto"]) for e in tl["escenas"] for f in e["frases"]]
WORDS = {f["key"]: f["words"] for e in tl["escenas"] for f in e["frases"]}
mmss = lambda t: f"{int(t // 60)}:{t % 60:04.1f}"

_L = json.load(open("atlas/tomas/_lista.json", encoding="utf-8")) if os.path.exists("atlas/tomas/_lista.json") else {}
PENDIENTES = {n: v for n, v in _L.items() if not os.path.exists(os.path.join("atlas", "render", n + ".mp4"))}   # tomas sin render


def pendiente(t):
    return next((n for n, (a, b) in PENDIENTES.items() if a <= t < b), None)


def t_de(key, frag):
    """Segundo GLOBAL de la primera palabra de `frag` dentro de la frase `key` (la voz ya transcrita en timeline.json)."""
    ws = WORDS[key]
    pal = [SF._norm(w["w"]) for w in ws]
    ag = [w for w in (SF._norm(x) for x in frag.split()) if w]
    for i in range(len(pal) - len(ag) + 1):
        if all(pal[i + j] == ag[j] for j in range(len(ag))):
            return ws[i]["s"]
    raise SystemExit(f"_promesas: la frase {key} no dice «{frag}»")


def que_se_ve(t0, t1, con_rango=False):
    """FX visibles durante [t0, t1) (sin el fondo de marca)."""
    out = []
    for d in capa.fx:
        if d["tipo"] in ("mg", "pantalla", "imagen", "video") and d["de"] < t1 and d["a"] > t0:
            n = d.get("nombre") or d["tipo"]
            if d["tipo"] == "imagen":
                n = "tooltip/ficha de interfaz"
            out.append((n, d) if con_rango else n)
    if not con_rango:
        out += [f"rótulo «{r['texto']}»" for r in capa.rot if r["de"] < t1 and r["a"] > t0]
    return out


# PROMESAS EXPLÍCITAS: (frase, fragmento literal de la voz, qué debe enseñarlo, clave en lo que enseña la capa).
# clave «clip» = lo enseña el clip del beat (se mira en la hoja: veredicto en VISTO). Claves con «|» = cualquiera vale.
EXPL = [
    ("intro_0", "Fourth and goal from the one", "marcador 4th & goal", "marcador gancho"),
    ("intro_1", "The quarterback walks away", "Foles caminando fuera", "toma 3d|T1"),
    ("intro_2", "The ball goes to the running back", "snap directo a Clement", "toma 3d|T1"),
    ("intro_3", "And the tight end throws it", "Burton lanza", "toma 3d|T1"),
    ("intro_3", "Nobody is anywhere near him", "Foles solo", "toma 3d|T1"),
    ("intro_4", "This is the Philly Special", "sello PHILLY SPECIAL", "sello philly special"),
    ("intro_5", "rebuilding it in 3D", "holograma jugador por jugador", "rotulo rebuilt|T1"),
    ("contexto_0", "Super Bowl fifty-two", "fecha SB LII / estadio", "fecha sb lii"),
    ("contexto_1", "favorites by four and a half", "favoritos -4.5", "rotulo favoritos"),
    ("contexto_2", "Nick Foles", "tarjeta de Foles", "tarjeta 9 nick foles"),
    ("contexto_3", "Fifteen to twelve", "marcador 15-12", "marcador 15-12"),
    ("contexto_4", "on a wheel route for fifty-five yards", "el pase de 55 yd", "contador 55|T6"),
    ("contexto_6", "Fourth and goal. Thirty-eight seconds left", "marcador timeout", "marcador timeout"),
    ("banda_0", "Any coach takes the field goal", "field goal vs ir por ella", "rotulo field goal"),
    ("banda_1", "Doug Pederson", "Pederson", "rotulo pederson"),
    ("banda_3", "Philly Philly", "diálogo de la banda", "dialogo banda"),
    ("banda_5", "Philly Special", "sello nombre correcto", "sello nombre correcto"),
    ("formacion_1", "Jason Kelce, number sixty-two", "tarjeta Kelce", "tarjeta 62"),
    ("formacion_2", "Corey Clement, number thirty", "tarjeta Clement", "tarjeta 30"),
    ("formacion_3", "Trey Burton, number eighty-eight", "tarjeta Burton", "tarjeta 88"),
    ("formacion_4", "Alshon Jeffery, number seventeen", "tarjeta Jeffery", "tarjeta 17"),
    ("formacion_8", "you can count only six", "conteo 6 de 7 en la línea", "toma 3d|T2b"),
    ("formacion_9", "They lined up wrong", "sello ILLEGAL? + Pereira", "sello illegal|rotulo pereira"),
    ("formacion_10", "he pointed at the line judge", "Jeffery señala al juez", "toma 3d|T2b"),
    ("jugada_1", "Kelce snaps the ball", "snap a Clement", "toma 3d|T3a"),
    ("jugada_3", "Elandon Roberts, number fifty-two", "tarjeta Roberts", "tarjeta 52"),
    ("jugada_4", "Clement flips him the ball", "la reversa a Burton", "toma 3d|T3a"),
    ("jugada_8", "Kyle Van Noy, number fifty-three", "tarjeta Van Noy", "tarjeta 53"),
    ("jugada_9", "The pass was option number four", "las 4 lecturas de Burton", "lecturas de burton"),
    ("jugada_11", "Foles catches it alone", "Foles atrapa / TD", "sello touchdown|T3b"),
    ("jugada_11", "Twenty-two to twelve", "marcador 22-12", "marcador 22-12"),
    ("jugada_12", "They drew it up good", "diálogo de Chung", "dialogo chung"),
    ("origen_0", "A napkin", "la servilleta", "toma 3d|T4a"),
    ("origen_1", "In 2011, at Gray Military Academy", "árbol del origen", "arbol del origen|T4a"),
    ("origen_5", "Matt Barkley caught the touchdown", "Bears 2017 recreado", "toma 3d|T4b"),
    ("origen_6", "The same building, the same end zone", "mismo estadio", "rotulo mismo estadio|T4b"),
    ("origen_7", "Alshon Jeffery", "Jeffery de señuelo", "tarjeta 17|T4b"),
    ("origen_8", "kept trick plays in a folder", "Press Taylor y la carpeta", "carpeta press taylor"),
    ("brady_2", "Amendola throws back to Brady", "pase a Brady", "toma 3d|T5"),
    ("brady_3", "the ball goes right through Brady's hands", "se le cae a Brady", "sello dropped|T5"),
    ("despues_1", "five hundred and five yards", "505 yardas", "contador 505"),
    ("despues_2", "one thousand, one hundred and fifty-one yards", "1151 yardas", "contador 1151"),
    ("despues_3", "Brandon Graham stripped the ball", "strip-sack de Graham", "br14|clip"),
    ("despues_3", "forty-one to thirty-three", "marcador final 41-33", "marcador final"),
    ("despues_4", "Nick Foles was named MVP", "MVP", "rotulo mvp"),
    ("despues_5", "one hundred twenty-seven diamonds", "suma del anillo", "suma anillo"),
    ("despues_6", "a bronze statue", "la estatua", "rotulo estatua|br13|clip"),
    ("despues_8", "dumb Philly Special", "cita de Van Noy", "dialogo van noy"),
    ("cierre_0", "Three things", "las 3 claves", "claves cierre"),
    ("cierre_4", "subscribe", "botón suscribir", "boton subscribe"),
    ("cierre_5", "which play should we rebuild next", "comentarios", "rotulo comentarios"),
]
_BIEN = ""   # se llena tras mirar las hojas
_VISTO_FILA = {}


def _filas(txt):
    out = []
    for x in (y for y in txt.split(",") if y):
        a, _, b = x.partition("-")
        out += list(range(int(a), int(b or a) + 1))
    return out


VISTO = {EXPL[n - 1][1]: "bien" for n in _filas(_BIEN)}
VISTO.update({EXPL[n - 1][1]: v for n, v in _VISTO_FILA.items()})

# SUCESOS que la voz cuenta (R35): (frase, fragmento, suceso, clip que debería enseñarlo)
ESCENAS = [
    ("intro_3", "And the tight end throws it", "Burton lanza a Foles", "toma"),
    ("jugada_4", "Clement flips him the ball", "la reversa", "toma"),
    ("jugada_11", "Foles catches it alone", "la atrapada", "toma"),
    ("brady_3", "the ball goes right through Brady's hands", "el pase que se le cae a Brady", "toma"),
    ("despues_3", "Brandon Graham stripped the ball", "strip-sack", "broll"),
]
VISTO_ESC = {}



# 20-dic: segundo LOCAL de la toma Atlas donde se ve lo prometido (medido en atlas/final/Tn.mp4, hojas cada 2 s)
_LISTA = json.load(open("atlas/tomas/_lista.json", encoding="utf-8"))
TF_TOMA = {}


def _proms():
    out = []
    for k, frag, debe, clave in EXPL:
        t = t_de(k, frag)
        ve = que_se_ve(t - .3, t + 2.5, con_rango=True)
        nombres = list(dict.fromkeys(n for n, _ in ve))
        txt = " · ".join(nombres).lower()
        alt = [c for c in clave.lower().split("|") if c != "clip"]
        hit = next((d for n, d in ve for c in alt if c in n.lower()), None)
        pend = pendiente(t)
        if pend and clave.startswith("toma 3d"):
            ok = f"pendiente toma {pend}"
        elif hit is not None:
            ok = "sí (capa)"
        elif "clip" in clave.split("|"):
            ok = "clip: mirar hoja"
        else:
            ok = "FALTA"
        if pend and not ok.startswith("pendiente"):
            ok += f" · en ventana {pend}"
        # cuadro: con el FX que lo cumple a medio camino de su entrada; si no, 1 s después del fragmento
        tf = max(t + .4, min(hit["de"] + 1.3, (hit["de"] + hit["a"]) / 2)) if hit is not None else t + 1.0
        if debe in TF_TOMA:                           # 20-dic: la toma enseña lo prometido unos s después de entrar
            tn, loc = TF_TOMA[debe]
            tf = _LISTA[tn][0] + loc
        out.append(dict(k=k, frag=frag, debe=debe, clave=clave, t=t, tf=tf, ve=nombres, ok=ok, beat=capa.beat_en(t + .05)["id"]))
    return out


def md(ps):
    with open("promesas.md", "w", encoding="utf-8") as f:
        f.write("# Promesas visuales — nfl_philly_special\n\nGenerado por `_promesas.py` (R33/R34). Segundo = el de la primera palabra "
                "del fragmento; «lo que enseña la capa» = FX visibles de −0,3 s a +2,5 s; cuadro en `previews/promesas_NN.jpg` "
                "(número = fila). «visto» = mirado a mano en la hoja. Ventanas T7-T11 = tomas 3D que se diseñan en otro hilo.\n\n"
                "## PROMESAS EXPLÍCITAS (lo que la voz manda ver)\n\n| # | la voz | s | beat | debe enseñarlo | en la capa | auto | visto |\n"
                "|---|---|---|---|---|---|---|---|\n")
        for i, p in enumerate(ps):
            v = VISTO.get(p["frag"], "")
            f.write(f"| {i + 1} | {p['k']}: «{p['frag']}» | {mmss(p['t'])} | {p['beat'][6:]} | {p['debe']} | "
                    f"{' · '.join(p['ve']) or 'solo el clip'} | {p['ok']} | {v} |\n")
        falta = [i + 1 for i, p in enumerate(ps) if p["ok"].startswith("FALTA") or VISTO.get(p["frag"], "").startswith("MAL")]
        pend = [i + 1 for i, p in enumerate(ps) if p["ok"].startswith("pendiente")]
        f.write(f"\n**Resumen:** {len(ps)} promesas · FALTA/MAL: {falta or 'ninguna'} · pendientes de toma 3D: {pend}\n\n")
        f.write("## Frase por frase\n\nUna fila por frase: qué se ve mientras la dice (clip del beat + capa de efectos).\n\n"
                "| # | frase | s | beat | lo que se ve |\n|---|---|---|---|---|\n")
        for i, (k, t0, t1, tx) in enumerate(FRASES):
            b = capa.beat_en(t0 + .3)["id"]
            ve = " · ".join(dict.fromkeys(que_se_ve(t0, t1))) or "solo el clip"
            pend = " **(ventana " + ", ".join(n for n, (a, z) in PENDIENTES.items() if a < t1 and z > t0) + ")**" \
                if any(a < t1 and z > t0 for a, z in PENDIENTES.values()) else ""
            f.write(f"| {i + 1} | {k}: {tx[:70]}… | {mmss(t0)} | {b[6:]} | {ve}{pend} |\n")
    print("promesas.md:", len(ps), "promesas ·", len(FRASES), "frases")


def md_escenas(dif):
    with open("escenas.md", "w", encoding="utf-8") as f:
        f.write("# Escenas en movimiento — nfl_philly_special (R35)\n\nSucesos que cuenta la voz y que vale la pena VER pasar. "
                "Cuadros en `previews/escenas_NN.jpg` (t, t+1 s, t+2 s del fragmento; dif = cambio medio de píxeles entre "
                "cuadros, ≈ 0 = imagen quieta).\n\n| # | s | frase | suceso | clip (beat · fuente) | dif | se ve | en movimiento | nota |\n"
                "|---|---|---|---|---|---|---|---|---|\n")
        for i, (k, frag, suc, deb) in enumerate(ESCENAS):
            t = t_de(k, frag)
            b = capa.beat_en(t + .05)
            fu = json.load(open("fuentes.json", encoding="utf-8")).get(b["id"], {})
            ve, mov, nota = VISTO_ESC.get(frag, ("?", "?", "mirar hoja"))
            pend = pendiente(t)
            if pend and ve == "?":
                ve, mov, nota = "pendiente", "-", f"pendiente toma {pend}"
            f.write(f"| {i + 1} | {mmss(t)} | {k}: «{frag}» | {suc} | {b['id'][6:]} · {fu.get('video', '?')}@{fu.get('desde', '?')} | "
                    f"{dif.get(frag, '-')} | {ve} | {mov} | {nota} |\n")
    print("escenas.md:", len(ESCENAS), "escenas")


def _legible(r):   # toma a medio escribir (render en curso) = «moov atom not found»: se salta como si faltara
    if not os.path.exists(r):
        return False
    c = cv2.VideoCapture(r)
    ok = c.isOpened() and c.read()[0]
    c.release()
    return ok


def cuadro(t, mw=480, mh=270):
    kb = next((j for j, b in enumerate(capa.bs) if b["t0"] <= t < b["t1"]), len(capa.bs) - 1)
    b = capa.bs[kb]
    f = capa.aplicar(capa.envolver(S._fuente(b, kb, True, capa), b).cuadro(t), t)
    return cv2.resize(f, (mw, mh), interpolation=cv2.INTER_AREA), b


def rotulo(m, txt):
    mh, mw = m.shape[:2]
    cv2.rectangle(m, (0, mh - 24), (mw, mh), (20, 18, 18), -1)
    cv2.putText(m, txt.encode("ascii", "replace").decode(), (5, mh - 7), cv2.FONT_HERSHEY_SIMPLEX, .42, (90, 214, 255), 1,
                cv2.LINE_AA)


def hojas(minis, base, cols, n):
    for h in range(0, len(minis), n):
        g = minis[h:h + n] + [np.zeros_like(minis[0])] * (-len(minis[h:h + n]) % cols)
        ruta = f"previews/{base}_{h // n + 1:02d}.jpg"
        cv2.imwrite(ruta, np.vstack([np.hstack(g[i:i + cols]) for i in range(0, len(g), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
        print(ruta)


def main():
    ps = _proms()
    faltan = [d for d in capa.fx if d["tipo"] == "video" and not _legible(d["ruta"])]
    if faltan:
        print("sin render todavía:", ", ".join(os.path.basename(d["ruta"]) for d in faltan))
        capa.fx = [d for d in capa.fx if d not in faltan]
    if "--md" in sys.argv:
        md(ps)
        dj = "previews/_escenas_dif.json"
        md_escenas(json.load(open(dj, encoding="utf-8")) if os.path.exists(dj) else {})
        return
    md(ps)
    import glob
    for viejo in glob.glob("previews/promesas_*.jpg") + glob.glob("previews/escenas_*.jpg"):
        os.remove(viejo)
    minis = []
    for i, p in enumerate(ps):
        m, b = cuadro(p["tf"])
        rotulo(m, f"{i + 1} {mmss(p['tf'])} {b['id'][6:]} {p['debe'][:44]}")
        minis.append(m)
    hojas(minis, "promesas", 4, 12)
    # escenas: tres cuadros seguidos por suceso (una fila por suceso, cuatro filas por hoja)
    filas, dif = [], {}
    for i, (k, frag, suc, _) in enumerate(ESCENAS):
        t = t_de(k, frag)
        cs = []
        for j, dt in enumerate((0.3, 1.3, 2.3)):
            m, b = cuadro(t + dt, 426, 240)
            cs.append(m)
        dif[frag] = round(float(np.mean([np.abs(cs[j + 1].astype(int) - cs[j].astype(int)).mean() for j in range(2)])), 1)
        for j, m in enumerate(cs):
            rotulo(m, f"E{i + 1} {mmss(t + (.3, 1.3, 2.3)[j])} {b['id'][6:]} {suc[:34] if j == 0 else ''} dif {dif[frag]}")
        filas.append(np.hstack(cs))
    for h in range(0, len(filas), 4):
        ruta = f"previews/escenas_{h // 4 + 1:02d}.jpg"
        cv2.imwrite(ruta, np.vstack(filas[h:h + 4]), [cv2.IMWRITE_JPEG_QUALITY, 88])
        print(ruta)
    md_escenas(dif)
    json.dump(dif, open("previews/_escenas_dif.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
