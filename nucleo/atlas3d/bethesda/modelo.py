# -*- coding: utf-8 -*-
"""Modelo 3D de Skyrim SE / Fallout New Vegas → .glb con texturas para el Kit Atlas (13-dic-2026, estilo_atlas3d §8.17).
Equivalente a wow.export para los juegos de Bethesda:
  (1) saca los .nif de los .bsa del juego (bsa.py, propio)  →  videos/_kit_atlas3d/bethesda_crudo/<juego>/meshes/…
  (2) lee qué .dds pide cada .nif, los saca y los pasa a PNG (Pillow decodifica BC1-BC7; tope 1024 px)
  (3) Blender 4.2 sin ventana + PyNifly v19.4 → .glb (nif_a_glb_blender.py)  →  videos/_kit_atlas3d/modelos_tes|fo/<nombre>.glb

  python -I nucleo/atlas3d/bethesda/modelo.py tes <nombre> meshes/architecture/whiterun/wrcastlemainbuilding01.nif
  python -I nucleo/atlas3d/bethesda/modelo.py fo  <nombre> meshes/architecture/strip/lucky38.nif "otra.nif@x,y,z,giro"
  python -I nucleo/atlas3d/bethesda/modelo.py tes busca "*dragonsreach*"        → rutas dentro de los .bsa del juego
Todo lo extraído es material del juego: NUNCA a git (.gitignore). Se corre con -I (datos no confiables).
"""
import io
import os
import re
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(AQUI)))
sys.path.insert(0, AQUI)
import bsa  # noqa: E402

BLENDER = r"C:/Program Files/Blender Foundation/Blender 4.2/blender.exe"
PYNIFLY = r"C:/Herramientas/pynifly_v19.4"
KIT = os.path.join(RAIZ, "videos", "_kit_atlas3d")
SK = "D:/SteamLibrary/steamapps/common/Skyrim Special Edition/Data/"
NV = "C:/Program Files (x86)/Steam/steamapps/common/Fallout New Vegas/Data/"
JUEGOS = {
    "tes": dict(carpeta="modelos_tes", mallas=[SK + "Skyrim - Meshes0.bsa", SK + "Skyrim - Meshes1.bsa"],
                texturas=[SK + f"Skyrim - Textures{i}.bsa" for i in range(9)]),
    "fo": dict(carpeta="modelos_fo", mallas=[NV + "Fallout - Meshes.bsa", NV + "Update.bsa"],
               texturas=[NV + "Fallout - Textures.bsa", NV + "Fallout - Textures2.bsa", NV + "Update.bsa"]),
}
# DLC de NV (15-dic-2026, fo_lugares_perturbadores): Dead Money (Sierra Madre), Honest Hearts (Zion), Old World Blues (Big MT),
# Lonesome Road (Divisoria) y packs traen mallas Y texturas en su «- Main.bsa»; van al final (el último gana si se repite ruta).
_DLC_NV = [NV + f"{d} - Main.bsa" for d in ("DeadMoney", "HonestHearts", "OldWorldBlues", "LonesomeRoad", "GunRunnersArsenal",
                                            "CaravanPack", "ClassicPack", "MercenaryPack", "TribalPack")]
JUEGOS["fo"]["mallas"] += _DLC_NV
JUEGOS["fo"]["texturas"] += _DLC_NV
TOPE = 1024
RE_TEX = re.compile(rb"[A-Za-z0-9_ \\/.\-]{4,}?\.dds", re.I)


def _abre(lista):
    return bsa.abrir([r for r in lista if os.path.exists(r)])


def texturas_de(nif_bytes):
    out = []
    for m in RE_TEX.findall(nif_bytes):
        t = m.decode("cp1252").replace("\\", "/").lower().lstrip("/")
        t = t[t.find("textures/"):] if "textures/" in t else "textures/" + t
        if t not in out:
            out.append(t)
    return out


def a_png(dds_bytes, destino):
    from PIL import Image
    im = Image.open(io.BytesIO(dds_bytes))
    im.load()
    im = im.convert("RGBA")
    if max(im.size) > TOPE:
        k = TOPE / max(im.size)
        im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)
    if im.getextrema()[3][0] == 255:
        im = im.convert("RGB")
    im.save(destino)


def preparar(juego, nifs, estricto=True):
    J = JUEGOS[juego]
    crudo = os.path.join(KIT, "bethesda_crudo", juego)
    mallas, tex = _abre(J["mallas"]), _abre(J["texturas"])
    rutas, faltan = [], []
    for item in nifs:
        r, pos = (item.split("@") + [None])[:2]
        r = r.lower().replace("\\", "/")
        b = bsa.buscar(mallas, r)
        if not b:
            if estricto:
                raise SystemExit(f"no está en los .bsa: {r}")
            faltan.append(r)
            continue
        p = b.saca(r, crudo)
        for t in texturas_de(open(p, "rb").read()):
            png = os.path.join(crudo, *t.split("/"))[:-4] + ".png"
            if os.path.exists(png):
                continue
            bt = bsa.buscar(tex, t)
            if not bt:
                faltan.append(t)
                continue
            os.makedirs(os.path.dirname(png), exist_ok=True)
            try:
                a_png(bt.lee(t), png)
            except Exception as e:      # noqa: BLE001
                faltan.append(f"{t} ({e})")
        rutas.append(p + ("@" + pos if pos else ""))
    return rutas, faltan


def main(a):
    juego, nombre = a[0], a[1]
    if nombre == "busca":
        for b in _abre(JUEGOS[juego]["mallas"]):
            for r in b.lista(a[2]):
                print(r)
        return
    rutas, faltan = preparar(juego, a[2:])
    if faltan:
        print("texturas que no salieron:", *faltan, sep="\n  ")
    salida = os.path.join(KIT, JUEGOS[juego]["carpeta"], nombre + ".glb")
    r = subprocess.run([BLENDER, "-b", "--factory-startup", "--python", os.path.join(AQUI, "nif_a_glb_blender.py"), "--",
                        PYNIFLY, salida, *rutas], capture_output=True, text=True, encoding="utf-8", errors="replace")
    lineas = [l for l in r.stdout.splitlines() if l.startswith(("NIF", "MALLAS", "GLB", "MAT", "Traceback"))]
    print("\n".join(lineas[-30:]))
    if not os.path.exists(salida) or r.returncode:
        print(r.stdout[-3000:], r.stderr[-3000:])
        raise SystemExit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
