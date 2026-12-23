# -*- coding: utf-8 -*-
"""Los tres escenarios de la novela, en yardas: python sets.py [choza plaza alcaldia] → set/<n>.glb. Suelos: choza 3.95 · plaza 0 · alcaldía 0.8 (estrado 2.5)."""
import os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from arma_set import Set, A, WX
B = "world/wmo/azeroth/buildings/"; H = "world/generic/human/passivedoodads/"; P = "world/generic/passivedoodads/"; D = "world/azeroth/duskwood/passivedoodads/"
rng = np.random.default_rng(7); T = os.path.join(WX, "tileset")
def tierra(oscuro=.62, mezcla="ashenvale/ashenvalegrass.png", k=.35, camino=None, lado=2048, rep=7):
    """textura única para un suelo: tierra del Ocaso con pasto muerto a manchas (y camino pisado si se pide)"""
    a = Image.open(f"{T}/duskwood/duskwooddirt.png").convert("RGB"); b = Image.open(f"{T}/{mezcla}").convert("RGB"); m = lado // rep
    def teja(i): i = i.resize((m, m), Image.LANCZOS); o = Image.new("RGB", (lado, lado)); [o.paste(i, (x * m, y * m)) for x in range(rep + 1) for y in range(rep + 1)]; return np.asarray(o, float)
    n = np.asarray(Image.fromarray((rng.random((22, 22)) * 255).astype(np.uint8)).resize((lado, lado), Image.BICUBIC), float) / 255; w = np.clip((n - .5) * 3 + .5, 0, 1) * k * 2
    if camino is not None: w = w * (1 - camino)
    w = np.clip(w, 0, 1)[..., None]; g = teja(b); g = g.mean(-1, keepdims=True) * .55 + g * .45
    o = (teja(a) * (1 - w) + g * w) * oscuro
    if camino is not None: o = o * (1 + .35 * camino[..., None])
    return Image.fromarray(np.clip(o, 0, 255).astype(np.uint8))
def aranazos():
    """rasguños en la madera: PNG con transparencia (lo pone toma.py en la pared del fondo)"""
    im = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = np.random.default_rng(3)
    for _ in range(11):
        x, y, a, l = r.uniform(170, 800), r.uniform(120, 560), r.uniform(-.35, .35), r.uniform(190, 420)
        for f in range(4):
            q = l * (1 - .13 * abs(f - 1.4)); p = [(x + f * 27 + np.sin(a) * q * s + 5 * np.sin(7 * s + f), y + np.cos(a) * q * s) for s in np.linspace(0, 1, 16)]
            for i in range(15): g = 9 * np.sin(np.pi * (i + .7) / 16) + 1.5; d.line([(p[i][0] + 3, p[i][1] + 2), (p[i + 1][0] + 3, p[i + 1][1] + 2)], fill=(196, 160, 112, 150), width=int(g)); d.line([p[i], p[i + 1]], fill=(14, 7, 4, 245), width=int(g))
    im.filter(ImageFilter.GaussianBlur(.8)).save("set/aranazos.png")
def arbol(s, x, z, y, e, g, cual="trees/duskwoodtree06"): s.pon(D + cual + ".glb", x, y, z, g, e)

