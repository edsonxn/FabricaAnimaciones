# -*- coding: utf-8 -*-
"""Montaje de la prueba del kit ATLAS 3D: une las tomas 3D (render/*.mp4), pone la capa 2D (nucleo/mg_atlas.py) anclada a
los puntos 3D (render/*.anclas.json), aplica el acabado de cámara y mezcla voz + OST + SFX → salida/kit_atlas3d_MASTER.mp4

    python videos/_kit_atlas3d/montaje.py [--audio] [--cuadros 12.5 30 ...]
--audio solo rehace la mezcla; --cuadros saca JPEG de esos segundos (revisión) sin hacer el video.
"""
import json
import math
import os
import subprocess
import sys

import cv2
import numpy as np
import soundfile as sf
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
import mg_atlas as M  # noqa: E402

FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe"
FPS, W, H = 30, 1920, 1080
TOTAL = 89.0
SFXD = r"E:\FabricaAnimaciones\sfx_biblioteca"
INICIOS = [2.2, 10.9, 20.4, 28.5, 32.0, 41.6, 49.6, 56.6, 66.0, 75.3]          # arranque de cada frase de voz
FR = json.load(open(os.path.join(AQUI, "voz", "frases.json"), encoding="utf-8"))
# tramos de video: (desde, hasta, archivo, segundo del archivo que cae en `desde`)
TRAMOS = [(0.0, 10.6, "A_intro", 0), (10.6, 41.3, "B_crestagrana", 0), (41.3, 56.0, "C_cartas", 0), (56.0, 66.0, "D_corte", 0),
          (66.0, 75.0, "E_bolvar", 0), (75.0, TOTAL, "F_final", 0)]


def w(i, palabra, extra=0.0):
    """segundo global en que la frase i dice la palabra (comparación sin acentos ni signos)."""
    import unicodedata
    lim = lambda s: "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalnum())  # noqa: E731
    for p, s, _ in FR[i]["palabras"]:
        if lim(palabra) in lim(p):
            return INICIOS[i] + s + extra
    raise KeyError(f"frase {i}: no encuentro «{palabra}»")


RET = {k: Image.open(os.path.join(AQUI, "render", "retratos", f"ret_{k}.png")).convert("RGBA") for k in ("orco", "gnoll", "dragon")}
CARTA = Image.open(os.path.join(RAIZ, "nucleo", "datos", "iconos_wow", "inv_letter_15.jpg")).convert("RGBA")
ROJO, MORADO, AZUL = (226, 90, 70), (190, 150, 255), (120, 170, 255)


