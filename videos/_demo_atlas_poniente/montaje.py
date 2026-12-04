# -*- coding: utf-8 -*-
"""Montaje de la DEMO «Páramos de Poniente» del Kit Atlas 3D (3-dic-2026): une las tomas 3D (atlas/render/*.mp4) con los
CLIPS REALES del juego (clips/, U13), pone la capa 2D de U17 (nucleo/mg_atlas: placa verde de PNJ, tarjeta con VIDEO,
tarjeta-foto con línea a su lugar, píldora de época, placa de veredicto, íconos de dato, regradúa, destapa + niebla del
VIAJE) anclada a los puntos 3D (atlas/render/*.anclas.json), acabado de cámara (tilt-shift + gradación) y mezcla voz
(Remy) + OST oficial de Poniente (audio/R7FGebBI8JM.wav) + SFX → salida/demo_atlas_poniente_MASTER.mp4 (1080p).
NO se sube: es la vitrina del kit.

    python nucleo/atlas3d/turno.py --yo _demo_atlas_poniente "python videos/_demo_atlas_poniente/montaje.py"
    python videos/_demo_atlas_poniente/montaje.py --cuadros 12.5 30 ...   (JPEG de revisión, sin video)
    python videos/_demo_atlas_poniente/montaje.py --audio                 (solo la mezcla)

Caras (R44): caras/*.jpg (warcraft.wiki.gg, retratos/_fuentes.json). Íconos: nucleo/datos/iconos_wow (Wowhead).
"""
import json
import math
import os
import subprocess
import sys
import unicodedata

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
SFXD = r"E:\FabricaAnimaciones\sfx_biblioteca"
ICO = os.path.join(RAIZ, "nucleo", "datos", "iconos_wow")
FR = {d["i"]: d for d in json.load(open(os.path.join(AQUI, "voz", "frases.json"), encoding="utf-8"))}
LISTA = json.load(open(os.path.join(AQUI, "atlas", "tomas", "_lista.json")))
FIN_VOZ = max(d["inicio"] + d["dur"] for d in FR.values())


def _n(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalnum())


def F(i):
    return FR[i]["inicio"]


def E(i):
    return FR[i]["inicio"] + FR[i]["dur"]


def W_(i, pal, n=0, extra=0.0):
    """segundo global en que la frase i dice (la n-ésima vez) una palabra que EMPIEZA por `pal` (como atlas/tomas.py)."""
    p = _n(pal)
    hits = [FR[i]["inicio"] + s for w, s, e in FR[i]["palabras"] if _n(w).startswith(p)]
    if len(hits) <= n:
        raise KeyError(f"frase {i}: no está «{pal}»")
    return hits[n] + extra


TOMAS = ["A_reinos", "B_granjas", "C_albaniles", "D_viaje", "E1_minas", "E2_cala", "F_carta", "F_regreso"]
# pasadas GEMELAS (misma cámara, solo papel) para la destapa de U17; NO van en TOMAS (base() las cogería por orden)
GEMELA = {"D_viaje": "D_viaje_papel", "F_regreso": "F_regreso_papel"}
PASADAS = {}
TOTAL = round(LISTA["F_regreso"][1], 2)


# ------------------------------------------------------------------ clips reales (U13): (g0, g1, archivo, desde, opciones)
def _clip(nombre):
    return os.path.join(AQUI, "clips", nombre + ".mp4")


CLIPS = [
    (LISTA["A_reinos"][1], LISTA["B_granjas"][0], "01c_granja_en_ruinas", 1.5, {}),                   # «O eso eran»
    (W_(2, "gólems"), E(2) + .25, "02_golem_cosecha_calabazas", .5, {}),                              # gólems de la cosecha
    (W_(5, "para"), W_(5, "Y", 1) - .1, "01_campos_granja", 1.5, dict(gris=.35)),                             # campos quemados y salados
    (LISTA["B_granjas"][1], LISTA["C_albaniles"][0], "03_defias_piratas_muelle", 2.5, {}),          # «¿quiénes son…?»
    (W_(9, "Si"), E(9) + .2, "03_defias_piratas_muelle", 11.0, {}),                                   # «se lo iban a cobrar»
    (LISTA["D_viaje"][1], LISTA["E1_minas"][0], "05b_entrada_mina_noche", .5, {}),                   # las Minas de la Muerte
    (LISTA["E1_minas"][1], W_(13, "Con", 0, -.05), "06_minas_tunel_vigas_faroles", 2.0, {}),         # «…que se abre a cañonazos»
    (W_(13, "Con", 0, -.05), LISTA["E2_cala"][0], "07c_canon_defias_ui", 0.0,
     dict(vel=.66, caja=(.16, .08, .80, .72))),                                                       # el cañón (sin interfaz)
    (W_(14, "construido"), E(14) + .25, "07_cala_acorazado_barco", .5, {}),                           # el barco
    (LISTA["E2_cala"][1], F(16) + 1.9, "07b_cala_barco_lejos", 1.5, {}),                              # «y arriba, en el barco…»
    (F(16) + 1.9, LISTA["F_carta"][0], "08_vancleef_camarote", 13.6, dict(gamma=1.7, caja=(.18, .12, .82, .88))),
    (W_(18, "Gryan"), E(18) + .2, "04_colina_centinela_torre", 2.0, {}),                              # la torre de Gryan
]


