# -*- coding: utf-8 -*-
"""Montaje de la prueba del kit ATLAS 3D, v2 (2-dic-2026): une las tomas 3D (render/*.mp4), pone la interfaz del juego
(nucleo/mg_atlas.py) anclada a los puntos 3D (render/*.anclas.json), acabado de cámara y mezcla voz (Remy Eleven) + OST +
SFX → salida/kit_atlas3d_MASTER.mp4

    python videos/_kit_atlas3d/montaje.py [--audio] [--cuadros 12.5 30 ...]
--audio solo rehace la mezcla; --cuadros saca JPEG de esos segundos (revisión) sin hacer el video.

Cada amenaza tiene SU pieza de interfaz (no se repite el mismo estilo dos veces seguidas): Solomon = marco de misión con
resaltado; Estepas/Petravista = rótulo con etiqueta roja; Gath'Ilzogg = medallón + cartel de SE BUSCA; gnolls = rótulo con
etiqueta morada; Morganth = medallón morado; cartas = objeto del juego que vuela; Bolvar = medallón dorado + cita + sello.
"""
import json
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
TOTAL = 80.5
SFXD = r"E:\FabricaAnimaciones\sfx_biblioteca"
INICIOS = [2.0, 9.7, 17.9, 25.34, 30.88, 39.32, 45.54, 51.76, 59.4, 68.66]       # arranque de cada frase de voz
FR = json.load(open(os.path.join(AQUI, "voz", "frases.json"), encoding="utf-8"))
# tramos: (desde, hasta, toma, transición de entrada) — «empalme» = fundido directo (las cámaras coinciden), «zambullida» = zoom
TRAMOS = [(0.0, 8.9, "A_intro", None), (8.9, 39.0, "B_crestagrana", "empalme"), (39.0, 51.4, "C_cartas", "empalme"),
          (51.4, 59.0, "D_corte", "zambullida"), (59.0, 68.3, "E_bolvar", "zambullida"), (68.3, TOTAL, "F_final", "zambullida")]


def w(i, palabra, extra=0.0, n=1):
    """segundo global en que la frase i dice la palabra por n-ésima vez (sin acentos ni signos). Primero busca la palabra
    exacta y, si no está, como parte de otra (Whisper escribe «Gathilsog»): «Lo» ya no cae en el «lo» de «se lo contaron»."""
    import unicodedata
    lim = lambda s: "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalnum())  # noqa: E731
    q = lim(palabra)
    exactas = [s for p, s, _ in FR[i]["palabras"] if lim(p) == q]
    parte = [s for p, s, _ in FR[i]["palabras"] if q in lim(p)]
    for lista in (exactas, parte):
        if len(lista) >= n:
            return INICIOS[i] + lista[n - 1] + extra
    raise KeyError(f"frase {i}: no encuentro «{palabra}» ({n}.ª vez)")


RET = {k: Image.open(os.path.join(AQUI, "retratos", k + ".png")).convert("RGBA")
       for k in ("solomon", "gath", "grunt", "gnoll", "morganth", "bolvar", "dragon")}
ICO = {k: Image.open(os.path.join(AQUI, "iconos", k + ".jpg")).convert("RGBA") for k in ("inv_letter_04", "inv_letter_05", "inv_scroll_03")}
ROJO, MORADO, AZUL = (226, 90, 70), (190, 150, 255), (120, 170, 255)
CAPS = ["El asedio", "Las cartas", "El Vuelo Negro"]
T_CAP = [9.6, 39.3, 51.6]


