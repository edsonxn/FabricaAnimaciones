# -*- coding: utf-8 -*-
"""SFX de las tomas Atlas de er_zampaheces_atrocidades (18-dic-2026) → render/<toma>_sfx.json = [[s LOCAL de la toma, ruta, vol]].

Van DEBAJO del narrador (vol .2-.4) y solo en los momentos ★ (lo que se mueve en pantalla). Fuente: la biblioteca de SFX de
Runa Caída (E:/FabricaAnimaciones/sfx_biblioteca, piezas er_*; ElevenLabs dark fantasy de videos anteriores del canal).
Cada pieza UNA vez en todo el Atlas (§R58 también en el oído).
    PYTHONUTF8=1 python videos/er_zampaheces_atrocidades/atlas/sfx_tomas.py
"""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import tomas as T  # noqa: E402

B = r"E:\FabricaAnimaciones\sfx_biblioteca"
S = lambda n: os.path.join(B, f"er_{n}.mp3")  # noqa: E731

PLAN = {   # 18-dic (Gavilán): 21 piezas, cada una UNA vez; las voces (s_*) no se usan
    "T1_gancho": (T.T1_G0, [
        (T.tVes_1 - .1, S("miquella_atrocidades__susurro"), .25),        # el espíritu rojo se levanta de la madera
        (T.tNo_1 - .35, S("miquella_atrocidades__campana"), .3),         # la cúpula de la tregua
        (T.tPuede_1 + .05, S("radagon_atrocidades__martillo"), .3),      # golpea la cúpula
        (T.tQuitas_1 - .1, S("radahn_atrocidades__estrella"), .35),      # la cúpula se rompe
        (T.tNunca_1 - .05, S("melina_atrocidades__cadenas"), .3),        # las raíces arrastran las almas
        (T.tLlevo_1, S("malenia_atrocidades__flor"), .25),               # las cinco maldiciones vuelven a la Mesa
    ]),
    "T2_puerta": (T.T2_G0, [
        (T.tGracia_2 - .25, S("melina_atrocidades__ignicion"), .25),     # se enciende la gracia
        (T.tAltus_2 + .1, S("ranni_atrocidades__hilos"), .2),            # los rayos de la guía cruzan
        (T.T2_LLEGA, S("malenia_atrocidades__sello"), .3),               # la puerta se abre sola
    ]),
    "T3_bajo": (T.T3_G0, [
        (T.tEncerrada_3 + .2, S("radahn_atrocidades__cadenas_luz"), .3), # la tapa sube y late la rejilla
        (T.tBreve2_3, S("radahn_atrocidades__lanzas"), .3),              # la tapa cae de golpe
    ]),
    "T4_firma": (T.T4_G0, [
        (T.tRunas_4 - .3, S("miquella_atrocidades__runa"), .25),         # remolinos de runas
        (T.tSentados_4 - .35, S("radahn_atrocidades__balanza"), .3),     # brotan las sillas
        (T.tAtados_4 + .1, S("miquella_atrocidades__costura"), .3),      # la cuerda aprieta
        (T.tFirma_4 - .25, S("malenia_atrocidades__aguja"), .3),         # la rúbrica roja
    ]),
    "T5_copia": (T.T5_G0, [
        (T.tSalas_5 - .3, S("malenia_atrocidades__alas"), .3),           # la copia vuela a la Mesa
        (T.tSentado_5 - .1, S("radagon_atrocidades__revela"), .25),      # el hilo rojo une las salas
        (T.tMatar_5 - .2, S("malenia_atrocidades__fuego"), .3),          # la mancha de sangre
    ]),
    "T6_celda": (T.T6_G0, [
        (T.tSubsuelo_6, S("melina_atrocidades__silbido"), .25),          # se excava el laberinto
        (T.CELDA_ABRE_6 - .75, S("melina_atrocidades__mano"), .35),      # golpes desde dentro de la celda
        (T.tGrita_6 - .1, S("radahn_atrocidades__aullido"), .35),        # grita
    ]),
    "T7_trasno": (T.T7_G0, [
        (T.tMuda_7 - .2, S("radagon_atrocidades__lobo"), .2),            # las pisadas
        (T.tFoso_7 + .1, S("ranni_atrocidades__llamas"), .25),           # brota la olla sobre brasas
    ]),
}

if __name__ == "__main__":
    vistos = set()
    for toma, (g0, ev) in PLAN.items():
        out = []
        for t, ruta, vol in ev:
            assert os.path.exists(ruta), ruta
            assert ruta not in vistos, f"SFX repetido: {ruta}"
            vistos.add(ruta)
            out.append([round(t - g0, 3), ruta, vol])
        dst = os.path.join(AQUI, "render", toma + "_sfx.json")
        json.dump(out, open(dst, "w", encoding="utf-8"), indent=0)
        print(toma, [o[0] for o in out])
