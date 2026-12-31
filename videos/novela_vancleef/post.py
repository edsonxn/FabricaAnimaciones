# -*- coding: utf-8 -*-
"""Postproducción de «La niña del barco», capítulo completo (16 escenas, un solo video): mezcla, ventana de misión, título, letreros, créditos y montaje.
python post.py mezcla | piezas | hoja | srt | arma [HASTA=seg] | ligero. Todo sale de tiempos.json + voz.json; el título entra entre `sopa` y `asamblea`.
Escena sin render/<escena>.mp4 = negro con su nombre (para probar el montaje antes de tenerlas todas)."""
import json, os, re, subprocess, sys
import numpy as np
A = os.path.dirname(os.path.abspath(__file__)) + "/"; E1 = A + "../novela_ermitano/"; sys.path[:0] = [A, A + "../../nucleo"]
from libreto import E, PARTE1; ULT = list(E)[-1]
J = json.load(open(A + "tiempos.json")); V = json.load(open(A + "voz.json")); TIT, CRED, W, H, FPS = 5.6, 20.0, 1920, 1080, 30
S = {k: [a + (TIT if k != "sopa" else 0), b + (TIT if k != "sopa" else 0)] for k, (a, b) in J["esc"].items()}
ESC = {l[0]: k for k in PARTE1 for l in E[k]["lineas"]}; T = {l: t + (TIT if ESC[l] != "sopa" else 0) for l, t in J["voz"].items()}
a = lambda e: S[e][0]; b = lambda e: S[e][1]; fin = lambda l, o=0: T[l] + V[l]["dur"] + o; TOT = b(ULT) + CRED
SAL = A + "salida/nina_del_barco.mp4"
# ——— música del propio juego (audio/musica_wow del capítulo 1): pista, entra, sale, dB, desde, entrada, salida, por qué
MUS = [("tab_h1a", .3, T["a8"] - .1, -23, 6, 1.5, .5, "Sopa: taberna tranquila; se calla para «¿Y tenía familia?»"),
       ("haunted2", b("sopa") + .25, a("asamblea") + .5, -17, 0, .02, 2.0, "Golpe del título, el mismo de la serie"),
       ("tab_h1b", a("asamblea") + .2, T["b16"] - .2, -22, 8, 1, .5, "La junta: comedia; se corta en «Punto tres»"),
       ("mystery4", T["b16"] + .4, b("asamblea") + .3, -23, 6, 1.5, 2, "La finca de los Cejade: algo está mal"),
       ("gloomy2", T["d5"], b("cien") + .4, -24, 4, 2.5, 2, "Nuevo ya no se acuerda de su nombre"),
       ("bosque_d2", a("obra") + .1, T["c7"] - .1, -22, 8, 1, .4, "Papá y su barco: lo más luminoso del capítulo; se corta con el reloj robado"),
       ("../juego/mus_ventormenta", T["c8"] - .3, T["c12"] - .1, -23, 10, 1.5, .4, "La ciudad que él construyó; silencio en «¿eran nobles?»"),
       ("mystery5", a("carta") + .3, T["q1"] - .3, -23, 8, 1.5, .8, "La carta que no manda. La orden de quemar va SIN música"),
       ("haunted1", fin("q5", .25), b("carta") + .6, -21, 6, .3, 1.6, "«Pues a los del molino se lo lees»"),
       ("gloomy1", T["g4"] - .6, b("despedida") + .3, -23, 0, 2.5, 2, "Nuevo se va"),
       ("tab_ali2", T["h2"] - .2, T["h13"] - .2, -23, 8, .8, .5, "Los cinco y las calzas: comedia"),
       ("mystery1", fin("h16", .2), b("encargo") + .4, -20, 8, 1.2, 1, "La ventana de misión: aceptar"),
       ("mystery6", a("escolta") + .2, T["i11"] - .1, -23, 6, 1.5, .8, "Arroyo de la Luna. Silencio cuando va a decir lo de la niña"),
       ("battle2", T["i12"] - .1, T["i13"] - .05, -20, 0, .1, .08, "La emboscada; se corta en «¿Una qué?». El remate de la letrina va en silencio, con puro viento"),
       ("ocaso_d1", T["j3"] - .3, T["j10"] - .2, -23, 5, 1.5, .5, "La última cena: «¿y si nos vamos?». «Mañana» va sin música"),
       ("battle6", a("canon") + 4.1, T["k2"] - .5, -21, 0, .1, 1.2, "El asalto: la única batalla grande del capítulo"),
       ("ocaso_n3", T["l1"] - .6, fin("l5", .2), -24, 6, 1.0, .8, "Hasta cien. Al cerrarse la puerta se acaba la música: dentro del ropero solo hay ruido y números"),
       ("ocaso_n1", fin("m2", .5), T["n5"] + .3, -21, 2, 2.0, 2.5, "«Ya llegué a cien» y el camino sola"),
       ("tab_u3b", T["o3"] - .3, b("cocina") - .3, -23, 9, 1.5, 1.5, "La cocina: primer lugar tibio desde el barco"),
       ("mystery3", T["r3"] + .2, b("tomas") + .3, -22, 8, 1.5, 1.5, "Tomás la reconoce"),
       ("tab_h1a", a("sopa2") + .1, T["p2"] - .1, -23, 6, .8, .12, "La misma taberna del principio; se corta en «Noventa y ocho»"),
       ("cursed4", fin("p5", .3), T["p14"] - .15, -22, 10, 3.0, .5, "Marda entiende. Del negro en adelante, nada"),
       ("tab_h2b", b(ULT) + 1.6, TOT, -23, 14, 2, 3, "Créditos")]
