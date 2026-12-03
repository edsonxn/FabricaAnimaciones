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
EXPL = [
    ("intro_4", "te llevo a las tres, en el mapa", "mapa del mundo con las dos entradas", "mapa"),
    ("t_donde_1", "debajo del Monte Hyjal… tres entradas", "toma 3D K1 (Kalimdor)", "toma 3d k1"),
    ("t_donde_3", "desde Bastión Faucenegra… en el norte de Azshara", "toma 3D K1", "toma 3d k1"),
    ("t_lore_0", "ahí abajo estuvo encerrado Illidan", "toma 3D K2 (corte del túmulo) + Illidan", "illidan"),
    ("t_lore_3", "la Prisión de Vord'anaar", "pantalla de las Cavernas con el rótulo", "vord"),
    ("t_lore_4", "se llaman los Vigías", "tarjeta de los Vigías (Nelanna)", "vigías"),
    ("t_jefes_0", "los ocho jefes, con su nombre", "lista oficial de los 8 (logro de Wowhead)", "logro_profundo"),
    ("t_puerta_2", "los cinco fragmentos, uno por jefe", "MG gema: cinco fragmentos con su nombre", "gema"),
    ("t_puerta_3", "su campamento en Cuna del Invierno", "MG gema → los Vigías + mapa de Cuna del Invierno", "cuna del invierno"),
    ("t_puerta_4", "se forja el Broche de los Celadores", "MG reputación: el broche se forja", "broche"),
    ("t_puerta_5", "una estatuilla de búho", "MG reputación: la estatuilla sube la barra", "estatuilla"),
    ("t_puertab_0", "una pieza pide Honorable", "MG reputación: ¿HONORABLE?", "honorable"),
    ("t_puertab_1", "cuatro líneas de anillos, una por rol", "ficha de 4 roles + anillo real", "anillos"),
    ("overgear_2", "sesiones individuales por horas", "captura de la página de coaching", "og_coaching"),
    ("overgear_10", "el código CRONICAS10", "creativo de Overgear con CRONICAS10", "og codigo"),
    ("h_donde_1", "en la cumbre, junto a Nordrassil", "toma 3D K2b (corte de la cima)", "toma 3d k2b"),
    ("h_donde_2", "dos maestros de vuelo: Bluebell y Fayran Elthas", "toma 3D K3 (Monte Hyjal)", "bluebell"),
    ("h_jefes_0", "los trece jefes", "lista oficial de los 13 (logro de Wowhead)", "logro_salvaje"),
    ("burla1_0", "alguien resumió el canal: ia slop", "tarjeta del comentario", "com_"),
    ("h_rey_3", "el Amuleto del Rey Salvaje", "tarjeta + tooltip real", "rey_salvaje"),
    ("h_reyb_0", "Taldramir, un bastón a dos manos", "imagen oficial de Taldramir (3-dic)", "taldramir"),
    ("o_guarida_1", "en el Marjal Revolcafango, al sur de Theramore", "toma 3D K4 (Marjal)", "marjal"),
    ("o_guarida_3", "el Amuleto Pirodraco en sus bolsas", "tarjeta + tooltip real", "pirodraco"),
    ("o_alianza1_0", "Estepas Ardientes, Helendis Rivacuerno", "toma 3D K5 + Helendis", "helendis"),
    ("o_alianza2_4", "Rowe en las puertas… hasta el castillo", "mapa de Ventormenta con la ruta", "ventormenta"),
    ("o_alianza2b_2", "dieciséis misiones", "MG sellos: 16 misiones de la Alianza", "sellos"),
    ("o_horda_0", "la única novedad: Sangre y truenos", "MG sellos: 15 misiones, la 1.ª NUEVA", "sellos"),
    ("o_horda_1", "Dientegore, en Kargath", "mapa de las Tierras Inhóspitas", "inhóspitas"),
    ("o_hordab_2", "Arúspice… Somnus", "toma 3D K9 + cráneos + clip del Arúspice (V4g3)", "cráneo"),
    ("o_hordab_3", "Chronalis… Axtroz", "toma 3D K9 + cráneos + clip de Chronalis (V4h2) + Axtroz rojo", "cráneo"),
    ("o_fases_2", "aliento de llamas y barrido de cola", "MG fases: fase 1", "fase 1"),
    ("o_fases_5", "en la segunda… se va al aire", "MG fases: fase 2", "fase 2"),
    ("o_fases_10", "el audio de «muchas crías, encárguense»", "rótulo + EL AUDIO (scene-166, cita real)", "crías"),
    ("o_fasesb_0", "en la tercera… baja otra vez", "MG fases: fase 3", "fase 3"),
    ("o_fasesb_1", "avisa con un temblor de pantalla", "temblor de pantalla", "temblor"),
    ("prep2_2", "Asia el diez; América la tarde del nueve", "calendario", "calendario"),
    ("gracias2_2", "Zona Interditada y Jornada Casual", "tarjetas de los dos comentarios", "com_"),
    ("cierre_1", "Lord Solux", "tarjeta del comentario", "com_"),
    ("cierre_4", "la votación de la voz", "papeleta", "papeleta"),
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
