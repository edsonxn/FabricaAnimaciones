# -*- coding: utf-8 -*-
"""Cuadros de prueba de los 6 MG nuevos de este video (R48), llamando a las funciones de nucleo/mg_cod.py directamente
(no es el render del video). Fondo = un cuadro real del clip de ese tramo (medios/scene-NNN.mp4).
    python _prueba_anim_nuevas.py [misteriosa bobina remitente rastreo operador sensor]
Salida: previews/anim_nueva_<nombre>.jpg = cuadros apilados a 640 px de ancho (para MIRARLOS a 640 px)."""
import os
import subprocess
import sys
from io import BytesIO

import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
import mg_cod as C  # noqa: E402

PEG = os.path.join(AQUI, "pegatinas")
CAR = os.path.join(AQUI, "_inv", "caras")
FF = "C:/ffmpeg/bin/ffmpeg.exe"
_fl = ImageFont.truetype("C:/Windows/Fonts/consolab.ttf", 22)


def P(s):
    for e in (".png", ".jpg", ".webp"):
        r = os.path.join(PEG, s + e)
        if os.path.exists(r):
            return r
    raise FileNotFoundError(s)


def fondo(scene, t):
    r = subprocess.run([FF, "-v", "error", "-ss", str(t), "-i", os.path.join(AQUI, "medios", f"scene-{scene:03d}.mp4"),
                        "-frames:v", "1", "-vf", "scale=1920:1080", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
    return Image.open(BytesIO(r.stdout)).convert("RGBA")


def cuadro(fn, dt, dur, marcas, bg, x=.5, y=.5):
    a = fn(dt, dur, marcas)
    im = Image.fromarray(np.ascontiguousarray(a[..., [2, 1, 0, 3]]), "RGBA")
    capa = Image.new("RGBA", bg.size, (0, 0, 0, 0))
    x0, y0 = int(x * bg.width - im.width / 2), int(y * bg.height - im.height / 2)
    capa.paste(im, (x0, y0))
    out = bg.copy()
    out.alpha_composite(capa)
    return out


def hoja(nombre, piezas, ancho=640):
    """piezas = [(etiqueta, imagen 1920x1080)] → apiladas a `ancho`."""
    ims = []
    for et, im in piezas:
        p = im.convert("RGB").resize((ancho, int(ancho * im.height / im.width)), Image.LANCZOS)
        d = ImageDraw.Draw(p)
        d.rectangle((0, 0, 9 + d.textlength(et, font=_fl), 26), fill=(0, 0, 0))
        d.text((4, 2), et, font=_fl, fill=(255, 230, 0))
        ims.append(p)
    H = sum(i.height for i in ims) + 4 * (len(ims) - 1)
    out = Image.new("RGB", (ancho, H), (255, 0, 255))
    y = 0
    for i in ims:
        out.paste(i, (0, y))
        y += i.height + 4
    ruta = os.path.join(AQUI, "previews", f"anim_nueva_{nombre}.jpg")
    out.save(ruta, quality=88)
    print(ruta, out.size)


def detalle(nombre, im, caja):
    """Recorte a tamaño real (para mirar caras y letras sin reducir)."""
    r = im.convert("RGB").crop(caja)
    r.thumbnail((640, 640))
    ruta = os.path.join(os.environ.get("SCRATCH", AQUI), f"an_det_{nombre}.jpg")
    r.save(ruta, quality=90)
    print(ruta, r.size)


# ------------------------------------------------------------------ las 6 pruebas
def p_misteriosa():
    # intro_0 + intro_1: de=0,55 s; marcas en s desde el inicio del MG (timeline.json del 3-dic)
    t0 = .45
    T = [.55, 2.51, 5.55, 7.58, 11.2, 12.5, 14.6, 15.8, 18.0, 20.2, 21.6]
    mk = [t - t0 for t in T]
    dur = 22.45 - t0
    fn = C.misteriosa([
        dict(foto=P("peck"), cab="WILLIAM PECK", rotulo="NADIE LO MATÓ", efecto="eter", rotulo2="TIRADO EN EL ÉTER"),
        dict(foto="pizza", cab="MOTIVO", rotulo="UNA PIZZA"),
        dict(foto=P("zakhaev"), cab="VICTOR ZAKHAEV", rotulo="SIGUE VIVO", efecto="chip",
             chip=(P("weaver"), "VIALES DE UN HÉROE MUERTO")),
        dict(foto=P("modi"), cab="REVATI MODI", rotulo="SE LA TRAGÓ", efecto="traga", rotulo2="SU PROPIO PACIENTE"),
        dict(foto=P("monty_bufanda"), cab="DOCTOR MONTY", rotulo="EL VILLANO FINAL", efecto="bufanda", rotulo2="SOLO SU BUFANDA"),
    ], thundergun=P("thundergun"))
    bg = fondo(1, 3.0)
    tiempos = [("ruleta", 1.6), ("Peck cae", 2.8), ("eter", 6.3), ("pizza", 8.5), ("chip Weaver", 12.9), ("tentaculo", 16.4),
               ("bufanda polvo", 20.6), ("monty final", 21.1), ("oso", 21.9)]
    hoja("misteriosa", [(f"{e} t={t + t0:.1f}", cuadro(fn, t, dur, mk, bg, .27, .30)) for e, t in tiempos])
    return fn, mk, dur, bg


def p_bobina():
    M_ = [193.4, 196.4, 203.5, 205.9, 208.4, 210.6, 211.9, 215.6, 217.2, 218.3]
    kw = dict(atrapados=[("Sally", P("iw_sally")), ("Poindexter", P("iw_poindexter")), ("A.J.", P("iw_aj")), ("Andre", P("iw_andre"))],
              quien=("Willard Wyler", P("wyler")), dueno=("Mefistófeles", P("mephisto")))
    g, b = C.bobina(**kw), C.bobina(**kw, modo="banda")
    bg1, bg2, bg3 = fondo(23, 4.0), fondo(25, 2.0), fondo(26, 2.0)
    tramos = [(g, 192.5, 199.1, bg1, .5), (b, 203.3, 211.9, bg2, .80), (g, 211.85, 219.3, bg3, .5)]
    piezas = []
    for t in (194.4, 195.9, 197.0, 204.1, 206.5, 208.75, 211.2, 218.9):
        fn, de, a, bg, y = next(x for x in tramos if x[1] <= t < x[2])
        piezas.append((f"t={t}", cuadro(fn, t - de, a - de, [m - de for m in M_], bg, .5, y)))
    hoja("bobina", piezas)


def p_remitente():
    # p14: de=("Von List confiesa", .7) = 297,66 · a=("Nyzva nos pidió", -.35) = 320,41
    de, a = 297.66, 320.41
    M_ = [297.8, 298.66, 300.32, 301.28, 302.56, 303.12, 304.7, 312.24, 315.55, 316.11, 317.25, 319.29]
    fn = C.remitente(("Mi amor:", "sigue trabajando."), "Tu Sasha", "W. v. List", "W. Von List", P("vonlist_hd"),
                     de="Sasha", para="Prof. Krafft", nota_de="murió hace meses", prueba="PRUEBA 14-A / CORRESPONDENCIA",
                     horas=72, remate=("3 DÍAS", "CON EL CADÁVER"), flecha_para=(.742, .60))
    bgs = [(292.48, 35), (303.68, 36), (315.43, 37)]
    piezas = []
    for t in (298.9, 300.8, 301.9, 302.85, 303.7, 308.0, 312.4, 316.25, 318.3, 319.95):
        t0s, sc = [b for b in bgs if b[0] <= t][-1]
        bg = fondo(sc, t - t0s)
        piezas.append((f"t={t}", cuadro(fn, t - de, a - de, [m - de for m in M_], bg, .5, .5)))
    hoja("remitente", piezas)
    return fn, M_, de, a


def p_rastreo():
    # p10: de="En Moon, Maxis" = 462,03 · a=("trabajado: al aire|fin", .7) = 482,38
    de, a = 462.03, 482.38
    M_ = [462.57, 463.73, 465.41, 465.95, 467.71, 469.41, 470.49, 471.13, 473.41, 476.26, 477.50, 478.20, 479.36, 480.92]
    fn = C.rastreo(
        cuerpos={"luna": dict(pos=(.62, .28), r=84, nombre="Luna", pin="Griffin Station", pin_en=8),
                 "tierra": dict(pos=(.26, .60), r=140, nombre="Tierra", pin="Der Eisendrache", pin_en=4, foto=P("eisendrache"))},
        salvas=[dict(de="luna", a="tierra", n=3, lado=1, juego="BLACK OPS · MOON", portada=P("c_bo1"),
                     cara=(P("maxis"), "Maxis", "desde la Luna")),
                dict(de="tierra", a="luna", n=1, lado=-1, juego="BLACK OPS III · DER EISENDRACHE", portada=P("c_bo3"),
                     equipo=[P("dempsey"), P("nikolai"), P("takeo"), P("richtofen_p")], arriba=[0, 0, 0, .2], rotulo_equipo="PRIMIS")],
        testigo=dict(foto=P("groph"), nombre="Dr. Groph", lugar="Griffin Station · Luna", en="luna",
                     cita=("¿TREINTA SEGUNDOS", "PARA EL IMPACTO?"), gamma=.72, brillo=1.15),
        cuenta=30)
    bgs = [(456.059, 54), (465.86, 55), (476.142, 56)]
    piezas = []
    for t in (463.0, 464.6, 465.6, 466.4, 468.3, 469.9, 470.9, 472.2, 474.0, 477.0, 477.9, 478.6, 480.2, 481.6):
        t0s, sc = [b for b in bgs if b[0] <= t][-1]
        bg = fondo(sc, t - t0s)
        piezas.append((f"t={t}", cuadro(fn, t - de, a - de, [m - de for m in M_], bg, .5, .5)))
    hoja("rastreo", piezas)
    return fn, M_, de, a


def p_operador():
    # p05: de="En Rex Infernus" = 640,16 · a=("acabó de operador jugable|fin", .3)
    de, a = 640.16, 659.25
    M_ = [641.26, 642.24, 643.36, 645.10, 645.94, 646.69, 648.91, 650.32, 651.94, 655.73, 656.91, 657.71, 658.09]
    fn = C.operador("El Alcaide", P("warden_hd"), P("rex_restos"),
                    [("SOMBRERO", (.303, .62), (.19, .16)), ("GAFAS", (.456, .718), (.08, .07))],
                    desbloqueo=("FACCIÓN GREMIO · TEMPORADA 6", "RECOMPENSA DEL SÚPER EASTER EGG"))
    restos_bg = fondo(77, 0.0)
    bgs = [(640.036, 75), (649.342, 76), (655.608, 77)]
    piezas = []
    for t in (640.9, 641.5, 642.9, 643.9, 644.7, 646.3, 646.85, 647.5, 649.3, 650.8, 652.5, 656.3, 657.2, 657.95, 659.0):
        if 647.04 <= t < 648.85:
            bg = fondo(77, t - 647.04)
        else:
            t0s, sc = [b for b in bgs if b[0] <= t][-1]
            bg = fondo(sc, t - t0s)
        piezas.append((f"t={t}", cuadro(fn, t - de, a - de, [m - de for m in M_], bg, .5, .5)))
    hoja("operador", piezas)
    return fn, M_, de, a


def _bg_seg(t, cortes):
    t0s, sc = [b for b in cortes if b[0] <= t][-1]
    return fondo(sc, max(0.0, t - t0s))


def p_sensor():
    # p02: 4 apariciones del mismo sensor (vivo / registro / apagón / emergencia)
    cortes = [(780.0, 91), (785.822, 92), (794.231, 93), (802.591, 94), (820.43, 95), (823.97, 96)]
    suj = [("Peck", P("peck")), ("Strauss", P("strauss"))]
    tit = "SENSOR DE LATIDOS · PORTAL"
    A1 = (C.sensor(tit, suj, [("aparece", "Peck"), ("aparece", "Strauss"), ("entra", "Peck", "Strauss"),
                              ("sale", "Strauss", "REGRESÓ"), ("queda", "Peck", "SIN RETORNO…")], sub="BLACK OPS 7"),
          785.63, 793.77, [785.93, 786.97, 787.45, 789.57, 790.65], (.62, .50))
    A2 = (C.sensor(tit, suj, [("aparece", "Peck"), ("objeto", "pizza", "PIZZA DE STRAUSS"), ("aparece", "Strauss"),
                              ("cruza", "pizza", "ESPÉCIMEN")], sub="PRUEBA ANTERIOR", modo="registro"),
          797.39, 802.8, [799.25, 800.43, 800.81, 801.67], (.62, .50))
    ini3 = [("aparece", "Peck"), ("aparece", "Strauss"), ("entra", "Peck", "Strauss"), ("sale", "Strauss", "REGRESÓ"),
            ("queda", "Peck", "SIN RETORNO…")]
    A3 = (C.sensor(tit, suj, [("aviso",), ("apaga",)], sub="BLACK OPS 7", inicio=ini3, pos=(.5, .64)),
          806.0, 818.8, [811.13, 814.65], None)
    A4 = (C.sensor(tit, suj, [("cara", "Peck", "AGENTE DEL MI6"), ("rotulo", "DESTINO OFICIAL:", "DESCONOCIDO"),
                              ("destella", "ÚLTIMO REGISTRO: *PROYECTOR APAGADO*")], sub="BLACK OPS 7",
                   inicio=[("aparece", "Strauss"), ("perdido", "Peck")], modo="emergencia"),
          820.25, 830.3, [820.55, 820.69, 821.63, 825.95], (.62, .50))
    radio = C.radio("DOCTOR STRAUSS · INTEL", "«Sería una pena terrible que alguien apagara el proyector del portal… Uy.»",
                    origen="ARCHIVO DE VOZ / EXPEDIENTE 141")
    piezas = []
    for etq, A, t in [("A1", A1, 786.3), ("A1", A1, 787.9), ("A1", A1, 788.6), ("A1", A1, 790.3), ("A1", A1, 792.0),
                      ("A2", A2, 799.6), ("A2", A2, 801.2), ("A2", A2, 802.4),
                      ("A3", A3, 807.0), ("A3", A3, 812.0), ("A3", A3, 814.8), ("A3", A3, 815.3), ("A3", A3, 816.05),
                      ("A3", A3, 816.3), ("A3", A3, 817.3),
                      ("A4", A4, 820.5), ("A4", A4, 822.3), ("A4", A4, 826.4), ("A4", A4, 828.5)]:
        fn, de, a, M_, _ = A
        bg = _bg_seg(t, cortes)
        im = cuadro(fn, t - de, a - de, [m - de for m in M_], bg, .5, .5)
        if etq == "A3" and 806.05 <= t < 818.65:
            im = cuadro(radio, t - 806.05, 12.6, [], im, .5, .18)
        piezas.append((f"{etq} t={t}", im))
    hoja("sensor", piezas)
    return A1, A2, A3, A4


PRUEBAS = {k[2:]: v for k, v in dict(globals()).items() if k.startswith("p_")}

if __name__ == "__main__":
    for n in (sys.argv[1:] or list(PRUEBAS)):
        PRUEBAS[n]()
