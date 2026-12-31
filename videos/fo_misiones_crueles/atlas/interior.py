# -*- coding: utf-8 -*-
"""Refs de una celda INTERIOR del juego (esm.py solo saca mundos exteriores) con el mismo formato que esm.py saca.
  python -I -X utf8 interior.py <juego> <edid|formid hex> <salida.json> [--lista]"""
import json, os, struct, sys
from collections import Counter
sys.path.insert(0, "C:/FabricaAnimaciones/nucleo/atlas3d/bethesda")
import esm


def main(a):
    juego, quiere, salida = a[:3]
    L = esm.Lector(juego)
    fid_q = int(quiere, 16) if quiere.lower().startswith("0x") else None
    cel, refs = None, []
    for t, fid, fl, i, tam, pila in L.recorre(lambda e: e == b"CELL"):
        if t == b"CELL":
            for st, sd in esm.subregistros(esm.datos(L.buf, i, tam, fl)):
                if st == b"EDID":
                    n = sd.rstrip(b"\0").decode("latin-1")
                    if "--lista" in a:
                        if quiere.lower() in n.lower():
                            print(hex(fid), n)
                    elif (fid_q and fid == fid_q) or n.lower() == quiere.lower():
                        cel = fid
                    break
        elif t in (b"REFR",) and cel is not None:
            c = next((struct.unpack("<I", e)[0] for e, g in pila if g == 6), None)
            if c != cel:
                continue
            base = pos = None; esc = 1.0
            for st, sd in esm.subregistros(esm.datos(L.buf, i, tam, fl)):
                if st == b"NAME": base = struct.unpack("<I", sd)[0]
                elif st == b"DATA": pos = struct.unpack_from("<6f", sd)
                elif st == b"XSCL": esc = struct.unpack("<f", sd)[0]
            if base is not None and pos:
                refs.append([base, *[round(v, 4) for v in pos], round(esc, 4)])
    if "--lista" in a:
        return
    mods = L.modelos()
    if juego in esm.MAESTRO:
        mods = {**esm.Lector(esm.MAESTRO[juego]).modelos(), **mods}
    out = [["meshes/" + m if not m.startswith("meshes/") else m, *r[1:]] for r in refs
           if (m := mods.get(r[0])) and m.endswith(".nif") and "marker" not in m]
    json.dump(dict(mundo=quiere, refs=out, land={}), open(salida, "w", encoding="utf-8"))
    print(len(refs), "refs →", len(out), "con modelo")
    for m, n in Counter(r[0] for r in out).most_common(200):
        print(f"  {n:4d} {m}")


if __name__ == "__main__":
    main(sys.argv[1:])
