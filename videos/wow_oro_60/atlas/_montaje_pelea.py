# -*- coding: utf-8 -*-
"""PRUEBA (8-dic-2026): capa 2D de la PELEA DE FARMEO (render/pelea_devis.mp4 + .anclas.json) → salida/wow_oro_60_PELEA_PRUEBA.mp4
Interfaz del juego anclada a los modelos: placas de nombre con barra de vida, números de daño que saltan (crítico grande),
«PARADA», emote del rugido con sacudida, barra de acción que se pulsa, barra de lanzamiento «Desollando», el cuero vuela al
rastreador, tooltip del objeto y el «primo» que ya viene.
  python videos/wow_oro_60/atlas/_montaje_pelea.py [--cuadros 5 9.5 12.1 …]
"""
import math
import os
import random
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(AQUI)))
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
import mg_atlas as M  # noqa: E402

FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe"
FPS, W, H = 30, 1920, 1080
REND = os.path.join(AQUI, "render", "pelea_devis.mp4")
AN = M.Anclas(REND.replace(".mp4", ".anclas.json"))
ICO = os.path.join(RAIZ, "nucleo", "datos", "iconos_wow")
ic = lambda n: Image.open(os.path.join(ICO, n + ".jpg")).convert("RGBA")  # noqa: E731
CUERO, ESP1, ESP2, GRITO, DEFENSA = (ic("inv_misc_leatherscrap_08"), ic("inv_sword_04"), ic("inv_sword_39"),
                                     ic("ability_warrior_battleshout"), ic("ability_warrior_defensivestance"))

# golpes del grunt al devilsaurio (t de impacto, daño, crítico) y mordidas al grunt (t, daño; 0 = PARADA)
DANO_D = [(9.45, 312, 0), (10.45, 298, 0), (12.05, 845, 1), (14.25, 305, 0), (15.25, 290, 0), (17.05, 1120, 1), (18.05, 330, 0),
          (18.95, 1460, 1)]
DANO_G = [(11.2, 0), (13.2, 1240), (16.0, 1180)]
VIDA_D, VIDA_G = sum(d for _, d, _ in DANO_D), 4400
# botones de la barra de acción: (t en que se pulsa, botón)
PULSA = [(9.0, 0), (10.0, 0), (10.95, 3), (11.6, 1), (13.8, 0), (14.8, 0), (16.6, 1), (17.6, 0), (18.5, 1), (24.7, 2)]
BOTONES = [ESP1, ESP2, GRITO, DEFENSA]
T_DESOLLAR, D_DESOLLAR = 21.2, 3.2
T_VUELA = T_DESOLLAR + D_DESOLLAR
RASTR = (1450, 300)


def A(t, i):
    return AN.P(t, i, margen=200)


def vida(t, lista, total, idx_dano=1):
    hecho = sum(x[idx_dano] for x in lista if x[0] <= t)
    return max(0.0, 1 - hecho / total)


def texto(s, tam, color, borde=4, fuente="friz"):
    f = M.fuente(fuente, tam)
    w, h = M.texto_ancho(f, s) + 2 * borde + 8, int(tam * 1.35) + 2 * borde
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(c).text((borde + 4, borde), s, font=f, fill=color + (255,), stroke_width=borde, stroke_fill=(0, 0, 0, 255))
    return c


def placa(img, t, xy, nombre, sub, frac, frac_lag, color, alfa):
    """placa de nombre del juego: nombre, nivel y barra de vida (con el trozo que se acaba de perder en blanco)."""
    if xy is None or alfa <= 0:
        return
    bw, bh = 190, 16
    c = Image.new("RGBA", (bw + 40, 104), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    f1, f2 = M.fuente("friz", 28), M.fuente("friz", 19)
    d.text(((c.width - M.texto_ancho(f1, nombre)) / 2, 0), nombre, font=f1, fill=color + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 255))
    d.text(((c.width - M.texto_ancho(f2, sub)) / 2, 36), sub, font=f2, fill=(255, 209, 0, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255))
    x0, y0 = 20, 66
    d.rectangle((x0 - 3, y0 - 3, x0 + bw + 3, y0 + bh + 3), fill=(0, 0, 0, 230))
    d.rectangle((x0, y0, x0 + bw, y0 + bh), fill=(40, 10, 8, 255))
    d.rectangle((x0, y0, x0 + int(bw * frac_lag), y0 + bh), fill=(255, 240, 200, 255))
    col_b = (200, 30, 20) if color != M.VERDE_PNJ else (40, 190, 40)
    d.rectangle((x0, y0, x0 + int(bw * frac), y0 + bh), fill=col_b + (255,))
    d.rectangle((x0, y0, x0 + int(bw * frac), y0 + 5), fill=tuple(min(255, v + 70) for v in col_b) + (255,))
    M.pegar(img, c, xy[0], xy[1] - 70, alfa, 1.0, centro=True)