SALA = dict(sopa=(.25, .03), asamblea=(1.0, .10), cien=(.9, .10), obra=(1.0, .08), carta=(.45, .10), despedida=(.6, .12), encargo=(.5, .10), escolta=(.25, .03),
            cena=(.45, .10), canon=(.6, .06), ropero=(.35, .08), papi=(.45, .12), camino=(.25, .03), cocina=(.4, .08), tomas=(.25, .03), sopa2=(.25, .03))
SALA_L = dict(b5=(.3, .02)); SEP = dict(b5=24)      # frases con menos eco / más separación que el resto (13 dB): el coro «trabajar y no nos pagaron» se emborronaba con el eco de la cueva
M1 = dict(fuente="https://www.wowhead.com/classic/es/quest=166", npc="Gryan Mantorrecio", retrato=A + "set/retrato_gryan.png", titulo="La hermandad de los Defias",
          texto="Todavía hay una tarea que debes cumplir. Edwin VanCleef debe ser asesinado. Aunque me entristece condenar a alguien a la pena de muerte, el bien común de las gentes de los Páramos de Poniente exige que VanCleef descanse de una vez por todas.")
def ventanas():      # nombre: (abre, clic, dura). La primera solo se lee; en la segunda el guante duda y acepta.
    x = T["h1"] - .9; y = max(fin("h16", .25), b("encargo") - 4.6)
    return dict(lee=(x, 99, fin("h1", .35) - x), acepta=(y, b("encargo") - y - 1.0, b("encargo") - y))
