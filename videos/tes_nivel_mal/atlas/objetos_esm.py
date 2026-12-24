# -*- coding: utf-8 -*-
"""Busca en Skyrim.esm (+ Dawnguard/Dragonborn) los registros WEAP/ARMO cuyo EDID contenga un texto y da su modelo de MUNDO
(WEAP → MODL; ARMO → MOD2 = modelo en el suelo) para sacarlo con nucleo/atlas3d/bethesda/modelo.py. Solo lee los .esm.
  python -I -X utf8 videos/tes_recompensas_nunca/atlas/objetos_esm.py chillrend nightingale bolar …
"""
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(RAIZ, "nucleo", "atlas3d", "bethesda"))
import esm  # noqa: E402

DATA = os.path.dirname(esm.SK) + "/"
for k, f in (("tes_dg", "Dawnguard.esm"), ("tes_db", "Dragonborn.esm"), ("tes_up", "Update.esm")):
    esm.ESM[k] = DATA + f
TIPOS = {b"WEAP": (b"MODL",), b"ARMO": (b"MOD2", b"MODL"), b"MISC": (b"MODL",)}
quiere = [a.lower() for a in sys.argv[1:]]
for juego in ("tes", "tes_dg", "tes_db"):
    L = esm.Lector(juego)
    for t, fid, fl, i, tam, _ in L.recorre(lambda e: e in TIPOS):
        if t not in TIPOS:
            continue
        sub = dict()
        for st, sd in esm.subregistros(esm.datos(L.buf, i, tam, fl)):
            sub.setdefault(st, sd)
        ed = sub.get(b"EDID", b"").rstrip(b"\0").decode("cp1252")
        if not any(q in ed.lower() for q in quiere):
            continue
        mod = next((sub[m] for m in TIPOS[t] if m in sub), b"").rstrip(b"\0").decode("latin-1").replace("\\", "/").lower()
        tmpl = sub.get(b"CNAM")
        print(f"{juego:6} {t.decode()} {fid:08X} {ed:40} {mod}" + (f"  (plantilla {int.from_bytes(tmpl[:4], 'little'):08X})" if tmpl and t == b'WEAP' else ""))
