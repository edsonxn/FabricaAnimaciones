# -*- coding: utf-8 -*-
"""PROMESAS VISUALES (R33/R34/R35) de fo_malvados_15 — copiado de fo_armas_nunca (24-dic-2026):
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
    ('intro_0', 'hay una viejita', 'Jeannie May con la cara', 'p15_jeannie|toma 3d'),
    ('intro_0', 'Y adentro, un recibo', 'el recibo de verdad', 'nueva recibo|toma 3d'),
    ('intro_1', 'Mil chapas', 'la cifra en el recibo', 'nueva recibo|toma 3d'),
    ('intro_2', 'El número uno quería', 'el Maestro', 'p1_maestro'),
    ('p15_1', 'El motel del dinosaurio', 'Novac y Dinky', 'toma 3d|clip'),
    ('p15_1', 'Boone, el francotirador', 'Boone con la cara', 'p15_boone|toma 3d'),
    ('p15_4', 'la boina de Boone', 'la boina', 'p15_boina|toma 3d'),
    ('p14_1', 'Dirige la Crimson Caravan', 'Alice con la cara', 'p14_alice|toma 3d'),
    ('p14_2', 'Primero ardió la caravana', 'la caravana ardiendo', 'p14_cassidy|toma 3d'),
    ('p14_2', 'tres montones de ceniza', 'la ceniza', 'toma 3d|clip'),
    ('p14_4', 'para que le compres a Cass', 'Cass con la cara', 'p14_cass|toma 3d|clip'),
    ('p14_5', 'Luis Gael nos oyó', 'tarjeta de Luis Gael', 'com_Ugwe9P'),
    ('p13_1', 'el coronel pone', 'el coronel Hsu', 'p13_hsu|toma 3d|clip'),
    ('p13_2', 'Curtis te recibe', 'Curtis con la cara', 'p13_curtis|toma 3d|clip'),
    ('p13_3', 'sube a la torre de control', 'la torre', 'p13_torre|toma 3d|clip'),
    ('p13_4', 'hay una bomba en el monorriel', 'el monorriel', 'toma 3d|clip'),
    ('p12_1', 'en el casino Gomorra', 'Gomorra', 'p12_gomorra|toma 3d|clip'),
    ('p12_2', 'Nero dirige a los Omertas', 'Nero con la cara', 'p12_nero|toma 3d'),
    ('p12_3', 'gas de cloro', 'el cloro', 'toma 3d|clip'),
    ('p12_4', 'Dile a Big Sal', 'Big Sal con la cara', 'p12_sal|toma 3d|clip'),
    ('p11_1', 'Una máscara de hierro', 'Lanius', 'p11_lanius|toma 3d|clip'),
    ('p11_3', 'César lo curó', 'César con la cara', 'p12_cesar|toma 3d|clip'),
    ('p11_4', 'uno de cada diez', 'la decimación', 'toma 3d'),
    ('p11_5', 'Y se retira', 'Lanius se va', 'toma 3d|clip'),
    ('p10_1', 'su voz sale en la radio', 'la radio del Enclave', 'radio'),
    ('p10_2', 'es una computadora', 'la máquina', 'nueva identidad|clip'),
    ('p10_3', 'echar un frasco', 'el frasco', 'p10_frasco'),
    ('p10_4', 'Rub quince escribió', 'tarjeta de Rub15', 'com_UgxDh_'),
    ('p10_5', 'se autodestruye', 'la base explota', 'p10_boom|clip'),
    ('p9_1', 'Te vende un boleto', 'Tobar con la cara', 'p9_tobar|clip'),
    ('p9_2', 'respirar una planta sagrada', 'el pantano', 'p9_pantano|clip'),
    ('p9_2', 'tienes una cicatriz', 'la cicatriz', 'aviso'),
    ('p9_3', 'te abrió el cráneo', 'el cerebro y el pedazo', 'nueva cerebro'),
    ('p9_5', 'Georgie nos corrigió', 'tarjeta de Georgie', 'com_Ugyk02'),
    ('p8_1', 'este señor echó a andar', 'Collins con la cara', 'p8_theo|clip'),
    ('p8_3', 'ahí está la receta', 'la lata y sus ingredientes', 'nueva lata'),
    ('p8_5', 'Marcos nos oye', 'tarjeta de Marcos', 'com_Ugxw71'),
    ('p7_1', 'Tiene diecinueve años', 'Myron', 'p7_myron'),
    ('p7_2', 'Myron les inventó el Jet', 'el Jet', 'p7_jet'),
    ('p7_3', 'unos cien esclavos', 'la cifra', 'contador'),
    ('p7_5', 'Su actor de voz', 'Jason Marsden', 'p7_marsden'),
    ('p6_1', 'Diez años fue Minuteman', 'Clint con la cara', 'p6_clint|clip'),
    ('p6_2', 'El pueblo de Quincy', 'Quincy', 'p6_quincy|clip'),
    ('p6_5', 'Veinte personas', '20 y quedan 5', 'sobreviven'),
    ('p6_5', 'Preston Garvey', 'Preston en el museo', 'clip'),
    ('subs_0', 'Sander dice', 'tarjeta de Sander', 'com_Ugx3a4'),
    ('p5_1', 'una cara nueva', 'la clínica', 'p5_clinica|clip'),
    ('p5_2', 'lo operó drogado', 'Crocker con la cara', 'p5_crocker|clip'),
    ('p5_4', 'Jeison nos escribe', 'tarjeta de Jeison', 'com_UgwArC'),
    ('p4_1', 'Era un jefe de la mafia', 'Winter con la cara', 'p4_eddie|clip'),
    ('p4_2', 'era Nick Valentine', 'Nick con la cara', 'p4_nick|clip'),
    ('p4_5', 'Juntan diez cintas', 'las diez cintas', 'ficha'),
    ('p3_1', 'vive en una plataforma petrolera', 'la plataforma', 'p3_oficina|clip'),
    ('p3_3', 'te lo explica desde su escritorio', 'Richardson', 'p3_rich|clip'),
    ('p3_4', 'suelta el veneno', 'el gas por la ventilación', 'nueva ventilacion'),
    ('p3_5', 'Francisco nos cuenta', 'tarjeta de Francisco', 'com_UgwiwL'),
    ('p2_1', 'mató a tu pareja', 'el refugio 111', 'p2_shaun|clip'),
    ('p2_2', 'En University Point', 'University Point', 'p2_univ|clip'),
    ('p2_3', 'Kellogg llegó a exigir', 'Kellogg con la cara', 'p2_kellogg|clip'),
    ('p2_4', 'mensajes de odio', 'los correos reales', 'nueva correos'),
    ('p2_5', 'Ella sigue ahí', 'la oficina', 'p2_sedg|clip'),
    ('p1_1', 'Debajo de una catedral', 'la catedral', 'p1_catedral|clip'),
    ('p1_1', 'una cuba de virus', 'las cubas', 'p1_cubas'),
    ('p1_3', 'enseñarle un informe', 'el informe de Vree', 'objetivo'),
    ('p1_4', 'Oye lo que contesta', 'el Maestro hablando', 'clip'),
    ('cierre_0', 'Sebaz escribió', 'tarjeta de Sebaz', 'com_UgyNbe'),
    ('cierre_1', 'Crónicas de Tamriel', 'Crónicas de Tamriel', 'aviso'),
]
_BIEN = "1-67"   # hojas miradas (filas)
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
    ("p14_2", "Primero ardió la caravana", "la caravana arde", "toma 3D"),
    ("p11_5", "Y se retira", "Lanius se va sin pelear", "clip"),
    ("p10_5", "se autodestruye", "Raven Rock explota", "clip"),
    ("p5_3", "Ahí está el doctor", "Crocker en el sótano", "clip"),
    ("p4_5", "abren la puerta", "la puerta del búnker de Winter", "clip"),
    ("p3_4", "suelta el veneno", "el gas", "MG ventilacion"),
    ("p1b_0", "enciende la bomba", "el Maestro vuela la catedral", "clip"),
]
VISTO_ESC = {}

_LISTA = json.load(open("atlas/tomas/_lista.json", encoding="utf-8")) if os.path.exists("atlas/tomas/_lista.json") else {}
TF_TOMA = {}   # {lo que debe verse: (toma, segundo local)}: se llena con las hojas de atlas/final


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
        f.write("# Promesas visuales — fo_malvados_15\n\nGenerado por `_promesas.py` (R33/R34). Segundo = el de la primera palabra "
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
        f.write("# Escenas en movimiento — fo_malvados_15 (R35)\n\nSucesos que cuenta la voz y que vale la pena VER pasar. "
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
