# -*- coding: utf-8 -*-
"""Utilería de la segunda mitad: python utileria4.py manta → set/*.glb. La manta va en el hueso SpineUp de la niña (x frente, y arriba, z derecha, desde el hueso)."""
import math, sys
from utileria1 import *
def lana(c=(142, 58, 44), c2=(196, 168, 120), n=512):
    """cobija tejida: franjas, trama y desgaste"""
    y, x = np.mgrid[0:n, 0:n] / n; t = .84 + .1 * np.sin(x * n * .8) * np.sin(y * n * .8) + rng.normal(0, .05, (n, n)); f = np.zeros((n, n)); 
    for a, w in ((.08, .025), (.16, .012), (.80, .045), (.89, .014), (.95, .014)): f = np.maximum(f, np.abs(y - a) < w)
    m = np.asarray(Image.fromarray(rng.random((9, 9)).astype(np.float32)).resize((n, n), Image.BICUBIC)); a = (np.array(c) * (1 - f[..., None]) + np.array(c2) * f[..., None]) * (t * (.78 + .4 * m))[..., None]; return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def manta():
    """cobija echada sobre los hombros, abierta por delante, con pliegues que crecen hacia abajo"""
    s, v = nuevo(); mt = s.textura(lana(), "lana", .97); A_, F = 56, 18; an = np.linspace(-1, 1, A_); P = np.zeros((A_, F, 3)); U = np.zeros((A_, F, 2))
    al = np.array([.215, .20, .165, .12, .06, 0, -.08, -.16, -.24, -.32, -.40, -.47, -.53, -.58, -.62, -.65, -.67, -.68]); lx = np.array([.085, .115, .14, .155, .165, .172, .18, .19, .20, .215, .23, .25, .27, .295, .32, .345, .37, .40]); lz = np.array([.085, .14, .195, .235, .255, .265, .27, .275, .28, .29, .30, .315, .33, .35, .37, .39, .41, .43])
    for j in range(F):
        ab = 34 + 28 * math.exp(-((al[j] + .16) / .13) ** 2); a = np.radians(180 + an * (180 - ab)); br = .055 * math.exp(-((al[j] + .16) / .14) ** 2)      # a la altura de los brazos abre más por delante y se infla a los lados: por ahí salen las mangas
        g = .004 + .030 * (j / F) ** 1.2; pl = g * (np.sin(a * 9 + .5) + .5 * np.sin(a * 17 + 1.3 + j * .08)); P[:, j] = np.stack([np.cos(a) * (lx[j] + pl) - .02, al[j] + .012 * np.sin(a * 5) * (j / F), np.sin(a) * (lz[j] + br + pl)], -1); U[:, j] = np.stack([np.linspace(0, 2.2, A_), np.full(A_, j / (F - 1))], -1)
    n = P.copy(); n[..., 0] += .02; n[..., 1] = 0; n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9
    malla_reja(s, P, U, mt, "manta"); malla_reja(s, P - n * .012, U, mt, "forro", True); s.guarda(A + "/set/manta.glb"); print("manta", P.reshape(-1, 3).min(0).round(2), P.reshape(-1, 3).max(0).round(2))
R_M, H_M = .036, .0085
def oro(): 
    n = 128; y, x = np.mgrid[0:n, 0:n] / n * 2 - 1; r = np.hypot(x, y); b = .80 + .22 * (np.abs(r - .84) < .05) - .25 * (np.abs(r - .74) < .03) + .22 * ((np.abs(x) < .12) & (np.abs(y) < .45)) + .18 * ((np.abs(y - .25) < .08) & (np.abs(x) < .3)) - .3 * (r > .97); return Image.fromarray(np.clip(np.array((226, 176, 74)) * b[..., None] * (1 + rng.normal(0, .035, (n, n, 1))), 0, 255).astype(np.uint8))
def una(s, mt, c, a=0., i=0.):
    """una moneda con canto; c = centro de abajo"""
    E = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]) @ np.array([[1, 0, 0], [0, math.cos(i), -math.sin(i)], [0, math.sin(i), math.cos(i)]])
    giro(s, [(R_M * .93, 0), (R_M, H_M * .25), (R_M, H_M * .75), (R_M * .93, H_M)], mt, "canto", c=c, n=18, eje=E); disco(s, R_M * .94, H_M, mt, "cara", n=18, eje=E, c=c)
