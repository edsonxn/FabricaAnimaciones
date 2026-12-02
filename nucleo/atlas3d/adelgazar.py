# -*- coding: utf-8 -*-
"""Adelgaza un GLB de wow.export: deja solo las animaciones que se usan (2-dic-2026, kit ATLAS 3D).

Un personaje del pestaña Characters sale con ~400 animaciones (~100 MB); el navegador sin ventana carga cinco a la vez y se
queda sin memoria. Con 8-10 animaciones queda en ~5 MB. Reempaca el buffer con solo lo que siguen usando mallas, pieles,
imágenes y las animaciones elegidas.

  python nucleo/atlas3d/adelgazar.py <entrada.glb> <salida.glb> [Stand Walk Run ...]
Sin lista usa CONSERVAR. Compara por el nombre base («Walk (ID 4 variation 0)» → «Walk»), solo la variación 0.
"""
import json
import re
import struct
import sys

CONSERVAR = ["Stand", "Walk", "Run", "Attack1H", "Attack2H", "AttackUnarmed", "EmoteTalk", "EmoteTalkExclamation",
             "EmotePoint", "BattleRoar", "SpellCastDirected", "SpellCastOmni", "ReadySpellDirected", "ChannelCastDirected",
             "Ready1H", "EmoteSalute", "EmoteRoar", "Fly", "FlyStand", "Hover", "Death", "EmoteCheer", "EmoteNo"]


def leer(ruta):
    b = open(ruta, "rb").read()
    L = struct.unpack("<I", b[12:16])[0]
    j = json.loads(b[20:20 + L])
    o = 20 + L
    bl = struct.unpack("<I", b[o:o + 4])[0]
    return j, b[o + 8:o + 8 + bl]


def base(nombre):
    m = re.match(r"(.+?) \(ID \d+ variation (\d+)\)", nombre or "")
    return (m.group(1), int(m.group(2))) if m else (nombre or "", 0)


def adelgazar(ent, sal, conservar=CONSERVAR):
    j, binario = leer(ent)
    quiero = {c.lower() for c in conservar}
    anims = [a for a in j.get("animations", []) if base(a.get("name"))[0].lower() in quiero and base(a.get("name"))[1] == 0]
    j["animations"] = anims
    # accesores en uso
    usados = set()
    for m in j.get("meshes", []):
        for p in m["primitives"]:
            usados.update(p["attributes"].values())
            if "indices" in p: usados.add(p["indices"])
            for t in p.get("targets", []): usados.update(t.values())
    for s in j.get("skins", []):
        if "inverseBindMatrices" in s: usados.add(s["inverseBindMatrices"])
    for a in anims:
        for sm in a["samplers"]: usados.update([sm["input"], sm["output"]])
    acc_viejo = j["accessors"]
    mapa_acc, nuevos_acc = {}, []
    for i in sorted(usados):
        mapa_acc[i] = len(nuevos_acc); nuevos_acc.append(acc_viejo[i])
    # bufferViews en uso (accesores + imágenes)
    vistas = {a["bufferView"] for a in nuevos_acc if "bufferView" in a} | {im["bufferView"] for im in j.get("images", []) if "bufferView" in im}
    mapa_bv, nuevos_bv, trozos, pos = {}, [], [], 0
    for i in sorted(vistas):
        v = dict(j["bufferViews"][i]); o, n = v.get("byteOffset", 0), v["byteLength"]
        pad = (-pos) % 4
        if pad: trozos.append(b"\0" * pad); pos += pad
        trozos.append(binario[o:o + n]); v["byteOffset"] = pos; v["buffer"] = 0; pos += n
        mapa_bv[i] = len(nuevos_bv); nuevos_bv.append(v)
    for a in nuevos_acc:
        if "bufferView" in a: a["bufferView"] = mapa_bv[a["bufferView"]]
    for im in j.get("images", []):
        if "bufferView" in im: im["bufferView"] = mapa_bv[im["bufferView"]]
    for m in j.get("meshes", []):
        for p in m["primitives"]:
            p["attributes"] = {k: mapa_acc[v] for k, v in p["attributes"].items()}
            if "indices" in p: p["indices"] = mapa_acc[p["indices"]]
            if "targets" in p: p["targets"] = [{k: mapa_acc[v] for k, v in t.items()} for t in p["targets"]]
    for s in j.get("skins", []):
        if "inverseBindMatrices" in s: s["inverseBindMatrices"] = mapa_acc[s["inverseBindMatrices"]]
    for a in anims:
        for sm in a["samplers"]: sm["input"] = mapa_acc[sm["input"]]; sm["output"] = mapa_acc[sm["output"]]
    j["accessors"], j["bufferViews"] = nuevos_acc, nuevos_bv
    cuerpo = b"".join(trozos); cuerpo += b"\0" * ((-len(cuerpo)) % 4)
    j["buffers"] = [{"byteLength": len(cuerpo)}]
    js = json.dumps(j, separators=(",", ":")).encode(); js += b" " * ((-len(js)) % 4)
    total = 12 + 8 + len(js) + 8 + len(cuerpo)
    with open(sal, "wb") as f:
        f.write(struct.pack("<III", 0x46546C67, 2, total))
        f.write(struct.pack("<II", len(js), 0x4E4F534A)); f.write(js)
        f.write(struct.pack("<II", len(cuerpo), 0x004E4942)); f.write(cuerpo)
    print(f"{ent} -> {sal}: {len(anims)} animaciones ({', '.join(base(a['name'])[0] for a in anims)}), {total / 1e6:.1f} MB")


if __name__ == "__main__":
    adelgazar(sys.argv[1], sys.argv[2], sys.argv[3:] or CONSERVAR)
