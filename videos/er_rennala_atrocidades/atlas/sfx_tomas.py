# -*- coding: utf-8 -*-
"""SFX de las tomas Atlas de er_rennala_atrocidades (20-dic-2026; copia del de er_zampaheces) → render/<toma>_sfx.json = [[s LOCAL de la toma, ruta, vol]].

Van DEBAJO del narrador (vol .2-.4) y solo en los momentos ★ (lo que se mueve en pantalla). Fuente: la biblioteca de SFX de
Runa Caída (E:/FabricaAnimaciones/sfx_biblioteca, piezas er_*; ElevenLabs dark fantasy de videos anteriores del canal).
Cada pieza UNA vez en todo el Atlas (§R58 también en el oído).
    PYTHONUTF8=1 python videos/er_rennala_atrocidades/atlas/sfx_tomas.py
"""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import tomas as T  # noqa: E402

B = r"E:\FabricaAnimaciones\sfx_biblioteca"
S = lambda n: os.path.join(B, f"er_{n}.mp3")  # noqa: E731

PLAN = {   # 20-dic (Gavilán, er_rennala): 24 piezas, cada una UNA vez; solo en los momentos ★; ninguna dentro de una ventana de clip
    "T1_gancho": (T.T1_G0, [
        (T.tCem_1 + .3, S("miquella_atrocidades__susurro"), .25),        # brotan las lápidas
        (T.tAcuerdan_1 - .1, S("melina_atrocidades__silbido"), .22),     # las letras se hacen polvo
        (T.tLuna_1 - .3, S("miquella_atrocidades__campana"), .28),       # la luna llena brota del lago
        (T.tSentada_1, S("malenia_atrocidades__alas"), .2),              # los libros abren y vuelan
        (T.tBaja_1 + 1.05, S("radagon_atrocidades__revela"), .3),        # la luna baja: destello
    ]),
    "T2_academia": (T.T2_G0, [
        (T.tLuna_2 - .2, S("radagon_atrocidades__campana"), .25),        # luna y reflejo en el lago
        (T.tLlave_2 - .1, S("melina_atrocidades__sello_deber"), .3),     # el sello de la llave
        (T.tEncuentras_2 - .2, S("ranni_atrocidades__hilos"), .25),      # Rennala aparece
        (T.tLuna4_2 - .2, S("malenia_atrocidades__sello"), .28),         # la luna hechiza la Academia
    ]),
    "T3_lunas": (T.T3_G0, [
        (T.tAcurr_3 - .2, S("miquella_atrocidades__runa"), .25),         # se acurrucan
        (T.tLejos_3 - .5, S("melina_atrocidades__coro"), .22),           # se separan: la de Rellana se hunde
        (T.tQuedo_3, S("radahn_atrocidades__cadenas_luz"), .25),         # la de Rennala se va al norte
    ]),
    "T4_caballeros": (T.T4_G0, [
        (T.tCab2_4 - .3, S("radahn_atrocidades__cuernos"), .25),         # brota la guardia de cascos
        (T.tUngidos_4 - .1, S("melina_atrocidades__ignicion"), .3),      # el haz lunar
        (T.tCayeron_4 - .05, S("radagon_atrocidades__martillo"), .3),    # caen en dominó
        (T.tTirado_4 - .2, S("melina_atrocidades__mano"), .22),          # el casco tirado con destello de botín
    ]),
    "T5_represalia": (T.T5_G0, [
        (T.tSecreto_5 - 1.0, S("malenia_atrocidades__aguja"), .2),       # las espadas se forman en secreto
        (T.tCaminos_5 - .1, S("radahn_atrocidades__balanza"), .25),      # luna y estrellas se separan
        (T.tVolver_5 - .2, S("miquella_atrocidades__costura"), .25),     # el trazo dorado «volver en contra»
        (T.tCastigar_5 - .6, S("radahn_atrocidades__lanzas"), .33),      # las espadas apuntan y destellan
    ]),
    "T6_juramento": (T.T6_G0, [
        (T.tJurado_6 - .1, S("miquella_atrocidades__cruz"), .28),        # el emblema cariano grabado
        (T.tInvoco_6 - .1, S("radahn_atrocidades__aullido"), .22),       # las ondas de llamada
        (T.tIguales_6 - .05, S("melina_atrocidades__cadenas"), .3),      # las espadas se cruzan
        (T.tGuardia_6 - .2, S("ranni_atrocidades__llamas"), .25),        # todos los fantasmas se encienden
        (T.tSaca_6 - .1, S("malenia_atrocidades__fuego"), .3),           # salen hechos cometas a la biblioteca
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
