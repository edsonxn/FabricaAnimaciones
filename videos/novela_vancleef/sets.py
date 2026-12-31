# -*- coding: utf-8 -*-
"""python sets.py → set/camarote.glb (camarote real de Minas de la Muerte + muebles, una malla por material), set/puerta_{i,d}.glb y set/dado.glb
Coordenadas propias: x = x_wmo + 167, y = y_wmo - 9, z = z_wmo - 76 (yardas). Popa (ropero) en z = -6.6; puerta a cubierta en z = +6.7; el piso sube 4° hacia la proa."""
import io, os, sys, numpy as np
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(A, "../.."); sys.path[:0] = [os.path.join(R, "nucleo/atlas3d"), os.path.join(R, "videos/novela_ermitano")]
import viste; from arma_set import Set
WX = os.path.join(R, "videos/_kit_atlas3d/wx"); P = "world/generic/human/passivedoodads/"; CAP = os.path.join(A, "exp/crudo/cap.glb")
ROP = dict(x=.6, z=-6.18, giro=-90, esc=.95)      # el frente del ropero es +x: con -90° mira a +z (a la puerta del camarote)
piso = lambda z: max(.21, .67 + (z - .04) * .0774)      # medido en la malla del piso
def camarote(roto=False):
    """roto = después de la pelea (papi): sillas volcadas, tapete corrido, cajas reventadas, la mesa sigue en pie con los dos platos"""
    s = Set(); v = viste.Viste(s, WX); v.pon(CAP, 167, -9, -76, oculta=None)
    y0 = piso(ROP["z"] + .25) - .02; ROP["y"] = y0
    # ropero sin puertas: los triángulos del frente con uv de tablón se van a puerta_i / puerta_d
    V, N, U, I, m = viste.piezas(os.path.join(WX, P + "wardrobe/duskwoodwardrobe01.glb"), None)[0]; T = I.reshape(-1, 3); fuera = np.array([set(t.tolist()) <= {147, 148, 149, 150, 151, 152} for t in T]); assert fuera.sum() == 4
    viste._C[("ropero_abierto", "housesmoke")] = [(V, N, U, T[~fuera].ravel().astype(np.uint32), m)]; v.ruta = (lambda f: lambda g: g if g == "ropero_abierto" else f(g))(v.ruta)
    TR = (.92, .80, .70)      # la madera del ropero viene verdosa: se lleva hacia la del barco
    v.pon("ropero_abierto", ROP["x"], y0, ROP["z"], ROP["giro"], ROP["esc"], tinte=TR)
    loc = lambda x, y, z: (ROP["x"] - z * ROP["esc"], y0 + y * ROP["esc"], ROP["z"] + x * ROP["esc"])      # del ropero (x frente) al set
    for g, x, z, y, gi, e in (("clothing/hangingcloakblue", -.05, -.5, 1.25, 8, .95), ("clothing/hangingshirtbrown", -.12, -.1, 1.75, -4, .9), ("clothing/hangingcloakblue", -.02, .5, 1.22, -12, .97), ("clothing/hangingshirtbrown", .18, .6, 1.7, 80, .8), ("clothing/hangingshirtbrown", .2, -.6, 1.72, 97, .8)): v.pon(P + g, *loc(x, y, z), ROP["giro"] + gi, e, tinte=(.62, .5, .46))
    # la barra de donde cuelga la ropa y la cena de dos
    en = lambda g, x, z, giro=0, esc=1, **k: v.sobre(P + g, x, z, k.pop("desde", 3.2), giro, esc, **k)
    v.pon(P + "rugs/stormwindrug02", *((.9, .745, -.1, 68) if roto else (.4, .712, .3, 90)), 1.7, tinte=(.62, .42, .36), incl=(0, -4.4)); MX, MZ = 3.6, -1.9
    en("tables/inntabletiny", MX, MZ, 8, .86); SI = P + "chairs/generalchairloend01"      # el respaldo del modelo está en -x: la silla mira hacia +x (27-dic: estaban al revés, el respaldo quedaba entre Edwin y la mesa)
    if roto: v.pon(SI, 1.55, piso(-2.9), -2.9, 40, .92, incl=(0, 88), apoya=True); v.pon(SI, 4.85, piso(-.55), -.55, 200, .92, incl=(82, 0), apoya=True)
    else: v.sobre(SI, 2.60, MZ - .12, 3.2, -8, .92); v.pon(SI, 4.36, piso(MZ + .12) + .005, MZ + .12, 172, .92, apoya=True)      # metida bajo la mesa: por detrás queda paso
    en("mugs/mug02", MX + .38, MZ - .55, 200, .62)
    en("desks/fancydesk01", 5.2, 2.7, 180, .85); en("footlockers/duskwoodfootlocker01", -4.3, .9, 90, 1.1); en("beds/bunkbed01", -5.0, 3.6, 90, .8)
    en("crates/replacecrate01", -2.5, -5.9, 12, .75); en("crates/stormwindcrate01", 3.6, -6.0, -14, .7); en("deadminepowderkeg/" + os.listdir(os.path.join(WX, P + "deadminepowderkeg"))[0][:-4], -2.05, -5.35, 40, .8)
    # (27-dic: el ancla salía sin textura, un poste azul detrás de Edwin; fuera también del glb)
    # en("anchor/" + os.listdir(os.path.join(WX, P + "anchor"))[0][:-4], 5.6, 5.4, 60, .5)
    v.cierra()
    # faroles aparte: el motor los busca por nombre para ponerles llama y luz
    ym = v.encima(MX + .05, MZ - .02, 3.2); s.pon(P + "lanterns/generallantern01.glb", MX + .02, ym, MZ - .02, 25, .42, nombre="farol_mesa"); s.pon(P + "lanterns/generallantern01.glb", -2.5, v.encima(-2.5, -5.9, 3.5), -5.9, 70, .5, nombre="farol_caja")
    
    if roto:
        for k, (x, z, g, i, e) in enumerate(((-1.6, .9, 20, (0, 0), .55), (-1.1, 1.5, 70, (0, 64), .5), (2.0, 1.2, 130, (0, 0), .45), (-2.3, 2.2, 200, (70, 0), .5))): v.pon(P + "crates/replacecrate02" if os.path.exists(os.path.join(WX, P + "crates/replacecrate02.glb")) else P + "crates/replacecrate01", x, piso(z) - .01, z, g, e, incl=i, apoya=True)
    s.guarda(os.path.join(A, f"set/camarote{'_roto' if roto else ''}.glb")); __import__("tirador").quita(os.path.join(A, f"set/camarote{'_roto' if roto else ''}.glb")); return m, V, U
