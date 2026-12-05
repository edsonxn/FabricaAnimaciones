# -*- coding: utf-8 -*-
"""Cuadros de prueba de las 5 animaciones NUEVAS de este video (R48), llamando a cada función del kit directamente (no es
el render del video). Las marcas son las de la voz real (timeline.json, 4-dic) restadas al inicio de cada MG.
    python _prueba_anim_nuevas.py [nombre ...]          -> previews/anim_nueva_<nombre>.jpg (hoja de 640 px, momentos clave)
    python _prueba_anim_nuevas.py <nombre> <t> [<t>…]    -> cuadros sueltos a 640 px en previews/_t_<nombre>_<t>.jpg
Revisar a 640 px: texto encima de casillas, nada cortado por el borde, caras visibles, nada borroso.
"""
import os
import sys

from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
import mg_er as E

_G = lambda s: os.path.join(AQUI, "pegatinas", s + ".png")

LIBROS = [("Radagon", 463), ("Miquella", 1215), ("Ranni", 737), ("Malenia", 1175), ("Melina", 1232), ("Radahn", 1479),
          ("Morgott", 1268), ("Mohg", 1453), ("Godrick", 1496), ("El Sinluz", 1678), ("Godfrey", 1503), ("Rykard", 1609),
          ("Messmer", 1495), ("Maliketh", 1476), ("Márika", 1478)]   # canales/metricas/runa_caida_2026-12-04.json (= 5 h 29 min)


def _rel(t0, *ts):
    return [round(t - t0, 2) for t in ts]


def pruebas():
    P = {}
    # tomos: introc_1 · de («Ligeramente. Quince», -.15)=97.84 a («Hoy los protagonistas», .3)=107.63
    t0 = 97.84
    P["tomos"] = (lambda: E.tomos(LIBROS), _rel(t0, 97.99, 99.03, 101.35, 102.33, 103.06, 105.85), 107.63 - t0,
                  [0.9, 2.6, 4.0, 4.7, 6.3, 8.3, 9.2])
    # molino: p4b_5 · de («Un traje con sangre», -.35)=360.09 a («Pero las bailarinas siguen», .7)=374.69
    t0 = 360.09
    P["molino"] = (lambda: E.molino(pruebas=(("Un traje con sangre", _G("traje_festivo"), "gota", None),
                                             ("Una grasa de huesos", _G("grasa_festiva"), "huesos", None),
                                             ("Un alma que tiembla con la música", None, "tiembla", None))),
                   # alma_varada.png es la de Dectus (R32): el alma de Dominula va genérica, por código
                   _rel(t0, 360.44, 362.23, 364.20, 365.38, 367.79, 369.00, 370.67, 372.55, 373.99), 374.69 - t0,
                   [1.3, 2.0, 3.5, 5.7, 8.3, 10.0, 11.4, 13.0, 14.3])
    # molino (avance): p4b_2 · de («Lo sabían», -.25)=324.63 a («para otro lado», .9)≈328.96
    t0 = 324.63
    P["molino_avance"] = (lambda: E.molino(modo="avance", w=1200, h=660), _rel(t0, 324.88, 327.76), 328.96 - t0,
                          [.7, 1.6, 3.6, 4.2])
    # forja_enterrada: p3b_1 · de («Un pueblo que quiso», -.25)=481.8 a («Y hay una prueba», -.2)=495.3
    t0 = 481.8
    P["forja_enterrada"] = (lambda: E.forja_enterrada(icono=_G("lagrima_mimetica")),
                            _rel(t0, 482.05, 483.03, 484.97, 488.65, 490.29, 493.99), 495.3 - t0,
                            [.9, 2.6, 4.0, 5.6, 7.4, 8.4, 9.6, 11.4, 12.9, 13.3])
    # eclipse_fallido A: p2_4-p2_5 · de («Oh, gran sol», -.3)=635.44 a («se tragara al sol|fin», .8)=648.14
    t0 = 635.44
    P["eclipse_A"] = (lambda: E.eclipse_fallido(
        [("sol", "¡Oh, gran sol!", "Ohh great sun!"), ("frio", "¡Frío sol de Sól!", "Frigid sun of Sol!"),
         ("muerde", "¡Entrégate al eclipse!", "Surrender yourself to the eclipse!"),
         ("huesos", "¡Da vida a los huesos sin alma!", "Grant life to the soulless bones!"), ("avanza", "", None)],
        quien="Alma varada · Iglesia del Eclipse"),
        _rel(t0, 635.74, 637.26, 640.0, 641.48, 646.24), 648.14 - t0, [.6, 1.4, 2.6, 5.0, 7.0, 11.6])
    # eclipse_fallido B: p2b_0 · de («Señor Miquella», -.3)=661.55 a («Ya nunca», 0)=671.2
    t0 = 661.55
    P["eclipse_B"] = (lambda: E.eclipse_fallido(
        [("alma", "Señor *Miquella*, perdóname.", "Lord Miquella, forgive me."),
         ("falla", "El sol no ha sido tragado.", "The sun has not been swallowed."),
         ("apaga", "~Nuestras plegarias no bastaron.~", "Our prayers were lacking."),
         ("texto", "Tu camarada sigue sin alma.", "Your comrade remains soulless..."), ("sin_alma", None, None)],
        quien="Alma de la azotea", desde=.80, destinatario=("Miquella", _G("miquella"), (.10, .20, .66, .76))),
        _rel(t0, 661.85, 664.09, 666.43, 668.73, 670.03), 671.2 - t0, [1.0, 2.9, 3.4, 6.4, 8.0, 9.3])
    # eclipse_fallido C: p2b_6 · de («Un castillo aterrado», -.33)=744.5 a («una y otra vez|fin», .6)≈752.2
    t0 = 744.5
    P["eclipse_C"] = (lambda: E.eclipse_fallido([("arma", None, None), ("bucle", None, None)],
                                                arma=_G("shotel_eclipse")),
                      _rel(t0, 744.83, 749.07), 752.2 - t0, [.7, 1.6, 3.2, 5.6, 6.6, 7.4])
    # mesa_peones (avance): intro_2 · de («te da también la dirección», -.3)=30.76 a («terminar el trabajo|fin», 1.0)=37.72
    t0 = 30.76
    P["mesa_avance"] = (lambda: E.mesa_peones("avance", casillas=("El pueblo", None), vasija=_G("vasija_albinaurica")),
                        _rel(t0, 31.06, 33.54, 35.78), 37.72 - t0, [.2, 1.0, 1.9, 3.0, 4.2, 5.3, 6.0, 6.7])
    # mesa_peones (peones): p1d_0-p1d_1 · de («Su padre la echó», -.3)=969.01 a («que mataste», 0)=984.13
    t0 = 969.01
    P["mesa_peones"] = (lambda: E.mesa_peones("peones", **CARAS, vasija=_G("vasija_albinaurica")),
                        _rel(t0, 969.31, 973.27, 977.89, 980.11, 982.27), 984.13 - t0,
                        [.4, 1.3, 1.9, 3.2, 6.0, 9.6, 10.6, 12.0, 12.8, 14.8])
    # mesa_peones (recadero): p1e_2-p1e_3 · de («Una mujer interrogada», -.3)=1104.3 a («El recadero eras tú|fin», .6)=1115.78
    t0 = 1104.3
    P["mesa_recadero"] = (lambda: E.mesa_peones("recadero", **CARAS, vasija=_G("vasija_albinaurica"),
                                                medallon=_G("medallon_izq")),
                          _rel(t0, 1104.60, 1106.92, 1109.26, 1113.58), 1115.78 - t0,
                          [.1, 1.8, 3.3, 4.3, 6.4, 8.6, 9.9, 11.2])
    return P


