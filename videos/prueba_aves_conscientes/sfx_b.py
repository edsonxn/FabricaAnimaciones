# -*- coding: utf-8 -*-
"""SFX de la muestra B «El coleccionista» (biblioteca primero; ElevenLabs lo que falte). uso: python sfx_b.py [--seco]"""
import sys
sys.path.insert(0, r"C:\FabricaAnimaciones\nucleo")
import sfx_eleven as S

SFX = {
    "graznido": dict(prompt="American crow cawing proudly, three loud harsh caws, close up, outdoors", seg=2.0),
    "cable": dict(prompt="Cartoon rope stretching and creaking then a boing spring", seg=2.0),
    "tarde": dict(prompt="Peaceful small town evening ambience: distant birds, children playing far away", seg=16.0),
    "campana": dict(prompt="Single soft distant church bell toll at dusk, long gentle decay", seg=4.0),
    "tesoro": dict(prompt="Many gold coins spilling and scattering across cobblestones", seg=2.0),
    "clink": dict(prompt="Small metal clink, short", seg=0.6),
    "brillo": dict(prompt="Small magical sparkle twinkle, short bright chime, cute", seg=0.7),
}

if __name__ == "__main__":
    S.resolver(SFX, seco="--seco" in sys.argv)
