# -*- coding: utf-8 -*-
"""Montaje del Short vertical de Gaia Eterna «mejores jugadas de arena» (base: videos/tes_embry_short/montar.py).

Capas: cabecera con el n.º y nombre de la jugada + los marcos REALES de los rivales (sArena, recortados del cuadro) ·
ventana 4:5 que sigue la acción · telestrador (pausa desaturada, anillo, etiqueta, punzón de zoom) · cámara lenta en
los remates · tomas del Kit Atlas (atlas/render/T*.mp4) · voz clonada de Gaia · audio del juego · SFX · OST.

Uso:
  python montar.py --hoja t1 t2 ...   cuadros finales en previews/fx_NN.jpg (540x960)
  python montar.py --hoja-clave       un cuadro por bloque (inicio, pausa, final) → previews/fx_NN.jpg
  python montar.py --tiempos          imprime la línea de tiempo
  python montar.py                    render → salida/gaia_arenas_jugadas_MASTER.mp4 (+ .srt)
"""
import json, math, os, re, subprocess, sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
import mg_tes as T  # noqa: E402

FPS, W, H, SR = 30, 1080, 1920, 48000
HEAD_H = 380                        # cabecera
WIN_Y0, WIN_H = HEAD_H, 1350        # ventana del juego 4:5
CLIPS = os.path.join(AQUI, "segmentos", "clips")
ATLAS = os.path.join(AQUI, "atlas", "render")
FRIZ = "E:/FabricaAnimaciones/wowexport/fonts/frizqt__.ttf"
TURQ, ROJO, ORO, BLANCO = (53, 214, 232), (255, 59, 48), (255, 206, 84), (255, 255, 255)
RIV = (1200, 285, 1600, 575)        # marcos de arena de los rivales en el cuadro 1920x1080 (medido 20-dic)
GAP, PRE = 0.35, 0.25
CONV = 0.8          # conversión video⇄3D de las repeticiones (cada sentido)

# ---------------------------------------------------------------- bloques (mismo id que ESCENAS del guion)
# clip/a = clip y segundo de arranque · pausas = (s_clip, dur, (x, y, r) en el cuadro 1920x1080, etiqueta, color)
# lento = (s0, s1, factor) · cam = [(s, x%, y%, zoom)] · ancla = (frase, s_clip): la frase n arranca cuando el clip
# llega a s_clip (el arranque `a` se calcula para cumplirla)
B = [
    dict(id="gancho", tipo="cortes", cortes=[("j5", 6.2), ("j1", 1.6), ("j3", 8.4), ("j1", 10.6)],
         gancho=("ME HICIERON RANA", "Y AUN ASÍ GANÉ")),
    dict(id="arena", clip="intro", a=0.8, ancla=(0, 1.0), titulo="SOLO SHUFFLE", sub="6 JUGADORES · 6 RONDAS · RUINAS DE LORDAERON",
         cam=[(0, 50, 50, 1.0)]),
    dict(id="j5", clip="j5", a=2.3, voz={1: 7.9}, ancla=(1, 8.6), titulo="#4  TRINKET AL AIRE", sub="COLISEO DE MALDRAXXUS · RONDA 1",
         pausas=[(8.95, 1.6, (1565, 312, 46), "TRINKET CON VIDA LLENA", ROJO)],
         cam=[(0, 50, 46, 1.0)], remate=("¿CONTRA EL AIRE?", "🤡")),
    dict(id="j3", clip="j3", a=7.35, voz={1: ("R", 0, CONV + 0.3), 2: 17.4}, ancla=(0, 7.6), titulo="#3  LA RANA GANA", sub="COLISEO DE MALDRAXXUS · RONDA 1",
         pausas=[(8.4, 1.5, (838, 495, 70), "MALEFICIO = RANA", TURQ)], lento=[(18.6, 19.8, 0.5)], repes=[(9.5, "R3")],
         cam=[(0, 46, 48, 1.0)], remate=("DE 1 MILLÓN A 0", "🐸"), remate_s=19.0),
    dict(id="error", clip="error", a=4.3, pre=0.6, orden=["error_0", "error_r_0", "error_1", "error_2"], voz={1: ("R", 0, CONV + 0.3), 2: 8.05, 3: 10.55}, ancla=(1, 8.6), titulo="MI ERROR (SÍ, YO)", sub="COLISEO DE MALDRAXXUS · RONDA 2",
         pausas=[(9.3, 1.4, None, "«NO PUEDES HACER ESO EN MOVIMIENTO»", ROJO), (10.1, 1.4, (1020, 735, 150), "CURA LENTA CON 14 %", ROJO)], repes=[(8.0, "R2")], lento=[(8.0, 9.3, 0.5)],
         cam=[(0, 50, 50, 1.0)], remate=("0.6 s TARDE", "😬"), remate_s=10.6),
    dict(id="j2", clip="j2", a=6.35, voz={1: 10.0, 2: 11.3}, ancla=(0, 6.6), titulo="#2  PENITENCIA DEFINITIVA", sub="COLISEO DE MALDRAXXUS · RONDA 3",
         pausas=[(10.6, 1.4, None, "MAGO AL 13 %", TURQ)], lento=[(8.0, 9.6, 0.6)],
         cam=[(0, 50, 44, 1.0)], remate=("…Y SE CURA", "🙄")),
    dict(id="j1", clip="j1", a=4.0, orden=["j1_0", "j1_r_0", "j1_1", "j1_2"], voz={1: ("R", 0, CONV + 0.3), 2: 10.4, 3: 12.3}, ancla=(1, 10.2), titulo="#1  REMATE EN EL AIRE", sub="RUINAS DE LORDAERON · RONDA 5",
         repes=[(9.2, "R1")], lento=[(9.25, 12.2, 0.55)], pausas=[(12.3, 1.2, None, "RONDA GANADA · 37 s", ORO)],
         cam=[(0, 46, 44, 1.0)], remate=("SIN TRINKET, SIN CURAS", "🏆")),
    dict(id="cierre", tipo="cierre", clip="j1", s=13.5),
]
BID = {b["id"]: b for b in B}