def capa2d(img, g, A):
    """interfaz del segundo global g. A(id) = (x, y) del ancla en el tramo actual o None."""
    M.insignia(img, g - .6, dur=TOTAL - 3.4)
    # rastreador de capítulos con guiones (arriba-derecha), desde que arranca la historia
    if g >= T_CAP[0]:
        act = sum(g >= t for t in T_CAP)
        M.rastreador_capitulos(img, g - T_CAP[0], CAPS, act, t_cambio=T_CAP[act - 1] - T_CAP[0] if act > 1 else 0.0,
                               dur=TOTAL - 3.2 - T_CAP[0])
    # ---- A · mosaico
    M.rotulo(img, g - w(0, "bosque", .1), A("elwynn"), "BOSQUE DE ELWYNN", "el corazón de Ventormenta", dur=3.6, color=AZUL, lado="arriba")
    M.rotulo_zona(img, g - w(0, "montañas", -.1), A("crestagrana"), "MONTAÑAS CRESTAGRANA", "AL ESTE DE ELWYNN", dur=4.0,
                  color=M.ORO, color_etiqueta=(150, 92, 22), t_etiqueta=.45)
    # ---- B · Villa del Lago
    M.tarjeta_capitulo(img, g - 9.8, "I", "El asedio", "Villa del Lago · Montañas Crestagrana", dur=4.2)
    M.rotulo(img, g - 11.0, A("lago"), "VILLA DEL LAGO", "a orillas del Lago Sempiterno", dur=2.4, lado="arriba", linea=50)
    M.medallon(img, g - 11.9, A("solomon"), RET["solomon"], "SOLOMON", "Magistrado de Villa del Lago", dur=1.6, linea=50)
    M.mision(img, g - w(1, "frase", -.2), "La ley de Solomon", "Vivimos bajo un asedio constante.", RET["solomon"], sub="Magistrado Solomon",
             dur=w(1, "exagera", .9) - w(1, "frase", -.2), resaltar=[("asedio constante", w(1, "asedio") - w(1, "frase", -.2))],
             boton=("Aceptar", w(1, "exagera") - w(1, "frase", -.2)), objetivo="Ayuda a Villa del Lago a resistir el asedio.")
    # orcos
    M.rotulo_zona(img, g - w(2, "estepas", -.1), A("estepas"), "LAS ESTEPAS ARDIENTES", "AL NORTE", dur=3.4, color=ROJO,
                  t_etiqueta=w(2, "norte") - w(2, "estepas", -.1))
    M.rastreador(img, g - w(2, "orcos", -.2), "Amenazas de Villa del Lago",
                 [(o, w(i, p) - w(2, "orcos", -.2), None) for o, i, p in
                  (("Orcos Roca Negra", 2, "orcos"), ("Gath'Ilzogg", 3, "Gath"), ("Gnolls Pielsombra", 4, "Piel"), ("Brujo Morganth", 4, "Morganth"))],
                 dur=38.8 - w(2, "orcos", -.2), x=1440, y=150)
    M.rotulo_zona(img, g - w(2, "fuerte", -.2), A("petravista"), "FUERTE DE PETRAVISTA", "TOMADO", dur=2.9, color=ROJO,
                  t_etiqueta=w(2, "Petravista", .2) - w(2, "fuerte", -.2))
    M.medallon(img, g - w(3, "Gath", -.3), A("gath"), RET["gath"], "GATH'ILZOGG", "dirige los ataques", dur=w(3, "cabeza") - w(3, "Gath") + .9,
               color=ROJO, linea=40)
    M.cartel_busca(img, g - w(3, "precio", -.25), (330, 1030), RET["gath"], "Gath'Ilzogg", "Se paga por su cabeza",
                   dur=w(4, "Luego", .3) - w(3, "precio", -.25))
    # gnolls y Morganth
    M.rotulo_zona(img, g - w(4, "Piel", -.2), A("pielsombra"), "GNOLLS PIELSOMBRA", "SIN VOLUNTAD PROPIA", dur=3.0, color=MORADO,
                  color_etiqueta=(96, 44, 150), t_etiqueta=w(4, "piensan") - w(4, "Piel", -.2), lado="abajo")
    M.medallon(img, g - w(4, "Morganth", -.3), A("morganth"), RET["morganth"], "MORGANTH", "brujo de la Torre de Ilgalar",
               dur=w(4, "torre", .5) - w(4, "Morganth", -.3), color=MORADO, linea=45)
    # ---- C · cartas
    M.tarjeta_capitulo(img, g - 39.5, "II", "Las cartas", "Poniente y el Bosque del Ocaso", dur=3.0)
    t_c = w(5, "Escribió", -.3)
    M.carta(img, g - t_c, ICO["inv_letter_04"], "Carta de Solomon", "Villa del Lago pide ayuda: vivimos bajo un asedio constante.",
            x=110, y=150, dur=w(5, "Oscura", .8) - t_c, resaltar=[("pide ayuda", w(5, "ayuda") - t_c + .9)])
    M.vuela(img, g - w(5, "Poniente", -.5), (158, 198), A("centinela"), ICO["inv_letter_05"], dur=1.0)
    M.vuela(img, g - w(5, "Oscura", -.5), (158, 198), A("oscura"), ICO["inv_letter_05"], dur=.9, curva=.25)
    fin_c = 51.2
    M.rotulo_zona(img, g - w(5, "Poniente", .1), A("centinela"), "PÁRAMOS DE PONIENTE", "NO AYUDARÁ", dur=fin_c - w(5, "Poniente", .1),
                  color=AZUL, t_etiqueta=w(6, "no", -.15) - w(5, "Poniente", .1))
    M.rotulo_zona(img, g - w(5, "Oscura", .1), A("oscura"), "VILLA OSCURA", "NO AYUDARÁ", dur=fin_c - w(5, "Oscura", .1),
                  color=MORADO, color_etiqueta=(168, 28, 22), t_etiqueta=w(6, "no", .15) - w(5, "Oscura", .1), lado="abajo")
    # ---- D · corte
    M.tarjeta_capitulo(img, g - 51.6, "III", "El Vuelo Negro", "La montaña Roca Negra, vista en corte", dur=3.4)
    M.rotulo(img, g - w(7, "orcos", -.1), A("orcos"), "CLAN ROCA NEGRA", "abajo", dur=58.8 - w(7, "orcos", -.1), color=ROJO, lado="abajo",
             linea=30)
    M.rotulo(img, g - w(7, "vuelo", -.2), A("dragones"), "EL VUELO NEGRO", "arriba", dur=58.8 - w(7, "vuelo", -.2), color=MORADO, lado="arriba",
             linea=40)
    M.conector(img, g - w(7, "Detrás", 0), A("dragones"), A("orcos"), "CONTROLA", dur=58.8 - w(7, "Detrás"), curva=-.35)
    # ---- E · Bolvar
    M.medallon(img, g - w(8, "Bolvar", -.4), A("bolvar"), RET["bolvar"], "BOLVAR", "Alto señor de Ventormenta",
               dur=w(8, "respuesta", .2) - w(8, "Bolvar", -.4), color=M.ORO, linea=50)
    M.rotulo(img, g - w(8, "Ventormenta", -.2), A("ventormenta"), "VENTORMENTA", "capital de la Alianza", dur=2.2, color=AZUL, lado="arriba",
             linea=40)
    M.cita(img, g - w(8, "Dragones", -.25), "¿Dragones? ¡No es posible!", "Alto señor Bolvar Fordragon",
           dur=w(8, "Lo", n=2) - w(8, "Dragones") + .1)
    M.sello(img, g - w(8, "era", -.12), (W // 2, H // 2 - 40), "LO ERA", dur=68.2 - w(8, "era"), color=(170, 26, 20), giro=-8, tam=2.3)
    # ---- F · final
    M.rotulo(img, g - w(9, "Orcos", -.2), A("orcos"), "ORCOS", "en las montañas", dur=1.5, color=ROJO, lado="arriba", linea=40)
    M.rotulo(img, g - w(9, "gnolls", -.2), A("gnolls"), "GNOLLS", "en los caminos", dur=1.4, color=MORADO, lado="arriba", linea=40)
    t_tab = w(9, "encima", .1)
    M.rotulo(img, g - w(9, "dragones", -.2), A("dragones"), "DRAGONES", "encima", dur=t_tab - w(9, "dragones", -.2), color=MORADO,
             lado="abajo", linea=30)
    M.tablero(img, g - t_tab, "AMENAZAS DE VILLA DEL LAGO",
              [(RET["gath"], "Orcos Roca Negra", "Fuerte de Petravista", 0, None, 0),
               (RET["gnoll"], "Gnolls Pielsombra", "Torre de Ilgalar", .2, None, 0),
               (RET["dragon"], "Vuelo Negro", "Montaña Roca Negra", .4, None, 0),
               (None, "Aliados", "Poniente y el Ocaso", w(9, "aliado") - t_tab - .5, "NINGUNO", w(9, "aliado") - t_tab + .2)],
              dur=w(9, "Por") - t_tab - .1)
    M.rotulo_zona(img, g - w(9, "Villa", -.2), A("lago"), "VILLA DEL LAGO", "BAJO ASEDIO", dur=TOTAL - w(9, "Villa", -.2), lado="arriba", linea=50,
                  t_etiqueta=w(9, "asedio") - w(9, "Villa", -.2))
    if g >= 77.9:
        fin(img, g - 77.9)


def fin(img, t):
    from PIL import ImageDraw
    a = M.env(t, 3.0, .6, .01)
    capa = Image.new("RGBA", (W, H), (10, 7, 5, int(185 * a)))
    d = ImageDraw.Draw(capa)
    f1, f2 = M.fuente("cinzel", 64, "Black"), M.fuente("cinzel", 24, "Bold")
    for i, l in enumerate(["¿POR QUÉ VILLA DEL LAGO", "VIVE BAJO ASEDIO?"]):
        d.text(((W - M.texto_ancho(f1, l)) / 2, 400 + i * 84), l, font=f1, fill=(250, 232, 190, int(255 * a)))
    s = "CRÓNICAS DE WARCRAFT · KIT ATLAS 3D"
    d.text(((W - M.texto_ancho(f2, s)) / 2, 600), s, font=f2, fill=M.ORO + (int(255 * a),))
    img.alpha_composite(capa)


# ------------------------------------------------------------------ video
class Tramo:
    def __init__(self, desde, hasta, nombre, trans):
        self.desde, self.hasta, self.nombre, self.trans = desde, hasta, nombre, trans
        self.cap = cv2.VideoCapture(os.path.join(AQUI, "render", nombre + ".mp4"))
        self.an = json.load(open(os.path.join(AQUI, "render", nombre + ".anclas.json")))["anclas"]
        self.i = -1
        self.fr = None

    def cuadro(self, g):
        k = int(round((g - self.desde) * FPS))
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
    h, w_ = fr.shape[:2]
    m = cv2.getRotationMatrix2D((w_ / 2, h / 2), 0, s)
    z = cv2.warpAffine(fr, m, (w_, h), borderMode=cv2.BORDER_REFLECT)
    return cv2.GaussianBlur(z, (0, 0), 1 + 14 * k)


def componer(g, tramos, ultimo):
    tr = next(t for t in tramos if t.desde <= g < t.hasta + 1e-6)
    fr, an = tr.cuadro(g)
    cerca = tr.nombre in ("B_crestagrana", "E_bolvar", "F_final")
    fr = M.gradacion(M.tiltshift(fr, .7 if cerca else (.3 if tr.nombre == "D_corte" else .5)))
    dentro = g - tr.desde
    T = .6 if tr.trans == "empalme" else .45
    if dentro < T and tr.trans and ultimo.get("prev") is not None:
        k = M.suave(dentro / T)
        if tr.trans == "empalme":
            fr = cv2.addWeighted(ultimo["prev"], 1 - k, fr, k, 0)
        else:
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
        p.stdin.write(componer(i / FPS, tramos, ultimo).tobytes())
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
    return y.astype(np.float32)


def audio(destino):
    n = int(TOTAL * SR)
    t = np.arange(n) / SR
    voz = np.zeros((2, n), np.float32)
    for i, t0 in enumerate(INICIOS):
        y = cargar(os.path.join(AQUI, "voz", f"f{i:02d}.wav"))
        a = int(t0 * SR); voz[:, a:a + y.shape[1]] += y[:, :n - a]
    voz *= 10 ** (-1 / 20) / (np.abs(voz).max() + 1e-6)
    # música: Crestagrana → (corte y Bolvar) Estepas Ardientes → Crestagrana; cruces de 1.5 s
    def largo(m):
        return m[:, :n] if m.shape[1] >= n else np.pad(m, ((0, 0), (0, n - m.shape[1])))
    m1 = largo(cargar(os.path.join(AQUI, "audio", "ost_redridge.wav"))[:, int(4 * SR):])
    m2 = largo(cargar(os.path.join(AQUI, "audio", "ost_estepas.wav")))
    k2 = np.clip((t - 50.8) / 1.5, 0, 1) * np.clip((68.9 - t) / 1.5, 0, 1)
    mus = m1 * (1 - k2) + np.roll(m2, int(50.8 * SR), axis=1) * k2
    mus /= np.abs(mus).max() + 1e-6
    env = np.convolve(np.abs(voz).mean(0), np.ones(int(.25 * SR)) / int(.25 * SR), mode="same")
    duck = 1 - .55 * np.clip(env / (env.max() * .08 + 1e-6), 0, 1)
    mus *= .30 * duck * np.clip(t / 1.5, 0, 1) * np.clip((TOTAL - t) / 2.5, 0, 1)
    sfx = np.zeros((2, n), np.float32)

    def pon(nombre, tg, vol=.5, dur=None):
        y = cargar(os.path.join(SFXD, nombre + ".mp3"))
        if dur:
            y = y[:, :int(dur * SR)] * np.clip((dur - np.arange(min(y.shape[1], int(dur * SR))) / SR) / .3, 0, 1)
        a = int(tg * SR)
        if a >= n or a < 0:
            return
        sfx[:, a:a + y.shape[1]] += (y[:, :n - a] / (np.abs(y).max() + 1e-6)) * vol
    # tierra que sube: losas, relieve, edificios, fuerte (los efectos sencillos que dan la diferencia)
    pon("terror_ben_drowned__piedra", 2.55, .40)                 # sube Elwynn
    pon("terror_ben_drowned__piedra", 3.95, .45)                 # sube Crestagrana
    pon("caxcan_mixton__derrumbe", 9.1, .42, dur=3.2)           # crece el relieve con polvo
    for k in range(4):
        pon("duo_promo_60__mueble_a", 11.2 + k * .3, .22)        # brotan los edificios de Villa del Lago
    pon("tes_exploits_rotos__mision_a", w(1, "frase", -.25), .4) # marco de misión
    pon("duo_promo_60__boton", w(1, "exagera"), .45)             # Aceptar
    pon("tequisquiapan__whoosh_1", 19.8, .35)                    # flecha de los orcos
    pon("guason_fumado__llegada", 23.9, .30)                     # estandartes Roca Negra en Petravista
    pon("mods_ia_fusion__sello", w(2, "Petravista", .2) + .1, .45)
    pon("guason_fumado__llegada", 26.6, .32)                     # Gath'Ilzogg sale de la tierra
    pon("wow_estofado_poniente__pergamino", w(3, "precio", -.25), .45)
    for k in range(4):
        pon("tequisquiapan__papel_1", 31.5 + k * .3, .18)        # gnolls que salen
    pon("tes_misiones_daedricas__navaja", w(4, "Morganth", -.3), .32)
    pon("wow_tres_noches__portal", w(4, "dominados", -.2), .28, dur=1.6)
    pon("wow_estofado_poniente__pergamino", w(5, "Escribió", -.3), .4)
    pon("tequisquiapan__whoosh_1", w(5, "Poniente", -.5), .35)
    pon("terror_ben_drowned__piedra", 42.5, .3)
    pon("tequisquiapan__whoosh_1", w(5, "Oscura", -.5), .35)
    pon("terror_ben_drowned__piedra", 44.0, .3)
    pon("tequisquiapan__sello_2", w(6, "no", -.15), .6)
    pon("tes_misiones_nunca__sello", w(6, "no", .15), .55)
    pon("terror_ben_drowned__piedra", 47.9, .25)                 # las dos se hunden
    pon("agotado_cortisol__villano", w(7, "vuelo", -.3), .42)
    pon("duo_promo_60__pagina", w(8, "Dragones", -.3), .32)
    pon("wow_estofado_poniente__aleteo", 66.2, .45)              # el dragón cruza sobre Ventormenta
    pon("tes_misiones_nunca__sello", w(8, "era", .05), .6)
    for k in (0, .2, .4):
        pon("duo_promo_60__tarjeta", w(9, "encima", .1) + .1 + k, .32)
    pon("mods_ia_fusion__sello", w(9, "aliado", .2) + .18, .55)
    pon("er_radagon_atrocidades__campana", 77.8, .4)
    for tg in (51.25, 58.85, 68.15):
        pon("duo_promo_60__whoosh_a", tg, .32)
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