def sube(xy, dy=70):
    return None if xy is None else (xy[0], xy[1] - dy)


def flota(img, t, xy, s, color, tam, crit=False, lado=0):
    """número de daño que salta del modelo y sube (crítico: grande con rebote)."""
    if xy is None or t < 0 or t > 1.2:
        return
    c = texto(s, tam, color, 5 if crit else 4)
    esc = (.55 + .75 * M.rebote(t / .28)) if crit else (.8 + .2 * M.suave(t / .15))
    a = 1 - M.clamp((t - .8) / .4)
    M.pegar(img, c, xy[0] + lado + t * 30 * (1 if lado >= 0 else -1), xy[1] - 40 - 120 * M.suave(t / 1.2), a, esc, centro=True)


def barra_accion(img, t):
    a = M.env(t - 8.4, 18.4, .4, .4)
    if a <= 0:
        return
    n, lado = len(BOTONES), 74
    c = Image.new("RGBA", (n * (lado + 10) + 18, lado + 22), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, c.width - 1, c.height - 1), radius=10, fill=(14, 10, 8, 200), outline=M.ORO + (255,), width=2)
    for i, ico in enumerate(BOTONES):
        x, y = 12 + i * (lado + 10), 11
        k = max([1 - M.clamp((t - tp) / .35) for tp, b in PULSA if b == i and t >= tp] + [0])
        im = ico.resize((lado, lado), Image.LANCZOS)
        if k > 0:
            im = Image.blend(im, Image.new("RGBA", im.size, (255, 255, 200, 255)), .45 * k)
        c.alpha_composite(im, (x, y))
        d.rectangle((x - 1, y - 1, x + lado, y + lado), outline=(255, 220, 90, int(120 + 135 * k)) if k > 0 else (90, 80, 60, 255),
                    width=3 if k > 0 else 2)
        d.text((x + 4, y + 2), str(i + 1), font=M.fuente("friz", 18), fill=(255, 255, 255, 230), stroke_width=2, stroke_fill=(0, 0, 0, 255))
    M.pegar(img, c, (W - c.width) / 2, H - c.height - 34, a)


def barra_lanzar(img, t):
    k = (t - T_DESOLLAR) / D_DESOLLAR
    a = M.env(t - T_DESOLLAR + .15, D_DESOLLAR + .45, .15, .3)
    if a <= 0:
        return
    bw, bh = 420, 30
    c = Image.new("RGBA", (bw + 12, bh + 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, bw + 11, bh + 11), radius=6, fill=(0, 0, 0, 220), outline=(200, 200, 210, 255), width=2)
    hecho = k >= 1
    col = (40, 220, 60) if hecho else (255, 180, 0)
    d.rectangle((6, 6, 6 + int(bw * M.clamp(k)), 6 + bh), fill=col + (255,))
    s = "Desollando" if not hecho else "Desollado"
    f = M.fuente("friz", 22)
    d.text(((c.width - M.texto_ancho(f, s)) / 2, 8), s, font=f, fill=(255, 255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0, 255))
    M.pegar(img, c, (W - c.width) / 2, H - 190, a)


