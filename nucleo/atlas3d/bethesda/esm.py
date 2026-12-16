# -*- coding: utf-8 -*-
"""Lector mínimo del .esm de Skyrim SE / Fallout New Vegas (13-dic-2026, Kit Atlas §8.17): saca de un worldspace las
referencias colocadas (REFR → modelo .nif, posición, giro, escala) y el terreno (LAND → alturas VHGT y colores VCLR), para
armar una ciudad ENTERA en su sitio real (Carrera Blanca, el Strip) en vez de un edificio suelto. Solo lee el .esm.

  python -I nucleo/atlas3d/bethesda/esm.py mundos tes|fo                         → worldspaces (EDID) con cuántas refs
  python -I nucleo/atlas3d/bethesda/esm.py saca tes WhiterunWorld <salida.json> [--caja x0 y0 x1 y1] [--filtro arch]
       salida = {"refs": [[nif, x, y, z, rx, ry, rz, escala], …], "land": {"x,y": {"alt": [33×33], "col": [33×33×3]}}}
Las cabeceras de registro y grupo miden 24 bytes en los dos juegos; los registros comprimidos (flag 0x40000) son zlib.
"""
import json
import os
import struct
import sys
import zlib

SK = "D:/SteamLibrary/steamapps/common/Skyrim Special Edition/Data/Skyrim.esm"
NV = "C:/Program Files (x86)/Steam/steamapps/common/Fallout New Vegas/Data/FalloutNV.esm"
ESM = {"tes": SK, "fo": NV}
# DLC de New Vegas (15-dic-2026): sus REFR apuntan a bases del juego (índice 00 = FalloutNV.esm) y a las suyas (01); los
# modelos se leen de los dos (el maestro primero). fo_dm = Sierra Madre · fo_hh = Zion · fo_owb = Big MT · fo_lr = la Divisoria
_NVD = os.path.dirname(NV) + "/"
for _k, _f in (("fo_dm", "DeadMoney"), ("fo_hh", "HonestHearts"), ("fo_owb", "OldWorldBlues"), ("fo_lr", "LonesomeRoad")):
    ESM[_k] = _NVD + _f + ".esm"
MAESTRO = {k: "fo" for k in ("fo_dm", "fo_hh", "fo_owb", "fo_lr")}
CON_MODELO = {b"STAT", b"MSTT", b"ACTI", b"TREE", b"FURN", b"DOOR", b"CONT", b"FLOR", b"MISC", b"LIGH", b"SCOL",
              b"PWAT", b"TACT", b"MOVS", b"ADDN", b"IDLM", b"BOOK", b"WEAP", b"ARMO", b"ALCH", b"INGR", b"KEYM", b"NOTE",
              b"CCRD", b"CHIP", b"IMOD", b"AMMO"}


def subregistros(d):
    i, grande = 0, None
    while i + 6 <= len(d):
        t, n = d[i:i + 4], struct.unpack_from("<H", d, i + 4)[0]
        i += 6
        if t == b"XXXX":
            grande = struct.unpack_from("<I", d, i)[0]
            i += n
            continue
        if grande is not None:
            n, grande = grande, None
        yield t, d[i:i + n]
        i += n


def datos(buf, i, tam, flags):
    d = buf[i + 24:i + 24 + tam]
    if flags & 0x40000:
        try:
            d = zlib.decompress(d[4:])
        except zlib.error:                        # NV: algunos registros traen la suma adler mal; el contenido sirve
            d = zlib.decompressobj(-15).decompress(d[6:])
    return d