class Clip:
    def __init__(self, g0, g1, nombre, desde, op):
        self.g0, self.g1, self.nombre, self.desde, self.op = g0, g1, nombre, desde, op
        self.cap = cv2.VideoCapture(_clip(nombre))
        self.fps = self.cap.get(cv2.CAP_PROP_FPS) or 30
        self.k = -1
        self.fr = None

    def cuadro(self, g):
        t = self.desde + (g - self.g0) * self.op.get("vel", 1.0)
        k = int(round(t * self.fps))
        if k < self.k or self.k < 0:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, max(0, k)); self.k = k - 1
        while self.k < k:
            ok, f = self.cap.read()
            if not ok:
                break
            self.fr = f; self.k += 1
        fr = self.fr
        if fr is None:
            return np.zeros((H, W, 3), np.uint8)
        if "caja" in self.op:
            x0, y0, x1, y1 = self.op["caja"]
            h, w = fr.shape[:2]
            fr = fr[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]
        if fr.shape[:2] != (H, W):
            fr = cv2.resize(fr, (W, H), interpolation=cv2.INTER_CUBIC)
        if "gamma" in self.op:
            lut = np.clip(((np.arange(256) / 255.0) ** (1 / self.op["gamma"])) * 255, 0, 255).astype(np.uint8)
            fr = cv2.LUT(fr, lut)
        if "gris" in self.op:
            g_ = cv2.cvtColor(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
            fr = cv2.addWeighted(fr, 1 - self.op["gris"], g_, self.op["gris"], 0)
        return fr


# ------------------------------------------------------------------ tomas 3D
class Toma:
    def __init__(self, nombre):
        self.nombre = nombre
        self.g0, self.g1 = LISTA[nombre]
        self.cap = cv2.VideoCapture(os.path.join(AQUI, "atlas", "render", nombre + ".mp4"))
        self.an = json.load(open(os.path.join(AQUI, "atlas", "render", nombre + ".anclas.json")))["anclas"]
        self.i = -1
        self.fr = None

    def cuadro(self, g):
        k = max(0, min(int(round((g - self.g0) * FPS)), len(self.an) - 1))
        if k < self.i:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, k); self.i = k - 1
        while self.i < k:
            ok, f = self.cap.read()
            if not ok:
                break
            self.fr = f; self.i += 1
        return self.fr, self.an[k]


def _ico(nombre):
    return Image.open(os.path.join(ICO, nombre + ".jpg")).convert("RGBA")


def _cara(nombre):
    return Image.open(os.path.join(AQUI, "caras", nombre + ".jpg")).convert("RGBA")


# ------------------------------------------------------------------ capa 2D (U17): EV = [(g0, dur, toma|None, función)]
# función(img, t_local, A, g) — A(ancla) = (x, y) en píxeles o None (fuera de cuadro o tapada). Se llena con las anclas
# que dejaron los directores (atlas/tomas.py) y se revisa con --cuadros.
EV = []


def ev(g0, dur, toma=None):
    def deco(fn):
        EV.append((g0, dur, toma, fn)); return fn
    return deco


TV = {}          # clips dentro de una tarjeta con video (tarjeta_video): nombre → Clip


def _tv(nombre, g0, dur, desde):
    TV[nombre] = Clip(g0, g0 + dur, nombre, desde, {})
    return TV[nombre]


def capa2d(img, g, tr_nombre, A):
    for g0, dur, toma, fn in EV:
        if g0 - .05 <= g <= g0 + dur + .4 and (toma is None or toma == tr_nombre):
            fn(img, g - g0, A, g)


# ------------------------------------------------------------------ composición
CERCA = {"A_reinos": .45, "B_granjas": .7, "C_albaniles": .55, "D_viaje": .75, "E1_minas": .6, "E2_cala": .6, "F_carta": .55,
         "F_regreso": .5}