def choza(noche=False, dos=False):
    s = Set(); F = 3.95; r = lambda X, Z: np.hypot(X, Z)
    alt = lambda X, Z: 3.42 - 7.5 * np.clip((r(X, Z) - 15) / 34, 0, 1) ** 1.3 + (np.sin(X * .31 + 1) * np.cos(Z * .27) * .5 + np.sin(X * .83) * np.sin(Z * .71 + 2) * .16) * np.clip((r(X, Z) - 10) / 8, 0, 1)
    v = np.linspace(-60, 60, 2048); X, Z = np.meshgrid(v, v); cam = np.clip(1.25 - np.abs(X + 1.5 - 3.2 * np.sin((Z - 7) * .09)) / 1.7, 0, 1) * (Z > 5)
    s.suelo(alt, -60, 60, -60, 60, 1.5, s.textura(tierra(camino=cam), "tierra"), None)
    s.pon(B + "redridge_human_farm/redridge_human_farm.glb", 0, 0, 0, oculta="exterior|housesmoke"); s.pon(B + "ocaso_glb/duskwood_human_farm_set0.glb", 0, 0, 0)
    # — mesa de las visitas, frente al fuego
    M = (1.2, -1.2); a = 1.13
    s.pon(H + "tables/inntablesmall.glb", M[0], F, M[1], 8)
    s.pon(H + "chairs/generalmedchair01.glb", M[0] + 2.35, F, M[1] + .1, 180, nombre="silla_eliza")
    s.pon(H + "chairs/generalchairloend01.glb", M[0] - 2.2, F, M[1] + .2, -12, nombre="silla_visita")
    s.pon(H + "flowers/flowersbunch03.glb", M[0] + .72, F + a, M[1] + .1, 30, .8, (0, 0)); s.pon(H + "mugs/mug01.glb", M[0] - .7, F + a, M[1] + .45, 120, .8); s.pon(H + "mugs/mug02.glb", M[0] + .5, F + a, M[1] - .6, 20, .8)
    s.pon(P + "lights/candle01.glb", M[0] - .15, F + a, M[1] - .1, 40, .8, nombre="vela_mesa")
    if dos: s.pon(H + "bottles/bottle01.glb", M[0] + .28, F + a, M[1] + .35, 30, .75, nombre="licor")
    # — rincón de costura (poniente)
    s.pon(H + f"tables/{'bloodytable2' if noche else 'duskwoodtable01'}.glb", -4.0 if noche else -4.1, F, 2.6 if noche else 3.0, 0 if noche else 4, nombre="mesa_costura")
    a = s.textura("set/aranazos.png", "aranazos", alfa=True); x0, x1, y0, y1, zz = 3.15, 4.2, F + 1.3, F + 2.45, -5.56; s.malla([[x0, y0, zz], [x1, y0, zz], [x1, y1, zz], [x0, y1, zz]], [[0, 0, 1]] * 4, [[0, 1], [1, 1], [1, 0], [0, 0]], [[0, 1, 2], [0, 2, 3]], a, "aranazos")
    for i, (n, x, z, g) in enumerate(() if noche else (("clothboltwhite", -4.2, 3.2, 70), ("clothboltgreen", -4.5, 4.2, 95))): s.pon(H + f"cloth/{n}.glb", x, F + 1.34 + (.08 if "bolt" in n else 0), z, g, incl=(0, 90) if n.startswith("clothbolt") else (0, 0))
    if noche: s.pon(H + "tables/inntabletiny.glb", -3.6, F, -.35, 10); s.pon(P + "lights/candle02.glb", -3.7, F + 1.12, -.3, 0, .8, nombre="vela_costura"); s.pon(H + "cloth/clothspoolredlow.glb", -3.25, F + 1.12, -.1, 0); s.pon(H + "cloth/clothspoolblue.glb", -3.4, F + 1.12, -.75, 0); s.pon(H + "bottles/bottle01.glb", -4.0, F + 1.12, -.7, 0, .8)
    else: s.pon(P + "lights/candle02.glb", -4.6, F + 1.34, 1.65, 0, .8, nombre="vela_costura"); s.pon(H + "food&utensils/kitchenknife.glb", -3.5, F + 1.34, 3.3, 60, .7)
    # — muros
    s.pon(H + "bookshelves/duskwoodbookshelf02.glb", -5.3, F, -2.9, 0, (.9, .9, .85)); s.pon(H + "wardrobe/duskwoodwardrobe01.glb", 5.6, F, 3.6, 180, .95)
    s.pon(H + "vials/vialsbottles.glb", 5.0, F + .47, -3.0, 0, .8); s.pon(H + "footlockers/duskwoodfootlocker01.glb", 5.0, F, -2.9, 0, 1)
    s.pon(H + "firewood/firewoodpile01.glb", 1.15, F + .42, -6.5, 90, .62, nombre="lena"); s.pon(H + "rugs/generalbearskinrug01.glb", 1.2, F + .02, -3.2, 90, .55); s.pon(H + "clothing/hangingshirtbrown.glb", -5.62, F + 1.9, 3.6, 0)
    s.pon(D + "webs/webdangle01.glb", 5.55, F + 1.6, -4.9, 45, .7)
    # — afuera: tumba de Eliza detrás de la casa, cercas, árboles
    s.pon(D + "tombs/dirtmound01.glb", 4.2, 3.4, -9.6, 90, .9, nombre="tumba_eliza"); s.pon(D + "tombs/woodcross01.glb", 4.2, 3.4, -11.2, 90, .9); pass
    for x, z, g in ((-9, 11, 10), (-13.2, 11.8, 12), (4.5, 12, -8), (8.7, 12.6, -10), (12.6, 9.5, 60), (-16.5, 8, 120)): s.pon(D + f"fence/duskwoodfence{'top' if x > 0 else 'bottom'}.glb", x, float(alt(np.array(x), np.array(z))), z, g)
    s.pon(H + "lampposts/duskwoodlamppost.glb", 1.9, 3.4, 9.6, 90, .8, nombre="farol_choza")
    for i, (x, z, e, g, c) in enumerate(((-17, -9, .36, 20, 1), (-13, -20, .42, 100, 0), (4, -24, .40, 200, 1), (17, -15, .34, 310, 0), (21, 3, .38, 60, 1), (-23, 6, .42, 170, 0), (24, 23, .34, 250, 0), (-14, 24, .36, 15, 1), (30, -24, .45, 90, 0), (-32, -20, .45, 140, 1), (34, 15, .42, 220, 1), (-33, 26, .4, 280, 0))): arbol(s, x, z, float(alt(np.array(x), np.array(z))) - .3, e, g, "spooklesstrees/duskwoodtreespookless01" if c else "trees/duskwoodtree06")
    for x, z in ((-7.6, 5), (8.2, -4.5), (-8.5, -6), (8.4, 6.5), (6.5, 14), (-6, 15)): s.pon(D + "bush/duskwoodbush07.glb", x, float(alt(np.array(x), np.array(z))), z, rng.uniform(0, 360), rng.uniform(.45, .8))
    s.pon("world/azeroth/elwynn/passivedoodads/shovel/shovel.glb", -2.6, F, 5.05, 80, 1, (-9, 0), nombre="pala_puerta")
    s.guarda(f"set/choza{'_noche' if noche else '2' if dos else ''}.glb")