def capa2d(img, t):
    # rótulo de la zona al acercarse
    if t < 4.2:
        M.rotulo(img, t - .5, A(t, "volcan"), "CRÁTER DE UN'GORO", "farmeo: cuero de demosaurio", dur=3.4)
    # placas con barra de vida
    dv, dl = vida(t, DANO_D, VIDA_D), vida(t - .45, DANO_D, VIDA_D)
    a_d = M.env(t - 4.4, 16.0, .25, .5)
    gv, gl = vida(t, DANO_G, VIDA_G), vida(t - .45, DANO_G, VIDA_G)
    a_g = M.env(t - 8.6, 12.0, .25, .5)
    xyd, xyg = A(t, "devil"), A(t, "grunt")
    if xyd and xyg and a_g > 0 and abs(xyd[0] - xyg[0]) < 250 and abs(xyd[1] - xyg[1]) < 110:
        # cuerpo a cuerpo las placas se enciman: se abren a los lados (como el juego apila las placas)
        mx, lado = (xyd[0] + xyg[0]) / 2, 1 if xyd[0] >= xyg[0] else -1
        y0 = min(xyd[1], xyg[1])
        xyd, xyg = (mx + lado * 125, y0), (mx - lado * 125, y0)
    placa(img, t, xyd, "Demosaurio", "55  Élite", dv, max(dv, dl), M.ROJO_PNJ, a_d)
    placa(img, t, xyg, "Tú", "60  Guerrero orco", gv, max(gv, gl), M.VERDE_PNJ, a_g)
    # emote del rugido
    if 6.0 <= t <= 9.0:
        xy = A(t, "devil")
        if xy:
            M.pegar(img, texto("¡El Demosaurio ruge con furia!", 30, (255, 128, 64), 3), xy[0], xy[1] - 150,
                    M.env(t - 6.0, 3.0, .2, .4), 1.0, centro=True)
    # números de daño
    for i, (ti, dmg, crit) in enumerate(DANO_D):
        lado = (-1) ** i * (30 + 10 * (i % 3))
        flota(img, t - ti, sube(A(ti, "devil")), f"{dmg:,}".replace(",", " "), (255, 255, 255) if not crit else (255, 220, 40),
              84 if crit else 50, crit, lado)
        if crit and 0 <= t - ti <= 1.0:
            xy = A(ti, "devil")
            if xy:
                M.pegar(img, texto("¡CRÍTICO!", 30, (255, 90, 40), 3), xy[0] + lado, xy[1] - 210 - 40 * M.suave((t - ti) / 1.0),
                        1 - M.clamp((t - ti - .7) / .3), 1.0, centro=True)
    for ti, dmg in DANO_G:
        if dmg:
            flota(img, t - ti, A(ti, "grunt"), f"-{dmg:,}".replace(",", " "), (255, 50, 40), 46, False, -40)
        else:
            flota(img, t - ti, A(ti, "grunt"), "PARADA", (255, 255, 255), 44, True, -30)
    barra_accion(img, t)
    # muerte y desuello
    if 20.3 <= t <= 22.3:
        xy = A(20.3, "devil")
        if xy:
            M.pegar(img, texto("Demosaurio muere.", 30, (255, 255, 255), 3), xy[0], xy[1] - 40, M.env(t - 20.3, 2.0, .2, .4), 1.0, centro=True)
    barra_lanzar(img, t)
    T_R = 20.4                                           # el rastreador cuenta desde aquí: los tiempos van relativos
    obj = [("Demosaurios abatidos: 1/1", .2, .9),
           ("Cuero de demosaurio: " + ("1/1" if t >= T_VUELA + 1.4 else "0/1"), .5, T_VUELA + 1.4 - T_R)]
    M.rastreador(img, t - T_R, "Farmeo · Un'Goro", obj, dur=9.0, x=RASTR[0], y=RASTR[1])
    M.vuela(img, t - T_VUELA, A(T_VUELA, "devil") or (W / 2, H / 2), (RASTR[0] + 40, RASTR[1] + 140), CUERO, dur=1.3, curva=-.25, tam=78)
    M.tooltip(img, t - (T_VUELA + 1.5), 1120, 600, CUERO, "Cuero de demosaurio", [("Material de comercio", (255, 255, 255)),
                                                                              ("Se apila hasta 10", (255, 255, 255))], dur=3.2)
    # el primo
    if t >= 25.6:
        xy = A(t, "primo")
        a = M.env(t - 25.6, 6.0, .3, .3)
        if xy:
            placa(img, t, xy, "Demosaurio", "55  Élite", 1.0, 1.0, M.ROJO_PNJ, a)
            M.pegar(img, texto("…y su primo ya viene", 40, (255, 255, 255), 4, "morpheus"), xy[0], xy[1] - 170, a * M.suave((t - 26.0) / .4),
                    .9 + .1 * M.rebote((t - 26.0) / .3), centro=True)


