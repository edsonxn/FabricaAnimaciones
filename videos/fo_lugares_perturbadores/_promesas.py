# -*- coding: utf-8 -*-
"""PROMESAS VISUALES (R33/R34/R35) de fo_lugares_perturbadores — copiado de fo_nv_enemigos (15-dic-2026):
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
    ("intro_1", "En New Vegas hay un casino", "el casino Sierra Madre", "toma 3d|clip"),
    ("intro_2", "En Fallout tres hay un pueblito", "Andale", "l11_|x11_|clip"),
    ("intro_3", "un pueblo con un test de personalidad", "Covenant / test SAFE", "l5_|x5_|clip"),
    ("p25_1", "Hoy es un campo de refugiados", "el campo de Bitter Springs", "toma 3d|clip"),
    ("p25_3", "hay doce tumbas", "las 12 tumbas y el casco Khan", "toma 3d|clip"),
    ("p25_4", "la bandera de la RNC ondea al revés", "la bandera al revés", "toma 3d|x25_2|clip"),
    ("p24_1", "fortificada con caravanas apiladas", "la estación Charlie", "toma 3d|clip"),
    ("p24_3", "una escopeta bajo las literas", "la trampa de escopeta", "toma 3d|clip"),
    ("p23_1", "Antes de la guerra era una estación militar", "Black Mountain", "toma 3d|clip"),
    ("p23_2", "Tabitha", "Tabitha con la cara", "toma 3d|tabitha|x23_3|clip"),
    ("p23_5", "Raul, un mecánico necrófago", "Raul", "raul|clip"),
    ("p22_1", "Es el casino más elegante", "el Ultra-Luxe", "toma 3d|clip"),
    ("p22_4", "Mortimer", "Mortimer", "mortimer|clip"),
    ("p21_1", "desvió un convoy de residuos nucleares", "el convoy / el cuartel", "toma 3d|clip"),
    ("p21_4", "Hoy las calles están llenas de soldados", "los soldados necrófagos de la RNC", "x21_2|clip"),
    ("p20_4", "salió una nube roja", "la nube roja de la Villa", "toma 3d|clip"),
    ("p20_5", "la gente fantasma", "la gente fantasma", "clip"),
    ("p19_1", "Era un pueblo rodeado de silos nucleares", "Hopeville y sus silos", "toma 3d|clip"),
    ("p19_5", "Hoy la Divisoria es un cañón", "la Divisoria y los hombres marcados", "x19_1|clip"),
    ("p18_1", "Todos ven las cruces", "Nipton: cruces y pueblo quemado", "toma 3d|clip"),
    ("p18_3", "lo quemó vivo en la pila de neumáticos", "la pila de neumáticos", "toma 3d|clip"),
    ("p18_6", "Vendió su pueblo por ocho mil chapas", "contador 8 000 chapas", "contador"),
    ("p17_1", "levantó una fortaleza de chapa", "el Fuerte y sus tiendas rojas", "toma 3d|clip"),
    ("p17_3", "hay una arena", "la arena de chatarra", "toma 3d|clip"),
    ("p17_4", "un soldado de la RNC crucificado", "el soldado crucificado", "toma 3d|clip"),
    ("p17_5", "un búnker lleno de", "el búnker de securitrones", "clip"),
    ("p16_1", "Frederick Sinclair construyó", "el casino Sierra Madre / la cámara", "toma 3d|clip"),
    ("p16_4", "En su terminal dejó escrito", "terminal de Sinclair", "terminal"),
    ("p15_1", "veinticinco grabaciones de humanos abducidos", "las grabaciones de los abducidos", "clip|grabaci"),
    ("p15_3", "En el laboratorio hay dos sobre mesas", "los híbridos en las mesas", "clip"),
    ("p15_4", "Y en el laboratorio de criogenia", "el laboratorio de criogenia", "x15_2|clip"),
    ("p14_1", "Ahí hay esclavos con collares", "los esclavos en la acería", "x14_3|clip"),
    ("p14_3", "Ashur", "Ashur", "ashur|clip"),
    ("p13_1", "Una torre de lujo al oeste de Washington", "la Torre Tenpenny", "clip"),
    ("p13_4", "Los humanos están en el sótano", "los cuerpos en el sótano", "clip"),
    ("p12_1", "Debajo hay una cueva que rompe tumbas", "la cueva con ataúdes y tótems", "clip"),
    ("p12_2", "está el Krivbeknih", "el Krivbeknih en el cuenco", "krivbeknih|clip"),
    ("p12_5", "Obadiah Blackhall", "Obadiah en su altar", "obadiah|clip"),
    ("p11_1", "con casitas limpias y vecinos amables", "Andale", "x11_1|clip"),
    ("p11_4", "El viejo Harris te lo dice de frente", "Old Man Harris", "harris|clip"),
    ("p10_4", "junto a un obelisco", "el obelisco del Edificio Dunwich", "x10_1|clip"),
    ("p9_1", "Una mansión en Nahant", "la Mansión Croup", "x9_1|clip"),
    ("p9_2", "Theodore Croup, escribió", "terminal de Croup", "terminal"),
    ("p8_2", "Los cuadros son doce", "los cuadros de Pickman", "clip"),
    ("p8_3", "expone esculturas hechas con cadáveres", "los túneles con cadáveres", "clip"),
    ("p7_1", "Es una atracción de terror", "la Mansión Grandchester", "x7_3|clip"),
    ("p7_2", "Lucy Grandchester", "Lucy Grandchester", "lucy|l7_|clip"),
    ("p6_2", "procedimiento de evacuación de ejecutivos", "el terminal de Med-Tek", "terminal|clip"),
    ("p6_4", "Mentats, veinticuatro por ciento", "informe de ventas", "informe"),
    ("p5_2", "El test SAFE", "el test SAFE", "test|safe"),
    ("p5_3", "el Complejo", "el Complejo bajo Covenant", "clip"),
    ("p4_2", "En la agenda de un jefe", "terminal de HalluciGen", "terminal"),
    ("p4_4", "una fuga de su gas", "los Gunners con el gas", "clip|x4_3"),
    ("p3_2", "Las fichas de los sujetos", "expediente FEV", "expediente"),
    ("p3_4", "Virgil, uno de los científicos", "expediente de Virgil censurado", "expediente|virgil"),
    ("p2_2", "Los cerebrobots", "los cerebrobots", "clip"),
    ("p2_4", "En el terminal de extracción", "terminal de extracción", "terminal|clip"),
    ("p1_2", "La empresa decía que sacaba mármol", "la cantera de Dunwich Borers", "x1_2|clip"),
    ("p1_4", "tienes una visión", "la visión del culto", "x1_1|clip"),
    ("p1_5", "Y aquí se cierra el círculo", "hilo Krivbeknih → Dunwich → Borers", "hilo"),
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
    ("p25_2", "dispararon contra todos", "la masacre de Bitter Springs", "toma 3d / clip"),
    ("p18_3", "La Legión lo sacó a rastras", "Steyn en la pila de neumáticos", "Nipton"),
    ("p17_3", "pelean a muerte", "pelea en la arena del Fuerte", "arena"),
    ("p20_5", "la gente fantasma que te persigue", "la gente fantasma atacando", "la Villa"),
    ("p13_2", "Roy Phillips, quiere entrar a la fuerza", "Roy y los necrófagos", "Tenpenny"),
    ("p4_4", "se maten entre ellos", "los Gunners peleando entre ellos", "HalluciGen"),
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
