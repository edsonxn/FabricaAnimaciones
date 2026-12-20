# -*- coding: utf-8 -*-
"""PROMESAS VISUALES (regla 5-nov-2026): cuadro real (clip + capa de efectos) de cada frase de la voz y lo que se ve mientras
la dice. Copiado y ampliado de wow_ruta_profesiones/_promesas.py (subagente C, 26-nov-2026):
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
EXPL = [   # mc_farlands (19-dic-2026): frase -> qué debe enseñarlo -> clave en los nombres de la capa
    ("intro_1", "a wall of stone… waterfalls", "toma 3D T1 (la Edge)", "toma 3d t1"),
    ("intro_2", "the man who created the game wrote…", "toast Notch 2011", "toast notch"),
    ("ruido_1", "sixteen octaves", "contador 16 OCTAVES", "16 octaves"),
    ("ruido_3", "whole numbers", "bits de 32 que se atoran", "bits"),
    ("ruido_5", "the Edge", "título THE EDGE + toma T2", "edge"),
    ("ruido_7", "Corner Far Lands", "título CORNER + toma T2", "corner"),
    ("ruido_8", "the Abyss", "título THE ABYSS", "abyss"),
    ("raro_1", "rain falls black", "BLACK RAIN + toma T5 (lluvia negra 3D)", "black rain"),
    ("raro_2", "squid", "subtítulo Squid swims + calamares T5", "squid"),
    ("raro_3", "lag: sand and gravel", "toast lag arena + arena cayendo T5", "lag"),
    ("raro_4", "sixteen point eight million", "F3 16.7M", "16.7m"),
    ("raro_5", "thirty-two million", "título 32,000,000", "32m"),
    ("raro_6", "the Farther Lands", "título FARTHER LANDS + T6", "farther"),
    ("raro_7", "the Nether", "toast Nether 1/8 + portales T6", "nether"),
    ("notch_0", "blog post", "fecha MARCH 9, 2011", "blog"),
    ("kurt_1", "episode eleven… west", "toast oeste", "oeste"),
    ("kurt_2", "Wolfie", "toma 3D T7: Steve doma a Wolfie", "toma 3d t7"),
    ("kurt_3", "eight hundred hours", "contador 800 h", "800"),
    ("kurt_4", "Child's Play", "toast Child's Play", "childs play"),
    ("quitadas_0", "Beta 1.8, the Adventure Update", "título BETA 1.8 + T8a", "beta 1.8"),
    ("quitadas_1", "fifty-three quadrillion", "53,905,378,859,432,519", "53"),
    ("quitadas_2", "Check out the far lands!", "splash del menú", "splash check"),
    ("quitadas_4", "Notch had tweeted", "tuit «the end»", "tuit the end"),
    ("quitadas_5", "froze his game in Beta 1.7.3", "toast 1.7.3 congelado", "1.7.3"),
    ("quitadas_6", "world border at 29,999,984", "título WORLD BORDER", "world border"),
    ("quitadas_7", "Pocket Edition… Bedrock 1.17.30", "toast Pocket", "pocket"),
    ("quitadas_8", "skygrid", "título SKYGRID", "skygrid"),
    ("llegada_1", "jumps a full block", "F3 que tiembla en 8.39 M + toast precision", "jitter"),
    ("llegada_3", "Guinness World Records", "toast Guinness", "guinness"),
    ("llegada_4", "KilloCrazyMan", "toast KilloCrazyMan", "killocrazyman"),
    ("llegada_5", "Notch tweeted", "tuit «I was wrong»", "tuit notch"),
    ("llegada_6", "pressed F3… 12,550,825", "F3 llegada + fecha", "fecha llegada"),
    ("llegada_7", "a sign now marks the spot", "toma 3D T9b: cartel legible", "toma 3d t9b"),
    ("llegada_8", "853 episodes", "contador 853", "853"),
    ("llegada_9", "One does not simply walk…", "splash del menú", "splash one"),
    ("llegada_10", "We said it wasn't possible…", "libro con la cita de Mojang", "libro mojang"),
    ("regreso_0", "Story Mode… Smash Ultimate", "toasts Story Mode y Smash", "story mode"),
    ("regreso_1", "Java Edition 26.3 Pre-Release 1", "título 26.3", "26.3"),
    ("regreso_3", "Java arguments", "args java ENABLE_FARLANDS", "args"),
    ("regreso_4", "Nether… sea of lava", "toma 3D T10", "toma 3d t10"),
    ("cierre_2", "Foxitee3 commented", "tarjeta del comentario", "com_"),
    ("cierre_4", "our last video", "toast Herobrine", "herobrine"),
]


def explicitas():
    por_key = {k: (t0, t1, tx) for k, t0, t1, tx in FRASES}
    filas = ["## PROMESAS EXPLÍCITAS (lo que la voz manda ver)\n\n| # | la voz | s | beat | debe enseñarlo | en la capa | ok |\n"
             "|---|---|---|---|---|---|---|\n"]
    for i, (k, voz, debe, clave) in enumerate(EXPL):
        t0, t1, tx = por_key[k]
        ve = list(dict.fromkeys(que_se_ve(t0, t1)))
        txt = " · ".join(ve).lower()
        ok = "clip (otro agente)" if clave == "clip" else ("sí" if any(c in txt for c in clave.lower().split("|")) else "FALTA")
        filas.append(f"| {i + 1} | {k}: {voz} | {mmss(t0)} | {capa.beat_en(t0 + .3)['id']} | {debe} | "
                     f"{' · '.join(ve) or 'solo el clip'} | {ok} |\n")
    filas.append("\n")
    return "".join(filas)


def md():
    with open("promesas.md", "w", encoding="utf-8") as f:
        f.write("# Promesas visuales — mc_farlands (generado por _promesas.py; el plan a mano está en promesas_plan.md)\n\n" + explicitas() + "## Frase por frase\n\nUna fila por frase de la voz: qué se ve mientras la dice (clip del beat + capa "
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
