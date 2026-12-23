# -*- coding: utf-8 -*-
"""PROMESAS VISUALES (regla 5-nov-2026): cuadro real (clip + capa de efectos) de cada frase de la voz y lo que se ve mientras
la dice. Copiado de mc_farlands/_promesas.py (23-dic-2026; EXPL por texto de la voz, no por key):
  - promesas.md: una fila por frase con su segundo, el beat (clip scene-NNN) y TODO lo que la capa enseña durante la frase
    (mapas con sus puntos, tarjetas, tooltips de Wowhead, pegatinas, MG, rótulos, Flow).
  - previews/promesas_NN.jpg: el cuadro a +2 s de cada frase (12 por hoja; un clip que aún falta sale como tarjeta «falta»).
    python _promesas.py            (desde la carpeta del video)   ·   python _promesas.py --md   (solo promesas.md)"""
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
mmss = lambda t: f"{int(t // 60)}:{t % 60:04.1f}"


def que_se_ve(t0, t1):
    """Nombres de los FX visibles durante [t0, t1) (sin el fondo de marca)."""
    out = []
    for d in capa.fx:
        if d["tipo"] in ("mg", "pantalla", "imagen", "video") and d["de"] < t1 and d["a"] > t0:
            n = d.get("nombre") or (f"apoyo {os.path.basename(d.get('ruta', ''))}" if d["tipo"] == "imagen" else d["tipo"])
            if d["tipo"] == "imagen":
                n = "tooltip/ficha de interfaz"
            out.append(n)
    out += ["temblor de pantalla" for d in capa.fx if d["tipo"] == "temblor" and d["de"] < t1 and d["a"] > t0]
    out += [f"rótulo «{r['texto']}»" for r in capa.rot if r["de"] < t1 and r["a"] > t0]
    return out


# PROMESAS EXPLÍCITAS (wow_bandas_9dic, 2-dic): frase donde la voz MANDA ver algo -> qué debe enseñarlo -> palabra que tiene
# que aparecer en lo que la capa enseña durante la frase (o «clip» si depende del gameplay que baja el otro agente).
EXPL = [   # mc_pack_seed (23-dic-2026): texto de la voz -> qué debe enseñarlo -> clave en los nombres de la capa
    ("A grassy hill, a waterfall", "toma 3D T1: pack.png se levanta", "toma 3d t1"),
    ("It's the default icon of the game", "toast pack.png", "toast pack"),
    ("two hundred eighty-one trillion worlds", "contador 2^48", "2^48"),
    ("Between 2010 and 2011", "línea de las 4 imágenes", "linea 4"),
    ("On August 31st, 2010", "toast 4chan + clip Alpha con niebla", "4chan"),
    ("In November, Alpha 1.2.2", "toast alpha 1.2.2", "alpha 1.2.2"),
    ("Notch and Dinnerbone both tried to help", "foro Notch & Dinnerbone", "foro notch"),
    ("a seed is a number with sixty-four bits", "título 64 BITS → 48", "64 a 48"),
    ("That still leaves two to the", "281,474,976,710,656", "2^48"),
    ("Clouds in Minecraft drift", "subtítulo nubes + clip/toma de nubes", "nubes"),
    ("Even the grass betrays you", "pasto girado", "pasto"),
    ("a YouTuber called SalC1", "toast SalC1", "salc1"),
    ("they launched a project called", "título MINECRAFT@HOME", "minecraft@home"),
    ("Two hundred thirty-one graphics cards", "contador 231", "231"),
    ("The view was standing at", "F3 61 / 75 / −69", "f3 panorama"),
    ("Dinnerbone later revealed", "toast seed 100", "seed 100"),
    ("Not at the hill, but about seventy-five", "toast cámara/colina + toma T7", "camara colina"),
    ("It was a bug in their own code", "sello BUG", "sello bug"),
    ("about three thousand seven hundred volunteers", "contador 3700", "3700"),
    ("It left just under seven hundred thousand candidates", "embudo de filtros", "embudo"),
    ("the alarm went off", "búsqueda con alarma + fecha", "busqueda alarma"),
    ("never be recreated: the pig", "toast cerdo", "toast cerdo"),
    ("He still had his original", "toast Zetterstrand", "zetterstrand"),
    ("two big trees, eight small ones", "título árboles + toma T11", "arboles"),
    ("One single leaf had been read wrong", "sello 1 LEAF", "sello hoja"),
    ("Kminster finally cracked it", "fecha JAN 16, 2021", "fecha herobrine"),
    ("Redman", "tarjeta del comentario de Redman", "com_"),
    ("A Mojang artist, Jappa", "tuit de Jappa", "tuit jappa"),
    ("Its seed was a typed phrase", "semilla thewildupdate tecleada", "semilla texto"),
    ("just fourteen hours after it appeared", "contador 14 h", "14 h"),
    ("The Pale Garden panorama", "toast pale garden + clip", "pale garden"),
    ("In 2023, they found the seed", "toast Story Mode", "story mode"),
    ("about three hundred twenty kilometers", "título ~320 KM + toma T13", "320 km"),
    ("Leave blank for a random seed", "casilla vacía", "casilla"),
    ("A player had already shared that exact seed", "foro 2014", "foro 2014"),
    ("On Bedrock Edition", "toast bedrock = pack.png", "bedrock pack"),
    ("our last video walks", "toast Far Lands", "far lands"),
]