def rojo(n=256):
    y, x = np.mgrid[0:n, 0:n] / n; m = np.asarray(Image.fromarray(rng.random((8, 8)).astype(np.float32)).resize((n, n), Image.BICUBIC)); t = (.80 + .10 * np.sin(x * n * 1.5) * np.sin(y * n * 1.5) + rng.normal(0, .04, (n, n))) * (.72 + .5 * m); a = np.array((158, 26, 24)) * t[..., None]; a[(np.abs(y - .93) < .012)] *= .55; return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def panuelo():
    """el pañuelo rojo colgando del puño: arrugado arriba, abierto en picos abajo. Origen = donde lo aprieta la mano; cuelga hacia -y"""
    s, v = nuevo(); mt = s.textura(rojo(), "panuelo", .95); A_, F = 60, 16; a = np.linspace(0, 2 * np.pi, A_); P = np.zeros((A_, F, 3)); U = np.zeros((A_, F, 2))
    for j in range(F):
        k = j / (F - 1); R = .016 + .085 * k ** 1.15; pl = 1 + (.10 + .42 * k) * np.sin(a * 5 + .6 + k * .5) + .18 * k * np.sin(a * 11 + 1.7); y = .045 - (.05 + .27 * k) + .035 * k * np.sin(a * 2 + .4) * k; P[:, j] = np.stack([np.cos(a) * R * pl, y, np.sin(a) * R * pl * .72], -1); U[:, j] = np.stack([a / (2 * np.pi) * 2, np.full(A_, k)], -1)
    malla_reja(s, P, U, mt, "panuelo"); malla_reja(s, P * np.array((.97, 1, .97)), U, mt, "forro", True); s.guarda(A + "/set/panuelo.glb")
def trapo():
    """la punta del trapo rojo que asoma en la manga: tirita arrugada de 11 cm. x = a lo largo del antebrazo (+x hacia los dedos)"""
    s, v = nuevo(); mt = s.textura(rojo(128), "panuelo", .95); A_, F = 40, 10; a = np.linspace(0, 2 * np.pi, A_); P = np.zeros((A_, F, 3)); U = np.zeros((A_, F, 2))
    for j in range(F):
        k = j / (F - 1); R = .030 * (1 - .35 * k) * (1 + .22 * np.sin(a * 4 + 3 * k)); P[:, j] = np.stack([np.full(A_, -.045 + .12 * k) + .012 * np.sin(a * 3) * k, np.cos(a) * R * (.55 + .2 * k) - .02 * k * k, np.sin(a) * R * 1.25], -1); U[:, j] = np.stack([a / 6.283, np.full(A_, k)], -1)
    malla_reja(s, P, U, mt, "trapo"); malla_reja(s, P * .96, U, mt, "forro", True); s.guarda(A + "/set/trapo.glb")