# ---------------------------------------------------------------- voz
def voz_wav(clave):
    for cand in (os.path.join(AQUI, "voz", "final", clave + ".wav"), os.path.join(AQUI, "voz", clave + ".wav")):
        if os.path.exists(cand):
            return cand
    prov = os.path.join(AQUI, "voz", "cands", clave + "_s1.wav")   # provisional antes de `seleccionar` (solo hojas)
    if os.path.exists(prov) and any(a.startswith(("--hoja", "--tiempos")) for a in sys.argv):
        return prov
    raise SystemExit("falta la voz seleccionada de " + clave)


def decodificar(ruta, mono=False):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", ruta, "-f", "f32le", "-ac", "1" if mono else "2", "-ar", str(SR), "-"],
                       capture_output=True, check=True)
    x = np.frombuffer(r.stdout, np.float32)
    return x.copy() if mono else x.reshape(-1, 2).copy()


sys.path.insert(0, AQUI)
import guion as G  # noqa: E402

TEXTOS = {}
VOZK = {}          # clave de frase → (audio mono, texto)
VOZ = {}           # id → lista de (offset_en_bloque, audio mono, texto)
for e in G.ESCENAS:
    off, frs = PRE, []
    for i, txt in enumerate(e["frases"]):
        try:
            x = decodificar(voz_wav("%s_%d" % (e["id"], i)), mono=True)
        except SystemExit:
            if not any(a_.startswith(("--hoja", "--tiempos")) for a_ in sys.argv):
                raise
            print("  (sin voz aún: %s_%d — hueco de %.1f s)" % (e["id"], i, len(txt) / 15))
            x = np.zeros(int(len(re.sub(r"\[[^\]]+\]", "", txt)) / 15 * SR), np.float32)
        frs.append((off, x, re.sub(r"\[[^\]]+\]\s*", "", txt).strip()))
        VOZK["%s_%d" % (e["id"], i)] = frs[-1][1:]
        off += len(x) / SR + GAP
    VOZ[e["id"]] = frs


def dur_repe(toma):
    return 2 * CONV + (dur_atlas(toma) or 7.0)


def dur_atlas(toma):
    p = os.path.join(ATLAS, toma + ".mp4")
    if not os.path.exists(p):
        return None
    c = cv2.VideoCapture(p)
    return c.get(cv2.CAP_PROP_FRAME_COUNT) / max(1, c.get(cv2.CAP_PROP_FPS))


# ---------------------------------------------------------------- línea de tiempo
def piezas_clip(b, largo):
    """[(u0, u1, s0, ritmo)] dentro del bloque: ritmo 0 = pausa (telestrador)."""
    evs = sorted([(s, "p", d) for s, d, *_ in b.get("pausas", [])] + [(s0, "l", (s1, f)) for s0, s1, f in b.get("lento", [])]
                 + [(s, "r", dur_repe(toma)) for s, toma in b.get("repes", [])], key=lambda e: (e[0], e[1] != "r"))
    # arranque: que la frase `ancla` caiga cuando el clip llegue a s_ancla
    fi, s_an = b["ancla"]
    u_an = VOZ[b["id"]][fi][0] + b.get("u_extra", 0.0)
    u, s, out = 0.0, None, []
    # cuánto tiempo de bloque consume el clip entre a y s_an (pausas y lentos antes del ancla)
    def consumo(a, hasta):
        uu, ss = 0.0, a
        for es, k, v in evs:
            if es >= hasta or es < a:
                continue
            uu += es - ss
            ss = es
            if k in ("p", "r"):
                uu += v
            else:
                s1, f = v
                s1 = min(s1, hasta)
                uu += (s1 - ss) / f
                ss = s1
        return uu + (hasta - ss)
    if "a" in b:
        a = b["a"]
        s = a
        u = 0.0
        return _armar(evs, a)
    a = s_an - u_an                         # punto fijo: a = s_an - u_an + (tiempo extra de pausas/lentos antes del ancla)
    for _ in range(20):
        a = s_an - u_an + (consumo(a, s_an) - (s_an - a))
    a = max(0.0, a)
    b["a"] = a
    s = a
    for es, k, v in evs:
        if es < s:
            continue
        if es > s:
            out.append((u, u + es - s, s, 1.0))
            u += es - s
            s = es
        if k == "p":
            out.append((u, u + v, s, 0.0))
            u += v
        elif k == "r":
            out.append((u, u + v, s, -1.0))
            u += v
        else:
            s1, f = v
            out.append((u, u + (s1 - s) / f, s, f))
            u += (s1 - s) / f
            s = s1
    out.append((u, max(largo, u) + 1.0, s, 1.0))
    return out


def _armar(evs, a):
    u, s, out = 0.0, a, []
    for es, k, v in evs:
        if es < s:
            continue
        if es > s:
            out.append((u, u + es - s, s, 1.0))
            u += es - s
            s = es
        if k == "p":
            out.append((u, u + v, s, 0.0))
            u += v
        elif k == "r":
            out.append((u, u + v, s, -1.0))
            u += v
        else:
            s1, f = v
            out.append((u, u + (s1 - s) / f, s, f))
            u += (s1 - s) / f
            s = s1
    out.append((u, u + 60.0, s, 1.0))
    return out


def u_de(piezas, b, anc):
    """Tiempo de bloque (sin dt_clip) en que el clip llega a s, o ("R", k, off) = off s después de empezar la repetición k."""
    if isinstance(anc, tuple):
        s_r = b["repes"][anc[1]][0]
        for u0, u1, s0, r in piezas:
            if r < 0 and abs(s0 - s_r) < 1e-3:
                return u0 + anc[2]
        return 0.0
    for u0, u1, s0, r in piezas:
        if r > 0 and s0 - 1e-6 <= anc <= s0 + (u1 - u0) * r:
            return u0 + (anc - s0) / r
        if r <= 0 and s0 >= anc - 1e-3:
            return u0
    return piezas[-1][0]