def choza2(): choza(False, True)
def choza_noche(): choza(True)

def plaza():
    s = Set(); O = "world/wmo/azeroth/buildings/ocaso_glb/duskwood_"; alt = lambda X, Z: np.sin(X * .21) * np.cos(Z * .19 + 1) * .22 * np.clip((np.hypot(X, Z) - 7) / 6, 0, 1)
    v = np.linspace(-75, 75, 2048); X, Z = np.meshgrid(v, v); cam = np.clip(1.3 - np.abs(np.hypot(X, Z) - 0) / 14, 0, 1) + np.clip(1.2 - np.abs(Z - 4 * np.sin(X * .06)) / 4, 0, 1); s.suelo(alt, -75, 75, -75, 75, 1.5, s.textura(tierra(.66, camino=np.clip(cam, 0, 1), rep=9), "tierra"), None)
    s.pon(P + "well/well.glb", 0, 0, 0, 20, 1.15, nombre="pozo")
    s.pon(O + "townhall_nowall_set0.glb", 2, -.4, -52, -90); s.pon(O + "inn_set0.glb", -34, .3, 4, 90); s.pon(O + "humantwostory_set0.glb", 26, .2, -18, 200); s.pon(O + "human_farm_set0.glb", 22, -3.5, 24, 215); s.pon(O + "blacksmith_set0.glb", -10, .2, 34, 100); s.pon(O + "stable_set0.glb", 46, 0, 6, 180)
    for x, z, g in ((5.2, -5.2, 45), (-6.2, -4.2, 130), (6.8, 6.4, -40), (-11.5, 8.2, 220), (16, -2, 0), (-17, -9, 90), (6.6, -21, 40), (-2.4, -29, 200), (7.2, -38, 40)): s.pon(H + "lampposts/duskwoodlamppost.glb", x, 0, z, g, .9)
    s.pon(H + "benches/innbench.glb", 3.4, 0, 2.6, 50, (1, .62, 1)); s.pon(D + "duskwoodhaywagon/duskwoodhaywagon.glb", 11, 0, 9, 200, .9); s.pon(H + "signposts/woodsignpostworn01.glb", -8.8, 0, -.4, 40, .8); s.pon(H + "signposts/woodsignpointerworn01.glb", -8.8, 0, -.4, 40, .8)
    s.pon(H + "benches/innbench.glb", -3.1, 0, -3.3, 45, (1, .62, 1), nombre="banca")
    for k, (px, pz, g) in enumerate(((-6.4, 9.5, 200),)):                                   # letrero de la posada, junto a su puerta
        s.pon(H + "signposts/woodsignpostworn01.glb", px, 0, pz, g, .8); a = np.radians(g); w, h, y = .8, .5, 2.65; cx, cz = px + .30 * np.cos(a) + .9 * np.sin(a) * 0, pz - .30 * np.sin(a)
        for sg in (1, -1): n = (np.sin(a) * sg, 0, np.cos(a) * sg); d = (np.cos(a) * sg, -np.sin(a) * sg); s.malla([[cx + d[0] * u * w + n[0] * .13, y + v * h, cz + d[1] * u * w + n[2] * .13] for v in (-1, 1) for u in (-1, 1)], [n] * 4, [[0, 1], [1, 1], [0, 0], [1, 0]], [[0, 1, 2], [1, 3, 2]], s.textura("set/p_posada.jpg", "posada"), "letrero_posada")
    px, pz = 7.6, -.8; s.pon(H + "signposts/woodsignpostworn01.glb", px, 0, pz, 90, (1.4, .62, 1.4), nombre="poste_encargos")
    for k, (dy, dg, im) in enumerate(((1.95, 4, "p_oficio"), (1.55, -7, "p_costillas"), (1.62, 9, "p_sobre"), (1.18, 3, "p_oficio"))):
        cx, cz = px - .08 + (.17 if k % 2 else -.17), pz - .84; q = np.radians(dg); w, h = .15, .2; s.malla([[cx + (u * np.cos(q) - v * np.sin(q)) * w, dy + (u * np.sin(q) + v * np.cos(q)) * h, cz - .02 * k] for v in (-1, 1) for u in (1, -1)], [[0, 0, -1]] * 4, [[0, 1], [1, 1], [0, 0], [1, 0]], [[0, 2, 1], [1, 2, 3], [0, 1, 2], [1, 3, 2]], s.textura(f"set/{im}.jpg", im), f"encargo_{k}")
    for n, x, z, g, y in (("barrel/barrel01", -6.9, 3, 0, 0), ("crate01/crate01", 9.2, -4.6, 20, 0), ("crate02/crate02", 10.6, -4.2, 55, 0), ("furniture/containers/sack01", 9.4, -3.1, 10, 0), ("furniture/containers/sack02", 2.6, -1.9, 80, 0)): s.pon(P + n + ".glb", x, y, z, g)
    for i, (x, z, e, g) in enumerate(((-24, -30, .42, 0), (-42, -22, .5, 80), (22, -46, .5, 160), (44, -34, .5, 30), (46, 32, .5, 200), (-32, 36, .45, 290), (10, 50, .5, 110), (62, -8, .55, 20), (-14, -24, .33, 60), (-58, 14, .55, 250))): arbol(s, x, z, -.4, e, g, "trees/duskwoodtree06" if i % 3 else "spooklesstrees/duskwoodtreespookless01")
    for x0, z0, g in ((-12, -11.5, -15), (-16, -10.4, -15), (13, 14, 80), (9.5, -20, 88), (9.8, -29, 92), (-5.2, -21, 86), (-5.6, -36, 90)): s.pon(D + "fence/duskwoodfencetop.glb", x0, 0, z0, g)
    for i, (x, z) in enumerate(((10.8, -24.5), (-6.9, -26), (-7.4, -32), (11.4, -34), (-6.8, -17), (12, -14), (-9, -41), (13.5, -42))): s.pon(D + f"bush/duskwoodbush0{(1, 2, 7)[i % 3]}.glb", x, 0, z, 47 * i, .55 + .07 * (i % 3))
    s.guarda("set/plaza.glb")