def mezcla():
    import librosa, soundfile as sf
    from scipy.ndimage import uniform_filter1d
    from scipy.signal import oaconvolve, butter, sosfilt
    SR = 48000; N = int(TOT * SR); rng = np.random.default_rng(3); c = {}; R = lambda x: 20 * np.log10(np.sqrt(np.mean(np.square(x, dtype=np.float64))) + 1e-9); db = lambda x: 10 ** (x / 20); falta = []
    def lee(p):
        if p not in c:
            if not os.path.exists(p): falta.append(p); c[p] = None
            else: y = librosa.load(p, sr=SR, mono=False)[0]; c[p] = np.stack([y] * 2) if y.ndim == 1 else y
        return c[p]
    def pon(bus, y, t, g=1., ent=.003, sal=.02):
        y = y.astype(np.float32) * g; n = y.shape[1]; e, s = min(int(ent * SR), n // 2), min(int(sal * SR), n // 2); y[:, :e] *= np.linspace(0, 1, e); y[:, n - s:] *= np.linspace(1, 0, s) ** 1.5; i = max(0, int(t * SR)); j = min(N, i + n); bus[:, i:j] += y[:, :j - i]
    Z = lambda: np.zeros((2, N), np.float32); voz, mus, efe = Z(), Z(), Z()
    def sala(y, seg, moj): n = int(seg * SR); h = sosfilt(butter(2, [250, 5200], "band", fs=SR, output="sos"), rng.normal(size=(2, n)) * np.exp(-6.9 * np.arange(n) / n)); h /= np.sqrt((h ** 2).sum(1, keepdims=True)); y = np.pad(y, ((0, 0), (0, n))); return y + moj * np.stack([oaconvolve(y[k], h[k])[:y.shape[1]] for k in (0, 1)])
    for l, t in T.items(): y = lee(f"{A}audio/voz/{l}.wav"); pon(voz, sala(y, *SALA_L.get(l, SALA[ESC[l]])), t)
    for e in PARTE1:      # efectos de la toma: [segundo local, archivo, ganancia]
        p = max((p for p in (f"{A}render/{e}_sfx.json", f"{A}toma/render/{e}_sfx.json") if os.path.exists(p)), key=os.path.getmtime, default=None)      # el más nuevo: los de render/ del 26-dic son de tiempos viejos
        for x, f, g in (json.load(open(p, encoding="utf-8")) if p else falta.append(e + "_sfx") or []):
            y = lee(f)
            if y is None: continue
            m = b(e) - a(e) - x
            if os.path.basename(f).startswith("amb") and y.shape[1] < m * SR: y = np.tile(y, (1, int(np.ceil(m * SR / y.shape[1]))))
            pon(efe, y[:, :int(m * SR)], a(e) + x, g, sal=.4 if os.path.basename(f).startswith("amb") else .02)
    for f, x, y, nv, de, en, sa, _ in MUS:
        q = lee(f"{E1}audio/musica_wow/{f}.mp3" if "/" not in f else f"{E1}audio/{f[3:]}.mp3")
        if q is None: continue
        n = int((y - x) * SR); q = q[:, int(de * SR):]; q = np.tile(q, (1, int(np.ceil(n / q.shape[1]))))[:, :n]; pon(mus, q, x, db(nv - R(q)), en, sa)
    I = A + "../../nucleo/datos/wow_mision/"
    v = ventanas()
    for x, f, g in ((v["lee"][0], "abre", .5), (v["acepta"][0], "abre", .5), (v["acepta"][0] + v["acepta"][1], "acepta", .7)): pon(efe, lee(f"{I}{f}.ogg"), x, g)
    on = Z()[0]; baja = np.zeros(N, np.float32); bajaE = np.zeros(N, np.float32); mus0, efe0 = R, R
    for l, t in T.items():
        i, j = int(t * SR), int(fin(l) * SR); q0, q1 = max(0, i - int(.3 * SR)), min(N, j + int(.3 * SR)); rv = R(voz[:, i:j]); baja[q0:q1] = np.minimum(baja[q0:q1], min(0, rv - SEP.get(l, 13) - R(mus[:, i:j]))); bajaE[q0:q1] = np.minimum(bajaE[q0:q1], min(0, rv - SEP.get(l, 13) - R(efe[:, i:j])))
    mus *= db(uniform_filter1d(baja, int(.6 * SR))); efe *= db(uniform_filter1d(bajaE, int(.3 * SR))); m = voz + mus + efe
    k = int(b(ULT) * SR); g = int(.05 * SR); m[:, k - g:k] *= np.linspace(1, 0, g); m[:, k:k + int(1.5 * SR)] = 0      # corte seco: negro y silencio
    import pyloudnorm as P
    L = P.Meter(SR).integrated_loudness(m.T[:int(b(ULT) * SR)]); m = np.tanh(m * db(-15 - L) * 1.1) / 1.1; L2 = P.Meter(SR).integrated_loudness(m.T); sf.write(A + "audio/_mezcla.wav", m.T * .97, SR); D = []
    for _ in range(60):      # se escribe aparte y se cambia de golpe: nadie lee una mezcla a medias
        try: os.replace(A + "audio/_mezcla.wav", A + "audio/mezcla.wav"); break
        except PermissionError: __import__("time").sleep(2)
    else: raise SystemExit("mezcla.wav está en uso")
    for l, t in T.items(): i, j = int(t * SR), int(fin(l) * SR); D.append((R(voz[:, i:j]) - R((mus + efe)[:, i:j]), l))
    D.sort(); print(f"dura {TOT:.1f} s · {L:.1f} → {L2:.1f} LUFS · pico {abs(m).max():.2f} · voz sobre lo demás: peores {[(l, round(float(d), 1)) for d, l in D[:5]]} mediana {np.median([d for d, _ in D]):.1f} dB · faltan {falta}")
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FU = A + "../_kit_atlas3d/wx/fonts/"; fu = lambda n, s: ImageFont.truetype(FU + n, s); suave = lambda x: (lambda k: k * k * (3 - 2 * k))(min(1, max(0, x)))
def rinde(p, dur, cuadro, alfa=False):
    cod = ["-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le"] if alfa else ["-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p"]
    q = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba" if alfa else "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", *cod, p], stdin=subprocess.PIPE)
    for i in range(round(dur * FPS)): q.stdin.write(cuadro(i / FPS).convert("RGBA" if alfa else "RGB").tobytes())
    q.stdin.close(); assert q.wait() == 0
def zoom(im, k): w, h = W / k, H / k; return im.transform((W, H), Image.AFFINE, (1 / k, 0, (W - w) / 2, 0, 1 / k, (H - h) / 2), Image.BICUBIC)
def lienzo(L): im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im); [d.text((W / 2, y), t, font=fu(f, s), fill=c, anchor="mm") for y, t, f, s, c in L]; return im
MO, FR, OR, GR = "morpheus.ttf", "frizqt__.ttf", (226, 196, 128), (176, 160, 130)
def titulo(t, _c={}):
    if not _c: _c["a"] = lienzo([(500, "Nadie Lee la Misión", MO, 132, OR)]); _c["b"] = lienzo([(500, "Nadie Lee la Misión", MO, 132, OR), (640, "La niña del barco", MO, 62, GR)])
    k = suave((t - .3) / .5) * suave((TIT - .5 - t) / .7); im = Image.blend(_c["a"], _c["b"], suave((t - 1.3) / .7)); return Image.blend(Image.new("RGB", (W, H)), zoom(im, 1 + .012 * t), k)