def capa2d(img, g, A):
    """dibuja la interfaz del segundo global g. A(id) = (x, y) del ancla en el tramo actual o None."""
    M.insignia(img, g - .6)
    act, tc = (1, 11.0) if g < 41.3 else ((2, 41.3) if g < 56.0 else (3, 56.0))
    M.capitulos(img, g - .8, 3, act if g >= 11.0 else 0, t_cambio=g - .8 - (g - tc) if g >= tc else None)
    # A · continente
    M.rotulo(img, g - 5.4, A("elwynn"), "BOSQUE DE ELWYNN", "el corazón de Ventormenta", dur=4.6, color=AZUL, lado="izq")
    M.rotulo(img, g - 6.2, A("crestagrana"), "MONTAÑAS CRESTAGRANA", "al este de Elwynn", dur=4.0, lado="arriba")
    # B · Crestagrana
    M.banner(img, g - 11.0, "I", "EL ASEDIO", "Montañas Crestagrana", dur=3.6)
    M.rotulo(img, g - 12.6, A("lago"), "VILLA DEL LAGO", "a orillas del Lago Sempiterno", dur=6.6)
    M.dialogo(img, g - w(1, "Vivimos", -.7), "Magistrado Solomon", "Vivimos bajo un asedio constante.", dur=5.0, x=1150, y=250, ancho=600)
    M.rotulo(img, g - w(2, "estepas", -.2), A("estepas"), "LAS ESTEPAS ARDIENTES", "al norte", dur=3.6, color=ROJO, lado="izq")
    M.rastreador(img, g - 21.4, "Amenazas de Villa del Lago",
                 [("Orcos Roca Negra", w(2, "orcos") - 21.4, None), ("Gath'Ilzogg", w(3, "Gath") - 21.4, None),
                  ("Gnolls Pielsombra", w(4, "Piel") - 21.4, None), ("Brujo Morganth", w(4, "Morgans") - 21.4, None)],
                 dur=41.0 - 21.4, x=1440, y=150)
    M.rotulo(img, g - w(2, "Petravista", -.3), A("petravista"), "FUERTE DE PETRAVISTA", "en manos de la Roca Negra", dur=3.2,
             color=ROJO, lado="izq")
    M.rotulo(img, g - w(3, "Gath", -.3), A("gath"), "GATH'ILZOGG", "dirige los ataques", dur=3.4, color=ROJO, lado="arriba", linea=40)
    M.rotulo(img, g - w(4, "Piel", -.2), A("pielsombra"), "GNOLLS PIELSOMBRA", "", dur=3.4, color=MORADO, lado="abajo")
    M.rotulo(img, g - w(4, "Morgans", -.3), A("morganth"), "MORGANTH", "el brujo de la torre", dur=3.6, color=MORADO, lado="arriba")
    # C · cartas
    M.banner(img, g - 41.6, "II", "LAS CARTAS", "Poniente y el Ocaso", dur=3.0)
    M.tooltip(img, g - w(5, "Escribió", -.2), 120, 330, CARTA, "Carta del Magistrado Solomon",
              [("Objeto de misión", (255, 255, 255)), ('"Petición de ayuda urgente"', (255, 209, 0))], dur=4.4)
    M.rotulo(img, g - w(5, "Poniente", -.1), A("centinela"), "PÁRAMOS DE PONIENTE", "", dur=55.6 - w(5, "Poniente"), color=AZUL, lado="izq")
    M.rotulo(img, g - w(5, "Oscura", -.1), A("oscura"), "VILLA OSCURA", "Bosque del Ocaso", dur=55.6 - w(5, "Oscura"), color=MORADO,
             lado="abajo")
    ce, os_ = A("centinela"), A("oscura")
    M.sello(img, g - w(6, "no", -.45), (ce[0] - 70, ce[1] - 70) if ce else None, "NEGADA", dur=55.6 - w(6, "no"))
    M.sello(img, g - w(6, "no", .05), (os_[0] + 80, os_[1] - 40) if os_ else None, "NEGADA", dur=55.6 - w(6, "no"), giro=9)
    # D · corte
    M.banner(img, g - 56.4, "III", "EL VUELO NEGRO", "Montaña Roca Negra", dur=2.9)
    M.esquematico(img, g - 56.2, "MONTAÑA ROCA NEGRA", "la montaña vista en corte", dur=9.6)
    M.rotulo(img, g - w(7, "orcos", -.1), A("orcos"), "CLAN ROCA NEGRA", "abajo", dur=8.4, color=ROJO, lado="abajo", linea=30)
    M.rotulo(img, g - w(7, "Vuelo", -.2), A("dragones"), "EL VUELO NEGRO", "arriba", dur=3.9, color=MORADO, lado="arriba", linea=40)
    M.conector(img, g - w(7, "Detrás", 0), A("dragones"), A("orcos"), "CONTROLA", dur=65.6 - w(7, "Detrás"), curva=-.35)
    # E · Bolvar
    M.rotulo(img, g - w(8, "Bolvar", -.4), A("bolvar"), "ALTO SEÑOR BOLVAR FORDRAGÓN", "Ciudad de Ventormenta", dur=3.1,
             lado="arriba", linea=50)
    M.cita(img, g - w(8, "Dragones", -.25), "¿Dragones? ¡No es posible!", "Alto señor Bolvar Fordragón",
           dur=w(8, "Lo") - w(8, "Dragones") + .1)
    M.sello(img, g - w(8, "era", -.1), (W // 2, H // 2), "LO ERA", dur=74.9 - w(8, "era"), color=(170, 26, 20), giro=-8, tam=1.3)
    # F · final
    M.rotulo(img, g - w(9, "Orcos", -.2), A("orcos"), "ORCOS", "en las montañas", dur=2.0, color=ROJO, lado="arriba", linea=40)
    M.rotulo(img, g - w(9, "gnolls", -.2), A("gnolls"), "GNOLLS", "en los caminos", dur=1.8, color=MORADO, lado="arriba", linea=40)
    t_tab = w(9, "dragones", -.1)
    M.rotulo(img, g - t_tab, A("dragones"), "DRAGONES", "encima", dur=1.0, color=MORADO, lado="abajo", linea=30)
    M.tablero(img, g - (t_tab + .9), "AMENAZAS DE VILLA DEL LAGO",
              [(RET["orco"], "Orcos Roca Negra", "Fuerte de Petravista", 0, None, 0),
               (RET["gnoll"], "Gnolls Pielsombra", "Torre de Ilgalar", .25, None, 0),
               (RET["dragon"], "Vuelo Negro", "Montaña Roca Negra", .5, None, 0),
               (None, "Aliados", "Poniente y el Ocaso", w(9, "aliado") - (t_tab + .9) - .5, "NINGUNO", w(9, "aliado") - (t_tab + .9) + .2)],
              dur=w(9, "Por") - (t_tab + .9) - .1)
    M.rotulo(img, g - w(9, "Villa", -.2), A("lago"), "VILLA DEL LAGO", "bajo asedio", dur=TOTAL - w(9, "Villa"), lado="arriba")
    if g >= 86.0:
        fin(img, g - 86.0)


def fin(img, t):
    from PIL import ImageDraw
    a = M.env(t, 3.0, .6, .01)
    capa = Image.new("RGBA", (W, H), (10, 7, 5, int(170 * a)))
    d = ImageDraw.Draw(capa)
    f1, f2 = M.fuente("cinzel", 64, "Black"), M.fuente("cinzel", 24, "Bold")
    for i, l in enumerate(["¿POR QUÉ VILLA DEL LAGO", "VIVE BAJO ASEDIO?"]):
        d.text(((W - M.texto_ancho(f1, l)) / 2, 400 + i * 84), l, font=f1, fill=(250, 232, 190, int(255 * a)))
    s = "KIT ATLAS 3D · PRUEBA"
    d.text(((W - M.texto_ancho(f2, s)) / 2, 600), s, font=f2, fill=M.ORO + (int(255 * a),))
    img.alpha_composite(capa)


# ------------------------------------------------------------------ video
class Tramo:
    def __init__(self, desde, hasta, nombre, off):
        self.desde, self.hasta, self.nombre, self.off = desde, hasta, nombre, off
        self.cap = cv2.VideoCapture(os.path.join(AQUI, "render", nombre + ".mp4"))
        self.an = json.load(open(os.path.join(AQUI, "render", nombre + ".anclas.json")))["anclas"]
        self.i = -1
        self.fr = None

    def cuadro(self, g):
        k = int(round((g - self.desde + self.off) * FPS))
        k = max(0, min(k, len(self.an) - 1))
        while self.i < k:
            ok, f = self.cap.read()
            if not ok:
                break
            self.fr = f; self.i += 1
        return self.fr, self.an[min(k, len(self.an) - 1)]


def zoom_blur(fr, k):
    """zambullida: acerca y desenfoca (k 0..1)."""
    if k <= 0:
        return fr
    s = 1 + .35 * k
    h, w = fr.shape[:2]
    m = cv2.getRotationMatrix2D((w / 2, h / 2), 0, s)
    z = cv2.warpAffine(fr, m, (w, h), borderMode=cv2.BORDER_REFLECT)
    return cv2.GaussianBlur(z, (0, 0), 1 + 14 * k)


def componer(g, tramos, ultimo):
    tr = next(t for t in tramos if t.desde <= g < t.hasta + 1e-6)
    fr, an = tr.cuadro(g)
    fr = M.gradacion(M.tiltshift(fr, .75 if tr.nombre != "D_corte" else .35))
    # transición: al entrar a un tramo, el cuadro anterior se zambulle y se funde
    T = .45
    dentro = g - tr.desde
    if dentro < T and tr.desde > 0 and ultimo.get("prev") is not None:
        k = M.suave(dentro / T)
        a = zoom_blur(ultimo["prev"], .6 + .4 * k)
        b = zoom_blur(fr, (1 - k) * .7) if k < 1 else fr
        fr = cv2.addWeighted(a, 1 - k, b, k, 0)
    else:
        ultimo["prev"] = fr
    img = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).convert("RGBA")

    def A(i):
        v = an.get(i)
        return (v[0], v[1]) if v and v[2] else None
    capa2d(img, g, A)
    return cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR)