EPOCA = ("C_albaniles", F(7) - .35, E(10) + .55)            # mapa de ÉPOCA (sepia) en C hasta que Poniente se vuelve roja
# U17 · VIAJE: el mundo real de D_viaje NACE sobre su papel gemelo desde el ancla «destino» (k 0→1 en .6 s desde «pueblo»)
VIAJE = ("D_viaje", W_(11, "pueblo", 0, .2), .6, "destino")
# U17 · REGRESO: el diorama de F_regreso se DISUELVE en su papel gemelo empezando por el NE (k 0→1 entre el 20 y el 80 %)
REGRESO = ("F_regreso", W_(19, "No", 0, -.2), 1.2, "disuelve")
NIEBLA = LISTA["D_viaje"][1]                                # corte D_viaje → clip 05b bajo un banco de niebla (U17)


def cuadro_toma(tr, gg):
    """cuadro de una toma con su destapa U17 (si la tiene), tilt-shift, gradación y época."""
    fr, an = tr.cuadro(gg)
    for nom, g0, dur, ancla in (VIAJE, REGRESO):
        if tr.nombre != nom or GEMELA[nom] not in PASADAS:
            continue
        if nom == VIAJE[0]:                                      # papel → mundo real que nace en el destino
            k = (gg - g0) / dur
            if k < 1:
                frp, _ = PASADAS[GEMELA[nom]].cuadro(gg)
                xy = (an or {}).get(ancla)
                fr = frp if k <= 0 else M.destapa(frp, fr, (xy[0], xy[1]) if xy else None, k)
        elif g0 <= gg < g0 + dur:                                # diorama → papel que nace por el lado contrario
            k = min(1.0, max(0.0, ((gg - g0) / dur - .2) / .6))
            if k > 0:
                frp, _ = PASADAS[GEMELA[nom]].cuadro(gg)
                xy = (an or {}).get(ancla)
                fr = M.destapa(fr, frp, (xy[0], xy[1]) if xy else None, k)
    fr = M.gradacion(M.tiltshift(fr, CERCA.get(tr.nombre, .6)), calor=.035)
    if tr.nombre == EPOCA[0]:
        k = min(1.0, (gg - EPOCA[1]) / .25) * (1 - min(1.0, max(0.0, (gg - W_(10, "Así", 0, -.2)) / .25)))
        fr = M.regradua(fr, k, "antiguo")
    return fr, an


def base(g, tomas, clips):
    """cuadro sin capa 2D: clip si hay uno encima, si no la toma; corte-fundido de .25 s en cada costura de clip, funde
    entre dos tomas que se solapan (C → D: misma cámara, U4) y banco de niebla en el corte D_viaje → clip (U17)."""
    def crudo(gg):
        c = next((c for c in clips if c.g0 <= gg < c.g1), None)
        if c:
            return c.cuadro(gg), None, None
        tr = next((t for t in tomas if t.g0 <= gg < t.g1 + 1e-6), tomas[-1])
        fr, an = cuadro_toma(tr, gg)
        sig = next((t for t in tomas if t is not tr and t.g0 > tr.g0 and t.g0 <= gg < t.g1), None)
        if sig:                                                  # solape: funde de la toma que acaba a la que empieza
            k = (gg - sig.g0) / max(1e-3, tr.g1 - sig.g0)
            fr2, an2 = cuadro_toma(sig, gg)
            fr = M.funde(fr, fr2, k)
            if k > .5:
                tr, an = sig, an2
        return fr, tr, an
    fr, tr, an = crudo(g)
    costuras = sorted({c.g0 for c in clips} | {c.g1 for c in clips})
    for s in costuras:
        if abs(s - NIEBLA) < 1e-6:
            continue
        if 0 < g - s < .25:
            prev, _, _ = crudo(s - 1 / FPS)
            fr = M.funde(prev, fr, (g - s) / .25)
            break
    if NIEBLA - .1 < g < NIEBLA + .1:
        fr = M.niebla_corte(fr, (g - (NIEBLA - .1)) / .2, color=(236, 226, 204))
    return fr, tr, an


def componer(g, tomas, clips):
    fr, tr, an = base(g, tomas, clips)
    nombre = tr.nombre if tr else None

    def A(i):
        v = (an or {}).get(i)
        return (v[0], v[1]) if v and v[2] and -40 <= v[0] < W + 40 and -40 <= v[1] < H + 40 else None
    if g < .6:
        fr = (fr.astype(np.float32) * M.suave(g / .6)).astype(np.uint8)
    img = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).convert("RGBA")
    capa2d(img, g, nombre, A)
    out = cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR)
    if g > TOTAL - 1.2:
        out = (out.astype(np.float32) * M.suave((TOTAL - g) / 1.2)).astype(np.uint8)
    return out


def pasadas():
    for nom, gem in GEMELA.items():
        PASADAS[gem] = Toma(gem)


def video(destino):
    tomas = [Toma(n) for n in TOMAS]
    pasadas()
    clips = [Clip(*c) for c in CLIPS]
    p = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-framerate", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", destino],
                         stdin=subprocess.PIPE)
    n = int(TOTAL * FPS)
    for i in range(n):
        p.stdin.write(componer(i / FPS, tomas, clips).tobytes())
        if i % 300 == 0:
            print(f"  {i}/{n}", flush=True)
    p.stdin.close(); p.wait()


