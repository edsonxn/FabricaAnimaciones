# -*- coding: utf-8 -*-
"""PROMESAS VISUALES (R33/R34/R35) de fo_24_horas — copiado de fo_lugares_perturbadores (17-dic-2026):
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

PENDIENTES = {}   # 15-dic 18:20: las 11 tomas en atlas/final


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
    ("intro_1", "un soldado llamado Randall Clark", "Randall en la carretera de Utah", "toma 3d|clip"),
    ("intro_2", "contó doce destellos más", "los 12 destellos al sur", "toma 3d|clip"),
    ("intro_3", "escribió un diario, día por día, desde una cueva", "la cueva / el diario", "toma 3d|clip"),
    ("c1_1", "hay una terminal militar", "la terminal militar de Boston", "c1_switchboard|terminal|clip"),
    ("c1_3", "misiles en el aire: DEFCON uno", "tablero DEFCON 1", "DEFCON"),
    ("c1_4", "fuera de línea", "FUERA DE LÍNEA", "DEFCON"),
    ("c1_5", "en la estación de Black Mountain", "Black Mountain", "toma 3d|clip"),
    ("c1_7", "despegaron cazas y bombarderos", "cazas y bombarderos de Nellis", "toma 3d|clip"),
    ("c1_8", "la gente salió a las calles a celebrar", "la gente celebrando en el Strip", "toma 3d|clip"),
    ("c1_9", "el viento trajo la lluvia radiactiva", "la lluvia radiactiva sobre Las Vegas", "toma 3d|clip"),
    ("c2_1", "Lo cuenta Carol", "Carol con la cara", "c2_carol"),
    ("c2_2", "la sombra de su padre marcada", "la sombra del padre en la pared", "toma 3d|clip"),
    ("c2_3", "su superficie quedó convertida en un cráter", "Fort Bannister, cráter", "toma 3d|clip"),
    ("c2_5", "Ochenta y dos niños", "los 82 niños / linternas", "toma 3d|clip"),
    ("c2_7", "Su paracaídas sigue colgado de un árbol", "el paracaídas en el árbol", "clip"),
    ("c3_1", "tráeme una Nuka-Cola", "la Mahkra / Nuka-Cola", "c3_|holocinta|clip"),
    ("c3_2", "Hoy, ahí está Diamond City", "Fenway = Diamond City", "toma 3d|clip"),
    ("c3_4", "se estrelló contra el techo del Museo de la Libertad", "el vertibird en el techo del museo", "toma 3d|clip"),
    ("c3_6", "La hija, Emogene, lo mató", "Emogene Cabot", "c3_emogene|clip"),
    ("c3_7", "brindaron con vino envenenado", "el Club Boylston y los socios muertos", "c3_boylston|clip"),
    ("c3_8", "derrumbaron la entrada al resto del parque", "Kiddie Kingdom", "c3_kiddie|clip"),
    ("c4_1", "bajo el hotel Whitespring, había un búnker", "el búnker del Whitespring", "c4_|clip"),
    ("c4_2", "Y después, la ráfaga", "la ejecución de los congresistas", "clip"),
    ("c4_4", "Un tal Thomas Eckhart tomó el mando", "Eckhart / orden de sucesión", "sucesión|c4_eckhart"),
    ("c4_5", "reprogramó a los robots", "los robots del Whitespring", "clip"),
    ("c5_1", "el capitán Roger Maxson", "Roger Maxson", "c5_maxson|clip"),
    ("c5_3", "salió con servoarmadura a medir el aire", "la servoarmadura", "c3_servo|clip"),
    ("c5_5", "Ahí nacería la Hermandad del Acero", "la Hermandad / Lost Hills", "c5_|clip"),
    ("c6_4", "el contador Geiger empezó a saltar", "el Geiger", "toma 3d|clip"),
    ("c6_6", "los Caballos Muertos de Honest Hearts", "los Caballos Muertos", "toma 3d|clip"),
    ("c7_4", "murieron frente a las cerraduras con temporizador", "los moradores frente a la puerta", "c7_simulacion|clip"),
    ("c8_4", "Raul se puso un traje de vaquero", "el traje de vaquero de Raul", "c8_traje|clip"),
    ("c9_3", "la del Refugio ochenta y siete", "la puerta del Refugio 87", "c9_vault87|clip"),
    ("c10_4", "Y los dos murieron, cada uno por la trampa del otro", "los gemelos muertos en Reeb", "clip"),
    ("c11_1", "un pastelito Fancy Lads no tan rancio", "Fancy Lads", "c11_fancylads|clip"),
    ("c11_4", "los robots le entregaban las corcholatas", "corcholatas / robots", "c11_corcholatas|clip"),
    ("c12_2", "Era el snallygaster", "el snallygaster", "c12_snallygaster|clip"),
    ("c12_4", "Votaron en secreto", "la votación de Little Lamplight", "aviso|clip"),
    ("cierre_2", "Una nieve que brillaba verde", "la nieve verde", "clip"),
    ("cierre_4", "no hay nada vivo allá afuera", "Randall saliendo / el día 99", "reloj|clip"),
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
    ("c1_7", "Ninguno volvió", "aviones que no vuelven / ojivas sobre Nellis", "toma 3d / clip"),
    ("c3_4", "se estrelló contra el techo", "el vertibird que cae", "toma 3d"),
    ("c4_2", "Y después, la ráfaga", "la ráfaga en el búnker", "clip"),
    ("c8_3", "atrancaron las puertas y quemaron la casa", "el rancho ardiendo", "clip"),
    ("c10_4", "cada uno por la trampa del otro", "las trampas de los gemelos", "clip"),
    ("c12_2", "rompió la contención", "el snallygaster suelto", "clip"),
]
VISTO_ESC = {}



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
        out.append(dict(k=k, frag=frag, debe=debe, clave=clave, t=t, tf=tf, ve=nombres, ok=ok, beat=capa.beat_en(t + .05)["id"]))
    return out


def md(ps):
    with open("promesas.md", "w", encoding="utf-8") as f:
        f.write("# Promesas visuales — fo_lugares_perturbadores\n\nGenerado por `_promesas.py` (R33/R34). Segundo = el de la primera palabra "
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
        f.write("# Escenas en movimiento — fo_lugares_perturbadores (R35)\n\nSucesos que cuenta la voz y que vale la pena VER pasar. "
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