class Lector:
    def __init__(self, juego):
        self.buf = open(ESM[juego], "rb").read()

    def recorre(self, quiere_grupo=None):
        """genera (tipo, formid, flags, offset, tam, pila_de_grupos) de cada registro; salta grupos de primer nivel que
        quiere_grupo(etiqueta) rechace."""
        buf, pila, fin = self.buf, [], []
        i = 0
        while i < len(buf):
            while fin and i >= fin[-1]:
                fin.pop()
                pila.pop()
            t = buf[i:i + 4]
            if t == b"GRUP":
                tam, etiqueta, gtipo = struct.unpack_from("<I4si", buf, i + 4)
                if not pila and quiere_grupo and not quiere_grupo(etiqueta):
                    i += tam
                    continue
                pila.append((etiqueta, gtipo))
                fin.append(i + tam)
                i += 24
                continue
            tam, flags, fid = struct.unpack_from("<III", buf, i + 4)
            yield t, fid, flags, i, tam, pila
            i += 24 + tam

    def modelos(self):
        out = {}
        for t, fid, fl, i, tam, _ in self.recorre(lambda e: e in CON_MODELO):
            if t not in CON_MODELO:
                continue
            for st, sd in subregistros(datos(self.buf, i, tam, fl)):
                if st == b"MODL":
                    out[fid] = sd.rstrip(b"\0").decode("latin-1").replace("\\", "/").lower()
                    break
        return out

    def mundos(self):
        nombres, cuenta, actual = {}, {}, None
        for t, fid, fl, i, tam, pila in self.recorre(lambda e: e == b"WRLD"):
            if t == b"WRLD":
                for st, sd in subregistros(datos(self.buf, i, tam, fl)):
                    if st == b"EDID":
                        nombres[fid] = sd.rstrip(b"\0").decode("cp1252")
                        break
            elif t == b"REFR":
                w = next((struct.unpack("<I", e)[0] for e, g in pila if g == 1), None)
                cuenta[w] = cuenta.get(w, 0) + 1
        return [(nombres.get(w, hex(w)), n) for w, n in sorted(cuenta.items(), key=lambda x: -x[1])]

    def marcadores(self, mundo):
        """marcadores del mapa del juego (REFR de MapMarker con nombre): [[nombre, x, y], …] para calibrar el mapa 2D."""
        wid, out = None, []
        for t, fid, fl, i, tam, pila in self.recorre(lambda e: e == b"WRLD"):
            if t == b"WRLD":
                for st, sd in subregistros(datos(self.buf, i, tam, fl)):
                    if st == b"EDID":
                        if sd.rstrip(b"\0").decode("latin-1").lower() == mundo.lower():
                            wid = fid
                        break
                continue
            if t != b"REFR" or wid is None or next((struct.unpack("<I", e)[0] for e, g in pila if g == 1), None) != wid:
                continue
            base = pos = nombre = None
            for st, sd in subregistros(datos(self.buf, i, tam, fl)):
                if st == b"NAME":
                    base = struct.unpack("<I", sd)[0]
                elif st == b"DATA":
                    pos = struct.unpack_from("<6f", sd)
                elif st == b"FULL" and len(sd) > 4:
                    nombre = sd.rstrip(b"\0").decode("latin-1")
                elif st == b"FULL" and len(sd) == 4:
                    nombre = "#" + hex(struct.unpack("<I", sd)[0])
            if base == 0x10 and pos and nombre:
                out.append([nombre, round(pos[0], 1), round(pos[1], 1)])
        return out

    def saca(self, mundo, caja=None):
        wid = None
        refs, lands, celdas = [], {}, {}
        for t, fid, fl, i, tam, pila in self.recorre(lambda e: e == b"WRLD"):
            if t == b"WRLD":
                for st, sd in subregistros(datos(self.buf, i, tam, fl)):
                    if st == b"EDID":
                        if sd.rstrip(b"\0").decode("cp1252").lower() == mundo.lower():
                            wid = fid
                        break
                continue
            w = next((struct.unpack("<I", e)[0] for e, g in pila if g == 1), None)
            if wid is None or w != wid:
                continue
            d = datos(self.buf, i, tam, fl)
            if t == b"CELL":
                for st, sd in subregistros(d):
                    if st == b"XCLC":
                        celdas[fid] = struct.unpack_from("<ii", sd)
            elif t == b"REFR":
                base, pos, esc = None, None, 1.0
                for st, sd in subregistros(d):
                    if st == b"NAME":
                        base = struct.unpack("<I", sd)[0]
                    elif st == b"DATA":
                        pos = struct.unpack_from("<6f", sd)
                    elif st == b"XSCL":
                        esc = struct.unpack("<f", sd)[0]
                if base is not None and pos is not None:
                    if caja and not (caja[0] <= pos[0] <= caja[2] and caja[1] <= pos[1] <= caja[3]):
                        continue
                    refs.append([base, *[round(v, 4) for v in pos], round(esc, 4)])
            elif t == b"LAND":
                cel = next((struct.unpack("<I", e)[0] for e, g in pila if g == 6), None)
                xy = celdas.get(cel)
                if xy is None:
                    continue
                alt = col = None
                for st, sd in subregistros(d):
                    if st == b"VHGT":
                        off = struct.unpack_from("<f", sd)[0]
                        dl = struct.unpack_from("<1089b", sd, 4)
                        alt, fila = [], off
                        for r in range(33):
                            fila += dl[r * 33]
                            h, row = fila, [fila]
                            for c_ in range(1, 33):
                                h += dl[r * 33 + c_]
                                row.append(h)
                            alt.append([round(v * 8, 1) for v in row])
                    elif st == b"VCLR":
                        col = list(sd[:1089 * 3])
                if alt:
                    x0, y0 = xy[0] * 4096, xy[1] * 4096
                    if caja and (x0 + 4096 < caja[0] or x0 > caja[2] or y0 + 4096 < caja[1] or y0 > caja[3]):
                        continue
                    lands[f"{xy[0]},{xy[1]}"] = dict(alt=alt, col=col)
        if wid is None:
            raise SystemExit(f"no hay worldspace {mundo}")
        return refs, lands


def main(a):
    L = Lector(a[1])
    if a[0] == "mundos":
        for n, c in L.mundos()[:60]:
            print(f"{c:7d}  {n}")
        return
    if a[0] == "marcadores":
        json.dump(L.marcadores(a[2]), open(a[3], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
        print(len(json.load(open(a[3], encoding="utf-8"))), "marcadores →", a[3])
        return
    mundo, salida = a[2], a[3]
    caja = [float(v) for v in a[a.index("--caja") + 1:a.index("--caja") + 5]] if "--caja" in a else None
    filtro = a[a.index("--filtro") + 1].split(",") if "--filtro" in a else None
    mods = L.modelos()
    if a[1] in MAESTRO:                                   # DLC: bases del juego + las propias (las propias ganan)
        mods = {**Lector(MAESTRO[a[1]]).modelos(), **mods}
    refs, lands = L.saca(mundo, caja)
    out = []
    for base, x, y, z, rx, ry, rz, esc in refs:
        m = mods.get(base)
        if not m or not m.endswith(".nif"):
            continue
        if "marker" in m or m.startswith("marker"):
            continue
        if filtro and not any(f in m for f in filtro):
            continue
        out.append(["meshes/" + m if not m.startswith("meshes/") else m, x, y, z, rx, ry, rz, esc])
    os.makedirs(os.path.dirname(os.path.abspath(salida)), exist_ok=True)
    json.dump(dict(mundo=mundo, refs=out, land=lands), open(salida, "w", encoding="utf-8"))
    from collections import Counter
    print(len(refs), "refs →", len(out), "con modelo;", len(lands), "celdas de terreno")
    for m, n in Counter(r[0] for r in out).most_common(25):
        print(f"  {n:4d} {m}")


if __name__ == "__main__":
    main(sys.argv[1:])
