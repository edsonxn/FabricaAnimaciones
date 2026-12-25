# -*- coding: utf-8 -*-
"""Hoja de comprobación de plantas, utilería, edificios y criaturas de las 5 paradas con la luz PRO de día [Gavilán 21-dic-2026].

  python videos/wow_oro_1_30/atlas/hoja_modelos.py suelos            hoja de los suelos (sin GPU)
  python videos/wow_oro_1_30/atlas/hoja_modelos.py <zona> [--seco]   dentro de turno.py: escena + cuadros + rótulos
Cada página = 15 modelos sobre el suelo de su zona, todos llevados al mismo tamaño (lado mayor). NO es una toma del video."""
import glob, json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
from sanos import fallas
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, "..", "..", "..")); P = os.path.join(A, "previews", "modelos")
WXD = os.path.join(R, "videos/_kit_atlas3d/wx"); WX = "/videos/_kit_atlas3d/wx/"; T = "tileset/"
Z = {  # zona: (suelo, patrones de GLB)
  "tuercespina": (T + "stranglethorn/stranglethorngrass", ["world/azeroth/stranglethorn/**", "world/wmo/azeroth/buildings/stranglethorn_bootybay/*_*", "world/wmo/azeroth/collidabledoodads/stranglethorn/**", "world/wmo/transports/transport_ship_pirate/*", "world/wmo/dungeon/md_pirateship/*", "world/generic/activedoodads/**", "world/generic/passivedoodads/barrel/*", "world/generic/passivedoodads/crate01/*", "world/azeroth/redridge/passivedoodads/rowboat/*"]),
  "pantano": (T + "swampofsorrows/swampsorrowsdirt02", ["world/azeroth/swamposorrow/**", "world/wmo/azeroth/collidabledoodads/swampofsorrows/**"]),
  "marjal": (T + "duskwallowmarsh/*dirt*", ["world/kalimdor/dustwallow/**", "world/wmo/kalimdor/collidabledoodads/dustwallowmarsh/**", "world/wmo/dungeon/md_mountaincave/md_junglecave_medium"]),
  "interior": (T + "aeriepeaks/aeriepeaksgrasshighlight", ["world/lordaeron/aeriepeaks/**", "world/wmo/lorderon/collidabledoodads/hinterlands/**", "world/generic/troll/**", "world/wmo/kalimdor/buildings/troll*/*", "world/wmo/azeroth/buildings/ziggurat/*", "world/generic/passivedoodads/waterfall/*", "world/azeroth/elwynn/passivedoodads/waterfall/*"]),
  "cuna": (T + "winterspringgrove/winterspringsnowsolid", ["world/kalimdor/winterspring/**", "world/wmo/kalimdor/buildings/goblinhut/*", "world/wmo/kalimdor/collidabledoodads/winterspring/**", "world/wmo/dungeon/md_mountaincave/md_icecave_medium"]),
  "hyjal": (T + "hyjal/hyjalgrassbase", ["world/kalimdor/hyjal/**", "world/wmo/kalimdor/collidabledoodads/hyjal/**"]),
  "vallefresno": (T + "ashenvale/ashenvalegrass", ["world/kalimdor/ashenvale/**", "world/wmo/kalimdor/buildings/nightelf*/*", "world/generic/nightelf/**"]),
  "baldios": (T + "barrens/barrensbasegrassgold", ["world/kalimdor/barrens/**", "world/wmo/kalimdor/buildings/tauren*/*"]),
  "mulgore": (T + "barrens/barrensbasegrass", ["world/kalimdor/mulgore/**", "world/wmo/kalimdor/collidabledoodads/mulgore/**", "world/generic/tauren/**", "world/azeroth/duskwood/passivedoodads/webs/*", "world/generic/human/passivedoodads/spideregg*/*", "world/kalimdor/stonetalon/passivedoodads/webbedtrees/*"]),
  "tanaris": (T + "tanaris/tanarissandbase01", ["world/kalimdor/tanaris/**", "world/wmo/kalimdor/buildings/tanarisshipyard/tanarisshipyard", "world/wmo/azeroth/buildings/oilplatform/oilplatformsmall"]),
  "estepas": (T + "burningstepps/burningsteppsash01", ["world/azeroth/burningsteppes/**", "world/wmo/transports/**"]),
  "inhospitas": (T + "thebadlands/badlandsdirt", ["world/khazmodan/badlands/**"]),
  "arathi": (T + "alteracmtns/alteracrockbase", ["world/lordaeron/arathi/**"]),
  "desolace": (T + "desolace/desolacedirt", ["world/kalimdor/desolace/**"]),
  "criaturas": (T + "barrens/barrensbasegrassgold", ["creatures/o1_*"])}