def alcaldia(dia=False):
    s = Set(); F = 2.36
    s.pon(B + "redridge_townhall/redridge_townhall.glb", 0, 0, 0, oculta=r"housesmoke|exterior(?!8|1$)|tower")
    x, z = -50, -7.6
    s.pon(H + "desks/fancydesk01.glb", x, F, z - 1.6, 90, (1, .68, 1), nombre="escritorio"); s.pon(H + "chairs/generalchairhighend01.glb", x + 2.3, F, z - 3.0, 60)
    s.pon(P + "lights/candelabra01.glb", x - 1.15, F + 1.18, z - 1.5, 0, .9, nombre="vela_1"); s.pon(H + "books/bookmediumopen05.glb", x + .55, F + 1.19, z - 1.6, 90, .75)
    m = lambda n, dx, dz, dy=0, g=0, e=1: s.pon(os.path.abspath(f"set/_p_{n}.glb"), x + dx, F + dy, z + dz, g, e, nombre="monton")
    m("monton_c", 1.35, -1.75, 1.18, 12, .9); m("monton_a", -1.75, -1.35, .02, 25); m("monton_b", 2.35, -1.7, .02, -14); m("monton_a", 2.75, -2.35, .02, 40); m("monton_c", -2.2, -2.0, .02, 70); m("monton_c", 1.9, -.85, .02, 110)
    if dia: m("monton_a", 1.32, -1.35, 1.18, -10, .8); m("monton_b", -2.55, -1.3, .02, 8); m("monton_b", 3.2, -1.3, .02, 33); m("monton_a", -2.3, -.5, .02, 95)
    for dx in (-5.4, 5.4): s.pon(P + "lights/candelabratallwall01.glb", x + dx, F, z - 3.2, 90, .8, nombre="candelabro")
    s.pon(H + "bookshelves/duskwoodbookshelf01.glb", x - 3.2, F, z - 4.0, -90, .9); s.pon(H + "bookshelves/duskwoodbookshelf02.glb", x + 3.2, F, z - 4.0, -90, .9)
    s.guarda(f"set/alcaldia{'_dia' if dia else ''}.glb")