def explicitas():
    def por_voz(v):
        m = [f for f in FRASES if v.lower() in f[3].lower()]
        if not m:
            raise SystemExit(f"promesa sin frase: {v}")
        return m[0]
    filas = ["## PROMESAS EXPLÍCITAS (lo que la voz manda ver)\n\n| # | la voz | s | beat | debe enseñarlo | en la capa | ok |\n"
             "|---|---|---|---|---|---|---|\n"]
    for i, (voz, debe, clave) in enumerate(EXPL):
        k, t0, t1, tx = por_voz(voz)
        ve = list(dict.fromkeys(que_se_ve(t0, t1)))
        txt = " · ".join(ve).lower()
        ok = "clip (otro agente)" if clave == "clip" else ("sí" if any(c in txt for c in clave.lower().split("|")) else "FALTA")
        filas.append(f"| {i + 1} | {k}: {voz} | {mmss(t0)} | {capa.beat_en(t0 + .3)['id']} | {debe} | "
                     f"{' · '.join(ve) or 'solo el clip'} | {ok} |\n")
    filas.append("\n")
    return "".join(filas)


def md():
    with open("promesas.md", "w", encoding="utf-8") as f:
        f.write("# Promesas visuales — mc_pack_seed (generado por _promesas.py)\n\n" + explicitas() + "## Frase por frase\n\nUna fila por frase de la voz: qué se ve mientras la dice (clip del beat + capa "
                "de efectos). Cuadros: `previews/promesas_NN.jpg` (a +2 s de cada frase). Lo que la voz nombra y no está en la capa "
                "lo enseña el clip del beat (`busquedas.json` / `fuentes.json`).\n\n| # | frase | s | beat | lo que se ve |\n|---|---|---|---|---|\n")
        for i, (k, t0, t1, tx) in enumerate(FRASES):
            b = capa.beat_en(t0 + .3)["id"]
            ve = " · ".join(dict.fromkeys(que_se_ve(t0, t1))) or "solo el clip"
            f.write(f"| {i + 1} | {k}: {tx[:70]}… | {mmss(t0)} | {b} | {ve} |\n")
    print("promesas.md:", len(FRASES), "frases")


def main():
    md()
    def legible(r):   # toma a medio escribir (render en curso) = «moov atom not found»: se salta como si faltara
        if not os.path.exists(r):
            return False
        c = cv2.VideoCapture(r)
        ok = c.isOpened() and c.read()[0]
        c.release()
        return ok
    faltan = [d for d in capa.fx if d["tipo"] == "video" and not legible(d["ruta"])]
    if faltan:   # tomas 3D aún sin render: el cuadro sale con el clip de debajo (la tabla sí las cuenta)
        print("sin render todavía:", ", ".join(os.path.basename(d["ruta"]) for d in faltan))
        capa.fx = [d for d in capa.fx if d not in faltan]
    minis, mw, mh = [], 480, 270
    for i, (k, t0, t1, tx) in enumerate(FRASES):
        t = t0 + min(2.0, (t1 - t0) / 2)
        kb = next((j for j, b in enumerate(capa.bs) if b["t0"] <= t < b["t1"]), len(capa.bs) - 1)
        b = capa.bs[kb]
        f = capa.aplicar(capa.envolver(S._fuente(b, kb, True, capa), b).cuadro(t), t)
        m = cv2.resize(f, (mw, mh), interpolation=cv2.INTER_AREA)
        cv2.rectangle(m, (0, mh - 26), (mw, mh), (20, 18, 18), -1)
        txt = f"{i + 1} {mmss(t)} {b['id'][6:]} {k} {tx[:40]}"
        cv2.putText(m, txt.encode("ascii", "replace").decode(), (6, mh - 8), cv2.FONT_HERSHEY_SIMPLEX, .45, (90, 214, 255), 1,
                    cv2.LINE_AA)
        minis.append(m)
    cols, n = 4, 12
    for h in range(0, len(minis), n):
        g = minis[h:h + n] + [np.zeros_like(minis[0])] * (-len(minis[h:h + n]) % cols)
        ruta = f"previews/promesas_{h // n + 1:02d}.jpg"
        cv2.imwrite(ruta, np.vstack([np.hstack(g[i:i + cols]) for i in range(0, len(g), cols)]))
        print(ruta)


if __name__ == "__main__":
    if "--md" in sys.argv:
        md()
    else:
        main()
