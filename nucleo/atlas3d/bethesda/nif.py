# -*- coding: utf-8 -*-
"""Lector mínimo de .nif de Fallout 3 / New Vegas (versión 20.2.0.7, BS 34) — 13-dic-2026, Kit Atlas §8.17.
PyNifly 19.4 importa la malla de FO3/NV pero NO sus texturas (deja el sombreador vacío). Aquí se lee, para cada forma
(NiTriShape / NiTriStrips), su textura difusa: propiedades → BSShaderPPLightingProperty → BSShaderTextureSet[0]
(o BSShaderNoLightingProperty → nombre de archivo). Python puro: lo usan los scripts de Blender.
  difusas(ruta_o_bytes) → {nombre_de_la_forma: "textures/…/x.dds"}
  python -I nucleo/atlas3d/bethesda/nif.py <a.nif>      (prueba)
"""
import struct
import sys

FORMAS = ("NiTriShape", "NiTriStrips", "BSSegmentedTriShape")


class _L:
    def __init__(self, b, o=0):
        self.b, self.o = b, o

    def u8(self):
        self.o += 1
        return self.b[self.o - 1]

    def u16(self):
        self.o += 2
        return struct.unpack_from("<H", self.b, self.o - 2)[0]

    def u32(self):
        self.o += 4
        return struct.unpack_from("<I", self.b, self.o - 4)[0]

    def i32(self):
        self.o += 4
        return struct.unpack_from("<i", self.b, self.o - 4)[0]

    def sized(self):
        n = self.u32()
        self.o += n
        return self.b[self.o - n:self.o].decode("latin-1")

    def export(self):
        n = self.u8()
        self.o += n
        return self.b[self.o - n:self.o].rstrip(b"\0").decode("latin-1")


def _bloques(b):
    L = _L(b, b.index(b"\n") + 1)
    ver = L.u32()
    if ver != 0x14020007:
        raise ValueError("versión de nif no soportada: %x" % ver)
    L.u8()                                   # endian
    L.u32()                                  # user version
    nb = L.u32()
    bsver = L.u32()
    L.export(); L.export(); L.export()       # autor, script de proceso, script de exportación
    if bsver >= 103:
        L.export()
    tipos = [L.sized() for _ in range(L.u16())]
    idx = [L.u16() & 0x7FFF for _ in range(nb)]
    tam = [L.u32() for _ in range(nb)]
    ns = L.u32()
    L.u32()
    cadenas = [L.sized() for _ in range(ns)]
    for _ in range(L.u32()):
        L.u32()
    pos, o = [], L.o
    for t in tam:
        pos.append(o)
        o += t
    return [tipos[i] for i in idx], pos, cadenas, bsver


def _net(L, cad):
    """NiObjectNET: nombre, extra data, controlador → nombre."""
    i = L.i32()
    for _ in range(L.u32()):
        L.i32()
    L.i32()
    return cad[i] if 0 <= i < len(cad) else ""


def _dds(s):
    s = s.replace("\\", "/").lower().strip()
    if not s:
        return None
    return s if s.startswith("textures/") else "textures/" + s


def difusas(fuente):
    b = fuente if isinstance(fuente, (bytes, bytearray)) else open(fuente, "rb").read()
    tipos, pos, cad, bsver = _bloques(b)

    def textura_de_prop(j):
        t = tipos[j]
        L = _L(b, pos[j])
        _net(L, cad)
        if t in ("BSShaderPPLightingProperty", "Lighting30ShaderProperty", "BSShaderNoLightingProperty"):
            L.u16(); L.u32(); L.u32(); L.u32(); L.o += 4     # flags, tipo, flags1, flags2, env map scale
            L.u32()                                           # texture clamp mode
            if t == "BSShaderNoLightingProperty":
                return _dds(L.sized())
            ts = L.i32()
            if 0 <= ts < len(tipos) and tipos[ts] == "BSShaderTextureSet":
                T = _L(b, pos[ts])
                n = T.i32()
                if n > 0:
                    return _dds(T.sized())
        return None

    def alfa_de_prop(j):
        """NiAlphaProperty: bit 0 = mezcla, bit 9 = prueba alfa (recorte)."""
        L = _L(b, pos[j])
        _net(L, cad)
        f = L.u16()
        return bool(f & 0x201)

    ALFA.clear()
    out = {}
    for j, t in enumerate(tipos):
        if t not in FORMAS:
            continue
        L = _L(b, pos[j])
        nombre = _net(L, cad)
        L.u32() if bsver > 26 else L.u16()                    # flags
        L.o += 4 * 13                                         # traslación, rotación 3x3, escala
        props = [L.i32() for _ in range(L.u32())]
        alfa = any(0 <= p < len(tipos) and tipos[p] == "NiAlphaProperty" and alfa_de_prop(p) for p in props)
        ALFA[nombre] = alfa
        for p in props:
            if 0 <= p < len(tipos):
                d = textura_de_prop(p)
                if d:
                    out[nombre] = d
                    break
    return out


ALFA = {}        # nombre de forma → lleva NiAlphaProperty con mezcla o recorte (lo llena difusas(); FO3/NV)


if __name__ == "__main__":
    for r in sys.argv[1:]:
        for k, v in difusas(r).items():
            print(repr(k), "->", v)


def poner_difusas(objetos, ruta_nif):
    """DENTRO de Blender: a cada malla de `objetos` (recién importada de `ruta_nif`) sin imagen le pone su difusa (el .png
    que modelo.py/ciudad.py dejan junto al .dds en <raíz>/textures/…). Devuelve cuántas puso. Solo hace algo en FO3/NV."""
    import os
    import re
    import bpy
    r = ruta_nif.replace("\\", "/")
    k = r.lower().rfind("/meshes/")
    if k < 0:
        return 0
    try:
        mapa = difusas(ruta_nif)
    except Exception as e:                                  # Skyrim (otra versión) u otro formato: no se toca
        return 0
    raiz, n = r[:k], 0
    for o in objetos:
        if o.type != "MESH":
            continue
        nom = o.name if o.name in ALFA else re.sub(r"\.\d{3}$", "", o.name)
        for m in o.data.materials:
            if m:
                m["_alfa_nif"] = int(ALFA.get(nom, False))    # la verdad del .nif (PyNifly marca casi todo como alfa)
        d = mapa.get(o.name) or mapa.get(re.sub(r"\.\d{3}$", "", o.name))
        if not d:
            continue
        png = os.path.join(raiz, *d.split("/"))[:-4] + ".png"
        if not os.path.exists(png):
            continue
        for m in o.data.materials:
            if not m or not m.use_nodes:
                continue
            if any(x.type == "TEX_IMAGE" and x.image for x in m.node_tree.nodes):
                continue
            tx = m.node_tree.nodes.new("ShaderNodeTexImage")
            tx.image = bpy.data.images.load(png, check_existing=True)
            n += 1
    return n