def alcaldia_dia(): alcaldia(True)

def costillas():
    """set/_p_costilla.glb (una) y _p_costillas7.glb (siete, en abanico): tubo curvo de hueso"""
    im = Image.fromarray(np.clip(np.array([206, 190, 158]) + rng.normal(0, 13, (128, 128, 1)) - 60 * (np.abs(np.linspace(-1, 1, 128)) ** 6)[:, None, None], 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
    def tubo(s, m, ox, oz, g, esc, y=.03):
        n, k = 22, 8; P, N, U, I = [], [], [], []
        for i in range(n + 1):
            f = i / n; a = -1.15 + 2.3 * f; c = np.array([np.sin(a) * .42, 0, np.cos(a) * .34 - .2]) * esc; t = np.array([np.cos(a) * .42, 0, -np.sin(a) * .34]); t /= np.linalg.norm(t); q = np.array([t[2], 0, -t[0]]); R = esc * (.036 - .018 * f + .014 * np.exp(-(f / .05) ** 2) + .008 * np.exp(-((1 - f) / .05) ** 2))
            for j in range(k + 1): b = 2 * np.pi * j / k; d = q * np.cos(b) * 1.35 + np.array([0, 1, 0]) * np.sin(b) * .8; p = c + d * R; G = np.radians(g); rot = lambda v: [v[0] * np.cos(G) + v[2] * np.sin(G), v[1], -v[0] * np.sin(G) + v[2] * np.cos(G)]; p = rot(p); P.append([p[0] + ox, p[1] + y, p[2] + oz]); N.append(rot(d / np.linalg.norm(d))); U.append([j / k, f])
        for i in range(n):
            for j in range(k): a = i * (k + 1) + j; I += [[a, a + 1, a + k + 1], [a + 1, a + k + 2, a + k + 1]]
        s.malla(P, N, U, I, m, "costilla")
    s = Set(); tubo(s, s.textura(im, "hueso"), 0, 0, 0, 1); s.guarda("set/_p_costilla.glb")
    s = Set(); m = s.textura(im, "hueso"); [tubo(s, m, -.36 + .12 * i, .02 * (-1) ** i, 90 + (i - 3) * 5, .62 + .05 * (i % 3), .03 + .012 * (i % 2)) for i in range(7)]; s.guarda("set/_p_costillas7.glb")

def bosque(s, alt, n, r0, r1, semilla, libre=lambda x, z: False, e=(.3, .5)):
    r = np.random.default_rng(semilla); V = []
    while len(V) < n:
        a, d = r.uniform(0, 6.283), r.uniform(r0, r1); x, z = np.cos(a) * d, np.sin(a) * d
        if libre(x, z) or any((x - p) ** 2 + (z - q) ** 2 < 42 for p, q in V): continue
        V.append((x, z)); arbol(s, x, z, float(alt(np.array(x), np.array(z))) - .35, r.uniform(*e), r.uniform(0, 360), "trees/duskwoodtree06" if r.random() < .6 else "spooklesstrees/duskwoodtreespookless01")
    for _ in range(n): a, d = r.uniform(0, 6.283), r.uniform(r0 * .7, r1 * .6); x, z = np.cos(a) * d, np.sin(a) * d; (None if libre(x, z) else s.pon(D + f"bush/duskwoodbush0{r.choice([1, 2, 7])}.glb", x, float(alt(np.array(x), np.array(z))), z, r.uniform(0, 360), r.uniform(.4, .8)))

def cementerio():
    s = Set(); alt = lambda X, Z: (np.sin(X * .23 + 1) * np.cos(Z * .2) * .55 + np.sin(X * .7) * np.sin(Z * .6) * .12) * np.clip((np.hypot(X, Z) - 4.5) / 8, 0, 1) - 6 * np.clip((np.hypot(X, Z) - 24) / 40, 0, 1) ** 1.4; A0 = lambda x, z: float(alt(np.array(float(x)), np.array(float(z))))
    v = np.linspace(-70, 70, 2048); X, Z = np.meshgrid(v, v); cam = np.clip(1.2 - np.abs(X - 3.2 - 2.5 * np.sin(Z * .12)) / 1.6, 0, 1); s.suelo(alt, -70, 70, -70, 70, 1.5, s.textura(tierra(.6, k=.45, camino=cam, rep=9), "tierra"), None); r = np.random.default_rng(12)
    L = ["tombs/tombstonemonument01", "tombs/tombstonemonument02", "tombs/woodcross01", "tombs/woodcross02"]
    for i, (x, z, k) in enumerate(((-3.6, -3.4, 1), (-.9, -4.4, 3), (6.2, -4.6, 0), (-6.8, -1.2, 2), (-5.6, 4.2, 3), (6.9, 1.6, 2), (7.4, 6.4, 1), (-2.4, -8.6, 0), (2.0, -9.8, 2), (-8.8, -7.0, 3), (-10.6, 3.6, 1), (10.8, -7.2, 3), (11.6, 2.4, 2), (-4.6, 9.4, 2), (5.8, 11.4, 3), (-12.4, -13, 0), (9.4, -14.6, 1), (15.2, -2.0, 3), (-14.4, 9.6, 2))): s.pon(D + L[k] + ".glb", x, A0(x, z) - .08, z, r.uniform(-14, 14) + 90 * (k > 1), r.uniform(.55, .7) if k < 2 else r.uniform(.85, 1.05), (r.uniform(-7, 7), r.uniform(-7, 7))); (s.pon(D + "tombs/dirtmound01.glb", x, A0(x, z + 1.4) - .05, z + 1.5, 90, .8) if k > 1 else None)
    s.pon(D + "tombs/dirtmound01.glb", -.9, -.02, -2.6, 90, .95); s.pon(D + "coffinlid/coffinlid.glb", 1.9, -.55, -2.9, 65, .8, (0, 8)); s.pon("world/azeroth/elwynn/passivedoodads/shovel/shovel.glb", -2.0, A0(-2, -2.6), -2.5, 20, 1, (10, 6))
    for k in range(9): x = -18 + 4.4 * k; s.pon(D + "irongate/gatesegment01.glb", x, A0(x, -18), -18, 90, 1.1)
    s.pon(D + "gates/duskwoodtallcemetarygate.glb", 3.4, A0(3, 17), 17, 90, .9); bosque(s, alt, 26, 19, 58, 5, lambda x, z: abs(x - 3.2) < 5 and z > 0); s.guarda("set/cementerio.glb")

def camino():
    """La fogata en (0, 0); el camino corre a lo largo de z por x ≈ 4: el cerro queda hacia -z y el pueblo hacia +z"""
    s = Set(); cx = lambda Z: 4 + 2.2 * np.sin(Z * .07); alt = lambda X, Z: 5.5 * np.clip((-Z - 10) / 55, 0, 1) ** 1.2 + (np.sin(X * .27) * np.cos(Z * .23 + 2) * .5 + np.sin(X * .8) * np.sin(Z * .7) * .1) * np.clip((np.hypot(X - 2, Z) - 7) / 7, 0, 1) * np.clip(np.abs(X - cx(Z)) / 4, .15, 1); A0 = lambda x, z: float(alt(np.array(float(x)), np.array(float(z))))
    v = np.linspace(-75, 75, 2048); X, Z = np.meshgrid(v, v); cam = np.clip(np.clip(1.35 - np.abs(X - cx(Z)) / 2.1, 0, 1) + np.clip(1.2 - np.hypot(X, Z) / 3.6, 0, 1), 0, 1); s.suelo(alt, -75, 75, -75, 75, 1.5, s.textura(tierra(.64, camino=cam, rep=9), "tierra"), None)
    s.pon("world/azeroth/elwynn/passivedoodads/campfire/elwynncampfire.glb", 0, 0, 0, 20, .62, nombre="fogata_lena")
    s.pon(H + "weaponracks/generalweaponrack01.glb", -4.6, 0, 1.4, 90, .8); s.pon("world/expansion04/doodads/bedroll_01.glb", -3.0, .02, 2.7, 25); s.pon(P + "barrel/barrel01.glb", -4.9, 0, -.7, 0, .8); s.pon(P + "crate01/crate01.glb", -4.4, 0, 3.0, 24, .8); s.pon(P + "furniture/containers/sack01.glb", -4.2, 0, .2, 50)
    s.pon(H + "lampposts/duskwoodlamppost.glb", 7.0, A0(7, 1), 1.0, 0, .85); s.pon(H + "signposts/woodsignpostworn01.glb", 6.9, A0(6.9, 6), 6.2, 90, .8); s.pon(H + "signposts/woodsignpointerworn01.glb", 6.9, A0(6.9, 6), 6.2, 90, .8)
    for x, z, g in ((-1.4, -3.6, 0), (2.7, -3.8, 0), (-1.6, 4.9, 4), (7.4, -6.0, 92), (7.7, -1.8, 88), (8.4, 11, 80)): s.pon(D + f"fence/duskwoodfence{'top' if x < 5 else 'bottom'}.glb", x, A0(x, z), z, g)
    for x, z, g in ((1.55, 1.5, 38), (-1.75, -1.2, 215)): s.pon(P + "crate02/crate02.glb", x, 0, z, g, .42, nombre="asiento")
    bosque(s, alt, 40, 13, 66, 21, lambda x, z: abs(x - float(cx(np.array(z)))) < 5.5); s.guarda("set/camino.glb")
if __name__ == "__main__":
    aranazos()
    for n in sys.argv[1:] or ("costillas", "choza", "choza2", "choza_noche", "plaza", "alcaldia", "alcaldia_dia", "cementerio", "camino"): globals()[n]()
