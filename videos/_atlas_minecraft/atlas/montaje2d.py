# -*- coding: utf-8 -*-
"""Montaje de la demo _atlas_minecraft (forma de _atlas_tes_modelos/atlas/montaje2d.py): A (0-2,8) + B (2,6-30) fundidas
bajo el desenfoque de pantalla + capa 2D con la INTERFAZ DEL JUEGO (letra bitmap de Minecraft, nucleo/atlas3d/minecraft/
letra.py; sprites de textures/gui) + audio OFICIAL (C418 «Minecraft», siseo, explosión, cerdo, pasos) + la narración.
  python videos/_atlas_minecraft/atlas/montaje2d.py [--cuadros 6 11 22 …]   → render/atlas_minecraft.mp4
Piezas 2D (textos oficiales de lang/es_mx.json donde los hay):
  título «Llanura» (como /title) · barra de objetos con objetos del juego · tooltip del modelo del cerdo (alto ⇄ ancho) ·
  aviso «¡Progreso realizado!» con la cara del creeper · barra de jefe de la mecha (1,5 s → 0) · subtítulos del juego
  («Gruñido de cerdo», «Creeper siseando», «Explosión») · medallón del creeper sobre el cráter del mapa.
"""
import os
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(AQUI)))
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
sys.path.insert(0, os.path.join(RAIZ, "nucleo", "atlas3d", "minecraft"))
sys.path.insert(0, AQUI)
import mg_atlas as M  # noqa: E402
import mg_atlas_ref as G  # noqa: E402
import letra as L  # noqa: E402
from tiempos import T, A1, B0, FIN, VOZ, VOZ0  # noqa: E402

FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe"
FPS, W, H = 30, 1920, 1080
R3 = os.path.join(AQUI, "render", "_3d")
AU = os.path.join(os.path.dirname(AQUI), "audio_juego")
VOZF = os.path.join(os.path.dirname(AQUI), "voz", f"narracion_{VOZ}.mp3")
TEX = os.path.join(L.MC, "textures")
VERDE_MC = (85, 255, 85)


class Video:
    def __init__(self, ruta):
        self.cap, self.i, self.f = cv2.VideoCapture(ruta), -1, None
        self.n = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))

    def cuadro(self, k):
        k = min(max(k, 0), self.n - 1)
        if k < self.i or k > self.i + 30:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, k)
            self.i = k - 1
        while self.i < k:
            ok, g = self.cap.read()
            if not ok:
                break
            self.f, self.i = g, self.i + 1
        return self.f


def rgba(bgr):
    return Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)).convert("RGBA")


VA, VB = Video(os.path.join(R3, "A.mp4")), Video(os.path.join(R3, "B.mp4"))
AN = M.Anclas(os.path.join(R3, "B.anclas.json"))


def P(t, i):
    return AN.P(t - B0, i, 200)