def video(destino):
    tramos = [Tramo(*t) for t in TRAMOS]
    p = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-framerate", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", destino],
                         stdin=subprocess.PIPE)
    ultimo = {}
    n = int(TOTAL * FPS)
    for i in range(n):
        g = i / FPS
        # al cambiar de tramo, conservar el último cuadro del anterior para la transición
        p.stdin.write(componer(g, tramos, ultimo).tobytes())
        if i % 300 == 0:
            print(f"  {i}/{n}", flush=True)
    p.stdin.close(); p.wait()


# ------------------------------------------------------------------ audio
SR = 48000


def cargar(ruta):
    import librosa
    y, _ = librosa.load(ruta, sr=SR, mono=False)
    if y.ndim == 1:
        y = np.stack([y, y])
    return y


def audio(destino):
    n = int(TOTAL * SR)
    voz = np.zeros((2, n), np.float32)
    for i, t in enumerate(INICIOS):
        y = cargar(os.path.join(AQUI, "voz", f"f{i:02d}.mp3"))
        a = int(t * SR); voz[:, a:a + y.shape[1]] += y[:, :n - a]
    voz *= 10 ** (-1 / 20) / (np.abs(voz).max() + 1e-6)
    # música: Crestagrana → (corte y Bolvar) Estepas Ardientes → Crestagrana; cruces de 1.5 s
    m1 = cargar(os.path.join(AQUI, "audio", "ost_redridge.wav"))[:, int(4 * SR):]
    m2 = cargar(os.path.join(AQUI, "audio", "ost_estepas.wav"))
    mus = np.zeros((2, n), np.float32)
    t = np.arange(n) / SR
    k2 = np.clip((t - 55.2) / 1.5, 0, 1) * np.clip((75.8 - t) / 1.5, 0, 1)
    mus += m1[:, :n] * (1 - k2) if m1.shape[1] >= n else np.pad(m1, ((0, 0), (0, n - m1.shape[1])))[:, :n] * (1 - k2)
    seg2 = m2[:, :n] if m2.shape[1] >= n else np.pad(m2, ((0, 0), (0, n - m2.shape[1])))
    mus += np.roll(seg2, int(55.2 * SR), axis=1) * k2
    mus /= np.abs(mus).max() + 1e-6
    # ducking bajo la voz
    env = np.abs(voz).mean(0)
    env = np.convolve(env, np.ones(int(.25 * SR)) / int(.25 * SR), mode="same")
    duck = 1 - .55 * np.clip(env / (env.max() * .08 + 1e-6), 0, 1)
    nivel = .30 * duck
    nivel *= np.clip(t / 1.5, 0, 1) * np.clip((TOTAL - t) / 2.5, 0, 1)
    mus *= nivel
    # efectos
    sfx = np.zeros((2, n), np.float32)

    def pon(nombre, tg, vol=.5):
        y = cargar(os.path.join(SFXD, nombre))
        a = int(tg * SR)
        if a >= n:
            return
        sfx[:, a:a + y.shape[1]] += (y[:, :n - a] / (np.abs(y).max() + 1e-6)) * vol
    for tg in (10.45, 41.15, 55.85, 65.85, 74.85):
        pon("duo_promo_60__whoosh_a.mp3", tg - .15, .35)
    pon("tes_exploits_rotos__mision_a.mp3", w(1, "Vivimos", -.75), .45)
    pon("duo_promo_60__mueble_a.mp3", 10.6 + 15.3, .35)
    pon("duo_promo_60__mueble_a.mp3", 10.6 + 15.8, .3)
    pon("tes_misiones_daedricas__navaja.mp3", w(4, "Morgans", -.3), .35)
    pon("duo_promo_60__pasa_b.mp3", w(5, "Escribió", -.2), .4)
    pon("mods_ia_fusion__sello.mp3", w(6, "no", -.27), .6)
    pon("tes_misiones_nunca__sello.mp3", w(6, "no", .23), .6)
    pon("agotado_cortisol__villano.mp3", w(7, "Vuelo", -.3), .45)
    pon("duo_promo_60__pagina.mp3", w(8, "Dragones", -.3), .35)
    pon("tes_misiones_nunca__sello.mp3", w(8, "era", .08), .6)
    t_tab = w(9, "dragones", -.1) + .9
    for k in (0, .25, .5):
        pon("duo_promo_60__tarjeta.mp3", t_tab + k, .35)
    pon("mods_ia_fusion__sello.mp3", w(9, "aliado", .2) + .18, .6)
    pon("er_radagon_atrocidades__campana.mp3", 85.9, .4)
    mezcla = voz + mus + sfx
    mezcla /= max(1.0, np.abs(mezcla).max() / .97)
    sf.write(destino, mezcla.T, SR)