def puertas(m, V, U):
    """hoja con grueso; origen en la bisagra de abajo, y = eje de la bisagra, +x = frente, z hacia la orilla libre (izquierda del ropero = +z)"""
    im = Image.open(io.BytesIO(m[0])).convert("RGB"); G = .055; HUECO = .042
    im = Image.fromarray(np.clip(np.asarray(im, float) * (.92, .80, .70), 0, 255).astype(np.uint8))
    for nom, abajo, arriba in (("i", (149, 147), (148, 150)), ("d", (151, 147), (152, 150))):
        b, l = V[abajo[0]], V[abajo[1]]; B, L = V[arriba[0]], V[arriba[1]]; q = np.array([b, l, B, L]); uv = np.array([U[abajo[0]], U[abajo[1]], U[arriba[0]], U[arriba[1]]])
        sg = np.sign(l[2] - b[2]); an = abs(l[2] - b[2]); q[1, 2] -= sg * HUECO; q[3, 2] -= sg * HUECO; k = HUECO / an; uv[1] += (uv[0] - uv[1]) * k; uv[3] += (uv[2] - uv[3]) * k; o = q[0].copy(); q -= o
        F = q; D = q - [G, 0, 0]; Pn, Nn, Un, In = [], [], [], []
        def cara(p, u, n):
            i = len(Pn); Pn.extend(p); Un.extend(u); Nn.extend([n] * 4); t = [[0, 1, 2], [1, 3, 2]]
            if np.dot(np.cross(np.subtract(p[1], p[0]), np.subtract(p[2], p[0])), n) < 0: t = [x[::-1] for x in t]
            In.extend([[i + y for y in x] for x in t])
        cara(F, uv, [1, 0, 0]); cara(D, uv, [-1, 0, 0]); w = uv[0] + (uv[1] - uv[0]) * .08
        for a, c, n in ((1, 3, [0, 0, float(sg)]), (0, 2, [0, 0, float(-sg)]), (0, 1, [0, -1, 0]), (2, 3, [0, 1, 0])): cara([F[a], D[a], F[c], D[c]], [uv[a], uv[a] + (uv[0] - uv[1]) * (.08 if a % 2 else -.08), uv[c], uv[c] + (uv[0] - uv[1]) * (.08 if a % 2 else -.08)], n)
        s = Set(); i = s.textura(im, "tablon_ropero"); s.J["materials"][i]["doubleSided"] = True; s.malla(Pn, Nn, Un, In, i, "puerta_" + nom); s.guarda(os.path.join(A, f"set/puerta_{nom}.glb"))
        e = ROP["esc"]; print("puerta", nom, "bisagra en el set:", [round(float(x), 3) for x in (ROP["x"] - o[2] * e, ROP["y"] + o[1] * e, ROP["z"] + o[0] * e)], "ancho", round((an - HUECO) * e, 3), "alto", round(float(B[1] - b[1]) * e, 2))
if __name__ == "__main__":
    camarote(True); viste._C.clear(); puertas(*camarote()); print("ropero", ROP, "piso interior", round(ROP["y"] + .63 * ROP["esc"], 3))
