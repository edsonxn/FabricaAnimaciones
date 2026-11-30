# -*- coding: utf-8 -*-
"""SFX de la muestra A por código (biblioteca primero; ElevenLabs lo que falte). uso: python sfx_a.py [--seco]"""
import sys
sys.path.insert(0, r"C:\FabricaAnimaciones\nucleo")
import sfx_eleven as S

SFX = {
    "coo": dict(prompt="Rock pigeon cooing softly, close up, single city pigeon, short", seg=1.5, variantes=2),
    "coo_feliz": dict(prompt="Pigeon happy content warbling coo, close, cute", seg=1.5),
    "patitas": dict(prompt="Tiny bird feet scurrying fast on stone pavement, quick light taps", seg=1.5),
    "caida": dict(prompt="Heavy object falling fast from above, short descending whoosh", seg=0.8),
    "pisoton": dict(prompt="Big sneaker stomping hard on concrete pavement, heavy deep thud with dust", seg=1.2),
    "aterriza": dict(prompt="Small bird landing with a soft flutter and a light thump", seg=1.0),
    "pluma": dict(prompt="Tiny soft feather landing on a head, delicate cartoon plink", seg=0.6),
    "parvada_llega": dict(prompt="Several pigeons landing together with loud wing flapping, close", seg=2.0),
    "picoteo": dict(prompt="Pigeons pecking at bread on pavement, quick soft beak taps", seg=2.0),
    "tic_ojo": dict(prompt="Cartoon eye twitching, quick comedic rubbery tics", seg=1.0),
    "nino": dict(prompt="Child running fast in sneakers across a plaza, giggling", seg=1.6),
    "despegue": dict(prompt="A flock of pigeons bursting into flight, loud wing flapping, close", seg=2.5),
    "pupila": dict(prompt="Cartoon eyes widening, cute bubbly pop", seg=0.5),
    "pasos": dict(prompt="Adult sneaker footsteps walking on pavement, steady, medium distance", seg=4.0),
}

if __name__ == "__main__":
    S.resolver(SFX, seco="--seco" in sys.argv)
