# -*- coding: utf-8 -*-
"""PROMESAS VISUALES (R33/R34/R35) de fo_secretos_15 — copiado de fo_armas_nunca (24-dic-2026):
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
    ("intro_1", "te subes a un tren", "el metro presidencial", "p1_linea|clip"),
    ("intro_2", "Es una prenda de ropa", "INV ROPA: vagón equipado", "aviso"),
    ("p15_1", "hay una fábrica de herramientas", "H&H Tools", "p15_letrero|toma 3d|clip"),
    ("p15_1", "Era de Anthony House", "el dueño del Strip / la fábrica", "c_house|toma 3d"),
    ("p15_2", "Mandó tapiar los baños", "baños tapiados y torretas", "reglamento|toma 3d|clip"),
    ("p14_0", "La tumba de Chance", "la tumba", "p14_tumba|toma 3d|clip"),
    ("p13_1", "hay un remolque viejo", "el remolque Lone Wolf", "p13_remolque|toma 3d|clip"),
    ("p13_2", "todos se han ido", "la pintada de la pared", "p13_pintada|toma 3d|clip"),
    ("p13_5", "April nos saluda", "tarjeta de April", "com_UgyNzr"),
    ("p12_1", "hay un músico sentado", "el Drifter con su guitarra", "p12_guitarra|toma 3d|clip"),
    ("p12_2", "una Mágnum cuarenta y cuatro", "la Mágnum", "p12_magnum|toma 3d"),
    ("p12_4", "apareciera el Forastero", "el Forastero Misterioso", "toma 3d|clip"),
    ("p12_5", "canta en el casino", "el Aces", "p12_aces|toma 3d|clip"),
    ("p11_1", "junto a un rancho abandonado", "Wolfhorn Ranch", "p11_loc|toma 3d|clip"),
    ("p11_2", "Ulises, el mensajero", "Ulises con la cara", "p11_ulises|toma 3d"),
    ("p11_3", "el mapa dice Campamento Ulises", "el rótulo del mapa", "aviso|toma 3d"),
    ("p11_4", "en la colina hay una tumba", "la tumba que susurra", "p11_tumba|toma 3d|clip"),
    ("p10_1", "el Padre Elijah llega", "Elijah con la cara", "p10_elijah|toma 3d"),
    ("p10_3", "una nube roja empieza", "la nube sobre el Mojave", "toma 3d"),
    ("p10_4", "se estrella contra la presa Hoover", "el cohete y la presa", "p10_final|toma 3d"),
    ("p9_1", "Three Dog es la voz", "Three Dog con la cara", "p9_three|clip"),
    ("p9_2", "Alguien más agarra el micrófono", "la radio con Margaret", "radio"),
    ("p9_3", "solo les voy a poner música", "la cita en pantalla", "holocinta"),
    ("p9_5", "Neko andaba", "tarjeta de Neko", "com_UgxC6X"),
    ("p8_1", "las aventuras de Herbert Dashwood", "la radionovela", "holocinta"),
    ("p8_2", "es un viejito", "Dashwood con la cara", "p8_dashwood"),
    ("p8_2", "hay una pared de piedra", "la roca con banderines", "p8_roca|clip"),
    ("p8_3", "junto a un cabezón de Vault-Tec", "Argyle", "p8_cabezon|clip"),
    ("p7_1", "Burke es el tipo del sombrero", "Burke con la cara", "p7_burke"),
    ("p7_1", "volar Megatón", "Megatón", "clip"),
    ("p7_2", "la cantina de Moriarty", "la cantina", "clip|p7_cantina"),
    ("p7_3", "En la tercera te llama", "las cuatro cartas", "nueva cartas"),
    ("p7_4", "DarkRonin nos corrigió", "tarjeta de DarkRonin", "com_UgxwRw"),
    ("p6_1", "asoma un techo en la arena", "la iglesia enterrada", "p6_iglesia|clip"),
    ("p6_2", "Un árbol cayó", "el agujero del techo", "clip"),
    ("p6_3", "hace aparecer un sanguinario", "el sanguinario", "enemigo"),
    ("p6_4", "Philip nos escucha", "tarjeta de Philip", "com_Ugw8sc"),
    ("subs_0", "El caballero Styr", "tarjeta de Styr", "com_UgzH5h"),
    ("subs_1", "de cada cien personas", "rejilla 5 de 100", "rejilla"),
    ("p5_1", "en un almacén de raciones", "el almacén", "p5_almacen|clip"),
    ("p5_1", "en la cervecería Beantown", "la cervecería", "p5_cerveceria|clip"),
    ("p5_2", "Tom secuestró a Lily", "Red, Tom y las entregas", "nueva entregas"),
    ("p5_5", "en la terminal de ella verás", "la terminal de Red", "terminal"),
    ("p4_1", "hay una alcantarilla", "la alcantarilla de Fens", "clip"),
    ("p4_2", "uno pescando con un cráneo", "los esqueletos", "p4_c2|clip"),
    ("p4_2", "En la pared, cruces", "las cruces", "p4_fantasma|clip"),
    ("p4_4", "En la última dice", "la cinta 4", "holocinta"),
    ("p3_1", "Deacon, el espía", "Deacon con la cara", "p3_deacon"),
    ("p3_2", "Era un guardia", "los cuatro disfraces", "nueva avistamientos"),
    ("p3_4", "Big D Angelo dice", "tarjeta de BigDAngelo", "com_UgzaSY"),
    ("p2_1", "hay cuervos por todas partes", "cuervos", "clip"),
    ("p2_2", "Algunos no son cuervos", "el vigilante", "p2_vigilante"),
    ("p2_3", "Cuatro en Diamond City", "el muro de monitores", "nueva vigilancia"),
    ("p2_4", "Los de verdad los tienen grises", "grises contra rojos", "ojos"),
    ("p1_1", "reparas el metro presidencial", "el metro", "p1_margot|clip"),
    ("p1_1", "hasta la base aérea Adams", "el letrero a Adams", "p1_metro2|clip"),
    ("p1_3", "encontró el tren entre la ropa", "el inventario con el vagón", "nueva prenda"),
    ("p1_4", "te mueve a ti por el túnel", "el viaje por el túnel", "clip"),
    ("cierre_0", "Nuke nos escribió", "tarjeta de Nuke", "com_UgxP-8"),
    ("cierre_1", "Crónicas de Tamriel", "Crónicas de Tamriel", "aviso"),
]
_BIEN = "1-60"   # hojas miradas 25-dic; 4-20 miradas en los tramos y tomas finales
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
    ("intro_1", "Se cierran las puertas", "el tren arranca", "clip"),
    ("p10_4", "se estrella contra la presa Hoover", "el cohete contra la presa", "toma 3D"),
    ("p7_2", "Burke se va", "Burke convencido", "clip"),
    ("p6_3", "hace aparecer un sanguinario", "el sanguinario arriba", "clip"),
    ("p1_4", "te mueve a ti por el túnel", "el viaje en primera persona", "clip"),
]
VISTO_ESC = {"se estrella contra la presa Hoover": ("sí", "sí", "toma T6: el cohete cruza, golpea la presa y suelta la nube"),
             "Se cierran las puertas": ("sí", "sí", "consola del vagón y el túnel corriendo"),
             "Burke se va": ("indirecto", "sí", "Megatón a salvo; no hay toma de Burke yéndose"),
             "hace aparecer un sanguinario": ("sí", "sí", "el sanguinario junto al techo de la iglesia"),
             "te mueve a ti por el túnel": ("sí", "sí", "viaje en primera persona")}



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
        f.write("# Promesas visuales — fo_secretos_15\n\nGenerado por `_promesas.py` (R33/R34). Segundo = el de la primera palabra "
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
        f.write("# Escenas en movimiento — fo_secretos_15 (R35)\n\nSucesos que cuenta la voz y que vale la pena VER pasar. "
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