def sacude(fr, t):
    """sacudida de cámara del rugido (6.2-7.9 s) y de los críticos."""
    amp = 0.0
    if 6.2 <= t <= 7.9:
        amp = 9 * (1 - (t - 6.2) / 1.7)
    for ti, _, crit in DANO_D:
        if crit and 0 <= t - ti < .25:
            amp = max(amp, 7 * (1 - (t - ti) / .25))
    if amp <= .2:
        return fr
    rnd = random.Random(int(t * 1000))
    dx, dy = rnd.uniform(-amp, amp), rnd.uniform(-amp, amp)
    m = np.float32([[1.02, 0, -W * .01 + dx], [0, 1.02, -H * .01 + dy]])
    return cv2.warpAffine(fr, m, (W, H), borderMode=cv2.BORDER_REFLECT)


def cuadro(fr, t):
    fr = sacude(fr, t)
    img = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).convert("RGBA")
    capa2d(img, t)
    return cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR)


def main():
    cap = cv2.VideoCapture(REND)
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    if "--cuadros" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--cuadros") + 1:]]
        for t in ts:
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * FPS))
            ok, fr = cap.read()
            cv2.imwrite(os.path.join(AQUI, "render", f"_pelea_{t:05.1f}.jpg"), cuadro(fr, t))
        return
    gancho = "--gancho" in sys.argv            # GANCHO del video (8-dic): render/gancho.mp4 sin audio + gancho_sfx.json para PISTAS
    dst = os.path.join(AQUI, "render", "gancho.mp4") if gancho else os.path.join(os.path.dirname(AQUI), "salida", "wow_oro_60_PELEA_PRUEBA.mp4")
    p = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-framerate", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", dst], stdin=subprocess.PIPE)
    for i in range(n):
        ok, fr = cap.read()
        if not ok:
            break
        p.stdin.write(cuadro(fr, i / FPS).tobytes())
    p.stdin.close(); p.wait()
    if gancho:
        import json
        json.dump([[round(t, 3), k, v] for t, k, v in eventos()], open(dst.replace(".mp4", "_sfx.json"), "w"), indent=0)
    else:
        sonido(dst)
    print(dst)


SFX_B = r"E:\FabricaAnimaciones\sfx_biblioteca"


def eventos():
    """(segundo, sfx de la biblioteca, volumen): golpes, parada, rugidos, caída y botín."""
    ev = [(ti, "tes_armas_poderosas__golpe_metal", .9 if c else .55) for ti, _, c in DANO_D]
    ev += [(ti, "wow_estofado_poniente__impacto" if d else "wow_tres_noches__espada", .6) for ti, d in DANO_G]
    ev += [(6.0, "estres_cuerpo__rugido", .9), (26.0, "estres_cuerpo__rugido", .45), (20.3, "wow_estofado_poniente__impacto", 1.0),
           (T_VUELA + 1.3, "tes_cosas_inutiles__monedas_b", .7)]
    return ev


def sonido(dst):
    """SFX de la biblioteca (prueba): cada evento en su segundo."""
    ev = eventos()
    f = {k: os.path.join(SFX_B, k + ".mp3") for _, k, _ in ev}
    args, fil = [FFMPEG, "-v", "error", "-y", "-i", dst], []
    for i, (ti, k, vol) in enumerate(ev):
        args += ["-i", f[k]]
        ms = int(ti * 1000)
        fil.append(f"[{i + 1}:a]atrim=0:2.5,volume={vol},adelay={ms}|{ms}[a{i}]")
    fil.append("".join(f"[a{i}]" for i in range(len(ev))) + f"amix=inputs={len(ev)}:normalize=0,apad,atrim=0:{900 / FPS}[s]")
    tmp = dst.replace(".mp4", "_sfx.mp4")
    args += ["-filter_complex", ";".join(fil), "-map", "0:v", "-map", "[s]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", tmp]
    subprocess.run(args, check=True)
    os.replace(tmp, dst)


if __name__ == "__main__":
    main()