COL, FIL, CX, CY = 5, 3, 3.5, 3.3; DX, DY = 24.5, 16.0      # página de 5×3; páginas cada DX,DY unidades (4×4 por escena)


def hoja_de(r):
    from con_alfa import FOLLAJE, NO, alfa          # follaje: la copia con recorte
    b = os.path.basename(r); return alfa(r) if FOLLAJE.search(b) and not NO.search(b) else WX + r


def archivos(z):
    v = []
    for p in Z[z][1]:
        for f in sorted(glob.glob(os.path.join(WXD, p + (".glb" if not p.endswith("**") else "/*.glb")), recursive=True)):
            r = os.path.relpath(f, WXD).replace("\\", "/")
            if r not in v and 2000 < os.path.getsize(f) < 130e6 and "scenario" not in r:
                e = fallas(f)
                if e: print("SE SALTA", r, e[:2], flush=True)
                else: v.append(r)
    return v


def suelo(z):
    f = sorted(x for x in glob.glob(os.path.join(WXD, Z[z][0] + ".png")))[0]; t = Image.open(f).convert("RGB").resize((128, 128), Image.LANCZOS)
    im = Image.new("RGB", (4096, 2731)); [im.paste(t, (x, y)) for x in range(0, 4096, 128) for y in range(0, 2731, 128)]
    s = os.path.join(P, "_suelo_%s.jpg" % z); im.save(s, quality=90); return "/" + os.path.relpath(s, R).replace("\\", "/")


