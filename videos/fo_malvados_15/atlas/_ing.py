# -*- coding: utf-8 -*-
"""ingredientes SUELTOS de miniatura (§R85), 1920x1080 sin HUD → ../miniatura_ing/src/. `python _ing.py` escribe tomas_ing/*.json; `python _ing.py render` (en turno) saca los cuadros."""
import json, os, subprocess, sys
from PIL import Image
AQ = os.path.dirname(os.path.abspath(__file__)); RZ = os.path.abspath(os.path.join(AQ, "..", "..", "..")); D = os.path.join(AQ, "tomas_ing"); SRC = os.path.join(AQ, "..", "miniatura_ing", "src")
os.makedirs(D, exist_ok=True); os.makedirs(SRC, exist_ok=True)
T1 = json.load(open(os.path.join(AQ, "tomas", "T1.json"), encoding="utf-8")); T5 = json.load(open(os.path.join(AQ, "tomas", "T5.json"), encoding="utf-8"))
GR = "#8c8c8c"; g = os.path.join(D, "gris.jpg"); Image.new("RGB", (1024, 1024), GR).save(g, quality=95)
MF = "/videos/_kit_atlas3d/modelos_fo/"
FIG = [("jeannie_34", "jeannie", "habla", 148, 0), ("jeannie_frente", "jeannie", "quieto", 180, 0), ("boone_34", "boone", "quieto", 150, 0), ("boone_apunta_34", "boone", "apunta", 115, 0),
       ("lanius_34", "lanius", "quieto", 150, .10), ("lanius_frente", "lanius", "quieto", 180, .10)]
E_ = .02; H = 128 * E_                                                            # persona = 2.56 unidades
def base(**k):
    J = {x: T1[x] for x in ("sol", "near", "ambientacion", "modulos", "calidad", "tonemap")}; J.update(bloom=0, ancho=1920, alto=1080, de=0, fondo=GR, sobreSuelo=.04, desenfoque=[[0, 0], [99, 0]], anclas={}); J.update(k); return J
def main():
    c = [dict(tipo="mapa", textura="/videos/fo_malvados_15/atlas/tomas_ing/gris.jpg", segs=8, relieve=0, orla=0, falda=GR), dict(tipo="ambiente", cielo=dict(arriba=GR, abajo=GR, op=[[0, 1], [99, 1]]), niebla=dict(color=GR, densidad=[[0, .02], [99, .02]]))]
    for i, (n, m, a, gi, ex) in enumerate(FIG):
        t = 2 * i; c.append(dict(tipo="modelo", gltf=MF + f"vivo_{m}.glb", u=.5, v=.5, escala=E_, nivel=0, t0=t, t1=t + 1.9, op=[[t, 0], [t + .1, 1], [t + 1.8, 1], [t + 1.9, 0]], anims=[[t, a]], giro=gi, mancha=1.6, realceTex=.16, sombraSol=False, manchaNegra=True))
    cam = [dict(t=0, u=.5, v=.5, dist=5.6, incl=7, giro=0, fov=32, sobre=H * .5), dict(t=8, u=.5, v=.5, dist=5.6, incl=7, giro=0, fov=32, sobre=H * .5), dict(t=8.2, u=.5, v=.5, dist=6.6, incl=7, giro=0, fov=32, sobre=H * .56), dict(t=13, u=.5, v=.5, dist=6.6, incl=7, giro=0, fov=32, sobre=H * .56)]
    json.dump(base(a=13, capas=c, camara=cam), open(os.path.join(D, "figuras.json"), "w"))
    m = [dict(T1["capas"][0])]; k = lambda t, u, v, d, i, g: dict(t=t, u=u, v=v, dist=d, incl=i, giro=g, fov=35)
    json.dump(base(a=4, fondo=T1["fondo"], capas=m, camara=[k(0, .55, .52, 78, 34, -14), k(1, .55, .52, 78, 34, -14), k(1.5, .55, .5, 62, 26, 12), k(4, .55, .5, 62, 26, 12)]), open(os.path.join(D, "mapa.json"), "w"))
    b = [x for x in T1["capas"] if x.get("ancla") == "boone_b"][0]["anims"]; ap, di = b[1][0], b[2][0]
    l = [x for x in T5["capas"] if x.get("ancla") == "lanius"][0]["t0"]
    TR = [("figuras", [(2 * i + 1, f[0]) for i, f in enumerate(FIG)]), ("mapa", [(.5, "mapa_pip_a"), (3, "mapa_pip_b")]), ("T1", [(ap + .9, "dinky_boone_a"), (di - .25, "dinky_boone_b")]), ("T5", [(l - 1.2, "campamento_a"), (l - .5, "campamento_b"), (l + .1, "campamento_c")])]
    # el campamento del Legado al atardecer, SIN gente: la escena final de T5 con la cámara quieta en tres ángulos
    r = [x["t"] for x in T5["camara"]][-6]; K = min(T5["camara"], key=lambda x: abs(x["t"] - r)); C5 = dict(T5, capas=[x for x in T5["capas"] if "vivo_" not in str(x.get("gltf")) and x["tipo"] not in ("onda_aire", "susurro")], anclas={})
    C5["camara"] = [dict(t=round(r - .01 + d, 3), u=K["u"], v=K["v"], dist=di_, incl=i_, giro=g_, fov=38, sobre=.9) for d, di_, i_, g_ in ((-.4, 5.5, 11, -24), (0, 5.5, 11, -24), (.02, 5.5, 11, 14), (.4, 5.5, 11, 14), (.42, 8.5, 20, -10), (.9, 8.5, 20, -10))]; json.dump(C5, open(os.path.join(D, "campo.json"), "w"))
    TR = TR[:3] + [("campo", [(r - .2, "campamento_a"), (r + .2, "campamento_b"), (r + .7, "campamento_c")]), ("T5", [(l - 1.5, "presa_hoover")])]
    print([(a, [(round(t, 2), n) for t, n in q]) for a, q in TR])
    if "render" not in sys.argv: return
    for a, q in TR:
        j = os.path.join(AQ, "tomas" if a[0] == "T" else "tomas_ing", a + ".json"); tmp = os.path.join(D, "_" + a); os.makedirs(tmp, exist_ok=True)
        for f in os.listdir(tmp): os.remove(os.path.join(tmp, f))
        subprocess.run([sys.executable, "-X", "utf8", os.path.join(RZ, "nucleo", "atlas3d", "render.py"), j, tmp, "--cuadros", *[str(round(t, 2)) for t, _ in q]], check=True, cwd=RZ)
        fs = sorted(f for f in os.listdir(tmp) if f.endswith(".jpg")); print(a, fs)          # los nombres llevan el tiempo con ceros: orden alfabético = orden de tiempo
        for f, (_, n) in zip(fs, q): os.replace(os.path.join(tmp, f), os.path.join(SRC, n + ".jpg"))
main()