def retrato_de_B(t, ancla, lado, dy=0):
    """medallón recortado de la PROPIA toma B alrededor de un ancla."""
    xy = P(t, ancla) or (W / 2, H / 2)
    x = int(min(max(xy[0], lado / 2), W - lado / 2))
    y = int(min(max(xy[1] + dy, lado / 2), H - lado / 2))
    return rgba(VB.cuadro(int(round((t - B0) * FPS)))).crop((x - lado // 2, y - lado // 2, x + lado // 2, y + lado // 2))


RET_CREEPER = retrato_de_B(T["creeper"] + .45, "cerdo", 420, 40)


def halo(pieza, r=6, k=.75):
    """contorno oscuro difuso detrás de la letra (se lee sobre cualquier fondo, §R72)."""
    a = pieza.getchannel("A").filter(ImageFilter.MaxFilter(2 * (r // 2) + 1)).filter(ImageFilter.GaussianBlur(r))
    s = Image.new("RGBA", pieza.size, (0, 0, 0, 0))
    s.putalpha(a.point(lambda v: int(v * k)))
    s.alpha_composite(pieza)
    return s


def con_margen(im, m):
    o = Image.new("RGBA", (im.width + 2 * m, im.height + 2 * m), (0, 0, 0, 0))
    o.paste(im, (m, m))
    return o


# ------------------------------------------------------------------------------------------------ piezas del juego
def titulo(img, t, t0, grande, chico, dur=3.6):
    """como /title: fundido 0,5 s, se queda, se va en 1 s; letra ×8 y subtítulo ×4."""
    a = M.env(t - t0, dur, .5, 1.0)
    if a <= 0:
        return
    g = halo(con_margen(L.texto(grande, 8), 16), 10, .55)
    s = halo(con_margen(L.texto(chico, 4, L.GRIS), 12), 7, .6)
    M.pegar(img, g, W / 2 - g.width / 2, 250 - g.height / 2, a)
    M.pegar(img, s, W / 2 - s.width / 2, 250 + 62, a)


def tooltip(lineas, esc=3):
    """tooltip del juego: fondo casi negro morado, marco de degradado morado, 1.ª línea blanca y las demás de color."""
    ws = [L.ancho(s) for s, _ in lineas]
    w = max(ws) + 8
    h = 4 + 10 + 2 + 10 * (len(lineas) - 1) + 2
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle((1, 0, w - 2, h - 1), fill=(16, 0, 16, 240))
    d.rectangle((0, 1, w - 1, h - 2), fill=(16, 0, 16, 240))
    for y in range(1, h - 1):                          # marco: de (80, 0, 255) arriba a (40, 0, 127) abajo
        k = (y - 1) / max(h - 3, 1)
        c = (int(80 - 40 * k), 0, int(255 - 128 * k), 255)
        d.point((1, y), c)
        d.point((w - 2, y), c)
    d.line((1, 1, w - 2, 1), fill=(80, 0, 255, 255))
    d.line((1, h - 2, w - 2, h - 2), fill=(40, 0, 127, 255))
    im = im.resize((w * esc, h * esc), Image.NEAREST)
    y = 3
    for i, (s, col) in enumerate(lineas):
        tx = L.texto(s, esc, col)
        im.alpha_composite(tx, (4 * esc, (y - 3) * esc))
        y += 12 if i == 0 else 10
    return im


TIP_CERDO = tooltip([("Modelo del cerdo", L.BLANCO), ("Notch cambió el alto", L.GRIS), ("por el ancho: ¡de pie!", L.GRIS),
                     ("Agosto de 2009", (85, 85, 255))], 4)
TIP_CREEPER = tooltip([("Creeper", VERDE_MC), ("Llegó en la versión", L.GRIS), ("0.24_SURVIVAL_TEST", L.GRIS)], 4)


def aviso_progreso(img, t, t0, titulo_, nombre, dur=3.4):
    """toast de logro: entra desde la derecha (0,4 s), se queda y sale; cara del creeper de su textura."""
    s = t - t0
    if s < 0 or s > dur:
        return
    esc = 3
    base = L.sprite("gui/sprites/toast/advancement.png", esc)
    cara = Image.open(os.path.join(TEX, "entity", "creeper", "creeper.png")).convert("RGBA").crop((8, 8, 16, 16))
    base.alpha_composite(cara.resize((16 * esc, 16 * esc), Image.NEAREST), (8 * esc, 8 * esc))
    base.alpha_composite(L.texto(titulo_, esc, L.AMARILLO), (30 * esc, 4 * esc))
    base.alpha_composite(L.texto(nombre, esc, L.BLANCO), (30 * esc, 15 * esc))
    k = M.suave(s / .45) * M.suave((dur - s) / .45)
    x = W - (base.width + 24) * k
    M.pegar(img, base, x, 24, 1.0)


def barra_jefe(img, t, t0, t1, nombre):
    """barra de jefe verde de la mecha: 1,5 s de juego (30 ticks) que se vacían hasta la explosión."""
    if t < t0 - .2 or t > t1 + .25:
        return
    a = M.suave((t - t0 + .2) / .3) * (1 - M.suave((t - t1) / .25))
    f = min(max((t - t0) / (t1 - t0), 0), 1)
    esc = 4
    fondo = L.sprite("gui/sprites/boss_bar/green_background.png", esc)
    prog = L.sprite("gui/sprites/boss_bar/green_progress.png", esc)
    ww = int(prog.width * (1 - f))
    if ww > 0:
        fondo.alpha_composite(prog.crop((0, 0, ww, prog.height)))
    resta = 1.5 * (1 - f)
    tx = halo(con_margen(L.texto(f"{nombre}  {resta:.1f} s".replace(".", ","), 3), 8), 5, .6)
    M.pegar(img, tx, W / 2 - tx.width / 2, 40, a)
    M.pegar(img, fondo, W / 2 - fondo.width / 2, 40 + tx.height - 6, a)


def subtitulos(img, t, lista):
    """subtítulos del juego (abajo a la derecha): caja negra, el texto pasa de blanco a gris en 3 s."""
    vivos = [(s, t0) for s, t0, dur in lista if t0 <= t <= t0 + dur]
    esc = 3
    y = H - 230
    for s, t0 in reversed(vivos):
        k = min((t - t0) / 3.0, 1)
        g = int(255 - 155 * k)
        tx = L.texto(s, esc, (g, g, g), sombra=False)
        caja = Image.new("RGBA", (tx.width + 10 * esc, tx.height + 1 * esc), (0, 0, 0, 205))
        caja.alpha_composite(tx, (5 * esc, 0))
        M.pegar(img, caja, W - 40 - caja.width, y - caja.height, 1.0)
        y -= caja.height + 2 * esc


OBJETOS = ["item/diamond_pickaxe.png", "item/diamond_sword.png", "block/torch.png", "item/bread.png", "item/wheat.png",
           "item/bow.png", "item/gunpowder.png", "item/apple.png", "item/cooked_porkchop.png"]
HOT = None


def barra_objetos(img, t, t0, t1, sel_t, nombre_sel):
    """barra de objetos del juego con objetos reales; en `sel_t` cambia a la espada y su nombre sube encima (2 s)."""
    global HOT
    a = M.suave((t - t0) / .4) * (1 - M.suave((t - t1) / .4))
    if a <= 0:
        return
    esc = 3
    if HOT is None:
        HOT = L.sprite("gui/sprites/hud/hotbar.png", esc)
        for i, o in enumerate(OBJETOS):
            ic = Image.open(os.path.join(TEX, *o.split("/"))).convert("RGBA").crop((0, 0, 16, 16))
            HOT.alpha_composite(ic.resize((16 * esc, 16 * esc), Image.NEAREST), ((3 + 20 * i) * esc, 3 * esc))
    im = HOT.copy()
    sel = L.sprite("gui/sprites/hud/hotbar_selection.png", esc)
    i = 1 if t >= sel_t else 0
    lien = Image.new("RGBA", (im.width + 2 * esc, im.height + 2 * esc), (0, 0, 0, 0))
    lien.alpha_composite(im, (esc, esc))
    lien.alpha_composite(sel, (20 * i * esc, 0))
    dy = (1 - M.suave((t - t0) / .4)) * 40
    M.pegar(img, lien, W / 2 - lien.width / 2, H - lien.height - 18 + dy, a)
    s = t - sel_t
    if 0 <= s <= 2.2:
        tx = L.texto(nombre_sel, esc, L.BLANCO)
        M.pegar(img, tx, W / 2 - tx.width / 2, H - lien.height - 18 - tx.height - 6, min(1, (2.2 - s) / .4))


def capa2d(img, t):
    titulo(img, t, T["zona0"] + .4, "Llanura", "Aldea de la llanura")
    barra_objetos(img, t, T["zona0"] + .9, T["vuelta"], T["sisear"] - .3, "Espada de diamante")
    p = P(t, "cerdo")
    a = M.env(t - (T["alto"] - .2), T["pie"] + 1.0 - (T["alto"] - .2), .25, .3)
    if p and a > 0:
        M.pegar(img, TIP_CERDO, min(p[0] + 150, W - TIP_CERDO.width - 30), p[1] - 40, a)
    aviso_progreso(img, t, T["nacio"] - .1, "¡Progreso realizado!", "Así nació el creeper", 3.4)
    barra_jefe(img, t, T["sisear"], T["boom"], "Creeper siseando")
    subtitulos(img, t, [("Gruñido de cerdo", T["cerdo"] + .15, 2.6), ("Gruñido de cerdo", T["pie"] + .05, 2.4),
                        ("Pasos", T["casi"] + .2, 2.2), ("Creeper siseando", T["sisear"], 3.8), ("Explosión", T["boom"], 3.0)])
    cm = P(t, "crater_mapa")
    t0m = T["mapa"] - .2
    G.medallon_lugar(img, t - t0m, cm and (cm[0], cm[1] - 170), RET_CREEPER, "", dur=FIN - t0m + .3, d=170, color=VERDE_MC)
    a = M.env(t - t0m - .35, FIN - t0m, .35, .3)
    if cm and a > 0:
        M.pegar(img, TIP_CREEPER, cm[0] + 85 + 34, cm[1] - 170 - TIP_CREEPER.height / 2, a)


def cuadro(t):
    if t < B0:
        f = VA.cuadro(int(round(t * FPS)))
    elif t > A1:
        f = VB.cuadro(int(round((t - B0) * FPS)))
    else:
        k = (t - B0) / (A1 - B0)
        f = cv2.addWeighted(VA.cuadro(int(round(t * FPS))), 1 - k, VB.cuadro(int(round((t - B0) * FPS))), k, 0)
    sg = float(np.interp(t, [1.25, 1.6, 2.0, 2.6, 2.85, 3.05, 29.2, 30], [0, 5, 9, 12, 6, 0, 0, 8]))
    if sg > .3:
        f = cv2.GaussianBlur(f, (0, 0), sg * f.shape[1] / 1920)
    img = rgba(f)
    capa2d(img, t)
    return cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR)


# audio: (archivo, inicio en el video, volumen dB, filtro extra)
TB = T["boom"]
SONIDOS = [("music_game_minecraft.wav", 0.0, -15, ""),
           (VOZF, VOZ0, 0, ""),
           ("dig_grass1.wav", T["zona0"], -12, ""), ("random_pop.wav", T["zona0"] + .3, -19, ""),
           ("dig_wood1.wav", T["zona0"] + .7, -17, ""), ("random_pop.wav", T["zona0"] + .9, -20, "asetrate=48000*1.2,aresample=48000"),
           ("random_pop.wav", T["cerdo"], -11, ""), ("mob_pig_say1.wav", T["cerdo"] + .15, -9, ""),
           ("mob_pig_say2.wav", T["pie"] + .05, -10, "asetrate=48000*0.85,aresample=48000"),
           ("ui_toast_in.wav", T["nacio"] - .1, -7, ""), ("ui_toast_out.wav", T["nacio"] + 3.0, -11, ""),
           *[(f"step_grass{1 + i % 4}.wav", T["casi"] + .2 + .42 * i, -17, "") for i in range(5)],
           ("random_fuse.wav", T["sisear"], -2, "asetrate=48000*0.76,aresample=48000"),     # 2,83 s → 3,72 s (cámara lenta)
           ("random_explode1.wav", TB, 0, ""), ("random_explode3.wav", TB + .06, -5, "")]


def audio(salida):
    ent, fil = [], []
    for i, (a, t0, db, ex) in enumerate(SONIDOS):
        ent += ["-i", a if os.path.isabs(a) else os.path.join(AU, a)]
        fil.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,{ex + ',' if ex else ''}volume={db}dB,"
                   f"adelay={int(t0 * 1000)}|{int(t0 * 1000)}[a{i}]")
    n = len(SONIDOS)
    fil.append("".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0,atrim=0:{FIN},"
               f"afade=t=in:d=0.4,afade=t=out:st={FIN - 1.6}:d=1.6,alimiter=limit=.9[m]")
    subprocess.run([FFMPEG, "-v", "error", "-y", *ent, "-filter_complex", ";".join(fil), "-map", "[m]", "-c:a", "pcm_s16le",
                    salida], check=True)


def main():
    out = os.path.join(AQUI, "render")
    if "--cuadros" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--cuadros") + 1:]]
        os.makedirs(os.path.join(out, "_cuadros2d"), exist_ok=True)
        for t in ts:
            cv2.imwrite(os.path.join(out, "_cuadros2d", f"m_{t:05.2f}.jpg"), cuadro(t))
        return
    mudo, wav = os.path.join(out, "_mudo.mp4"), os.path.join(out, "_audio.wav")
    audio(wav)
    p = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-framerate",
                          str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", mudo],
                         stdin=subprocess.PIPE)
    for i in range(int(FIN * FPS)):
        p.stdin.write(cuadro(i / FPS).tobytes())
    p.stdin.close()
    p.wait()
    final = os.path.join(out, "atlas_minecraft.mp4")
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", mudo, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-shortest", final], check=True)
    print(final)


if __name__ == "__main__":
    main()