CARAS = dict(jefe=("Sir Gideon Ofnir", "el Omnisciente", _G("gideon_cara"), (.44, .30, 1.7), 1.2),
             hija=("Nepheli", "su hija", _G("nepheli"), (.50, .27, 1.9)),
             peon=("Asesino de augurios", "su peón", _G("asesino_augurios"), (.57, .22, 4.2), 1.15),
             sub=("Ensha", "su subordinado", _G("ensha"), (.50, .22, 2.3), 1.35),
             cueva=("Latenna", "la albináurica", _G("latenna"), (.54, .25, 2.9), 1.25))


def cuadro(f, t, dur, mk, ancho):
    a = f(t, dur, mk)
    im = Image.fromarray(a[..., [2, 1, 0, 3]])
    bg = Image.new("RGBA", im.size, (60, 40, 40, 255))
    bg.alpha_composite(im)
    bg = bg.convert("RGB")
    return bg.resize((ancho, int(bg.height * ancho / bg.width)), Image.LANCZOS)


def hoja(nom, fab, mk, dur, ts):
    f = fab()
    celdas = [(t, cuadro(f, t, dur, mk, 316)) for t in ts]
    ch = celdas[0][1].height + 22
    filas = (len(celdas) + 1) // 2
    H = Image.new("RGB", (640, ch * filas + 4), (16, 13, 11))
    dr = ImageDraw.Draw(H)
    for k, (t, c) in enumerate(celdas):
        x, y = 4 + (k % 2) * 320, (k // 2) * ch + 2
        H.paste(c, (x, y + 20))
        prox = sum(1 for m in mk if m <= t)
        dr.text((x + 2, y + 2), f"{nom}  t={t:.2f}  marcas {prox}/{len(mk)}", fill=(230, 220, 190), font=E.fuente("r", 15))
    ruta = os.path.join(AQUI, "previews", f"anim_nueva_{nom}.jpg")
    H.save(ruta, quality=88)
    print("ok", ruta)


if __name__ == "__main__":
    P = pruebas()
    args = sys.argv[1:]
    if len(args) >= 2 and args[0] in P and all(x.replace(".", "", 1).isdigit() for x in args[1:]):
        fab, mk, dur, _ = P[args[0]]
        f = fab()
        for x in args[1:]:
            ruta = os.path.join(AQUI, "previews", f"_t_{args[0]}_{x}.jpg")
            cuadro(f, float(x), dur, mk, 640).save(ruta, quality=88)
            print("ok", ruta)
    else:
        for nom, (fab, mk, dur, ts) in P.items():
            if args and nom not in args:
                continue
            hoja(nom, fab, mk, dur, ts)
