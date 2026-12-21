# -*- coding: utf-8 -*-
"""PROMESAS VISUALES (regla 5-nov-2026): cuadro real (clip + capa de efectos) de cada frase de la voz y lo que se ve mientras
la dice. Copiado y ampliado de wow_raros_20_50/_promesas.py (12-dic: reglas de wow_16dic):
  - promesas.md: una fila por frase con su segundo, el beat (clip scene-NNN) y TODO lo que la capa enseña durante la frase
    (mapas con sus puntos, tarjetas, tooltips de Wowhead, pegatinas, MG, rótulos, Flow).
  - previews/promesas_NN.jpg: el cuadro a +2 s de cada frase (12 por hoja; un clip que aún falta sale como tarjeta «falta»).
    python _promesas.py            (desde la carpeta del video)   ·   python _promesas.py --md   (solo promesas.md)"""
import os
import sys

import cv2
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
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


# PROMESAS EXPLÍCITAS (wow_hardcore_reglas, 16-dic): reglas por frase -> qué debe enseñarlo -> palabra de la capa.
import re as _re
_NOMBRES = ("javierfuentesrodriguez", "Tu.gnomo.favorito", "Binchilling", "ValentinCabreraDelgado", "shukenzeleider", "Rykant",
            "Maironqt")
_REGLAS = [   # (regex en la frase, qué debe verse, palabras de la capa que lo cumplen)  — wow_hardcore_reglas, 16-dic
    (r"murieron para siempre casi tres millones", "el contador de muertos", "cementerio|toma"),
    (r"Piedra de alma|Reencarnación", "el hechizo que ya no sirve", "dato|piedra|reencarn"),
    (r"autosuficiente", "el modo autosuficiente", "autosuficiente|sello"),
    (r"barra pe ve pe", "el comando /pvp", "pvp"),
    (r"Mak'gora", "el duelo a muerte", "mak'gora|placa"),
    (r"ristra de orejas", "el trofeo", "orejas"),
    (r"bloqueo de al menos veinticuatro", "el bloqueo de 24 h", "bloqueo"),
    (r"vuelven a su zona", "la huida al borde", "correa"),
    (r"Aquelarre del Filo Ardiente", "la cueva y su cifra", "aquelarre|placa"),
    (r"quince puntos de vida", "aguante 10 → 15", "rangos|aguante"),
    (r"Fingir muerte|Esfumar|Nova de escarcha|Pisotón|Fusión de las sombras|acción libre|Muñeco-diana", "los botones de escape", "botones|fingir|esfumar|nova|pisot|fusi|acci|ingenier"),
    (r"Escudo divino", "la burbuja + la piedra de hogar", "escudo divino"),
    (r"Hogger|Hijo de Arugal|Mor'Ladim", "el élite con su nombre", "placa"),
    (r"barra de respiración|la de fatiga", "las barras de respiración y fatiga", "respiraci"),
    (r"setenta y cuatro mil", "la caída, causa n.º 1", "altura|toma"),
    (r"caída lenta", "la habilidad del cielonato", "caída"),
]


def _expl():
    out, vistos = [], set()
    for k, t0, t1, tx in FRASES:
        esc = k.rsplit("_", 1)[0]
        if _re.fullmatch(r"p\d+", esc) and esc not in vistos:
            vistos.add(esc)
            out.append((k, tx[:60], "rótulo del número", "rótulo atlas n.º"))
        if any(n in tx for n in _NOMBRES):
            out.append((k, tx[:60], "tarjeta del comentario", "com_"))
        for rx, debe, clave in _REGLAS:
            if _re.search(rx, tx):
                out.append((k, tx[:60], debe, clave))
        if "CRONICAS10" in tx:
            out.append((k, tx[:60], "creativo con CRONICAS10", "og codigo"))
    return out


EXPL = _expl()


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
        f.write("# Promesas visuales — wow_bandas_9dic\n\n" + explicitas() + "## Frase por frase\n\nUna fila por frase de la voz: qué se ve mientras la dice (clip del beat + capa "
                "de efectos). Cuadros: `previews/promesas_NN.jpg` (a +2 s de cada frase). Lo que la voz nombra y no está en la capa "
                "lo enseña el clip del beat (subagente A, `fuentes.json`).\n\n| # | frase | s | beat | lo que se ve |\n|---|---|---|---|---|\n")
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
