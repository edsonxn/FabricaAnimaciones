# -*- coding: utf-8 -*-
"""Extractor propio de archivos .bsa de Bethesda (13-dic-2026, Kit Atlas §8.17): v104 (Fallout 3 / New Vegas / Skyrim LE, zlib)
y v105 (Skyrim SE, LZ4 frame). Solo lectura sobre el juego; lo extraído va a una carpeta nueva (datos del juego, NUNCA a git).

  python -I nucleo/atlas3d/bethesda/bsa.py lista <archivo.bsa> [patrón glob]          → rutas que coinciden
  python -I nucleo/atlas3d/bethesda/bsa.py saca  <destino> <patrón glob> <a.bsa> [b.bsa …]
  python -I nucleo/atlas3d/bethesda/bsa.py busca <patrón glob> <a.bsa> [b.bsa …]       → en qué .bsa está cada ruta

Patrones en minúsculas con «/» (las rutas del juego vienen con «\\»; aquí se normalizan): «meshes/architecture/whiterun/*.nif».
"""
import fnmatch
import os
import struct
import sys
import zlib

ARCH_DIRS, ARCH_FILES, ARCH_COMP, ARCH_EMBED = 0x1, 0x2, 0x4, 0x100
BIT_COMP = 0x40000000


def _bz(f):
    n = f.read(1)[0]
    return f.read(n).rstrip(b"\0").decode("cp1252")


class BSA:
    def __init__(self, ruta):
        self.ruta = ruta
        with open(ruta, "rb") as f:
            magic, ver, off, aflags, nfold, nfile, lfold, lfile, fflags = struct.unpack("<4s8I", f.read(36))
            if magic != b"BSA\0" or ver not in (103, 104, 105):
                raise ValueError(f"{ruta}: no es BSA 103/104/105 ({magic!r} v{ver})")
            self.ver, self.flags = ver, aflags
            f.seek(off)
            carpetas = []
            for _ in range(nfold):
                if ver == 105:
                    _h, cnt, _p, o = struct.unpack("<QIIQ", f.read(24))
                else:
                    _h, cnt, o = struct.unpack("<QII", f.read(16))
                carpetas.append(cnt)
            regs = []                       # (carpeta, tamaño crudo, offset)
            for cnt in carpetas:
                nombre = _bz(f) if aflags & ARCH_DIRS else ""
                for _ in range(cnt):
                    _h, tam, o = struct.unpack("<QII", f.read(16))
                    regs.append((nombre, tam, o))
            nombres = f.read(lfile).split(b"\0")[:len(regs)] if aflags & ARCH_FILES else [b""] * len(regs)
        self.archivos = {}
        for (carp, tam, o), n in zip(regs, nombres):
            ruta_j = (carp + "\\" + n.decode("cp1252")).replace("\\", "/").lower()
            self.archivos[ruta_j] = (tam, o)

    def lista(self, patron="*"):
        return sorted(r for r in self.archivos if fnmatch.fnmatch(r, patron.lower()))

    def lee(self, ruta_j):
        tam, o = self.archivos[ruta_j.lower()]
        comp = bool(self.flags & ARCH_COMP) != bool(tam & BIT_COMP)
        tam &= ~BIT_COMP & 0xFFFFFFFF
        with open(self.ruta, "rb") as f:
            f.seek(o)
            if self.flags & ARCH_EMBED and self.ver >= 104:
                n = f.read(1)[0]
                f.read(n)
                tam -= n + 1
            datos = f.read(tam)
        if not comp:
            return datos
        orig = struct.unpack("<I", datos[:4])[0]
        if self.ver == 105:
            import lz4.frame
            out = lz4.frame.decompress(datos[4:])
        else:
            out = zlib.decompress(datos[4:])
        if len(out) != orig:
            raise ValueError(f"{ruta_j}: tamaño {len(out)} ≠ {orig}")
        return out

    def saca(self, ruta_j, destino):
        p = os.path.join(destino, *ruta_j.split("/"))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as g:
            g.write(self.lee(ruta_j))
        return p


def abrir(rutas):
    return [BSA(r) for r in rutas]


def buscar(archivos, ruta_j):
    """el ÚLTIMO .bsa de la lista que tenga la ruta gana (como el orden de carga del juego)."""
    ruta_j = ruta_j.lower().replace("\\", "/")
    for b in reversed(archivos):
        if ruta_j in b.archivos:
            return b
    return None


def main(a):
    if a[0] == "lista":
        for r in BSA(a[1]).lista(a[2] if len(a) > 2 else "*"):
            print(r)
    elif a[0] == "busca":
        for b in abrir(a[2:]):
            for r in b.lista(a[1]):
                print(os.path.basename(b.ruta), r)
    elif a[0] == "saca":
        destino, patron, bs = a[1], a[2], abrir(a[3:])
        n = 0
        for b in bs:
            for r in b.lista(patron):
                b.saca(r, destino)
                n += 1
        print(n, "archivos ->", destino)
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
