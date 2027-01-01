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
EXPL = [   # mc_ancient_city (31-dic-2026): texto de la voz -> qué debe enseñarlo -> clave en los nombres de la capa
    ('walk right over it', 'T1: el centro y el puente', 'toma 3d t1|clip'),
    ('This one', 'sonido de comer', 'toma 3d t1|eating'),
    ('We found a door, a key', 'receta de las 4 piezas', 'receta gancho'),
    ('minus fifty-one', 'rótulo de altura', '-51'),
    ('streets are made of. Wool', 'la lana de las calles', 'toma 3d t2|lana'),
    ('Because of this', 'onda del grito', 'onda grito'),
    ('The fourth time, it comes', '4 de 4', '4 de 4'),
    ('Twenty-two blocks wide', 'el marco medido en 3D', 'toma T3'),
    ("Pistons can't push it", 'lista de lo que no puede', 'lista marco'),
    ('tried to light it', 'chat', 'chat portal'),
    ('only the purple and black squares', 'textura perdida', 'textura perdida'),
    ('sculk portal', 'rótulo', 'sculk portal'),
    ("It's a piston door", 'la puerta se mueve', 'toma 3d t5'),
    ("there's a sensor", 'sensor', 'sensor'),
    ('each one has a different lock', 'tres cerraduras', '3 cerraduras'),
    ('Take a step', 'puerta 1', 'toma 3d t6'),
    ('A footstep is a one', 'dial', 'dial'),
    ('a wooden shovel', 'horno', 'horno'),
    ('subtracts seven', 'resta en el horno', 'horno'),
    ("there's a chest", 'cofre', 'toast cofre'),
    ('One golden apple', 'manzana', 'manzana'),
    ('Eat it right there', 'la pared se abre', 'toma 3d t8'),
    ('golden carrot', 'zanahoria', 'zanahoria'),
    ('has a target block', 'diana', 'diana'),
    ('made of lamps', 'lámparas', 'lamparas'),
    ('Barracks. Camp', 'carpeta con planos', 'archivos'),
    ('They had a bath', 'sauna', 'toma 3d t11|sauna'),
    ('stew, golden carrots', 'cofre de la nevera', 'rotulo nevera'),
    ('Two note blocks', 'timbre', 'timbre'),
    ('called Keraun', 'tarjeta del comentario', 'com_'),
    ('Soul fire', 'luz azul', 'azul'),
    ('wooden beams', 'antorchas', 'antorcha'),
    ('sign language', 'libro', 'rotulo señas'),
    ('row of eight note blocks', 'ocho notas', 'ocho notas'),
    ("It's called the Sift", 'título', 'sift'),
    ('These are the singers', 'singer', 'toma 3d t14'),
    ("It's healthy warden", 'nombre en los archivos', 'healthy warden'),
    ('starts to sway', 'el warden se mece', 'rotulo warden'),
    ('chiseled soulshale', 'bloque', 'soulshale'),
    ('the face of a singer', 'cara', 'titulo cara'),
    ('the Sift is coming', '2027', '2027'),
    ('eat something', 'rótulo', 'come'),
    ("don't run", 'cierre', 'no corras'),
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
        f.write("# Promesas visuales — mc_ancient_city (generado por _promesas.py)\n\n" + explicitas() + "## Frase por frase\n\nUna fila por frase de la voz: qué se ve mientras la dice (clip del beat + capa "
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
