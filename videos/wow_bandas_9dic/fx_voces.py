# -*- coding: utf-8 -*-
"""Capa de las TRES VOCES (el usuario, 2-dic-2026: Microsoft retiró la base de Applio → votación de 3 voces; narran por turnos,
4 partes cada una, e interactúan en cada cambio). Se suma a efectos.FX con `FX += fx_voces.fx()`.
- En cada `relevo_N`: placa NUEVA `mg_wow.relevo` (la voz que sale «pasa la palabra», chispa dorada, la que entra estalla) anclada
  a la primera frase de la voz que entra (relevo_N_1).
- Escena `voces` y frases de voto del cierre: papeleta `mg_wow.votacion` que enciende cada opción cuando esa voz se presenta.
Abajo a la izquierda (x .27, y .86): el resto de efectos.py deja libre esa esquina en los relevos (~4,5 s)."""
import os
import re
import sys

import mg_wow as M

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import guion as G  # noqa: E402

ICO = {"Remy Eleven": "achievement_character_bloodelf_male", "Remy Applio": "achievement_character_human_male",
       "el Profeta": "inv_misc_head_dragon_bronze"}


def _ancla(frase, n=5):
    t = re.sub(r"\[[^\]]+\]", "", frase).strip()
    return " ".join(t.split()[:n]).rstrip(".,:;¿?¡!")


def _frase(key):
    e, i = key.rsplit("_", 1)
    return next(x for x in G.ESCENAS if x["id"] == e)["frases"][int(i)]


def placas_relevo():
    out = []
    for e in G.ESCENAS:
        if not e["id"].startswith("relevo_"):
            continue
        k0, k1 = f"{e['id']}_0", f"{e['id']}_1"
        sale, entra = G.NARRA[k0], G.NARRA[k1]
        out.append(dict(tipo="mg", fn=M.relevo(sale, entra, G.LEMAS[entra], ICO[sale], ICO[entra]),
                        en=(_ancla(_frase(k1)), -.6), dur=4.6, x=.27, y=.86, sale=.3, nombre=f"relevo {sale} -> {entra}", ver=1.0))
    return out


OPC = ["1 · Remy Eleven", "2 · Remy Applio", "3 · El Profeta"]


def papeletas():
    icos = [ICO["Remy Eleven"], ICO["Remy Applio"], ICO["el Profeta"]]
    return [
        # voces_2 «La primera soy yo» · voces_3 «Y yo soy la segunda opción» · voces_4 «Y la tercera soy yo» · voces_5 «Vota en los comentarios»
        dict(tipo="mg", fn=M.votacion("VOTA LA VOZ DEL CANAL", OPC, remate="Escribe 1, 2 o 3 en los comentarios", icos=icos),
             de="La primera soy yo", a=("La que gane narra el siguiente|fin", .8),
             marcas=["La primera soy yo", "Y yo soy la segunda opción", "Y la tercera soy yo", "Vota en los comentarios"],
             x=.5, y=.40, sale=.3, nombre="papeleta voces", ver=1.0),
        dict(tipo="mg", fn=M.votacion("¿QUÉ VOZ SE QUEDA?", OPC, remate="La que tenga más votos narra el siguiente video", icos=icos),
             de="Y no olvides la votación de la voz", a=("con la última palabra|fin", .6),
             marcas=["uno, Remy de ElevenLabs", "dos, Remy con la voz mexicana", "tres, el Profeta", "Vota por el tres"],
             x=.5, y=.40, sale=.3, nombre="papeleta cierre", ver=1.0),
    ]


def fx():
    return placas_relevo() + papeletas()
