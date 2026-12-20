# -*- coding: utf-8 -*-
"""PROMESAS VISUALES (R33/R34/R35) de fo_armas_nunca — copiado de fo_24_horas (20-dic-2026):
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
PENDIENTES = {n: v for n, v in _L.items() if not os.path.exists(os.path.join("atlas", "final", n + ".mp4"))}   # tomas sin render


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
    ("intro_1", "con un rifle que dispara ciento sesenta y ocho", "cadencia 168 vs 3", "cadencia"),
    ("intro_2", "Y el rifle lleva su apellido", "el Faderator", "a_faderator|clip"),
    ("intro_3", "Empezamos con una granada bendita", "la granada santa", "a_holyfrag|clip"),
    ("p15_1", "En Campamento Searchlight", "Searchlight / la iglesia", "l_searchlight|toma 3d|clip"),
    ("p15_1", "vigiladas por dos gecos dorados", "los gecos dorados", "toma 3d|c_gecko|clip"),
    ("p15_1", "una cruz blanca pintada", "la granada con cruz", "toma 3d|a_holyfrag|clip"),
    ("p15_2", "el rasgo Yermo Salvaje", "el interruptor Yermo Salvaje", "interruptor"),
    ("p15_3", "ochocientos de daño de explosión", "800 de daño", "toma 3d|contador|clip"),
    ("p14_1", "un platillo volador puede estallar", "el ovni estallando", "toma 3d|clip"),
    ("p14_1", "Llueven piezas", "botín del ovni", "toma 3d|botín|clip"),
    ("p14_2", "Lo mejor es mandar a Albóndiga", "Albóndiga", "toma 3d|c_dogmeat|clip"),
    ("p14_4", "Jair nos pidió", "tarjeta de Jair", "com_Ugy3MM3"),
    ("p13_1", "En Jacobstown", "Jacobstown", "l_jacobstown|toma 3d|clip"),
    ("p13_1", "vive Lily", "Lily con la cara", "toma 3d|c_lily"),
    ("p13_2", "Su espada es el rotor de un vertibird", "la espada-rotor", "toma 3d|a_lilyblade|clip"),
    ("p13_4", "Cristian nos pidió", "tarjeta de Cristian", "com_Ugx1gw"),
    ("p12_1", "al monumento de Anchorage", "monumento de Anchorage", "l_anchorage|toma 3d|clip"),
    ("p12_2", "Sigue en los archivos", "la consola con el additem", "consola"),
    ("p12_2", "hace cero de daño", "0 de daño", "toma 3d|contador"),
    ("p12_3", "MRskuuull quiere", "tarjeta de MRskuuull", "com_UgyLDp"),
    ("p11_1", "En la base aérea de Nellis viven los Boomers", "Nellis / los Boomers", "l_nellis|l_boomers|toma 3d|clip"),
    ("p11_1", "un equipo con un obús", "el obús de los Boomers", "clip|toma 3d"),
    ("p11_3", "Nadie sabe para qué la hicieron", "consola Nellis", "consola"),
    ("p11_4", "Dave nos escucha", "tarjeta de Dave", "com_Ugxd4I"),
    ("p10_1", "en el cuartel de los Reguladores", "el cuartel de los Reguladores", "l_regulator|toma 3d|clip"),
    ("p10_1", "está Sonora Cruz", "Sonora con la cara", "toma 3d|c_sonora"),
    ("p10_2", "En la funda lleva una pistola", "ficha de la pistola", "toma 3d|ficha"),
    ("p10_3", "con ayuda de Albóndiga", "el truco de Albóndiga", "clip|c_dogmeat"),
    ("p10_4", "Paul nos escucha", "tarjeta de Paul", "com_Ugyyl4"),
    ("p9_1", "el robot gigante de la Hermandad del Acero dispara rayos", "Liberty Prime disparando", "c_liberty|clip"),
    ("p9_2", "vale nueve millones", "9 674 000 chapas", "contador"),
    ("p9_3", "en tus manos es invisible", "disparar con la mano vacía", "clip|aviso"),
    ("p8_1", "Tom el Chapuzas está probando su invento", "Tom y Terry en la prueba", "c_tinkertom|clip"),
    ("p8_2", "Si se lo robas a Terry", "la ventana [E] ROBAR", "ventana"),
    ("p8_3", "Uno de daño", "ficha 1 de daño", "ficha"),
    ("p7_1", "tu propio hijo, el niño sintético", "Shaun con la cara", "c_shaun"),
    ("p7_2", "un rifle láser que nunca hay que recargar", "el Wazer Wifle", "a_wazer_f4|clip"),
    ("p7_3", "Biwwy te vende", "Biwwy en Little Lamplight", "c_biwwy|clip"),
    ("p6_1", "La guía oficial impresa", "la guía impresa", "i_guia"),
    ("p6_1", "Automático, treinta y seis cargas", "ficha AX90", "ficha"),
    ("p6_2", "Solo existe en los archivos", "consola AX90", "consola"),
    ("p5_1", "aparece un tipo de gabardina", "el Forastero Misterioso en V.A.T.S.", "clip"),
    ("p5_2", "hace nueve mil de daño", "desborde 36 vs 9000", "desborde"),
    ("p5_3", "no hace nada de daño", "0 de daño", "contador"),
    ("p4_2", "La Debug MegaPistol", "desborde 16 vs 9999", "desborde"),
    ("p4_3", "Y The Disintegrator", "ficha Disintegrator", "ficha|clip"),
    ("p4_3", "queda hecho un montón de ceniza", "el montón de ceniza", "clip"),
    ("subs_0", "SergeantDornan propone", "tarjeta de SergeantDornan", "com_UgxwcM"),
    ("subs_1", "de cada cien personas", "rejilla 4 de 100", "rejilla"),
    ("p3_1", "un niño, Donny Kowalski", "Donny con la cara", "c_donny"),
    ("p3_2", "El ojo es un periscopio", "el periscopio con algas", "clip|toma 3d"),
    ("p3_2", "al capitán Zao", "Zao con la cara", "c_zao"),
    ("p3_3", "una ojiva nuclear del submarino cae", "la ojiva cayendo", "clip"),
    ("p2_1", "idéntico al Broadsider", "el Broadsider", "a_nuke|clip"),
    ("p2_1", "los robots del Constitution", "los robots del Constitution", "c_ironsides|clip"),
    ("p2_2", "Dos mil trescientos cuarenta y nueve", "2 349 de daño", "contador"),
    ("p2_3", "Solo está en un cofre", "consola Nuke", "consola"),
    ("p1_1", "se hizo una sala escondida", "la sala Mentats", "l_mentats|clip"),
    ("p1_2", "ocho brahmanes cargadores de agua", "los brahmanes de la sala", "l_mentats|clip"),
    ("p1_2", "Si intentas salir por cualquier puerta", "SALIDA BLOQUEADA", "aviso|clip"),
    ("p1_3", "ciento sesenta y ocho disparos por segundo", "ficha del Faderator", "ficha"),
    ("p1_3", "Veinte mil ciento sesenta", "20 160 de daño por segundo", "ficha"),
    ("cierre_1", "Óscar nos escribió", "tarjeta de Óscar", "com_Ugwnua"),
    ("cierre_1", "Crónicas de Tamriel", "Crónicas de Tamriel", "aviso"),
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
    ("p14_1", "un platillo volador puede estallar", "el ovni que revienta", "clip"),
    ("p8_2", "Si se lo robas a Terry", "Terry en el suelo y el robo", "clip"),
    ("p5_1", "remata a tu enemigo de un disparo", "el Forastero rematando", "clip"),
    ("p3_3", "una ojiva nuclear del submarino cae", "la ojiva de la baliza", "clip"),
    ("p1_3", "ciento sesenta y ocho disparos por segundo", "el Faderator disparando", "clip"),
]
VISTO_ESC = {}



# 20-dic: segundo LOCAL de la toma Atlas donde se ve lo prometido (medido en atlas/final/Tn.mp4, hojas cada 2 s)
_LISTA = json.load(open("atlas/tomas/_lista.json", encoding="utf-8"))
TF_TOMA = {"Searchlight / la iglesia": ("T1", 4.0), "los gecos dorados": ("T1", 8.0), "el ovni estallando": ("T2", 6.0),
           "botín del ovni": ("T2", 10.0), "Albóndiga": ("T2", 32.0), "Lily con la cara": ("T3", 6.0),
           "monumento de Anchorage": ("T4", 4.5), "Nellis / los Boomers": ("T5", 4.0),
           "el cuartel de los Reguladores": ("T6", 6.0), "Sonora con la cara": ("T6", 8.5), "ficha de la pistola": ("T6", 20.0)}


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