def creditos(t, _c={}):
    if not _c:
        _c["n"] = Image.new("RGB", (W, H))
        _c["c"] = lienzo([(200, "La niña del barco", MO, 70, OR), (320, "Vanessa · Edwin VanCleef · Nuevo · Marda · Hope", FR, 40, (220, 210, 190)), (380, "Don Mamporro · Verdetez · Tomás · Gryan Mantorrecio", FR, 40, (220, 210, 190)), (440, "Sombra · Olmo · Inés · Fendrel · Salma · Saldean", FR, 40, (220, 210, 190)),
                          (560, "Misión real: «La hermandad de los Defias», World of Warcraft Clásico.", FR, 36, GR), (612, "Vanessa VanCleef aparece en el juego desde Cataclysm.", FR, 36, GR), (664, "Los diálogos y varios personajes son invención nuestra.", FR, 36, GR), (760, "Voces generadas con inteligencia artificial.", FR, 34, GR), (810, "Obra de aficionados, sin relación con Blizzard Entertainment.", FR, 34, GR)])
    for n, x, y in (("c", 1.2, CRED - .8),):
        if x <= t < y: return Image.blend(_c["n"], _c[n], suave((t - x) / .8) * suave((y - t) / .8))
    return _c["n"]
def ventana(n, t):
    import mg_mision_juego as MJ
    x, clic, d = ventanas()[n]; v = MJ.ventana(M1, t, clic, aviso=0, duda=n == "acepta") if n == "acepta" else MJ.ventana(M1, t, clic, aviso=0); o = suave(t / .3) * (suave((d - t) / .3) if n == "lee" else 1 - suave((t - clic - .25) / .3))
    im = Image.new("RGBA", (W, H), (4, 5, 9, int(120 * o)))
    if n == "lee": v = v.crop((-520, 0, W - 520, H)); v.putalpha(v.getchannel("A").point(lambda q: int(q * o)))
    im.alpha_composite(v); return im
