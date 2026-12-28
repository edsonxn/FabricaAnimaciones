# -*- coding: utf-8 -*-
"""Kit Atlas · MINECRAFT (13-dic-2026): saca del juego instalado lo que usa el motor voxel.
  python nucleo/atlas3d/minecraft/extraer.py            → videos/_kit_atlas3d/modelos_mc/  (NO va a git: es del juego)
Del client.jar (Java 1.21.10, el más nuevo instalado: la carpeta versions/26.1.1 está vacía; el jar vanilla está en
libraries/v1/objects/<hash>/client.jar y también dentro de «OptiFine 1.21.10.jar»):
  textures/{block,item,entity,particle,map,gui,font,environment,colormap}  ·  models/{block,item}  ·  font/*.json  ·  lang/
Del índice de assets (assets/indexes/27.json + assets/objects/<hash>): sonidos y música oficiales (.ogg).
"""
import glob
import json
import os
import shutil
import sys
import zipfile

MC = os.path.expandvars(r"%APPDATA%/.minecraft")
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SAL = os.path.join(RAIZ, "videos", "_kit_atlas3d", "modelos_mc")
CARPETAS = ("textures/block/", "textures/item/", "textures/entity/", "textures/particle/", "textures/map/", "textures/gui/",
            "textures/font/", "textures/painting/", "textures/environment/", "textures/colormap/", "textures/misc/", "models/block/", "models/item/",
            "font/", "blockstates/")
SONIDOS = ("mob/creeper/", "random/explode", "random/fuse", "mob/pig/", "mob/villager/", "mob/cow/", "mob/sheep/", "mob/chicken/",
           "random/pop", "random/levelup", "random/orb", "ui/toast/", "block/grass/", "dig/grass", "dig/stone", "dig/wood",
           "dig/gravel", "step/grass", "step/stone", "step/wood", "ambient/weather/", "ambient/cave/", "block/campfire/",
           "music/game/", "music/menu/", "random/click", "item/book/", "block/wood/", "fire/", "liquid/water", "random/break",
           "entity/generic/explode", "mob/zombie/", "block/note_block/", "ui/button/", "random/bow", "block/stone/",
           "block/gravel/", "entity/player/", "random/successful_hit", "mob/cat/",
           "mob/wolf/", "portal/", "liquid/lava", "step/sand", "dig/sand", "step/gravel", "mob/squid/", "block/sand/",   # mc_farlands 19-dic
           # mc_mobs_secretos 27-dic: los 13 mobs de la lista (rutas mob/ y entity/ según el índice del juego)
           "mob/phantom/", "mob/ghast/", "mob/parrot/", "mob/rabbit/", "mob/ravager/", "mob/evocation_illager/", "mob/pillager/",
           "mob/illusion_illager/", "mob/irongolem/", "mob/endermen/", "mob/warden/", "mob/axolotl/", "mob/strider/", "mob/creaking/",
           "mob/zombie_villager/", "mob/zombiepig/", "entity/")


def jar():
    for j in sorted(glob.glob(os.path.join(MC, "libraries", "v1", "objects", "*", "client.jar"))):
        z = zipfile.ZipFile(j)
        v = json.loads(z.read("version.json"))
        if v["id"] == "1.21.10":
            return z, v["id"]
    raise SystemExit("no encuentro el client.jar 1.21.10")


def main():
    z, ver = jar()
    n = 0
    for nombre in z.namelist():
        if not nombre.startswith("assets/minecraft/"):
            continue
        rel = nombre[len("assets/minecraft/"):]
        if rel.startswith(CARPETAS) or rel in ("lang/en_us.json",):
            d = os.path.join(SAL, rel)
            if not os.path.exists(d):
                os.makedirs(os.path.dirname(d), exist_ok=True)
                open(d, "wb").write(z.read(nombre))
            n += 1
    print(f"jar {ver}: {n} archivos")
    idx = json.load(open(os.path.join(MC, "assets", "indexes", "27.json"), encoding="utf-8"))["objects"]
    m = 0
    for k, o in idx.items():
        if k == "minecraft/lang/es_mx.json" or k == "minecraft/lang/es_es.json" or (
                k.startswith("minecraft/sounds/") and k[len("minecraft/sounds/"):].startswith(SONIDOS)):
            src = os.path.join(MC, "assets", "objects", o["hash"][:2], o["hash"])
            d = os.path.join(SAL, k[len("minecraft/"):])
            if os.path.exists(src) and not os.path.exists(d):
                os.makedirs(os.path.dirname(d), exist_ok=True)
                shutil.copyfile(src, d)
            m += 1
    print(f"assets: {m} sonidos/idiomas → {SAL}")
    json.dump(dict(version=ver, fuente="client.jar + assets/indexes/27.json"), open(os.path.join(SAL, "version.json"), "w"))


if __name__ == "__main__":
    sys.exit(main())
