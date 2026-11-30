# -*- coding: utf-8 -*-
"""Único sonido real de la muestra C: el canto del zanate (lo demás es 8-bit sintetizado en sonido_c.py)."""
import sys
sys.path.insert(0, r"C:\FabricaAnimaciones\nucleo")
import sfx_eleven as S

SFX = {"zanate": dict(prompt="Great-tailed grackle male singing, loud metallic whistles, clacks and rising squeaks, close up", seg=2.5)}

if __name__ == "__main__":
    S.resolver(SFX, seco="--seco" in sys.argv)