TL = []      # bloques con t0, t1, voz, piezas
t = 0.0
for b in B:
    frs = VOZ.get(b["id"], [])
    if b.get("orden"):   # frases de otro bloque del guion intercaladas (las de las repeticiones)
        frs = [(0.0,) + VOZK[k] for k in b["orden"] if k in VOZK]
    largo_voz = (frs[-1][0] + len(frs[-1][1]) / SR + 0.45) if frs else 3.0
    seg = dict(b=b, t0=t, voz=frs)
    if b.get("tipo") == "cortes":
        largo = largo_voz
    elif b.get("tipo") == "atlas":
        d = dur_atlas(b["toma"])
        largo = max(largo_voz, d or 0)
        seg["atlas"] = d
    elif b.get("tipo") == "cierre":
        largo = largo_voz + 0.8
    else:
        d2 = dur_atlas(b["atlas_antes"]) if b.get("atlas_antes") else None
        if d2:   # la toma 3D va primero; la voz del bloque arranca encima y el clip sigue
            seg["atlas_antes"] = (b["atlas_antes"], d2)
            b["u_extra"] = 0.0
        largo = largo_voz
        seg["piezas"] = piezas_clip(b, largo)
        seg["dt_clip"] = d2 or 0.0
        if "a" in b:     # voz anclada frase por frase a la imagen (lo que se dice se ve en ese momento)
            vz, fin = [], b.get("pre", PRE) - GAP
            for i, (o, x, txt) in enumerate(frs):
                anc = b.get("voz", {}).get(i)
                uu = fin + GAP if anc is None else max(fin + GAP, u_de(seg["piezas"], b, anc))
                vz.append((uu, x, txt))
                fin = uu + len(x) / SR
            seg["voz"] = vz
            ult = max([u0 for u0, u1, s0, r in seg["piezas"][:-1]] + [0]) + 0.6
            largo = max(fin + 0.45, ult + 1.0)
        else:
            largo = max(largo, seg["piezas"][-1][0] + 0.3) + (d2 or 0.0)
        if d2:   # la voz se corre detrás de la toma 3D… salvo la primera frase («Y el número uno»), que va encima
            seg["voz"] = [(o + (d2 if k else 0.4), x, s) for k, (o, x, s) in enumerate(frs)]
    seg["t1"] = t + largo
    TL.append(seg)
    t += largo
TOTAL = t


def en(t):
    for sg in TL:
        if sg["t0"] <= t < sg["t1"]:
            return sg
    return TL[-1]


def fuente_clip(sg, u):
    """(clip, s, ritmo, pausa_k, dt_pausa) para el tiempo u dentro del bloque."""
    b = sg["b"]
    u -= sg.get("dt_clip", 0.0)
    for k, (u0, u1, s0, r) in enumerate(sg["piezas"]):
        if u0 <= u < u1 or k == len(sg["piezas"]) - 1:
            if r == 0:
                pk = [n for n, p in enumerate(b.get("pausas", [])) if abs(p[0] - s0) < 1e-3]
                return b["clip"], s0, 0.0, (pk[0] if pk else None), u - u0
            if r < 0:
                rk = [n for n, q in enumerate(b.get("repes", [])) if abs(q[0] - s0) < 1e-3]
                return b["clip"], s0, -1.0, rk[0], u - u0
            return b["clip"], s0 + (u - u0) * r, r, None, 0.0
    return b["clip"], 0.0, 1.0, None, 0.0


# ---------------------------------------------------------------- lectura de cuadros
class Lector:
    def __init__(self):
        self.caps, self.ult = {}, {}

    def leer(self, ruta, s):
        if ruta not in self.caps:
            c = cv2.VideoCapture(ruta)
            self.caps[ruta] = c
            self.dur = getattr(self, "dur", {})
            self.dur[ruta] = c.get(cv2.CAP_PROP_FRAME_COUNT) / max(1, c.get(cv2.CAP_PROP_FPS))
        s = min(max(0.0, s), self.dur[ruta] - 0.12)
        f = self._leer(ruta, s)
        if f is None:
            f = getattr(self, "bueno", {}).get(ruta)
        else:
            self.bueno = getattr(self, "bueno", {})
            self.bueno[ruta] = f
        return f

    def _leer(self, ruta, s):
        cap = self.caps.get(ruta)
        u = self.ult.get(ruta)
        if cap is None or u is None or s < u[0] - 1e-3 or s > u[0] + 1.0:
            if cap is None:
                cap = self.caps[ruta] = cv2.VideoCapture(ruta)
            cap.set(cv2.CAP_PROP_POS_MSEC, max(0, s - 0.03) * 1000)
            ok, f = cap.read()
            u = (cap.get(cv2.CAP_PROP_POS_MSEC) / 1000, f)
        while u[0] + 1 / 120 < s:
            ok, f = cap.read()
            if not ok:
                break
            u = (cap.get(cv2.CAP_PROP_POS_MSEC) / 1000, f)
        self.ult[ruta] = u
        return u[1]


# ---------------------------------------------------------------- texto
def fnt(tam, friz=False):
    return ImageFont.truetype(FRIZ, tam) if friz else T.fuente("Bold Condensed", tam)


EMOJI = {}


