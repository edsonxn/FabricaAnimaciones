# -*- coding: utf-8 -*-
"""CATÁLOGO de lo extraído, EN GRANDE: cada personaje en cada clip que usan las tomas (5 por cuadro, de frente y de 3/4) y cada objeto.
   dentro de turno.py:  python -X utf8 _catalogo.py  → previews/_camara/CAT_personajes.jpg · CAT_objetos.jpg"""
import glob, json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
A = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(A, "..", "..", "..")); D = os.path.join(A, "..", "previews", "_camara")
MF = os.path.join(RAIZ, "videos", "_kit_atlas3d", "modelos_fo"); solo = sys.argv[1:]
P, O = {}, {}
for f in sorted(glob.glob(os.path.join(A, "tomas", "T?.json"))):
    for c in json.load(open(f, encoding="utf-8"))["capas"]:
        if c["tipo"] != "modelo" or not c.get("gltf"): continue
        n = os.path.basename(c["gltf"])[:-4]
        if n.startswith("vivo_"): P.setdefault(n, []).extend(a[1] for a in c.get("anims", []) if a[1] not in P.get(n, []))
        elif not n.startswith("sec_"): O[n] = 1
falta = [n for n in [*P, *O] if not os.path.exists(os.path.join(MF, n + ".glb"))]; print("FALTAN:", falta)
def hoja(nombre, items, alto, paso):
    items = [i for i in items if i[0] not in falta and (not solo or any(s in i[0] for s in solo))]
    if not items: return
    capas = [dict(tipo="mapa", textura="/videos/fo_secretos_15/atlas/mapas/mojave_pip.jpg", segs=8, relieve=0, orla=0)]; ts = []; et = []
    for k, (n, clip) in enumerate(items):
        q, r = divmod(k, 5); t0 = q * 4.0; u = .5 + (r - 2) * paso / 100
        capas.append(dict(tipo="modelo", gltf=f"/videos/_kit_atlas3d/modelos_fo/{n}.glb", u=round(u, 5), v=.5, alto=alto, nivel=0, t0=t0, t1=t0 + 3.95, op=[[t0, 1], [t0 + 3.95, 1]], mancha=False,
                          giro=[[t0, 180], [t0 + 1.9, 180], [t0 + 1.95, 235]], vuelve="catálogo", **({"anims": [[t0, clip]]} if clip else {})))
        if r == 0: ts += [t0 + .9, t0 + 2.9]; et.append([])
        et[-1].append(f"{n.replace('vivo_', '')} {clip or ''}")
    fin = ts[-1] + 2; E = dict(capas=capas, camara=[dict(t=0, u=.5, v=.5, dist=paso * 5.6, incl=8, giro=0, sobre=alto * .5, fov=30), dict(t=fin, u=.5, v=.5, dist=paso * 5.6, incl=8, giro=0, sobre=alto * .5, fov=30)],
                             sol=[3, 6, 5], ancho=1920, alto=1080, de=0, a=fin, fondo="#3a4038", ambientacion=True, near=.02, desenfoque=0, sobreSuelo=.04)
    j = os.path.join(D, nombre + ".json"); json.dump(E, open(j, "w")); dst = os.path.join(D, nombre); os.makedirs(dst, exist_ok=True)
    for f in glob.glob(os.path.join(dst, "*.jpg")): os.remove(f)
    subprocess.run([sys.executable, "-X", "utf8", os.path.join(RAIZ, "nucleo", "atlas3d", "render.py"), j, dst, "--cuadros", *map(str, ts)], cwd=RAIZ, check=True)
    fs = sorted(glob.glob(os.path.join(dst, "*.jpg")), key=lambda f: float(f.rsplit("_", 1)[1][:-4])); W, H = 960, 400; fu = ImageFont.truetype("arialbd.ttf", 17)
    im = Image.new("RGB", (W * 2, H * ((len(fs) + 1) // 2)))
    for i, f in enumerate(fs):
        x = Image.open(f).convert("RGB").crop((0, 140, 1920, 940)).resize((W, H)); d = ImageDraw.Draw(x)
        for r, e in enumerate(et[i // 2]): d.text((r * W // 5 + 6, 2 + 18 * (r % 2)), e, fill="yellow", font=fu, stroke_width=2, stroke_fill="black")
        im.paste(x, (i % 2 * W, i // 2 * H))
    im.save(os.path.join(D, nombre + ".jpg"), quality=85); print(nombre, len(items))
hoja("CAT_personajes", [(n, c) for n, cs in P.items() for c in (cs or [None])], 2.0, 1.75)
hoja("CAT_objetos", [(n, None) for n in O], 1.2, 1.9)
