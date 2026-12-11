# -*- coding: utf-8 -*-
"""PROMESAS VISUALES (R33/R34/R35) de fo_nv_enemigos — copiado de fo_mojave_despues/_promesas.py (10-dic-2026):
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

PENDIENTES = {}   # ventanas de las tomas Atlas aún sin integrar: {"T1": (t0, t1)}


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
    ("intro_0", "la antena de Black Mountain", "Black Mountain / la radio", "radio|blackmountain|clip"),
    ("intro_1", "una cabeza de oso disecada", "Royez con la Sierra Abrasada", "toma 3d|e2_|clip"),
    ("intro_2", "hay tres alienígenas", "los alienígenas junto al platillo", "toma 3d|e1_|clip"),
    ("intro_3", "un oso en llamas", "el fantasma de Ella en llamas", "toma 3d|e3_|clip"),
    ("p15_0", "El rey acechador del lago", "el rey acechador", "e15_rey|clip"),
    ("p15_1", "En Guardian Peak", "las cuevas de Guardian Peak", "toma 3d|e15_cueva|clip"),
    ("p15_2", "Nivel dieciocho", "ficha del rey: nivel 18, 300 PV, 70", "ficha|clip"),
    ("p15_3", "entran en frenesí", "los acechadores atacándose", "objetivo|aviso|clip"),
    ("p14_0", "La Supervisora del Refugio treinta y cuatro", "la Supervisora con la cara", "e14_supervisora|clip"),
    ("p14_1", "El Refugio treinta y cuatro", "el Refugio 34", "toma 3d|e14_refugio|clip"),
    ("p14_3", "Tiene novecientos puntos de vida", "ficha: 900 PV", "ficha|clip"),
    ("p13_0", "El geco de fuego legendario", "el geco legendario", "e13_geco|clip"),
    ("p13_1", "la caverna Fire Root", "la caverna Fire Root", "toma 3d|e13_cueva|clip"),
    ("p13_2", "mide el doble que los normales", "escala geco legendario vs normal", "tamaños|escala|clip"),
    ("p13_3", "suelta su piel", "botín: piel de geco", "botín|clip"),
    ("p13_3", "un gnomo de jardín malvado", "el gnomo", "e13_gnomo"),
    ("p12_1", "el rasgo Yermo Salvaje", "el rasgo Yermo Salvaje encendido", "rasgos|interruptor|wildwasteland"),
    ("p12_2", "la cueva Broc Flower", "la cueva Broc Flower", "e12_cueva|clip"),
    ("p12_3", "La princesa prometida", "el homenaje a La princesa prometida", "holo|princesa|clip"),
    ("p11_0", "La hormiga gigante reina", "la reina", "e11_reina|clip"),
    ("p11_1", "hay una granja en ruinas con un hormiguero", "el hormiguero", "toma 3d|e11_hormiguero|clip"),
    ("p11_3", "feromonas de hormiga reina", "las feromonas", "objetivo|aviso|botín|e11_reina"),
    ("p10_0", "El Espécimen setenta y tres", "el espécimen 73", "e10_cazador|clip"),
    ("p10_1", "Pepsinae Z catorce", "el laboratorio", "e10_lab|clip"),
    ("p10_2", "Este tiene seiscientos setenta y cinco", "antes/después 400 → 675", "antes|ficha|clip"),
    ("p10_3", "un oscilador triradial de valencia atómica", "el oscilador", "botín|e10_oscilador"),
    ("p9_0", "La reina excarvadora", "la reina excarvadora", "e9_excarvador|clip"),
    ("p9_1", "la Cueva del Abaddon", "la cueva", "e9_cueva|clip"),
    ("p9_3", "ciento setenta y cinco de daño", "contador 175", "contador|ficha|clip"),
    ("p9_4", "ángel del abismo", "terminal: Abaddón / Apocalipsis 9:11", "terminal"),
    ("p8_0", "El acechador nocturno legendario", "el acechador legendario", "e8_acechador|clip"),
    ("p8_1", "hay una llave", "la llave", "objetivo|clip"),
    ("p8_3", "Amigo de los animales", "la ventaja Amigo de los animales", "e8_amigo"),
    ("p7_1", "que no aparece en tu Pip-Boy", "brújula sin marcador", "brújula|toma 3d|e7_madriguera"),
    ("p7_2", "más grande que un Corvega", "escala reina vs Corvega", "tamaños|escala|e7_corvega"),
    ("p7_4", "los mutascorpios albinos", "el albino", "e7_albino|clip"),
    ("p6_0", "Ironbelly", "Ironbelly", "e6_ironbelly|clip"),
    ("p6_3", "cinco hachas arrojadizas de inversión protónica", "las hachas", "botín|e6_hacha"),
    ("p5_0", "El arnés de lesiones maestro", "el arnés", "e5_arnes|clip"),
    ("p5_4", "la pistola ciberperro K nueve mil", "la K9000", "e5_k9000"),
    ("subs_0", "mil seiscientos oyentes suscritos", "contador 1600", "contador"),
    ("subs_1", "noventa y siete no lo están", "rejilla 97 de 100", "rejilla|cien"),
    ("p4_1", "Cerulean Robotics", "Cerulean Robotics", "e4_cerulean|clip"),
    ("p4_2", "Se llaman la malvada Maud", "las tres abuelas con su nombre", "ficha|e4_abuelas"),
    ("p4_3", "Catty Clara", "terminal G.E.C.K.: Catty Clara", "terminal"),
    ("p4_5", "Mr. New Vegas", "Mr. New Vegas", "e4_mrnewvegas"),
    ("p4_5", "el señor House", "House con la cara", "e4_house"),
    ("p3_2", "En el cañón Zion", "Zion / Ghost Den", "e3_zion|toma 3d|clip"),
    ("p3_2", "té de datura sagrada", "la datura", "e3_datura"),
    ("p3_3", "se divide en varias copias", "el oso dividiéndose", "clip"),
    ("p3_5", "Josh Sawyer", "Josh Sawyer con la cara", "e3_sawyer"),
    ("p2_1", "Ulises te deja elegir", "Ulises con la cara", "e2_ulises"),
    ("p2_1", "lanzar los misiles nucleares", "ramas de la decisión", "ramas|decisión"),
    ("p2_3", "la Sierra Abrasada", "la Sierra Abrasada", "e2_sierra"),
    ("p2_4", "el centurión Gaius Magnus", "Magnus con la cara", "e2_magnus"),
    ("p1_1", "un platillo volador estrellado", "el platillo", "e1_zeta|clip"),
    ("p1_2", "su capitán", "ficha del capitán", "ficha|e1_alien|clip"),
    ("p1_3", "un bláster alienígena", "el bláster", "e1_blaster"),
    ("p1_3", "Te dispara con una pistola láser", "la pistola láser", "aviso|objetivo|clip"),
    ("p1_5", "el YCS ciento ochenta y seis", "rasgo apagado: mercenarios y el YCS", "rasgos|interruptor|e1_ycs"),
    ("cierre_1", "en Crónicas de Tamriel contamos", "aviso del canal Crónicas de Tamriel", "tamriel|aviso"),
]
_BIEN = "1,3-4,6-7,10-11,13-19,21-22,24-26,28-30,32-33,36-38,40-49,51-61"   # 11-dic: hojas miradas (subagente)
_VISTO_FILA = {
    2: "bien · 11-dic: cae sobre la toma Atlas T1 → camafeo de Royez con la cara en «una cabeza de oso disecada»",
    5: "bien · toma Atlas T2 (lago Mead) + MG puesto; el rey sale en el clip 008 y en la ficha",
    8: "dudosa aceptada · aviso FRENESÍ + clip de la cueva; ningún video muestra a los acechadores peleando entre ellos",
    9: "bien · 11-dic: pegatina e14_supervisora con la cara antes de la toma T3 (que trae su cabeza en 3D)",
    12: "bien · 11-dic: clip 017 → bCvGYizEknI@30 (el geco legendario en VATS)",
    20: "bien · 11-dic: clip 031 → lPp5HPYk41Q@372 (la reina y su abdomen); la toma T5 la muestra en 3D",
    23: "bien · 11-dic: clip 038 → bb0YtVtNGoA@343 (Specimen 73 en la barra)",
    27: "bien · 11-dic: clip 046 → A5tugcZD7Xo@115 («Tunneler Queen Left Arm Crippled»)",
    31: "bien · 11-dic: clip 051 → daW4y-Lb4jI@0.5 («Legendary Night Stalker» en la barra)",
    34: "bien · toma Atlas T6 con el agujero; la brújula sin marcador entra 5 s después",
    35: "bien · MG tamaños (Corvega y reina) + barra «Radscorpion Queen» del clip",
    39: "bien · 11-dic: clip 070 → tn2C-mGD8KE@277.5 (el arnés aparece y recibe un crítico)",
    50: "dudosa aceptada · el oso entre llamas («The Ghost of She»); ningún video enseña las copias",
}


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
    ("p15_3", "entran en frenesí", "los acechadores se atacan entre ellos", "pelea en la cueva"),
    ("p14_3", "Lanza explosiones de radiación", "la Supervisora lanza su explosión", "pelea en el despacho"),
    ("p13_3", "Escupe fuego", "el geco escupe fuego", "pelea en Fire Root"),
    ("p11_2", "un aliento de fuego", "la reina echa fuego", "pelea en el hormiguero"),
    ("p6_2", "un lanzallamas en un brazo", "Ironbelly dispara el lanzallamas", "pelea en X-17"),
    ("p5_2", "metido en un arnés médico que se mueve solo", "el arnés camina", "X-12"),
    ("p4_1", "te asaltan tres abuelitas", "las abuelas atacan", "Freeside"),
    ("p3_3", "se divide en varias copias", "el oso se divide", "Ghost Den"),
    ("p2_2", "aparece el coronel Royez", "Royez aparece en Long 15", "Long 15"),
    ("p1_4", "los otros dos se quedan mirándote", "los alienígenas quietos", "la colina"),
]
VISTO_ESC = {   # 11-dic: hojas de escenas miradas (subagente); «no» = queda anotado, sin clip mejor en las fuentes
    "entran en frenesí": ("no", "sí", "clip real de la cueva; ningún video los muestra peleando entre ellos (aviso FRENESÍ encima)"),
    "Lanza explosiones de radiación": ("no", "no", "la Supervisora casi quieta; la explosión no sale en las fuentes"),
    "Escupe fuego": ("no", "sí", "el geco recibe disparos; el fuego no se distingue"),
    "un aliento de fuego": ("sí", "no", "toma 3D T5 con el modelo de la reina"),
    "un lanzallamas en un brazo": ("no", "sí", "Ironbelly en la puerta; no dispara el lanzallamas"),
    "metido en un arnés médico que se mueve solo": ("sí", "sí", "11-dic: tn2C-mGD8KE@287.5, el arnés caminando y el crítico"),
    "te asaltan tres abuelitas": ("no", "no", "diálogo en Cerulean; las abuelas en recuadro"),
    "se divide en varias copias": ("no", "sí", "el oso entre llamas; las copias no salen en ninguna fuente"),
    "aparece el coronel Royez": ("no", "sí", "el MG de ramas tapa; Royez en su foto del MG y en el clip 097"),
    "los otros dos se quedan mirándote": ("sí", "sí", "alienígenas en clip real"),
}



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
        f.write("# Promesas visuales — fo_nv_enemigos\n\nGenerado por `_promesas.py` (R33/R34). Segundo = el de la primera palabra "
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
        f.write("# Escenas en movimiento — fo_nv_enemigos (R35)\n\nSucesos que cuenta la voz y que vale la pena VER pasar. "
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