# Un letrero termina antes del corte de su plano si en el siguiente hay otro texto (31-dic: «Colina del Centinela» se montaba en la carta)
ROT = [("z", "Páramos de Poniente", .5, 3.0), ("r", "Cinco años antes", a("asamblea") + .3, 2.3), ("z", "Las Minas de la Muerte", a("asamblea") + 2.7, 1.97), ("z", "Colina del Centinela", a("encargo") + .1, 1.77), ("z", "Arroyo de la Luna", a("escolta") + .4, 2.9),
       ("z", "Finca de Saldean", a("cocina") + .3, 2.3), ("r", "Cinco años después", a("tomas") + .3, 2.4)]
def letrero(tp, x):
    im = Image.new("RGBA", (W, H)); f = fu(FR, 112) if tp == "z" else fu(MO, 84); k = dict(xy=(W / 2, 290), anchor="mm") if tp == "z" else dict(xy=(120, 930), anchor="ls"); q = k.pop("xy")
    ImageDraw.Draw(im).text(q, x, font=f, fill=(0, 0, 0, 255), stroke_width=7, stroke_fill=(0, 0, 0, 255), **k); im = im.filter(ImageFilter.GaussianBlur(5)); ImageDraw.Draw(im).text(q, x, font=f, fill=(255, 209, 0, 255) if tp == "z" else (240, 226, 196, 255), stroke_width=3, stroke_fill=(0, 0, 0, 255), **k); return im
def piezas():
    os.makedirs(A + "render", exist_ok=True)
    c = Image.open(A + "previews/reparto_p1.jpg").convert("RGB").crop((475 + 58, 271 + 38, 475 + 168, 271 + 148)).resize((440, 440), Image.LANCZOS); c.save(A + "set/retrato_gryan.png")
    rinde(A + "render/titulo.mp4", TIT, titulo); rinde(A + "render/creditos.mp4", CRED, creditos)
    for n, (_, _, d) in ventanas().items(): rinde(f"{A}render/v_{n}.mov", d, lambda t, n=n: ventana(n, t), True)
    for i, (tp, x, _, _) in enumerate(ROT): letrero(tp, x).save(f"{A}render/r{i}.png")
