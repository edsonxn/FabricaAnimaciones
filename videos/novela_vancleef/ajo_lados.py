# -*- coding: utf-8 -*-
"""Ajolote: un cuadro REAL (GPU) hacia cada lado de un escenario (RGC §R87.8). Dentro de turno.py:
python ajo_lados.py cubierta obra colina arroyo bodega torre camarote [obra+fondo_cueva=ajo_cala] → previews/ajolote_<lugar>[_v].jpg + cuadros en previews/_ajo/lados_<lugar>/"""
import glob, json, math, os, re, subprocess, sys
sys.stdout.reconfigure(encoding="utf8", errors="replace"); A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A)
import comun1; from PIL import Image, ImageDraw
# punto de vista (x, alto, z) por lugar y las miradas: (nombre, rumbo en grados desde +x hacia +z, inclinación, fov, otro punto)
G = [("boca / delante", 62, 2, 56, None), ("izquierda", 152, 2, 56, None), ("atrás", 242, 2, 56, None), ("derecha", 332, 2, 56, None), ("arriba", 62, 38, 60, None)]
L4 = lambda a: [("lado %d°" % (a + 90 * i), a + 90 * i, 2, 56, None) for i in range(4)] + [("arriba", a, 38, 60, None)]
V = dict(obra=((13, 4.4, 27), G + [("desde proa", 262, 3, 50, (14, 5, 42)), ("hacia tierra (canon)", 285, 2, 56, (16, 4.6, 6)), ("boca de cerca", 62, 1, 40, (16, 5, 36)), ("pared a la altura de la cara", 0, 6, 30, (13, 4.2, 24))]),
 cubierta=((13, 4.0, 17), G + [("desde proa", 262, 3, 50, (14, 5, 40)), ("pared a la altura de la cara", 0, 6, 30, (13, 4.2, 18)), ("hacia tierra", 285, 2, 56, (16, 4.6, 6)), ("borda hacia el muelle", 345, -8, 50, (24, 3.6, 4))]),
 colina=((14, 1.9, -9), L4(0) + [("fila", 300, 1, 40, (12, 1.8, -6)), ("grifos", 0, 2, 34, None)]),
 arroyo=((20, 2.0, 4), L4(0) + [("puerta de la mina", 0, 1, 44, (27, 2.0, 3)), ("dentro", 0, -3, 56, (34.5, 2.2, 3)), ("plaza hacia atrás", 180, 2, 44, (-10, 2, 0))]),
 bodega=((-1, 1.8, 0), L4(0) + [("rampa", 110, 14, 50, (-1, 1.6, -4)), ("fondo largo", 262, 2, 44, (0, 1.8, 7))]),
 torre=((1.2, 1.8, 1), L4(0) + [("puerta", 0, 0, 40, (-3, 1.8, 0))]),
 camarote=((1, 2.5, 1), L4(0) + [("puerta", 90, 0, 44, (1, 2.4, -3))]))
