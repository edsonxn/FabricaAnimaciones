# -*- coding: utf-8 -*-
"""Capa de las VOCES (5-dic-2026, el usuario: solo 2 voces, 75 % el Profeta / 25 % Remy Eleven, en bloques; sin relevos ni
votación). Se suma a efectos.FX con `FX += fx_voces.fx()`.
- En cada CAMBIO de voz (6 + la entrada del Humano): placa `mg_wow.relevo` (la que sale «pasa la palabra», chispa dorada, la que
  entra estalla) anclada a la primera frase de la voz que entra, abajo a la izquierda (x .27, y .86), 4,6 s.
- Escena `humano` (su voz clonada, «el Humano tras el Telón», nunca «el jefe»), justo después de Overgear: placa más ancha y chat
  «/llorar» del juego mientras explica que nos retiraron una voz."""
import os
import re
import sys

import mg_wow as M

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import guion as G  # noqa: E402

ICO = {"Remy Eleven": "achievement_character_bloodelf_male", "Remy Applio": "achievement_character_human_male",
       "el Profeta": "inv_misc_head_dragon_bronze", "el Humano tras el Telón": "inv_misc_head_human_01"}
SISTEMA, EMOTE, GRUPO = (255, 255, 0), (255, 128, 64), (170, 170, 255)   # colores del chat del juego


def _ancla(frase, n=5):
    t = re.sub(r"\[[^\]]+\]", "", frase).strip()
    return " ".join(t.split()[:n]).rstrip(".,:;¿?¡!")


def cambios():
    """[(clave de la primera frase de la voz que entra, sale, entra)] en orden del guion."""
    out, prev = [], None
    for e in G.ESCENAS:
        for i, f in enumerate(e["frases"]):
            k = f"{e['id']}_{i}"
            v = G.NARRA[k]
            if prev and v != prev:
                out.append((k, f, prev, v))
            prev = v
    return out


def placas():
    out = []
    for k, f, sale, entra in cambios():
        ancho = dict(ancho=1080) if "Humano" in entra or "Humano" in sale else {}   # nombre largo: placa más ancha
        out.append(dict(tipo="mg", fn=M.relevo(sale, entra, G.LEMAS[entra], ICO[sale], ICO[entra], **ancho),
                        en=(_ancla(f), -.6), dur=4.6, x=.32 if ancho else .27, y=.86, sale=.3,
                        nombre=f"relevo {sale} -> {entra}", ver=1.0))
    return out


def humano():
    return [dict(tipo="mg", fn=M.chat([("Remy Applio ha abandonado el grupo.", SISTEMA), ("El Humano tras el Telón llora.", EMOTE),
                                       ("[Grupo] El Profeta: Yo me quedo con la palabra.", GRUPO)], "/llorar"),
                 de="Si la voz te suena distinta", a=("Ahora sí, a la cumbre|fin", .3),
                 marcas=["Si la voz te suena", "nos retiraron la voz", "Después de secarnos las lágrimas", "el Profeta lleva casi todo"],
                 x=.27, y=.55, sale=.3, nombre="chat /llorar", ver=1.0)]


def fx():
    return placas() + humano()