def lee(): rinde(A + "render/v_lee.mov", ventanas()["lee"][2], lambda t: ventana("lee", t), True)
def hoja():
    v = ventanas(); fo = lambda im: (lambda b: (b.alpha_composite(im), b)[1])(Image.new("RGBA", (W, H), (70, 84, 74, 255))); c = Image.new("RGB", (1920, 1080)); L = [titulo(3), fo(letrero(*ROT[0][:2])), fo(letrero(*ROT[1][:2])), fo(ventana("lee", v["lee"][2] * .6)), fo(ventana("acepta", v["acepta"][1] * .55)), fo(ventana("acepta", v["acepta"][1] + .05)), creditos(4), creditos(14), Image.open(A + "set/retrato_gryan.png").resize((W, H))]
    for i, f in enumerate(L): c.paste(f.convert("RGB").resize((640, 360), Image.LANCZOS), (640 * (i % 3), 360 * (i // 3)))
    c.save(A + "previews/post.jpg", quality=90); print({k: tuple(round(x, 2) for x in q) for k, q in v.items()}, "encargo acaba", round(b("encargo"), 2))
def srt():
    f = lambda t: "%02d:%02d:%02d,%03d" % (t // 3600, t // 60 % 60, t % 60, round(t % 1 * 1000) % 1000); L = []
    for k in PARTE1:
        for l in E[k]["lineas"]:
            x = re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", "", l[2])).replace("★", "").strip(); d = V[l[0]]["dur"]; P = []
            for w in re.split(r"(?<=[.!?…»])\s+", x):
                if P and len(P[-1]) + len(w) < 80: P[-1] += " " + w
                else: P.append(w)
            t = T[l[0]]
            for p in P: q = d * len(p) / sum(map(len, P)); L.append([t, t + q + (.25 if p is P[-1] else 0), p]); t += q
    for i in range(len(L) - 1): L[i][1] = min(L[i][1], L[i + 1][0] - .02)
    open(SAL.replace(".mp4", ".srt"), "w", encoding="utf-8").write("\n".join(f"{i + 1}\n{f(x)} --> {f(y)}\n{p}\n" for i, (x, y, p) in enumerate(L)))
FL = "flags=bicubic+accurate_rnd+full_chroma_int"
def _pieza(p, x, y):      # una escena del armado, 1080p, con sus letreros y ventanas → render/arma/<p>.mp4; se rehace solo si cambió algo suyo
    q = round(y * FPS) - round(x * FPS); d = q / FPS; r = f"{A}render/{p}.mp4"; o = f"{A}render/arma/{p}.mp4"; x0 = round(x * FPS) / FPS; ent = ["-i", r]; usa = [r]; k = 0
    fl = f"[0:v]setsar=1,fps=30,scale={W}:{H}:in_color_matrix=bt601:in_range={'tv' if p in ('titulo', 'creditos') else 'pc'}:{FL},format=gbrp,tpad=stop_mode=clone:stop_duration=1,trim=end_frame={q},setpts=PTS-STARTPTS" + ("" if p in ("titulo", "creditos") else f",fade=in:st=0:d={.9 if p in ('sopa', 'asamblea') else .3}" + ("" if p == ULT else f",fade=out:st={d - .35:.3f}:d=0.35")) + "[b0];"
    if p != "titulo":
        for i, (_, _, t, dd) in enumerate(ROT):
            if x <= t < y: t -= x0; k += 1; f = f"{A}render/r{i}.png"; usa.append(f); ent += ["-itsoffset", f"{t:.4f}", "-loop", "1", "-framerate", "30", "-t", f"{dd}", "-i", f]; fl += f"[{k}:v]format=rgba,fade=in:st={t:.3f}:d=0.45:alpha=1,fade=out:st={t + dd - .5:.3f}:d=0.5:alpha=1[l{k}];[b{k - 1}][l{k}]overlay=eof_action=pass:format=auto[b{k}];"
        for v, (t, _, _) in ventanas().items():
            if x <= t < y: k += 1; f = f"{A}render/v_{v}.mov"; usa.append(f); ent += ["-itsoffset", f"{t - x0:.4f}", "-i", f]; fl += f"[b{k - 1}][{k}:v]overlay=eof_action=pass:format=auto[b{k}];"
    fl += f"[b{k}]scale=out_color_matrix=bt709:out_range=tv:{FL},format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709[o]"      # las tomas vienen en rango completo bt601 y los títulos no: sin igualarlos el negro del título salía gris
    cmd = ["ffmpeg", "-y", "-v", "error", "-threads", "6", *ent, "-filter_complex", fl, "-map", "[o]", "-frames:v", str(q), "-an", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-threads", "6", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-video_track_timescale", "15360"]
    h = json.dumps([cmd, [[f, os.path.getmtime(f), os.path.getsize(f)] for f in usa]]); m = o + ".json"
    if not (os.path.exists(o) and os.path.exists(m) and open(m, encoding="utf-8").read() == h):
        subprocess.run([*cmd, o], check=True); open(m, "w", encoding="utf-8").write(h); print("armada", p, q, flush=True)
    return o
def arma():      # 30-dic: escena por escena y luego unir (abrir las 18 a la vez pasaba de 8 GB). SALE=<archivo> para una copia de prueba
    from concurrent.futures import ThreadPoolExecutor
    P = [(e, *S[e]) for e in PARTE1]; P.insert(1, ("titulo", b("sopa"), a("asamblea"))); P.append(("creditos", b(ULT), TOT)); os.makedirs(A + "render/arma", exist_ok=True); srt()
    with ThreadPoolExecutor(2) as ex: L = list(ex.map(lambda p: _pieza(*p), P))
    c = A + "render/arma/lista.txt"; open(c, "w", encoding="utf-8").write("".join(f"file '{f.replace(chr(92), '/')}'\nduration {(round(p[2] * FPS) - round(p[1] * FPS)) / FPS:.6f}\n" for f, p in zip(L, P))); o = os.environ.get("SALE") or SAL
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", c, "-i", A + "audio/mezcla.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-t", f"{TOT:.3f}", "-movflags", "+faststart", o], check=True); print(o)
def trozo():      # ESC=encargo python post.py trozo → salida/<escena>_con_sonido.mp4 (720p, para verla suelta en el panel; sale de la misma pieza del armado)
    e = os.environ["ESC"]; x0, x1 = S[e]; v = _pieza(e, x0, x1); o = f"{A}salida/{e}_con_sonido.mp4"; d = (round(x1 * FPS) - round(x0 * FPS)) / FPS
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-threads", "6", "-i", v, "-ss", f"{x0:.4f}", "-t", f"{d:.4f}", "-i", A + "audio/mezcla.wav", "-map", "0:v", "-map", "1:a", "-vf", "scale=1280:-2,format=yuv420p", "-c:v", "libx264", "-crf", "23", "-preset", "fast", "-threads", "6", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", o], check=True); print(o)
CAP = dict(es=dict(sopa="La sopa", asamblea="Cinco años antes: la paga", cien="Contar hasta cien", obra="El barco que hizo papá", carta="La carta", despedida="«Voy por pan»", encargo="La hermandad de los Defias", escolta="Arroyo de la Luna", cena="Dos platos",
                   canon="El asalto", ropero="El ropero", camino="El camino", cocina="La finca de Saldean", tomas="Cinco años después", sopa2="Otra vez la sopa"),
           en=dict(sopa="The soup", asamblea="Five years earlier: payday", cien="Counting to a hundred", obra="The ship Dad built", carta="The letter", despedida="“Going out for bread”", encargo="The Defias Brotherhood", escolta="Moonbrook", cena="Two plates",
                   canon="The assault", ropero="The wardrobe", camino="The road", cocina="Saldean's Farm", tomas="Five years later", sopa2="The soup, again"))
def capitulos():      # reescribe las líneas m:ss de las descripciones de youtube.json con los tiempos vigentes
    p = A + "youtube.json"; j = json.load(open(p, encoding="utf-8")); f = lambda t: "%d:%02d" % divmod(int(t + .5), 60)
    def pon(d, k):
        L = d.split("\n"); q = [i for i, l in enumerate(L) if re.match(r"\d+:\d\d ", l)]; assert q and q[-1] - q[0] == len(q) - 1; return "\n".join(L[:q[0]] + [f"{f(a(e))} {x}" for e, x in CAP[k].items()] + L[q[-1] + 1:])
    j["descripcion"] = pon(j["descripcion"], "es"); j["idiomas"]["en"]["descripcion"] = pon(j["idiomas"]["en"]["descripcion"], "en"); json.dump(j, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2); print(re.findall(r"\d+:\d\d .*", j["descripcion"]), len(j["idiomas"]["en"]["descripcion"]))
def ligero(): subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", SAL, "-vf", "scale=1280:-2", "-c:v", "libx264", "-crf", "27", "-preset", "medium", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", SAL.replace(".mp4", "_ligero.mp4")], check=True)
if __name__ == "__main__": [globals()[x]() for x in sys.argv[1:]]
