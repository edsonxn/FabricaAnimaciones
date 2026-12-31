# -*- coding: utf-8 -*-
"""PROMESAS VISUALES (R33/R34/R35) de fo_misiones_crueles — copia de malvados (30-dic-2026):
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
    ('intro_0', 'una anciana llama a su perro', 'la vieja Gibson', 'p13_gibson|toma 3d'),
    ('intro_0', 'Y Rey viene corriendo', 'Rey, el perro', 'p13_rey|toma 3d'),
    ('intro_1', 'Y el enfermo era otro perro', 'Rex', 'p13_rex2|toma 3d'),
    ('intro_2', 'el regalo es una calavera', 'la calavera', 'p1_craneo|toma 3d'),
    ('p15_1', 'En un centro de cohetes', 'REPCONN', 'p15_repconn|toma 3d'),
    ('p15_1', 'una secta de necrófagos', 'la secta', 'p15_secta|toma 3d|clip'),
    ('p15_1', 'El mecánico se llama', 'Chris con la cara', 'p15_chris|toma 3d|clip'),
    ('p15_2', 'Es calvo', 'que es calvo, no necrófago', 'aviso|toma 3d'),
    ('p15_4', 'el día del viaje', 'los cohetes y los pasajeros', 'p15_listos|toma 3d'),
    ('p15_5', 'Gastón nos cuenta', 'tarjeta de Gastón', 'com_Ugw4-f'),
    ('p14_1', 'El refugio que dejó Chris', 'la puerta del Refugio 34', 'p14_puerta|toma 3d'),
    ('p14_2', 'Unos campesinos de la República', 'los campesinos', 'p14_bandera|toma 3d|clip'),
    ('p14_2', 'los vecinos ya son', 'necrófagos en el refugio', 'p14_pasillo|toma 3d|clip'),
    ('p14_3', 'en una terminal hay un mensaje', 'la terminal con el mensaje', 'terminal|toma 3d'),
    ('p14_4', 'Cierras los respiraderos', 'la palanca y sus dos salidas', 'nueva palanca'),
    ('p14_5', 'acaban en un campo de refugiados', 'el campo', 'p14_oficina|toma 3d|clip'),
    ('p13_1', 'El enfermo es Rex', 'Rex', 'p13_rex_rec|toma 3d'),
    ('p13_1', 'el doctor Henry', 'Henry con la cara', 'p13_henry|toma 3d|clip'),
    ('p13_2', 'Violetta, la perra', 'Violetta', 'p13_violetta|toma 3d'),
    ('p13_2', 'Lupa, la madre', 'Lupa', 'p13_lupa|toma 3d'),
    ('p13_3', 'Setecientas chapas', 'la etiqueta de precio', 'nueva etiqueta'),
    ('p13_5', 'Rex se cura', 'Rex curado', 'p13_final|toma 3d|clip'),
    ('p12_1', 'dos viejitos, Walter y Ethel', 'la pareja en la banca', 'p12_walter|toma 3d'),
    ('p12_1', 'Un magnate, Heck', 'Heck con la cara', 'p12_heck|toma 3d'),
    ('p12_2', 'Lo tienen en un congelador', 'el congelador', 'p12_beef|toma 3d|clip'),
    ('p12_4', 'Regateando, son quinientas', 'la carta con los precios', 'nueva menu'),
    ('p12_5', 'en la suite de su papá', 'la suite', 'toma 3d|clip'),
    ('p11_1', 'En el cañón de Zion', 'Zion', 'p11_zion|clip'),
    ('p11_1', 'Se llama Nube Despierta', 'Nube Despierta', 'p11_nube|clip'),
    ('p11_1', 'le preguntes a Daniel', 'Daniel', 'p11_daniel|clip'),
    ('p11_4', 'pone a parte de su tribu', 'la lámina del final', 'p11_fin_nube'),
    ('p10_1', 'Seba nos escucha', 'tarjeta de Seba', 'com_UgwWsd'),
    ('p10_1', 'Seba, aquí lo tienes', 'Elijah', 'p10_holo|clip'),
    ('p10_2', 'Ya no puede hablar', 'Christine', 'p10_christine|clip'),
    ('p10_3', 'bajarla en un ascensor', 'el ascensor', 'clip'),
    ('p9_1', 'Frank Weathers llora', 'Frank con la cara', 'p9_frank|toma 3d'),
    ('p9_2', 'Los encuentras junto al río', 'Cottonwood Cove', 'p9_cala|toma 3d'),
    ('p9_2', 'En una jaula', 'la jaula y los collares', 'toma 3d|clip'),
    ('p9_3', 'Pagas trescientas chapas', 'la cifra', 'contador|toma 3d'),
    ('p8_1', 'un pueblito encima de un puente roto', 'Arefu', 'p8_arefu|clip'),
    ('p8_2', 'los padres están muertos', 'la casa de los West', 'clip'),
    ('p8_3', 'Oniichan escribe', 'tarjeta de Oniichan', 'com_Ugwks8'),
    ('p8_4', 'Encuentras a Ian', 'Ian con la cara', 'p8_ian|clip'),
    ('p7_1', 'te mandan por un chip', 'el chip de agua', 'p7_super|clip'),
    ('p7_1', 'con la puerta cerrada', 'la puerta del refugio', 'p7_final|clip'),
    ('p7_2', 'Te da las gracias', 'el Supervisor', 'p7_super4|clip'),
    ('p6_1', 'Sierra Petrovita es la fan', 'Sierra con la cara', 'p6_sierra|clip'),
    ('p6_1', 'las mascotas escondidas', 'la mascota', 'p6_cappy2|clip'),
    ('p6_2', 'Su cabeza', 'la cabeza en el frasco', 'p6_brad|clip'),
    ('subs_0', 'Daniel escribió que él', 'tarjeta de Daniel', 'com_Ugy3Bp'),
    ('p5_0', 'Alexo se quejó', 'tarjeta de Alexo', 'com_UgyI1y'),
    ('p5_1', 'Danse te metió', 'Danse con la cara', 'p5_danse|clip'),
    ('p5_1', 'Maxson, te manda matarlo', 'Maxson', 'p5_maxson|clip'),
    ('p5_2', 'escondido en un búnker', 'el búnker', 'p5_bunker|clip'),
    ('p5_4', 'Te dan el rango', 'la placa', 'nueva placa'),
    ('p4_1', 'Una ciudad de esclavos', 'The Pitt', 'clip'),
    ('p4_2', 'Peleas en un foso', 'el foso', 'clip'),
    ('p4_2', 'Y hay una cuna', 'la cuna', 'p4_marie'),
    ('p4_3', 'la hija de Ashur', 'Ashur con la cara', 'p4_ashur|clip'),
    ('p4_6', 'A buscar osos de peluche', 'el oso', 'p4_oso'),
    ('p3_1', 'hay un bosque verde', 'Oasis', 'clip'),
    ('p3_2', 'Es Harold', 'Harold', 'p3_harold2'),
    ('p3_4', 'Una niña del pueblo', 'Retoño Tejo', 'p3_yew|clip'),
    ('p2_1', 'Los Warwick tienen una granja', 'la granja', 'p2_granja|clip'),
    ('p2_1', 'Y un día cambió', 'el antes y el ahora', 'antes'),
    ('p2_3', 'semillas de calabaza', 'las calabazas', 'p2_calabaza|clip'),
    ('p2_4', 'el capataz', 'Bill Sutton', 'p2_bill|clip'),
    ('p2_5', 'recuperar al sintético', 'el plan que se borra', 'nueva borrado'),
    ('p2_6', 'Gauchito nos dejó', 'tarjeta de Gauchito', 'com_UgyfgM'),
    ('p1_1', 'En esa isla', 'Far Harbor', 'p1_muelle|clip'),
    ('p1_1', 'la capitana Avery', 'Avery con la cara', 'p1_avery|clip'),
    ('p1_2', 'una fábrica de refrescos', 'la fábrica', 'p1_vim|clip'),
    ('p1_2', 'una mujer enterrada', 'la calavera en el sótano', 'p1_calavera'),
    ('p1_3', 'Reconoce el relicario', 'el relicario', 'nueva relicario'),
    ('p1_5', 'Queda la cinta', 'la holocinta', 'holocinta'),
    ('cierre_0', 'Alberto confiesa', 'tarjeta de Alberto', 'com_UgwbwI'),
    ('cierre_1', 'Crónicas de Tamriel', 'Crónicas de Tamriel', 'aviso'),
]
_BIEN = "1-77"   # hojas miradas (filas)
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
    ('p15_4', 'el día del viaje', 'los cohetes despegan', 'toma 3D'),
    ('p14_4', 'Cierras los respiraderos', 'la decisión en el refugio', 'MG palanca'),
    ('p10_4', 'avanza hacia el ascensor', 'Christine entra al ascensor', 'clip'),
    ('p8_2', 'Llegas, y los padres', 'la casa de los West', 'clip'),
    ('p7_2', 'Te tienes que ir', 'el habitante se va del refugio', 'clip'),
    ('p6_2', 'Se abre la puerta', 'aparece Bradberton', 'clip'),
    ('p5_1', 'te manda matarlo', 'Maxson da la orden', 'clip'),
    ('p4_2', 'Peleas en un foso', 'la pelea en el foso', 'clip'),
    ('p1_2', 'Escarbas', 'se desentierra a la mujer', 'clip'),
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
        f.write("# Promesas visuales — fo_misiones_crueles\n\nGenerado por `_promesas.py` (R33/R34). Segundo = el de la primera palabra "
                "del fragmento; «lo que enseña la capa» = FX visibles de −0,3 s a +2,5 s; cuadro en `previews/promesas_NN.jpg` "
                "(número = fila). «visto» = mirado a mano en la hoja.\n\n"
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
        f.write("# Escenas en movimiento — fo_misiones_crueles (R35)\n\nSucesos que cuenta la voz y que vale la pena VER pasar. "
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
