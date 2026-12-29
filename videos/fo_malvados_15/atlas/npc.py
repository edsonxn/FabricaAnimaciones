# -*- coding: utf-8 -*-
"""Qué lleva puesto un PNJ del juego (traje, pelo, sombrero, arma) para armarlo con pose_kf.py.
  python -I -X utf8 npc.py <juego> <texto del EDID o nombre> …"""
import struct, sys
sys.path.insert(0, "C:/FabricaAnimaciones/nucleo/atlas3d/bethesda")
import esm

T = (b"NPC_", b"ARMO", b"HAIR", b"WEAP", b"LVLI", b"EYES", b"HDPT", b"RACE", b"CLOT", b"LVLN", b"OTFT", b"MISC")


def carga(j):
    L, R = esm.Lector(j), {}
    for t, fid, fl, i, tam, _ in L.recorre(lambda e: e in T):
        if t in T:
            R[fid] = (t, list(esm.subregistros(esm.datos(L.buf, i, tam, fl))))
    return R


def edid(r): return next((s.rstrip(b"\0").decode("latin-1") for k, s in r[1] if k == b"EDID"), "?")
def mods(r): return [f"{k.decode()}:{s.rstrip(bytes(1)).decode('latin-1')}" for k, s in r[1] if k in (b"MODL", b"MOD2", b"MOD3") ]


j = sys.argv[1]
R = carga(esm.MAESTRO[j]) if j in esm.MAESTRO else {}
prop = carga(j); base = dict(R); R.update(prop)
for q in sys.argv[2:]:
    for fid, r in prop.items():
        if r[0] != b"NPC_": continue
        full = next((s.rstrip(b"\0").decode("latin-1") for k, s in r[1] if k == b"FULL"), "")
        if q.lower() not in edid(r).lower() and q.lower() not in full.lower(): continue
        print("###", hex(fid), edid(r), "|", full)
        for k, s in r[1]:
            if k in (b"RNAM", b"HNAM", b"ENAM", b"PNAM", b"TPLT") and len(s) == 4:
                f = struct.unpack("<I", s)[0]; b = R.get(f)
                print("  ", k.decode(), hex(f), edid(b) if b else "", mods(b)[:2] if b and b[0] != b"RACE" else "")
            if k == b"HCLR": print("   color pelo", tuple(s[:3]))
            if k == b"CNTO":
                f = struct.unpack_from("<I", s)[0]; b = R.get(f)
                if b: print("   ·", b[0].decode(), edid(b), mods(b))
