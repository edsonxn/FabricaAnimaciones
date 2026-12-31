# -*- coding: utf-8 -*-
"""Texturas alternas (MODS/MO2S/MO3S -> TXST) de un ARMO/WEAP: python -I -X utf8 _txalt.py EDID …"""
import struct, sys
sys.path.insert(0, "C:/FabricaAnimaciones/nucleo/atlas3d/bethesda")
import esm
L = esm.Lector("fo"); TX = {}; A = []
T = (b"TXST", b"ARMO", b"WEAP")
for t, fid, fl, i, tam, _ in L.recorre(lambda e: e in T):
    if t not in T: continue
    r = list(esm.subregistros(esm.datos(L.buf, i, tam, fl)))
    if t == b"TXST": TX[fid] = {k.decode(): s.rstrip(b"\0").decode("latin-1") for k, s in r if k in (b"EDID", b"TX00", b"TX01")}
    else: A.append((fid, r))
for fid, r in A:
    e = next((s.rstrip(b"\0").decode("latin-1") for k, s in r if k == b"EDID"), "")
    if not any(q.lower() in e.lower() for q in sys.argv[1:]): continue
    print("##", hex(fid), e)
    for k, s in r:
        if k in (b"MODL", b"MOD2", b"MOD3"): print("  ", k.decode(), s.rstrip(b"\0").decode("latin-1"))
        if k in (b"MODS", b"MO2S", b"MO3S"):
            n = struct.unpack_from("<I", s)[0]; p = 4
            for _ in range(n):
                l = struct.unpack_from("<I", s, p)[0]; nm = s[p+4:p+4+l].decode("latin-1"); p += 4 + l
                f, ix = struct.unpack_from("<II", s, p); p += 8
                print("    ", k.decode(), nm, ix, TX.get(f))
