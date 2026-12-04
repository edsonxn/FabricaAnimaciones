# -*- coding: utf-8 -*-
"""Capa de las TRES VOCES (el usuario, 2-dic-2026: Microsoft retiró la base de Applio → votación de 3 voces; narran por turnos,
4 partes cada una, e interactúan en cada cambio). Se suma a efectos.FX con `FX += fx_voces.fx()`.
- En cada `relevo_N`: placa NUEVA `mg_wow.relevo` (la voz que sale «pasa la palabra», chispa dorada, la que entra estalla) anclada
  a la primera frase de la voz que entra (relevo_N_1).
- Escena `voces` y frases de voto del cierre: papeleta `mg_wow.votacion` que enciende cada opción cuando esa voz se presenta.
- 3-dic (el usuario): escena `humano` (su voz clonada, «el Humano tras el Telón») con placa y chat «/llorar»; escena `intruso`:
  Oliver interrumpe a Remy Applio en el minuto 4 → chat «/expulsar Remy Applio» y placa al presentarse. La papeleta de `voces`
  sigue con «2 · Remy Applio» (la sorpresa llega después); la del cierre ya dice «2 · Oliver».
Abajo a la izquierda (x .27, y .86): el resto de efectos.py deja libre esa esquina en los relevos (~4,5 s)."""
import os
import re
import sys

import mg_wow as M

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import guion as G  # noqa: E402

ICO = {"Remy Eleven": "achievement_character_bloodelf_male", "Remy Applio": "achievement_character_human_male",
       "el Profeta": "inv_misc_head_dragon_bronze", "Oliver": "achievement_character_gnome_male",
       "el Humano tras el Telón": "inv_misc_head_human_01"}
SISTEMA, EMOTE, GRUPO = (255, 255, 0), (255, 128, 64), (170, 170, 255)   # colores del chat del juego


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
OPC_CIERRE = ["1 · Remy Eleven", "2 · Oliver", "3 · El Profeta"]


def cambio_de_voces():
    """El Humano tras el Telón explica la votación; Oliver echa a Remy Applio del grupo y se presenta."""
    return [
        dict(tipo="mg", fn=M.relevo("Remy Eleven", "el Humano tras el Telón", G.LEMAS["el Humano tras el Telón"],
                                    ICO["Remy Eleven"], ICO["el Humano tras el Telón"], ancho=1080),   # nombre largo: placa más ancha
             en=(_ancla(_frase("humano_0")), -.6), dur=4.6, x=.32, y=.86, sale=.3, nombre="relevo -> el Humano tras el Telón", ver=1.0),
        dict(tipo="mg", fn=M.chat([("Remy Eleven llora.", EMOTE), ("El Profeta llora en silencio.", EMOTE),
                                   ("Remy Applio llora con acento francés.", EMOTE)], "/llorar"),
             de="Pero nos quitaron la voz original", a=("solo pasa en este video|fin", .5),
             marcas=["Pero nos quitaron", "y después de secarnos", "las lágrimas", "toca elegir una"],
             x=.27, y=.55, sale=.3, nombre="chat /llorar", ver=1.0),
        dict(tipo="mg", fn=M.chat([("Remy Applio ha sido expulsado del grupo.", SISTEMA), ("Oliver se une al grupo.", SISTEMA),
                                   ("[Grupo] Oliver: Y desde aquí, sigo yo.", GRUPO)], "/expulsar Remy Applio"),
             de="Mira, mejor hablo yo por ti", a=("sigo yo|fin", .8),
             marcas=["Mira, mejor hablo", "un contestador descompuesto", "Mucho gusto, soy Oliver", "Y desde aquí, sigo yo"],
             x=.27, y=.55, sale=.3, nombre="chat /expulsar", ver=1.0),
        dict(tipo="mg", fn=M.relevo("Remy Applio", "Oliver", G.LEMAS["Oliver"], ICO["Remy Applio"], ICO["Oliver"]),
             en=("Mucho gusto, soy Oliver", -.3), dur=4.6, x=.27, y=.86, sale=.3, nombre="relevo Remy Applio -> Oliver", ver=1.0),
    ]


def papeletas():
    icos = [ICO["Remy Eleven"], ICO["Remy Applio"], ICO["el Profeta"]]
    icos2 = [ICO["Remy Eleven"], ICO["Oliver"], ICO["el Profeta"]]
    return [
        # voces_2 «La primera soy yo» · voces_3 «Y yo soy la segunda opción» · voces_4 «Y la tercera soy yo» · voces_5 «Vota en los comentarios»
        dict(tipo="mg", fn=M.votacion("VOTA LA VOZ DEL CANAL", OPC, remate="Escribe 1, 2 o 3 en los comentarios", icos=icos),
             de="La primera soy yo", a=("La que gane narra el siguiente|fin", .8),
             marcas=["La primera soy yo", "Y yo soy la segunda opción", "Y la tercera soy yo", "Vota en los comentarios"],
             x=.5, y=.40, sale=.3, nombre="papeleta voces", ver=1.0),
        dict(tipo="mg", fn=M.votacion("¿QUÉ VOZ SE QUEDA?", OPC_CIERRE, remate="La que tenga más votos narra el siguiente video", icos=icos2),
             de="Y no olvides la votación de la voz", a=("con la última palabra|fin", .6),
             marcas=["uno, Remy de ElevenLabs", "dos, Oliver, el que se coló", "tres, el Profeta", "Vota por el tres"],
             x=.5, y=.40, sale=.3, nombre="papeleta cierre", ver=1.0),
    ]


def fx():
    return placas_relevo() + cambio_de_voces() + papeletas()
