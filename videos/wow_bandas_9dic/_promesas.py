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
    out += [f"rótulo «{r['texto']}»" for r in capa.rot if r["de"] < t1 and r["a"] > t0]
    return out


# PROMESAS EXPLÍCITAS (wow_ajustes_macros, 30-nov): frase donde la voz MANDA ver algo -> qué debe enseñarlo -> palabra que
# tiene que aparecer en lo que la capa enseña durante la frase (o «clip» si depende del gameplay que baja el otro agente).
EXPL = [
    ("intro_3", "el menú de opciones y el editor de macros", "opciones + editor de macros lado a lado", "opciones|ajuste"),
    ("reglas_0", "la pregunta de Iván", "tarjeta del comentario de Iván", "com_"),
    ("reglas_2", "el buscador arriba a la derecha", "opciones con el buscador que teclea", "opciones|buscador"),
    ("reglas_6", "al final de cada puesto, su ficha", "ficha de muestra", "ficha"),
    ("p30_3", "Opciones > Audio > Diálogo > Sonidos de error", "opciones con la casilla que se desmarca", "opciones|ajuste"),
    ("p30_4", "letras rojas arriba de la pantalla", "rótulo rojo arriba + clip con el error", "rótulo"),
    ("p29_3", "el signo de exclamación pegado a Disparar", "editor de macros «/cast !Disparar»", "macro"),
    ("p29_4", "las dos en la ficha", "ficha p29", "ficha"),
    ("overgear_10", "el código CRONICAS10", "creativo de Overgear con CRONICAS10 grande", "og codigo|overgear"),
    ("p28_5", "Opciones > Barras de acción > última casilla", "opciones", "opciones|ajuste"),
    ("burla0_2", "una ficha quieta en pantalla", "fichas de muestra quietas (Ricardo, en la frase anterior)", "ficha quieta"),
    ("p26_0", "Alt con el ratón encima de los guantes", "pegatina guantes + clip de la ranura", "clip"),
    ("p25_2", "la rueda con cuatro avisos", "rueda del kit", "rueda"),
    ("p24_1", "encender las barras dos a cinco", "barras_accion", "barras"),
    ("p24_3", "doce teclas por cuatro = 48 botones", "teclado con los bindeos", "teclado"),
    ("p21_3", "los nombres tal como en la ficha", "editor de macros curar/llamar/revivir", "macro"),
    ("p18_3", "Modo de edición, marcos de banda", "opciones + clip del Modo de edición", "opciones|ajuste"),
    ("p16_1", "el objetivo de tu objetivo", "ficha del marco + clip del marco real", "clip"),
    ("p14_1", "el temporizador es una barra", "tiempos «TEMPORIZADOR» + clip", "temporizador"),
    ("p12_1", "el gestor de reutilizaciones", "pegatina/ficha + clip del gestor", "clip"),
    ("p10_1", "modelos originales o actualizados", "etiquetas + clip de los modelos", "clip"),
    ("p09_1", "el círculo en el suelo de la Bengala", "tooltip Bengala + clip del círculo", "clip"),
    ("p08_2", "lo escribes en el chat, con el 2.6", "chat que teclea «/console cameraDistanceMaxZoomFactor 2.6»", "chat|comando"),
    ("p07_2", "selecciona, pone la calavera", "editor de macros + calavera", "macro"),
    ("p04_0", "la respuesta para Iván: el chat vacío", "tarjeta de Iván + capas", "com_"),
    ("p04_4", "Opciones > Idioma y social > Idioma preferido", "opciones", "opciones|ajuste"),
    ("p02_1", "los tres ajustes de Combate", "opciones con las tres casillas", "opciones|ajuste"),
    ("p01_2", "la macro de una palabra, en la ficha", "editor «/focus»", "macro"),
    ("p01_3", "Polimorfia al foco", "editor de macros de la Polimorfia", "macro"),
    ("p01_6", "el nueve de diciembre abren las bandas", "calendario «ABREN LAS BANDAS»", "diciembre|calendario"),
    ("cierre_1", "José María", "tarjeta del comentario de José María", "com_"),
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
    filas.append("\nAdemás: FICHA de cada puesto (p30…p01) en su pausa final («ficha del ajuste N» en la tabla de abajo).\n\n")
    return "".join(filas)


def md():
    with open("promesas.md", "w", encoding="utf-8") as f:
        f.write("# Promesas visuales — wow_ajustes_macros\n\n" + explicitas() + "## Frase por frase\n\nUna fila por frase de la voz: qué se ve mientras la dice (clip del beat + capa "
                "de efectos). Cuadros: `previews/promesas_NN.jpg` (a +2 s de cada frase). Lo que la voz nombra y no está en la capa "
                "lo enseña el clip del beat (subagente A, `fuentes.json`).\n\n| # | frase | s | beat | lo que se ve |\n|---|---|---|---|---|\n")
        for i, (k, t0, t1, tx) in enumerate(FRASES):
            b = capa.beat_en(t0 + .3)["id"]
            ve = " · ".join(dict.fromkeys(que_se_ve(t0, t1))) or "solo el clip"
            f.write(f"| {i + 1} | {k}: {tx[:70]}… | {mmss(t0)} | {b} | {ve} |\n")
    print("promesas.md:", len(FRASES), "frases")


def main():
    md()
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