if __name__ == "__main__":
    a = sys.argv[1:]
    sal = os.path.join(AQUI, "salida"); os.makedirs(sal, exist_ok=True)
    if "--cuadros" in a:
        ts = [float(x) for x in a[a.index("--cuadros") + 1:]]
        tramos = [Tramo(*t) for t in TRAMOS]
        os.makedirs(os.path.join(AQUI, "render", "rev_montaje"), exist_ok=True)
        for g in ts:
            for tr in tramos:
                tr.cap.set(cv2.CAP_PROP_POS_FRAMES, 0); tr.i = -1
            fr = componer(g, tramos, {})
            cv2.imwrite(os.path.join(AQUI, "render", "rev_montaje", f"m_{g:05.1f}.jpg"), fr)
        sys.exit()
    wav = os.path.join(sal, "mezcla.wav")
    audio(wav)
    print("audio listo", flush=True)
    if "--audio" not in a:
        video(os.path.join(sal, "_video.mp4"))
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", os.path.join(sal, "_video.mp4"), "-i", wav, "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "256k", "-shortest", "-movflags", "+faststart", os.path.join(sal, "kit_atlas3d_MASTER.mp4")], check=True)
    print("MASTER:", os.path.join(sal, "kit_atlas3d_MASTER.mp4"))