def moneda(): s, v = nuevo(); una(s, s.textura(oro(), "oro", .34), (0, 0, 0)); s.guarda(A + "/set/moneda.glb")
def montones():
    """treinta montoncitos de ocho monedas en 6 x 5, casi derechos; origen en el centro, apoyado en y = 0"""
    s, v = nuevo(); mt = s.textura(oro(), "oro", .34); r = np.random.default_rng(4)
    J = []; m0 = s.malla; s.malla = lambda V, N, U, I, mt, nom: J.append((np.asarray(V, float).reshape(-1, 3), np.asarray(N, float).reshape(-1, 3), np.asarray(U, float).reshape(-1, 2), np.asarray(I).reshape(-1, 3)))      # todo en una sola malla
    for k in range(30):
        x, z = (k % 6 - 2.5) * .094 + r.normal(0, .004), (k // 6 - 2) * .094 + r.normal(0, .004)
        for q in range(8 if k else 7): una(s, mt, (x + r.normal(0, .0022), q * (H_M + .0004), z + r.normal(0, .0022)), r.random() * 6.28)
    o = np.cumsum([0] + [len(j[0]) for j in J]); m0(np.concatenate([j[0] for j in J]), np.concatenate([j[1] for j in J]), np.concatenate([j[2] for j in J]), np.concatenate([j[3] + k for j, k in zip(J, o)]), mt, "montones"); s.guarda(A + "/set/montones.glb")
def planos():
    """los planos del cañón, extendidos, con las esquinas que se levantan (.62 x .42 yd)"""
    W, H = 1240, 840; q = Image.new("RGB", (W, H), (206, 184, 140)); d = ImageDraw.Draw(q); f = ImageFont.truetype(FU + "georgiai.ttf", 40); t = (58, 42, 34)
    for i in range(0, W, 62): d.line((i, 0, i, H), fill=(190, 166, 122))
    for i in range(0, H, 60): d.line((0, i, W, i), fill=(190, 166, 122))
    d.polygon([(210, 330), (860, 372), (860, 498), (210, 540)], outline=t, width=6); d.rectangle((860, 350, 910, 520), outline=t, width=6); d.pieslice((130, 330, 290, 540), 90, 270, outline=t, width=6); d.ellipse((92, 412, 134, 458), outline=t, width=6)      # el tubo de lado
    [d.line((x, 332 + (x - 210) * .064, x, 538 - (x - 210) * .064), fill=t, width=4) for x in (330, 352, 560, 582, 760)]; d.line((210, 410, 912, 410), fill=(120, 60, 44), width=3); d.line((210, 460, 912, 460), fill=(120, 60, 44), width=3)
    for x in (380, 640): d.ellipse((x - 92, 520, x + 92, 704), outline=t, width=6); d.ellipse((x - 16, 596, x + 16, 628), outline=t, width=5); [d.line((x + 18 * math.cos(a), 612 + 18 * math.sin(a), x + 88 * math.cos(a), 612 + 88 * math.sin(a)), fill=t, width=4) for a in np.arange(8) * math.pi / 4]
    d.line((130, 250, 910, 250), fill=t, width=3); [d.line((x, 232, x, 268), fill=t, width=3) for x in (130, 910)]; d.text((520, 214), "12 pies", t, f, anchor="mm"); d.ellipse((990, 300, 1180, 490), outline=t, width=6); d.ellipse((1036, 346, 1134, 444), outline=t, width=5); d.text((1085, 530), "boca", t, f, anchor="mm"); d.text((90, 90), "Pieza de proa", t, ImageFont.truetype(FU + "georgiab.ttf", 58)); d.text((90, 760), "E. VanCleef, cantero", t, f)
    q = q.filter(ImageFilter.GaussianBlur(.6)); m = np.asarray(Image.fromarray(rng.random((8, 11)).astype(np.float32)).resize((W, H), Image.BICUBIC)); q = Image.fromarray(np.clip(np.asarray(q, float) * (.82 + .3 * m)[..., None], 0, 255).astype(np.uint8)); s, v = nuevo(); mt = s.textura(q, "planos", .95)
    x, z = np.meshgrid(np.linspace(-.31, .31, 24), np.linspace(-.21, .21, 16), indexing="ij"); y = .003 + .05 * np.clip(np.hypot(x / .31, z / .21) - 1.08, 0, 1) ** 1.3 + .10 * np.clip(x / .31 - .78, 0, 1) ** 1.5; U = np.stack([(x + .31) / .62, (z + .21) / .42], -1); P = np.stack([x, y, z], -1); malla_reja(s, P, U, mt, "planos"); malla_reja(s, P - [0, .0012, 0], U, mt, "reves", True); s.guarda(A + "/set/planos.glb")
def regla():
    """regla de cantero, .44 yd, con marcas; agarre en el origen, a lo largo de X"""
    W, H = 880, 76; q = Image.new("RGB", (W, H), (150, 104, 58)); d = ImageDraw.Draw(q); a = np.asarray(q, float) * (.86 + .22 * np.asarray(Image.fromarray(rng.random((9, 60)).astype(np.float32)).resize((W, H), Image.BICUBIC)))[..., None]; q = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(q); [d.line((x, 0, x, 34 if i % 4 == 0 else 18), fill=(30, 18, 10), width=4) for i, x in enumerate(range(20, W, 35))]
    s, v = nuevo(); mt = s.textura(q, "regla", .7); X, Y, Z = .22, .007, .019; c = [(-X, 0, -Z), (X, 0, -Z), (X, 0, Z), (-X, 0, Z)]; b = [(x, 2 * Y, z) for x, _, z in c]
    for p, n in ((b[::-1], (0, 1, 0)), (c, (0, -1, 0)), ([c[0], b[0], b[1], c[1]], (0, 0, -1)), ([c[2], b[2], b[3], c[3]], (0, 0, 1)), ([c[1], b[1], b[2], c[2]], (1, 0, 0)), ([c[3], b[3], b[0], c[0]], (-1, 0, 0))):
        t = [[0, 1, 2], [0, 2, 3]]
        if np.dot(np.cross(np.subtract(p[1], p[0]), np.subtract(p[2], p[0])), n) < 0: t = [k[::-1] for k in t]
        s.malla(p, [list(n)] * 4, [[(k[0] + X) / 2 / X, (k[2] + Z) / 2 / Z] for k in p], t, mt, "regla")
    s.guarda(A + "/set/regla.glb")
def _palos(s):
    from sets2 import tx
    return s.textura(tx("deadminecarvedlog", c=(.74, .60, .46)), "tabla_mampara"), s.textura(tx("deadminecarvedlog", c=(.50, .38, .28)), "palo_mampara"), s.textura(Image.fromarray(np.clip(np.array((66, 62, 60)) * (1 + rng.normal(0, .16, (64, 64, 1))), 0, 255).astype(np.uint8)), "hierro_mampara", .55)
CX, MW, MH, MY = .12, 1.15, 3.3, 1.2      # centro, medio ancho y alto del hueco, umbral
def mampara():
    """pared de tablones que cierra el vano del camarote (z = 6.62, x -2.5..2.7, y 1.1-6.9) y deja una puerta de dos hojas"""
    from sets2 import viga
    s, v = nuevo(); t, p, h = _palos(s); r = np.random.default_rng(8); Z = 6.66; x = CX - 2.80; viga(s, (CX, MY + MH + .1, Z + .05), (CX, 7.3, Z + .05), 5.6, .02, p, 1.3, "forro", arriba=(0, 0, 1)); [viga(s, (CX + l * (MW + .85), 1.05, Z + .05), (CX + l * (MW + .85), 7.3, Z + .05), 1.5, .02, p, 1.3, "forro", arriba=(0, 0, 1)) for l in (-1, 1)]      # el forro tapa las rendijas
    while x < CX + 2.80:
        w = .24 + .06 * r.random(); c = x + w / 2; b = MY + MH + .04 if abs(c - CX) < MW + .06 else 1.05; viga(s, (c, b, Z + r.normal(0, .006)), (c, 7.3, Z + r.normal(0, .006)), w - .008, .07, t, 1.1, "tablon", arriba=(0, 0, 1)); x += w
    for l in (-1, 1): viga(s, (CX + l * (MW + .09), 1.1, Z), (CX + l * (MW + .09), MY + MH + .2, Z), .18, .20, p, nombre="jamba", arriba=(0, 0, 1))
    viga(s, (CX - MW - .32, MY + MH + .13, Z), (CX + MW + .32, MY + MH + .13, Z), .22, .24, p, nombre="dintel", arriba=(0, 0, 1))
    for y in (1.75, 3.6, 5.6):
        for l in (-1, 1): viga(s, (CX + l * (MW + .2 if y < 5 else 0), y, Z), (CX + l * 2.8, y, Z), .16, .15, p, nombre="larguero", arriba=(0, 0, 1))
    s.guarda(A + "/set/mampara.glb")
def hojas_mampara():
    """las dos hojas: bisagra en el origen, abiertas hacia +x (i) o -x (d), alto MH, con herrajes por las dos caras; `rota` = la misma con dos tablones partidos"""
    from sets2 import viga
    for n, l in (("i", 1), ("d", -1)):
        for rota in (0, 1):
            s, v = nuevo(); t, p, h = _palos(s); k = 4; w = (MW - .02) / k
            for i in range(k):
                x = l * (.01 + w * (i + .5))
                if rota and i in (1, 2): viga(s, (x, .02, 0), (x + .015, 1.15 + .2 * i, 0), w - .008, .07, t, 1.1, "tabla", arriba=(0, 0, 1)); viga(s, (x, 1.95 + .15 * i, 0), (x, MH - .03, 0), w - .008, .07, t, 1.1, "tabla", arriba=(0, 0, 1)); viga(s, (x - .03, 1.2 + .2 * i, .02), (x + .05, 1.42 + .18 * i, .16), w * .4, .03, t, 1.3, "astilla", arriba=(0, 0, 1))
                else: viga(s, (x, .02, 0), (x, MH - .03, 0), w - .008, .07, t, 1.1, "tabla", arriba=(0, 0, 1))
            if not rota: viga(s, (l * MW / 2, .03, .03), (l * MW / 2, MH - .04, .03), MW - .03, .02, p, 1.3, "forro", arriba=(0, 0, 1))
            for y in (.5, 2.75): viga(s, (l * .02, y, 0), (l * (MW - .1), y, 0), .13, .10, h, nombre="herraje", arriba=(0, 0, 1))
            if not rota: viga(s, (l * .08, .62, 0), (l * (MW - .14), 2.62, 0), .12, .095, p, nombre="cruz", arriba=(0, 0, 1))
            s.guarda(A + f"/set/mamp_{n}{'_rota' if rota else ''}.glb")
if __name__ == "__main__":
    for q in sys.argv[1:]: globals()[q]()