# ------------------------------------------------------------------ audio
SR = 48000


def cargar_audio(ruta):
    import librosa
    y, _ = librosa.load(ruta, sr=SR, mono=False)
    if y.ndim == 1:
        y = np.stack([y, y])
    return y.astype(np.float32)


SFX = []          # (nombre, g, vol, dur) — capa2d.py y SFX_BASE los llenan


def pon(nombre, g, vol=.5, dur=None):
    SFX.append((nombre, g, vol, dur))


sys.path.insert(0, AQUI)
from capa2d import cargar  # noqa: E402  (capa 2D y SFX de la demo: capa2d.py, al lado; necesita ev, pon, Clip, TV…)
cargar(globals())


def audio(destino):
    n = int(TOTAL * SR)
    t = np.arange(n) / SR
    voz = np.zeros((2, n), np.float32)
    for i, f in FR.items():
        y = cargar_audio(os.path.join(AQUI, "voz", f"f{i:02d}.wav"))
        a = int(f["inicio"] * SR); voz[:, a:a + y.shape[1]] += y[:, :max(0, n - a)]
    voz *= 10 ** (-1 / 20) / (np.abs(voz).max() + 1e-6)
    ost = cargar_audio(os.path.join(AQUI, "audio", "R7FGebBI8JM.wav"))
    e = np.abs(ost).max(0); ost = ost[:, int(np.argmax(e > .01 * e.max())):]
    mus = ost[:, :n] if ost.shape[1] >= n else np.pad(ost, ((0, 0), (0, n - ost.shape[1])))
    mus = mus / (np.abs(mus).max() + 1e-6)
    k_ = int(.25 * SR); cs = np.cumsum(np.concatenate([np.zeros(k_ // 2 + 1), np.abs(voz).mean(0), np.zeros(k_)]))
    env_ = (cs[k_:k_ + n] - cs[:n]) / k_              # media móvil de .25 s (= np.convolve «same», pero O(n): 4-dic)
    duck = 1 - .55 * np.clip(env_ / (env_.max() * .08 + 1e-6), 0, 1)
    mus *= .48 * duck * np.clip(t / 1.2, 0, 1) * np.clip((TOTAL - t) / 2.5, 0, 1)
    sfx = np.zeros((2, n), np.float32)
    for nombre, g, vol, dur in SFX:
        ruta = os.path.join(SFXD, nombre + ".mp3")
        if not os.path.exists(ruta):
            print("  falta SFX", nombre); continue
        y = cargar_audio(ruta)
        if dur:
            m_ = min(y.shape[1], int(dur * SR))
            y = y[:, :m_] * np.clip((dur - np.arange(m_) / SR) / .4, 0, 1)
        a = int(g * SR)
        if 0 <= a < n:
            sfx[:, a:a + y.shape[1]] += (y[:, :n - a] / (np.abs(y).max() + 1e-6)) * vol
    mezcla = voz + mus + sfx
    k = max(1.0, np.abs(mezcla).max() / .97)
    mezcla /= k
    sf.write(destino, mezcla.T, SR)
    if os.environ.get("FAB_PISTAS"):
        for nom, x in (("voz", voz), ("musica", mus), ("sfx", sfx)):
            sf.write(destino.replace(".wav", f"_{nom}.wav"), (x / k).T, SR)


if __name__ == "__main__":
    a = sys.argv[1:]
    sal = os.path.join(AQUI, "salida"); os.makedirs(sal, exist_ok=True)
    if "--cuadros" in a:
        ts = [float(x) for x in a[a.index("--cuadros") + 1:]]
        os.makedirs(os.path.join(AQUI, "atlas", "rev_montaje"), exist_ok=True)
        for g in ts:
            tomas = [Toma(nm) for nm in TOMAS]; clips = [Clip(*c) for c in CLIPS]; pasadas()
            for c in TV.values():
                c.k = -1
            cv2.imwrite(os.path.join(AQUI, "atlas", "rev_montaje", f"m_{g:06.2f}.jpg"),
                        cv2.resize(componer(g, tomas, clips), (960, 540), interpolation=cv2.INTER_AREA))
        sys.exit()
    wav = os.path.join(sal, "mezcla.wav")
    audio(wav)
    print("audio listo", flush=True)
    if "--audio" not in a:
        video(os.path.join(sal, "_video.mp4"))
    final = os.path.join(sal, "demo_atlas_poniente_MASTER.mp4")
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", os.path.join(sal, "_video.mp4"), "-i", wav, "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "256k", "-shortest", "-movflags", "+faststart", final], check=True)
    print("MASTER:", final)