def pos(k):
    pag, i = divmod(k, COL * FIL); px, py = pag % 4, pag // 4
    x = 13 + px * DX + (i % COL - (COL - 1) / 2) * CX; y = 9 + py * DY + (i // COL - 1) * CY
    return x / 100, y / 66.7


def escena(z, v, n):
    cr = z == "criaturas"; L = [dict(tipo="mapa", textura=suelo(z), segs=4, falda="#3a2819")]
    for k, r in enumerate(v):
        u, w = pos(k)
        if cr: L.append(dict(tipo="modelo", gltf=WX + r, u=u, v=w, ancho=None, alto=1.9, giro=-90 + 25, anim="Stand", mancha=0, oculta="EyeGlow"))
        else: L.append(dict(tipo="arboles", medida="mayor", alto=2.7, semilla=k, modelos=[hoja_de(r)], puntos=[[u, w, 2.7, 30]]))
    if cr: [c.pop("ancho") for c in L[1:]]
    np_ = (len(v) - 1) // (COL * FIL) + 1; cam = []
    for p in range(np_):
        c = dict(u=(13 + p % 4 * DX) / 100, v=(9 + p // 4 * DY + .2) / 66.7, dist=17.5, incl=30, giro=0); cam += [dict(t=p, **c), dict(t=p + .6, **c)]
    L.append(dict(tipo="pro", muestras=24, brota=False, sol=[[0, [-40, 52, 30]]],
                  niebla=dict(densidad=.004, base=.2, alto=1.0, dia=.2, color="#d8d0b8", rayos=0, max=80), lente=dict(obturador=0, apertura=.4, foco=1.0, sol=.012),
                  bloom=dict(k=.2, umbral=.8, abre=.8), ao=.55, aoRadio=.5, color=dict(exposicion=1.0, contraste=1.04, sat=1.0, vineta=.05, grano=.004)))
    E = dict(estrella="hoja de comprobación", ancho=1920, alto=1080, fps=30, de=0, a=np_ + .5, modulos=["/nucleo/atlas3d/capas_pro.js"], fondo="#20242c", near=.2, far=600,
             desenfoque=0, sombra=dict(min=9), ambientacion=dict(sol=1.55, relleno=.62, solTinte=.10), camara=cam, capas=L)
    f = os.path.join(P, "%s%s.json" % (z, n or "")); json.dump(E, open(f, "w", encoding="utf-8"), indent=1); return f, np_


def rotula(d, z, n, v):
    F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 19)
    for f in glob.glob(os.path.join(d, "a3d_*.jpg")):
        p = int(round(float(os.path.basename(f)[:-4].split("_")[-1]))); im = Image.open(f).convert("RGB").resize((1920, 1080)); o = Image.new("RGB", (1920, 1080 + 100), "#111"); o.paste(im, (0, 0)); g = ImageDraw.Draw(o)
        for i, r in enumerate(v[p * 15:p * 15 + 15]): g.text((10 + (i % 5) * 382, 1086 + (i // 5) * 30), "%d %s" % (i + 1, os.path.basename(r)[:-4][:32]), font=F, fill="#fff")
        o.save(os.path.join(P, "%s%s_p%02d.jpg" % (z, n or "", p)), quality=88)


def suelos():
    F = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 13); fs = []
    for k in "stranglethorn swampofsorrows duskwallowmarsh aeriepeaks winterspringgrove hyjal ashenvale barrens".split(): fs += sorted(glob.glob(os.path.join(WXD, "tileset", k, "*.png")))
    c = 14; im = Image.new("RGB", (c * 136, (len(fs) // c + 1) * 152), "#111"); g = ImageDraw.Draw(im)
    for i, f in enumerate(fs):
        x, y = i % c * 136, i // c * 152; im.paste(Image.open(f).convert("RGB").resize((132, 132)), (x, y)); g.text((x, y + 134), os.path.basename(f)[:-4][-20:], font=F, fill="#fff")
    im.save(os.path.join(P, "suelos.jpg"), quality=88); print(len(fs), "suelos")


if __name__ == "__main__":
    os.makedirs(P, exist_ok=True); z = sys.argv[1]
    rp = os.path.join(A, "previews", "repaso.txt")                  # repaso de tomas corregidas dentro del mismo turno (mismo formato que tanda.txt; una sola pasada)
    if os.path.exists(rp) and "--seco" not in sys.argv:
        ls = [l.split() for l in open(rp, encoding="utf-8") if l.strip()]; os.replace(rp, rp[:-4] + "_hecho.txt")
        for l in ls: print("repaso", l[0], subprocess.run([sys.executable, os.path.join(A, "cuadros.py")] + l, env={**os.environ, "CUADROS": "--sola"}).returncode, flush=True)
    if z == "suelos": suelos(); sys.exit()
    V = archivos(z); print(z, len(V), "modelos", flush=True)
    K = 30 if z == "criaturas" else 240                      # 75 criaturas de golpe agotaron la memoria del servidor (24-dic)
    for n in range((len(V) - 1) // K + 1):
        v = V[n * K:n * K + K]; f, np_ = escena(z, v, n); d = os.path.join(P, "_" + z + str(n or ""))
        if "--seco" in sys.argv: print(f, np_, "páginas"); continue
        subprocess.run([sys.executable, os.path.join(R, "nucleo/atlas3d/render.py"), f, d, "--cuadros"] + [str(p + .3) for p in range(np_)], cwd=R, check=True)
        for x in glob.glob(os.path.join(d, "a3d_*.jpg")): os.replace(x, x.replace(".3.jpg", ".0.jpg").replace(".30.jpg", ".00.jpg"))
        rotula(d, z, n, v)