# la mina por dentro, con la luz de una mina: mismo set del Arroyo + lo que faltaba del edificio real (ajo_mina.py)
_m = dict(comun1.LUGAR["arroyo"]); _m.update(anexos=_m["anexos"] + ["ajo_mina"], luzSol=.16, fondo="#07080a", luz=dict(clave=dict(color="#ffcf98", int=.12, ang=44), contra=dict(color="#8fb0ff", int=.2, ang=205)), amb=dict(sol=.4, relleno=3.6, solTinte=.4), exp=2.1, nb=comun1.NB(.012, "#2a2c30", "#ffb877", max=60), l=[comun1.F("farolmina_t", (76, -42), radio=34, max=7, dist=11, int=.95, llama=.1, halo=.4, color="#ffcf98"), comun1.F("farolmina_s", (48, -10), radio=34, max=4, dist=13, int=1.0, llama=.1, halo=.3, color="#ffcf98")]); comun1.LUGAR["mina"] = _m
def _r(a, b): return math.degrees(math.atan2(b[2] - a[2], b[0] - a[0])), math.degrees(math.atan2(b[1] - a[1], math.hypot(b[0] - a[0], b[2] - a[2])))
MIN = [("salon desde la puerta", (39, 1.8, 2), (52, 3, -18), 60), ("escalera", (43, 1.8, -8), (50, 5.6, -25), 60), ("piso alto hacia el silo", (50, 8.3, -14), (59, 8, -19), 60), ("pasillo al silo", (58, 8.3, -12.5), (59, 7.6, -26), 56), ("asomado al silo", (62.5, 9.2, -26.5), (68, -8, -36), 66), ("bajando la rampa", (66, 0, -24), (68, -8, -40), 60), ("fondo del silo y boca", (63, -7.2, -33), (75, -8.6, -45), 58), ("la boca de cerca", (68, -8.6, -38), (77, -8.6, -47), 58), ("tunel hacia dentro", (77, -7.8, -46.5), (92, -7.6, -38), 58), ("del tunel al silo", (80, -7.8, -47), (66, -6, -36), 58)]
_v = lambda n, a, b, f: (n, *_r(a, b), f, a)
V["camino"] = ((-10, 1.8, 2), [("lado %d°" % g, g, 1, 56, None) for g in (0, 90, 180, 270)] + [("arriba", 90, 38, 60, None), _v("la granja a lo lejos", (-9, 1.9, -22), (45, 4.5, 15), 40), _v("trigo quemado de cerca", (-9.5, 1.2, -8), (-16, .6, -5), 44), _v("carreta y vereda", (-9, 1.7, -30), (-3, 1.0, -18), 46), _v("carreta de lado", (-13, 1.6, -19), (-4.3, 1.0, -19.1), 48), _v("farol cercano", (-10, 1.7, 7), (-11.8, 2.4, 13.5), 46), _v("farol y casa", (8, 1.8, -4), (24, 3, 1.5), 46), ("vereda hacia el final", 58, -2, 50, (0, 1.8, 24))])
V["cocina"] = ((1.5, 3.85, -4.5), [("lado %d°" % g, g, 0, 60, None) for g in (37, 127, 307)] + [("arriba", 37, 40, 60, None), _v("fogon", (0.6, 3.6, -3.6), (4.75, 2.9, .05), 46), _v("mesa y tres sillas", (1.2, 3.8, .2), (-3, 2.8, -3.2), 46), _v("puerta", (3, 3.8, -4), (9, 3.4, -13), 50), _v("ventana junto a la mesa", (0, 3.6, -2), (-5, 4, -6), 50), _v("por la puerta de cerca", (6.5, 3.8, -9), (9, 3.7, -13), 50)])
V["muelle"] = ((100, -26, -20), [_v("del muelle al arco", (112, -27.4, -19), (146, -27, -19), 50), _v("arco de cerca", (133, -29.4, -17), (147, -27.6, -19), 56), _v("roca sobre el arco", (118, -27, -30), (150, -10, -20), 60), _v("del arco al barco", (140, -29.2, -19), (40, -8, 10), 56), _v("lado del muelle", (112, -27.4, -16), (112, -30, 60), 60), _v("otro lado", (112, -27.4, -20), (118, -30, -100), 60), _v("cubierta hacia el arco", (24, 3.4, 4), (146, -26, -20), 40), _v("borda hacia el agua", (30, 2.5, 20), (90, -38, 60), 56), _v("agua a ras hacia la boca", (90, -31, -10), (90, -22, 160), 60)])
_m = dict(comun1.LUGAR["obra"]); _m["l"] = []; _m["luz"] = dict(clave=dict(color="#ffe2c0", int=.5, ang=44), contra=dict(color="#bcd6e0", int=.5, ang=205)); comun1.LUGAR["muelle"] = _m
V["mina"] = ((0, 0, 0), [(n, *_r(a, b), f, a) for n, a, b, f in MIN])
SAL = lambda l, v: f"{A}/previews/_ajo/lados_{l}{v}"
for q in sys.argv[1:]:
    l, _, cambio = q.partition("+"); O, M = V[l]; v = ""
    if cambio:      # varios cambios: obra+fondo_cueva=ajo_cala_dia+barco=ajo_barco (vale para anexos y para el set principal)
        for w in cambio.split("+"):
            a, b = w.split("="); v = v or "_" + b; L_ = comun1.LUGAR[l]; L_["anexos"] = [y for x in L_["anexos"] for y in ([x] if x != a else [q for q in b.split(",") if q != "nada"])]; L_["g"] = b if L_["g"] == a else L_["g"]
    e = comun1.escena(l, 0., len(M) * 1.)
    if l in ("arroyo", "colina", "camino"): import lugar; alto = lugar.alto(l); H = lambda x, z: max(0, float(alto([float(x)], [float(z)])[0])) if False else float(alto([float(x)], [float(z)])[0])
    else: H = lambda x, z: 0.
    for i, (n, g, inc, fov, o) in enumerate(M):
        o = o or O; C = (o[0], o[1] + H(o[0], o[2]), o[2]); r, k = math.radians(g), math.radians(inc); comun1.cam(e, i - (1. if i == 0 else 0), C, (C[0] + 8 * math.cos(r) * math.cos(k), C[1] + 8 * math.sin(k), C[2] + 8 * math.sin(r) * math.cos(k)), fov)
    if l == "mina": import suelo_v; suelo_v.LADO.pop("arroyo", None)      # la mina es interior: su prueba no depende del suelo de la plaza
    t = f"toma/_ajo_{l}{v}.json"; comun1.cierra(e, f"{A}/{t}"); c = SAL(l, v); os.makedirs(c, exist_ok=True); [os.remove(f) for f in glob.glob(c + "/*.jpg")]
    if os.environ.get("SECO"): print(l, "json listo"); continue
    r = subprocess.run([sys.executable, "nucleo/atlas3d/render.py", f"videos/novela_vancleef/{t}", c, "--cuadros", *["%.2f" % (i + .5) for i in range(len(M))]], cwd=A + "/../..", capture_output=True, text=True, encoding="utf8", errors="replace"); print(l, r.returncode, (r.stdout + r.stderr)[-700:] if r.returncode else "", flush=True)
    F = sorted(glob.glob(c + "/*.jpg"), key=lambda f: float(re.search(r"_(\d+\.\d+)\.jpg$", f)[1])); S = Image.new("RGB", (3 * 800, math.ceil(len(F) / 3) * 450)); d = ImageDraw.Draw(S)
    for i, f in enumerate(F): x, y = i % 3 * 800, i // 3 * 450; S.paste(Image.open(f).convert("RGB").resize((800, 450), Image.LANCZOS), (x, y)); d.rectangle((x, y, x + 210, y + 16), fill=(0, 0, 0)); d.text((x + 5, y + 2), M[i][0].encode("latin1", "replace").decode("latin1"), (255, 226, 150))
    S.save(f"{A}/previews/ajolote_{l}{v}.jpg", quality=90)
print("FIN")