def emoji(ch, tam):
    k = (ch, tam)
    if k not in EMOJI:
        f = ImageFont.truetype("C:/Windows/Fonts/seguiemj.ttf", 109)
        im = Image.new("RGBA", (220, 220), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((110, 110), ch, font=f, embedded_color=True, anchor="mm")
        bb = im.getbbox()
        im = im.crop(bb) if bb else im
        s = tam / max(im.size)
        EMOJI[k] = im.resize((max(1, int(im.size[0] * s)), max(1, int(im.size[1] * s))), Image.LANCZOS)
    return EMOJI[k]


def texto_grande(s, ancho_max=980, tam=118, color=BLANCO, stroke=10, giro=-2.5):
    f = fnt(tam)
    d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    while d0.textlength(s, font=f) > ancho_max and tam > 50:
        tam -= 4
        f = fnt(tam)
    w = int(d0.textlength(s, font=f)) + 2 * stroke + 20
    im = Image.new("RGBA", (w, tam + 2 * stroke + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((w / 2 + 5, im.size[1] / 2 + 7), s, font=f, fill=(0, 0, 0, 170), anchor="mm", stroke_width=stroke, stroke_fill=(0, 0, 0, 170))
    d.text((w / 2, im.size[1] / 2), s, font=f, fill=color + (255,), anchor="mm", stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
    return im.rotate(giro, resample=Image.BICUBIC, expand=True) if giro else im


def pildora(s, color, tam=52):
    f = fnt(tam)
    d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    w = int(d0.textlength(s, font=f)) + 60
    im = Image.new("RGBA", (w + 12, tam + 46), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([6, 6, w + 6, tam + 40], 18, fill=(8, 8, 10, 235), outline=color + (255,), width=5)
    d.text((w / 2 + 6, tam / 2 + 23), s, font=f, fill=color + (255,), anchor="mm")
    return im


CACHE = {}


def cc(k, fn):
    if k not in CACHE:
        CACHE[k] = fn()
    return CACHE[k]


def pegar(base, im, cx, cy, escala=1.0, alfa=1.0):
    if escala <= 0.02 or alfa <= 0.01:
        return
    if abs(escala - 1) > 1e-3:
        im = im.resize((max(1, int(im.size[0] * escala)), max(1, int(im.size[1] * escala))), Image.BICUBIC)
    if alfa < 0.999:
        im = im.copy()
        im.putalpha(im.getchannel("A").point(lambda v: int(v * alfa)))
    base.alpha_composite(im, (int(cx - im.size[0] / 2), int(cy - im.size[1] / 2)))


def pop(dt, dur=0.28):
    if dt <= 0:
        return 0.0
    u = dt / dur
    return 1.0 if u >= 1.8 else 1 - math.exp(-5 * u) * math.cos(8 * u)


def cabecera(titulo, sub):
    def f():
        im = Image.new("RGBA", (W, HEAD_H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, W, HEAD_H], fill=(6, 10, 12, 215))
        d.rectangle([0, HEAD_H - 6, W, HEAD_H], fill=TURQ + (255,))
        # izquierda: jugada
        d.text((40, 150), "GAIA · SACERDOTE DISCIPLINA", font=fnt(30, True), fill=TURQ + (255,), anchor="lm")
        tam = 76
        while d.textlength(titulo, font=fnt(tam)) > 560 and tam > 40:
            tam -= 3
        if titulo:
            d.text((40, 225), titulo, font=fnt(tam), fill=BLANCO + (255,), anchor="lm", stroke_width=4, stroke_fill=(0, 0, 0))
        if sub:
            d.text((40, 300), sub, font=fnt(26, True), fill=(200, 200, 200, 255), anchor="lm")
        d.text((850, 108), "RIVALES", font=fnt(26, True), fill=ROJO + (255,), anchor="mm")
        return im
    return cc(("cab", titulo, sub), f)


RIV_DST = (640, 125, 1060, 125 + int(420 * (RIV[3] - RIV[1]) / (RIV[2] - RIV[0])))   # dónde van los marcos en la cabecera


def ventana(fr, cx, cy, z):
    hc = 1080 / z
    wc = hc * 0.8
    x0 = float(np.clip(cx - wc / 2, 0, 1920 - wc))
    y0 = float(np.clip(cy - hc / 2, 0, 1080 - hc))
    return x0, y0, wc, hc


def cam(b, s):
    ks = b.get("cam") or [(0, 50, 46, 1.0)]
    ks = np.array(ks, float)
    return (float(np.interp(s, ks[:, 0], ks[:, 1])) * 19.2, float(np.interp(s, ks[:, 0], ks[:, 2])) * 10.8,
            float(np.interp(s, ks[:, 0], ks[:, 3])))


def lienzo_juego(fr, x0, y0, wc, hc, gris=0.0, franja=True):
    small = cv2.resize(fr, (192, 108), interpolation=cv2.INTER_AREA)
    bg = cv2.GaussianBlur(small, (0, 0), 6)
    bg = cv2.resize(bg[:, 48:144], (W, H), interpolation=cv2.INTER_LINEAR)
    bg = (bg.astype(np.float32) * 0.40).astype(np.uint8)
    xi, yi, wi, hi = int(x0), int(y0), int(round(wc)), int(round(hc))
    crop = fr[yi:yi + hi, xi:xi + wi]
    win = cv2.resize(crop, (W, WIN_H), interpolation=cv2.INTER_CUBIC if wi < W else cv2.INTER_AREA)
    if wi < 820:
        bl = cv2.GaussianBlur(win, (0, 0), 1.5)
        win = cv2.addWeighted(win, 1.4, bl, -0.4, 0)
    if gris > 0:
        g = cv2.cvtColor(cv2.cvtColor(win, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
        win = cv2.addWeighted(win, 1 - 0.65 * gris, g, 0.65 * gris, 0)
        win = (win.astype(np.float32) * (1 - 0.22 * gris)).astype(np.uint8)
    bg[WIN_Y0:WIN_Y0 + WIN_H] = win
    # marcos reales de los rivales en la cabecera
    r = fr[RIV[1]:RIV[3], RIV[0]:RIV[2]]
    x0d, y0d, x1d, y1d = RIV_DST
    bg[y0d:y1d, x0d:x1d] = cv2.resize(r, (x1d - x0d, y1d - y0d), interpolation=cv2.INTER_CUBIC)
    # franja esmerilada sobre las barras de acción del juego (abajo de la ventana); en pausa no: se lee la barra de lanzamiento
    if not franja:
        return bg
    y0b, y1b = WIN_Y0 + WIN_H - 300, WIN_Y0 + WIN_H
    reg = bg[y0b:y1b].astype(np.float32)
    rampa = np.ones(y1b - y0b, np.float32)
    rampa[:60] = np.linspace(0, 1, 60)
    bl = cv2.GaussianBlur(bg[y0b:y1b], (0, 0), 12).astype(np.float32) * 0.45
    bg[y0b:y1b] = (reg * (1 - rampa[:, None, None]) + bl * rampa[:, None, None]).astype(np.uint8)
    return bg


def _suave(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def repeticion(fr, ven, toma, dtr, lec, t):
    """Ventana de la repetición: el cuadro congelado se convierte al 3D (barrido de escaneo con bordes en alambre turquesa),
    corre la toma del Atlas vista por la MISMA ventana y vuelve al video. Cabecera = la del cuadro congelado."""
    x0, y0, wc, hc = ven
    img = lienzo_juego(fr, x0, y0, wc, hc, franja=False)
    win_v = img[WIN_Y0:WIN_Y0 + WIN_H].copy()
    D = dur_repe(toma)
    d3 = D - 2 * CONV
    if dtr < CONV:
        t3, p = 0.0, _suave(dtr / CONV)
    elif dtr > D - CONV:
        t3, p = max(0.0, d3 - 0.05), _suave((D - dtr) / CONV)
    else:
        t3, p = dtr - CONV, 1.0
    ruta = os.path.join(ATLAS, toma + ".mp4")
    if os.path.exists(ruta):
        f3 = lec.leer(ruta, t3)
        sc = f3.shape[1] / 1920.0
        c = f3[int(y0 * sc):int((y0 + hc) * sc), int(x0 * sc):int((x0 + wc) * sc)]
        win3 = cv2.resize(c, (W, WIN_H), interpolation=cv2.INTER_AREA)
    else:   # respaldo: el mismo cuadro en tono de plano (azul oscuro con bordes)
        g = cv2.cvtColor(win_v, cv2.COLOR_BGR2GRAY)
        win3 = cv2.applyColorMap(cv2.equalizeHist(g), cv2.COLORMAP_OCEAN)
        win3 = (win3.astype(np.float32) * 0.45).astype(np.uint8)
    if p >= 0.999:
        win = win3
    else:
        yl = int(p * (WIN_H + 200) - 100)          # línea de escaneo: baja al entrar, sube al salir
        win = win_v.copy()
        gv = cv2.cvtColor(cv2.cvtColor(win_v, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
        win = cv2.addWeighted(win, 1 - 0.6 * p, gv, 0.6 * p, 0)
        if yl > 0:
            win[:min(yl, WIN_H)] = win3[:min(yl, WIN_H)]
        # bordes en alambre turquesa en la franja de la línea
        a, bb = max(0, yl - 90), min(WIN_H, yl + 90)
        if bb > a:
            ed = cv2.Canny(cv2.cvtColor(win_v[a:bb], cv2.COLOR_BGR2GRAY), 60, 160)
            ed = cv2.dilate(ed, np.ones((2, 2), np.uint8))
            peso = (1 - np.abs(np.arange(a, bb) - yl) / 90.0)[:, None]
            capa = np.zeros_like(win[a:bb], np.float32)
            capa[ed > 0] = TURQ[::-1]
            win[a:bb] = np.clip(win[a:bb].astype(np.float32) + capa * peso[..., None] * 0.9, 0, 255).astype(np.uint8)
        if 0 <= yl < WIN_H:   # la línea con brillo
            glow = np.zeros((WIN_H, W), np.float32)
            glow[max(0, yl - 2):yl + 3] = 1.0
            glow = cv2.GaussianBlur(glow, (0, 0), 9) * 3.0
            glow[max(0, yl - 2):yl + 3] = 1.0
            win = np.clip(win.astype(np.float32) + glow[..., None] * np.array(TURQ[::-1], np.float32) * 0.9, 0, 255).astype(np.uint8)
    img[WIN_Y0:WIN_Y0 + WIN_H] = win
    return img


def a_pantalla(x, y, x0, y0, wc, hc):
    """Punto del cuadro 1920x1080 → (X, Y, escala) en el lienzo vertical; None si cae fuera."""
    if RIV[0] <= x <= RIV[2] and RIV[1] <= y <= RIV[3]:
        sx = (RIV_DST[2] - RIV_DST[0]) / (RIV[2] - RIV[0])
        return RIV_DST[0] + (x - RIV[0]) * sx, RIV_DST[1] + (y - RIV[1]) * sx, sx
    if x0 <= x <= x0 + wc and y0 <= y <= y0 + hc:
        sx = W / wc
        return (x - x0) * sx, WIN_Y0 + (y - y0) * (WIN_H / hc), sx
    return None


def anillo(d, X, Y, R, color, u, t):
    a = int(255 * min(1, u / 0.15))
    rr = R * (1.25 - 0.25 * min(1, u / 0.25)) * (1 + 0.04 * math.sin(t * 9))
    for k, (w, al) in enumerate([(16, 60), (9, 120), (5, 255)]):
        d.ellipse([X - rr, Y - rr, X + rr, Y + rr], outline=color + (int(a * al / 255),), width=w)


# ---------------------------------------------------------------- cuadro
def cuadro(t, lec):
    sg = en(t)
    b = sg["b"]
    u = t - sg["t0"]
    tipo = b.get("tipo")
    base = None
    pk, dtp, titulo, sub = None, 0.0, b.get("titulo", ""), b.get("sub", "")
    repe = None

    if tipo == "cortes":
        frs = sg["voz"]
        n = len(b["cortes"])
        # 3 cortes repartidos en la 1.ª frase, el último en la 2.ª
        u_f2 = frs[1][0] if len(frs) > 1 else sg["t1"] - sg["t0"]
        lim = [u_f2 * k / (n - 1) for k in range(n - 1)] + [u_f2]
        k = max([i for i, l in enumerate(lim) if u >= l] or [0])
        clip, s0 = b["cortes"][k]
        s = s0 + (u - lim[k])
        fr = lec.leer(os.path.join(CLIPS, clip + ".mp4"), s)
        z = 1.08 + 0.10 * min(1, (u - lim[k]) / 1.5)
        img = lienzo_juego(fr, *ventana(fr, 960, 500, z))
    elif tipo == "atlas" or (sg.get("atlas_antes") and u < sg["atlas_antes"][1]):
        toma = b["toma"] if tipo == "atlas" else sg["atlas_antes"][0]
        ruta = os.path.join(ATLAS, toma + ".mp4")
        if os.path.exists(ruta):
            fr = lec.leer(ruta, u)
            img = cv2.resize(fr, (W, H), interpolation=cv2.INTER_AREA) if fr.shape[:2] != (H, W) else fr.copy()
            titulo = titulo if tipo == "atlas" else "LA JUGADA EN 3D"
        else:   # respaldo mientras llega la toma 3D
            clip, s0 = b.get("respaldo", (b.get("clip"), 0.0))
            fr = lec.leer(os.path.join(CLIPS, clip + ".mp4"), s0 + u)
            img = lienzo_juego(fr, *ventana(fr, 960, 500, 1.0), gris=0.8)
    elif tipo == "cierre":
        fr = lec.leer(os.path.join(CLIPS, b["clip"] + ".mp4"), b["s"])
        img = lienzo_juego(fr, *ventana(fr, 960, 500, 1.0 + 0.06 * u / 4), gris=min(1, u / 0.5))
        titulo, sub = "RESULTADO", "SOLO SHUFFLE · RUINAS DE LORDAERON"
    else:
        clip, s, ritmo, pk, dtp = fuente_clip(sg, u)
        fr = lec.leer(os.path.join(CLIPS, clip + ".mp4"), s)
        cx, cy, z = cam(b, s)
        if ritmo < 0:        # repetición 3D: el cuadro congelado se convierte al Atlas con la misma cámara y vuelve
            rk, pk = pk, None
            x0, y0, wc, hc = ventana(fr, cx, cy, z)
            img = repeticion(fr, (x0, y0, wc, hc), b["repes"][rk][1], dtp, lec, t)
            repe = (b["repes"][rk][1], dtp)
            base = None
        elif pk is not None:   # punzón hacia el anillo durante la pausa
            p = b["pausas"][pk]
            if p[2] is not None and not (RIV[0] <= p[2][0] <= RIV[2] and RIV[1] <= p[2][1] <= RIV[3]):
                g = 1 - math.exp(-dtp / 0.18)
                cx += (p[2][0] - cx) * 0.55 * g
                cy += (p[2][1] - cy) * 0.55 * g
                z += 0.30 * g
        if ritmo >= 0:
            x0, y0, wc, hc = ventana(fr, cx, cy, z)
            img = lienzo_juego(fr, x0, y0, wc, hc, gris=min(1, dtp / 0.12) if pk is not None else 0, franja=pk is None)
            base = (x0, y0, wc, hc)

    if tipo == "atlas" or (sg.get("atlas_antes") and u < sg["atlas_antes"][1] and os.path.exists(os.path.join(ATLAS, sg["atlas_antes"][0] + ".mp4"))):
        lien = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)).convert("RGBA")
    else:
        lien = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)).convert("RGBA")
        cab = cabecera(titulo, sub)
        # la cabecera no tapa los marcos de rivales pegados por lienzo_juego: se compone con hueco
        hueco = cab.copy()
        ImageDraw.Draw(hueco).rectangle(RIV_DST, fill=(0, 0, 0, 0))
        lien.alpha_composite(hueco)
    d = ImageDraw.Draw(lien)

    # telestrador
    if pk is not None and base is not None:
        s_p, dur_p, ring, etiqueta, color = b["pausas"][pk]
        d.rounded_rectangle([30, WIN_Y0 + 30, 250, WIN_Y0 + 100], 14, fill=(8, 8, 10, 220))
        d.rectangle([52, WIN_Y0 + 47, 62, WIN_Y0 + 83], fill=ORO + (255,))
        d.rectangle([70, WIN_Y0 + 47, 80, WIN_Y0 + 83], fill=ORO + (255,))
        d.text((160, WIN_Y0 + 65), "PAUSA", font=fnt(40), fill=ORO + (255,), anchor="mm")
        if ring is not None:
            q = a_pantalla(ring[0], ring[1], *base)
            if q:
                X, Y, sx = q
                anillo(d, X, Y, max(40, ring[2] * sx), color, dtp, t)
                ly = Y + max(40, ring[2] * sx) + 70 if Y < WIN_Y0 + 700 else Y - max(40, ring[2] * sx) - 70
                pegar(lien, cc(("pil", etiqueta, color), lambda: pildora(etiqueta, color)), float(np.clip(X, 280, W - 280)),
                      float(np.clip(ly, WIN_Y0 + 140, WIN_Y0 + WIN_H - 380)), escala=pop(dtp - 0.1, 0.25))
        else:
            pegar(lien, cc(("pil", etiqueta, color), lambda: pildora(etiqueta, color, 64)), W / 2, WIN_Y0 + 520,
                  escala=pop(dtp - 0.05, 0.25))
    if repe is not None:
        toma, dtr = repe
        a_r = min(1, dtr / 0.3, max(0, (dur_repe(toma) - dtr) / 0.3))
        pegar(lien, cc("rep", lambda: pildora("REPETICIÓN 3D", TURQ, 46)), 210, WIN_Y0 + 70, alfa=a_r)
        if not os.path.exists(os.path.join(ATLAS, toma + ".mp4")) and CONV < dtr < dur_repe(toma) - CONV:
            pegar(lien, cc(("rep_p", toma), lambda: pildora("TOMA %s PENDIENTE" % toma, ORO, 52)), W / 2, WIN_Y0 + WIN_H / 2)
    # remate: desde la 1.ª pausa hasta el final del bloque
    if b.get("remate") and tipo is None:
        s_p0 = b["pausas"][0][0] if b.get("pausas") else None
        u_rem = None
        for u0, u1, s0, r in sg["piezas"]:
            if r == 0 and s_p0 is not None and abs(s0 - s_p0) < 1e-3:
                u_rem = u0 + sg.get("dt_clip", 0.0) + 0.35
        if b.get("remate_s") is not None:   # el remate sale cuando pasa lo que dice (no en la 1.ª pausa)
            u_rem = u_de(sg["piezas"], b, b["remate_s"]) + sg.get("dt_clip", 0.0)
        if u_rem is not None and u >= u_rem and repe is None:
            txt, em = b["remate"]
            pegar(lien, cc(("rem", txt), lambda: texto_grande(txt, color=ORO)), W / 2, WIN_Y0 + WIN_H - 175, escala=pop(u - u_rem, 0.3))
            pegar(lien, emoji(em, 150), W - 120, WIN_Y0 + WIN_H - 300, escala=pop(u - u_rem - 0.12, 0.3))
    # gancho
    if tipo == "cortes":
        l1 = cc("g1", lambda: texto_grande(b["gancho"][0], tam=116, giro=0))
        l2 = cc("g2", lambda: texto_grande(b["gancho"][1], tam=128, color=ORO, giro=-3))
        pegar(lien, l1, W / 2, WIN_Y0 + 980, escala=pop(u - 0.05, 0.25))
        u2 = sg["voz"][1][0] if len(sg["voz"]) > 1 else 2.0
        if u >= u2:
            pegar(lien, l2, W / 2, WIN_Y0 + 1120, escala=pop(u - u2, 0.28))
            pegar(lien, emoji("🐸", 150), W - 130, WIN_Y0 + 860, escala=pop(u - u2 - 0.15, 0.3))
    if tipo == "atlas" and not os.path.exists(os.path.join(ATLAS, b["toma"] + ".mp4")):
        pegar(lien, cc("pend", lambda: pildora("TOMA 3D PENDIENTE", ORO, 56)), W / 2, H / 2)
    if tipo == "cierre":
        pegar(lien, cc("c1", lambda: texto_grande("3 GANADAS · 3 PERDIDAS", tam=92, giro=0)), W / 2, 820, escala=pop(u - 0.1, 0.3))
        pegar(lien, cc("c2", lambda: texto_grande("+4 DE ÍNDICE", tam=120, color=TURQ, giro=-2)), W / 2, 980, escala=pop(u - 0.5, 0.3))
        u2 = sg["voz"][1][0] if len(sg["voz"]) > 1 else 3.0
        if u >= u2:
            pegar(lien, cc("c3", lambda: texto_grande("¿PARTE 2?", tam=150, color=ORO, giro=2)), W / 2, 1200, escala=pop(u - u2 - 0.6, 0.3))
            pegar(lien, cc("c4", lambda: pildora("SUSCRÍBETE", ROJO, 64)), W / 2, 1380, escala=pop(u - u2 - 1.6, 0.3))

    out = cv2.cvtColor(np.asarray(lien.convert("RGB")), cv2.COLOR_RGB2BGR)
    fl = 0.0
    for sg2 in TL[1:]:
        if 0 <= t - sg2["t0"] < 0.1:
            fl = max(fl, 0.6 * (1 - (t - sg2["t0"]) / 0.1))
    if pk is not None and dtp < 0.08:
        fl = max(fl, 0.35 * (1 - dtp / 0.08))
    if fl > 0:
        out = cv2.addWeighted(out, 1 - fl, np.full_like(out, 255), fl, 0)
    return out


# ---------------------------------------------------------------- audio
def poner(buf, x, t, g=1.0):
    i = int(t * SR)
    if i >= len(buf) or i < 0:
        return
    n = min(len(x), len(buf) - i)
    buf[i:i + n] += (x[:n] if x.ndim == buf.ndim else np.repeat(x[:n, None], 2, 1)) * g


def audio():
    n = int(TOTAL * SR) + SR
    voz, juego, fx = (np.zeros((n, 2), np.float32) for _ in range(3))
    for sg in TL:
        for o, x, _ in sg["voz"]:
            poner(voz, x, sg["t0"] + o, 1.0)
    vmono = np.abs(voz[:, 0])
    # audio del juego por pieza (pausas = silencio, lento = remuestreo)
    cache = {}
    for sg in TL:
        b = sg["b"]
        if b.get("tipo") or "piezas" not in sg:
            continue
        if b["clip"] not in cache:
            cache[b["clip"]] = decodificar(os.path.join(CLIPS, b["clip"] + ".mp4"))
        x = cache[b["clip"]]
        for u0, u1, s0, r in sg["piezas"]:
            u1 = min(u1, sg["t1"] - sg["t0"] - sg.get("dt_clip", 0))
            if u1 <= u0 or r <= 0:
                continue
            m = int((u1 - u0) * SR)
            idx = (s0 * SR + np.arange(m) * r).astype(int)
            idx = idx[idx < len(x)]
            y = x[idx].copy()
            f = min(int(0.01 * SR), len(y) // 2)
            if f:
                y[:f] *= np.linspace(0, 1, f)[:, None]
                y[-f:] *= np.linspace(1, 0, f)[:, None]
            poner(juego, y, sg["t0"] + sg.get("dt_clip", 0) + u0)
    rms = np.sqrt(np.mean(juego ** 2)) + 1e-6
    juego *= 10 ** (-21 / 20) / rms
    # ducking del juego bajo la voz
    env = (cv2.blur(vmono.reshape(1, -1), (int(0.25 * SR), 1)).ravel() > 0.01).astype(np.float32)
    env = cv2.blur(env.reshape(1, -1), (int(0.15 * SR), 1)).ravel()
    juego *= (1 - 0.72 * env)[:, None]   # 72 %: con 60 % el combate tapaba sílabas (Whisper en la mezcla final, 20-dic)

    sx = {}
    for k in ["boom_1", "boom_2", "ding", "bruh", "scratch", "whoosh_1", "whoosh_2", "whoosh_3", "risas"]:
        s = decodificar(os.path.join(AQUI, "sfx", k + ".mp3"))
        sx[k] = s / (np.abs(s).max() + 1e-6)
    for j, sg in enumerate(TL):
        if j:
            poner(fx, sx["whoosh_%d" % (j % 3 + 1)], sg["t0"] - 0.12, 0.28)
        b = sg["b"]
        if "piezas" in sg:
            for u0, u1, s0, r in sg["piezas"]:
                if r < 0:
                    tt = sg["t0"] + sg.get("dt_clip", 0) + u0
                    poner(fx, sx["whoosh_1"], tt - 0.05, 0.35)
                    poner(fx, sx["ding"], tt + 0.1, 0.25)
                    poner(fx, sx["whoosh_2"], tt + (u1 - u0) - CONV - 0.05, 0.35)
                if r == 0:
                    tt = sg["t0"] + sg.get("dt_clip", 0) + u0
                    poner(fx, sx["scratch"] if b["id"] == "error" else sx["ding"], tt, 0.35)
                    poner(fx, sx["bruh"] if b["id"] == "error" else sx["boom_2"], tt + 0.35, 0.40)
    cz = [sg for sg in TL if sg["b"].get("tipo") == "cierre"][0]
    poner(fx, sx["boom_1"], cz["t0"], 0.5)

    mus = decodificar(os.path.join(AQUI, "audio", "ost", "death_is_a_battlefield.mp3"))
    mus = mus[int(20 * SR):]   # arranque con percusión
    mus = mus / (np.sqrt(np.mean(mus ** 2)) + 1e-6) * 10 ** (-19 / 20)
    mus = np.tile(mus, (int(np.ceil(n / len(mus))), 1))[:n]
    e = np.full(n, 0.20, np.float32)
    e -= 0.08 * env
    i_c = int(cz["t0"] * SR)
    e[i_c:] = np.linspace(0.2, 0.45, n - i_c)
    e[-int(0.8 * SR):] *= np.linspace(1, 0, int(0.8 * SR))
    mezcla = voz * 1.0 + juego + fx * 0.9 + mus * e[:, None]
    mezcla = np.clip(mezcla[:int(TOTAL * SR)], -0.98, 0.98)
    ruta = os.path.join(AQUI, "audio", "mezcla_short.wav")
    import soundfile as sf
    sf.write(ruta, mezcla, SR, subtype="FLOAT")
    return ruta


def srt():
    def ts(x):
        h, r = divmod(x, 3600)
        mi, se = divmod(r, 60)
        return ("%02d:%02d:%06.3f" % (h, mi, se)).replace(".", ",")
    lin, k = [], 1
    for sg in TL:
        for o, x, s in sg["voz"]:
            a = sg["t0"] + o
            lin.append("%d\n%s --> %s\n%s\n" % (k, ts(a), ts(a + len(x) / SR), s))
            k += 1
    return "\n".join(lin)


def hoja(ts):
    lec = Lector()
    for n_, t in enumerate(ts):
        cv2.imwrite(os.path.join(AQUI, "previews", "fx_%02d.jpg" % n_), cv2.resize(cuadro(t, lec), (540, 960), interpolation=cv2.INTER_AREA),
                    [cv2.IMWRITE_JPEG_QUALITY, 85])
    print("hoja: %d cuadros · total %.1f s" % (len(ts), TOTAL))


def render():
    a = audio()
    os.makedirs(os.path.join(AQUI, "salida"), exist_ok=True)
    tmp = os.path.join(AQUI, "segmentos", "video_short.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "%dx%d" % (W, H),
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", tmp],
                         stdin=subprocess.PIPE)
    lec = Lector()
    nf = int(TOTAL * FPS)
    for f in range(nf):
        p.stdin.write(cuadro(f / FPS, lec).tobytes())
        if f % 300 == 0:
            print("cuadro %d/%d" % (f, nf), flush=True)
    p.stdin.close()
    p.wait()
    master = os.path.join(AQUI, "salida", "gaia_arenas_jugadas_MASTER.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-i", a, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                    "-movflags", "+faststart", master], check=True)
    open(master.replace(".mp4", ".srt"), "w", encoding="utf-8").write(srt())
    print("MASTER:", master, "%.1f s" % TOTAL)


if __name__ == "__main__":
    if "--tiempos" in sys.argv:
        for sg in TL:
            b = sg["b"]
            print("%-7s %6.2f-%6.2f (%5.2f s)" % (b["id"], sg["t0"], sg["t1"], sg["t1"] - sg["t0"]),
                  " ".join("[%.1f-%.1f s%.2f r%.2f]" % p for p in sg.get("piezas", [])))
        print("TOTAL %.1f s" % TOTAL)
    elif "--hoja" in sys.argv:
        hoja([float(x) for x in sys.argv[sys.argv.index("--hoja") + 1:]])
    elif "--hoja-clave" in sys.argv:
        ts = []
        for sg in TL:
            ts.append(sg["t0"] + 0.6)
            for u0, u1, s0, r in sg.get("piezas", []):
                if r == 0:
                    ts.append(sg["t0"] + sg.get("dt_clip", 0) + u0 + 0.8)
            ts.append(sg["t1"] - 0.3)
        hoja(ts)
    else:
        render()
