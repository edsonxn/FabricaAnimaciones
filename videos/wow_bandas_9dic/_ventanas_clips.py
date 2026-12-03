# -*- coding: utf-8 -*-
"""Clips REALES para las ventanas U13 de las tomas 3D (3-dic-2026): atlas/_dirigir/ventanas/ventanas.json → `faltan`.
Cada beat tapado llevaba relleno TAP (Roca Negra); aquí se rehace con la fuente que muestra lo que dice la voz JUSTO en el
tramo que deja ver la ventana (clip_desde-clip_hasta + fundidos). Mismo número de cuadros que el clip viejo (vel y
clip_desde no cambian). Piezas por beat, en orden de tiempo del archivo (s del medio; None = hasta el final):
  ("src", id, s_fuente_al_empezar, hasta, recorte)   tramo real (seek exacto sobre la URL de yt-dlp, ≤ 1080p avc1)
  ("hold", hasta)                                    congela el cuadro vecino (el de la pieza siguiente si va al inicio)
  ("old", hasta)                                     cuadros del clip viejo (las partes que nunca se ven)
recorte = (x0, y0, w) en fracciones del cuadro (alto = w, 16:9) para quitar interfaz; None = cuadro completo.
NO rebajar estos beats con `bajar`/`--rehacer` (perderían recorte y piezas): volver a correr este script.
uso: python _ventanas_clips.py [scene-008 ...]     construye (el viejo queda en medios/_antes_ventanas/)
     python _ventanas_clips.py --cuadros            saca los cuadros de control a atlas/_dirigir/ventanas/clips/"""
import json, os, shutil, subprocess, sys, time

os.chdir(os.path.dirname(os.path.abspath(__file__)))
FF, FP, FPS = r"C:\ffmpeg\bin\ffmpeg.exe", r"C:\ffmpeg\bin\ffprobe.exe", 30
ANTES, TMP, CLIPS = "medios/_antes_ventanas", "medios/_tmp_ventanas", "atlas/_dirigir/ventanas/clips"

QZ, RZ, HY, WK = "qzl0dQ_tRR4", "RztAP5jtsSs", "84Nyu57rqCc", "55HBXBVUhn0"
DK, SO, PR = "Nca2CgA66J8", "BYqTE1Fki1A", "cbcazfrlwsw"
DOC, GD, RX, MY = "C6PnfpkFFd0", "gd-Faatwvl0", "6IrngEdmb2s", "JEgZNLpsJtc"
EM, SC, SM, AX, DR, KG = "gHD9onmm0DQ", "yxJOquelkFE", "VQsnCCUFuWQ", "JxiBhtlEwCA", "6DesVGRMsKQ", "_7dPcK7jHug"

C_BM = (0.20, 0.10, 0.56, "eq=gamma=1.25")      # Faucenegra: sin chat, barras ni marco de grupo; se aclara un poco
C_DOC, C_GD, C_RX = (0.20, 0.08, 0.64), (0.12, 0.00, 0.70), (0.10, 0.00, 0.72)
C_MY1, C_MY2 = (0.00, 0.06, 0.58), (0.21, 0.06, 0.58)       # ventana de misión + Myranda · Myranda sola
C_EM, C_SC, C_SM = (0.20, 0.02, 0.60), (0.30, 0.00, 0.62), (0.08, 0.00, 0.66)
C_SC0 = (0.00, 0.03, 0.60)                               # ventana de misión de Emberstrife, sin el reloj de arriba ni el chat
C_AX, C_DR = (0.15, 0.00, 0.66), (0.12, 0.00, 0.70)
C_DK, C_SO, C_KG = (0.04, 0.02, 0.90), (0.02, 0.04, 0.88), (0.02, 0.02, 0.90)
# 3-dic tarde (revisión antes del render, ayudantes Horda y Alianza: propuestas_3dic/*/propuesta.json, hojas miradas)
BZ, TR, JB, COF, OH = "BiZhwICOcOc", "SiSLScfbQmQ", "CbRnU8TeQBM", "CoFATv1dcrM", "OhoaxtO_ayg"
C_MYA, C_BZ, C_SC2 = (0.245, 0.12, 0.52), (0.08, 0.04, 0.78), (0.25, 0.115, 0.48)   # Myranda llegada · Chronalis · Arúspice
C_JB = (0.31, 0.07, 0.52, "eq=gamma=1.2")                    # BRD Jailbreak: celda y Windsor, sin interfaz
C_OH = (0.31, 0.18, 0.40, "hue=h=-20:s=0.75")                # Cuna del Invierno 2019: Haleh y la runa, menos morado
C_DR2 = (0.30, 0.05, 0.46)                                   # Drakkisath (otro tramo de BloodyFox, fuera de V4j)
# ayudante Onyxia (propuestas_3dic/onyxia/propuesta.json): crías, guardas, cola, bolas, aliento profundo, rugido, lava
IMR, CUL, IMBN, BUF = "IMRKnrIj8b8", "cULw3cMPvPs", "imBnelnSG9s", "Buf7l3NdQUU"
C_IMR, C_CULW = (0.10, 0.08, 0.60), (0.04, 0.04, 0.69)
C_IMBN, C_BUF = (0.26, 0.05, 0.48), (0.22, 0.11, 0.55)        # imBn: no pasar de 7,2 (el video es un bucle)

# beat: (ventanas, pieza principal para créditos, piezas)
PLAN = {
    "scene-008": ("V1a", QZ, [("hold", 3.30), ("src", QZ, 28.85, None, None)]),
    # --- 3-dic tarde, ayudante Alianza (hallazgos #4/#17, #6/#15/#16 y #18) ---
    # «…es El Rey Salvaje»: Nordrassil y luego el plano del Rey Salvaje del tráiler (sin el negro ni Prestor)
    "scene-082": ("Rey Salvaje", TR, [("src", HY, 90.3, 3.4667, None), ("src", TR, 82.9, None, None)]),
    # «La fuga de la prisión… libera a sus amigos»: la celda y Windsor en las Profundidades; bajo el mapa, lo viejo; al
    # cerrar el mapa («Y en La gran farsa») las calles de Ventormenta
    "scene-117": ("Fuga de Windsor", JB, [("src", JB, 209.0, 1.30, C_JB), ("src", JB, 473.9, 4.8, C_JB), ("old", 8.7333),
                                          ("src", COF, 4.2, None, None)]),
    # «La gran farsa… hasta el castillo… se revela como Onyxia»: calles y el salón del trono (el dragón llega tras «se revela»)
    "scene-118": ("La gran farsa", COF, [("src", COF, 5.2, 4.7333, None), ("src", COF, 373.237, None, None)]),
    # VK7a (B): Haleh con su «?», la runa y el letrero «Mazthoril»
    "scene-121": ("VK7a", OH, [("src", OH, 58.4, 2.60, C_OH), ("old", None)]),
    # VK6b (B2, el ★ estandarte queda libre): Drakkisath en su sala
    "scene-124": ("VK6b", DR, [("old", 8.70), ("src", DR, 103.9, 11.25, C_DR2), ("old", None)]),

    "scene-011": ("V1b", RZ, [("src", RZ, 943.68, None, C_BM)]),
    "scene-063": ("V2c", HY, [("src", HY, 95.30, None, None)]),
    "scene-064": ("V2c", HY, [("src", HY, 95.30 + 275 / FPS, None, None)]),
    "scene-065": ("V2a", WK, [("src", WK, 62.0, None, None)]),
    "scene-066": ("V2b", HY, [("src", HY, 79.2, None, None)]),
    "scene-105": ("V3a", DK, [("src", DK, 122.3, None, C_DK)]),
    "scene-106": ("V3b", DK, [("src", DK, 139.68, None, C_DK)]),
    "scene-107": ("V3b (fundido)", None, [("src", DK, 149.38, 0.5, C_DK), ("old", None)]),
    "scene-109": ("V3c", SO, [("src", SO, 71.71, 5.9, C_SO), ("hold", None)]),
    "scene-111": ("V3d", PR, [("hold", 5.0), ("src", PR, 25.5, 8.3, None), ("hold", None)]),
    "scene-132": ("V4a (fundido)", None, [("old", 11.2), ("src", DOC, 180.42 - (355 / FPS - 11.2), None, C_DOC)]),
    "scene-133": ("V4a", DOC, [("src", DOC, 180.42, 3.6, C_DOC), ("hold", None)]),
    "scene-134": ("V4b", GD, [("src", GD, 25.11, None, C_GD)]),
    "scene-136": ("V4c+V4d", GD, [("src", GD, 40.09, 5.1, C_GD), ("hold", 6.8), ("src", RX, 0.2, None, C_RX)]),
    # V4d2 (3-dic tarde): la llegada hasta Myranda con su placa, entre el fundido de V4d y la ventana de misión de V4e
    "scene-137": ("V4d (fundido)+V4d2+V4e", MY, [("src", RX, 0.2 + (310 / FPS - 6.8), 0.45, C_RX), ("hold", 1.3),
                                                 ("src", MY, 12.86, 5.25, C_MYA), ("hold", 9.8), ("src", MY, 52.46, None, C_MY1)]),
    # «Y ahora llega la prueba de los cráneos»: la ventana de misión «The Test of Skulls, Scryer» con Emberstrife
    "scene-138": ("V4e", SC, [("src", SC, 8.0, 2.8, C_SC0), ("hold", None)]),
    "scene-139": ("V4f", MY, [("hold", 4.9), ("src", MY, 64.1 - (242 / FPS - 4.9), None, C_MY2)]),
    "scene-140": ("V4f (fundido)", None, [("src", MY, 64.1 - 1 / FPS, 1 / FPS, C_MY2), ("hold", 0.6), ("old", None)]),
    "scene-141": ("V4g (fundido)", None, [("old", 6.1), ("src", EM, 83.33 - (201 / FPS - 6.1), None, C_EM)]),
    "scene-142": ("V4g+V4g2", SC, [("src", EM, 83.33, 2.95, C_EM), ("src", SC, 82.0 - (3.25 - 2.95), None, C_SC)]),
    # V4g3 (3-dic tarde): el Arúspice contra el grupo en Mazthoril («del Vuelo Azul, en Mazthoril»), luego V4h igual
    "scene-143": ("V4g3+V4h", SC, [("hold", 0.3), ("src", SC, 76.92, 3.2, C_SC2), ("hold", 4.0), ("src", SM, 16.19, None, C_SM)]),
    # V4h2: Chronalis, el dragón de bronce, entra volando y se posa (la fuente no pasa de 29,40: a 29,42 se pone verde)
    "scene-144": ("V4h2", BZ, [("src", BZ, 26.69, 2.70, C_BZ), ("hold", None)]),
    "scene-145": ("V4i", AX, [("src", AX, 14.13, None, C_AX)]),
    # --- 3-dic tarde, ayudante Onyxia (hallazgos #5, #14) ---
    # VK10b: los guardas onyxianos reales en el túnel («guardas… con nova de fuego»; la nova la cuenta el mapa)
    "scene-156": ("VK10b", CUL, [("old", 4.75), ("src", CUL, 115.58, 7.4, C_CULW), ("old", None)]),
    "scene-158": ("cola", IMR, [("src", IMR, 50.0, None, C_IMR)]),                 # Onyxia de perfil con la banda al costado
    "scene-161": ("bolas", IMR, [("src", IMR, 104.7, None, C_IMR)]),               # fase 2: bolas de fuego desde el aire
    "scene-162": ("aliento profundo", IMBN, [("old", 6.745), ("src", IMBN, 0.6, None, C_IMBN)]),   # «cruza la sala»
    "scene-163": ("aliento profundo", IMBN, [("src", IMBN, 5.233, 1.978, C_IMBN), ("src", BUF, 12.58, None, C_BUF)]),
    "scene-164": ("crías", IMR, [("src", IMR, 77.18, None, C_IMR)]),               # «salen sus crías»
    "scene-165": ("crías", IMR, [("src", IMR, 88.4, 7.9, C_IMR), ("src", IMR, 99.45, None, C_IMR)]),
    "scene-167": ("rugido", IMR, [("old", 4.075), ("src", IMR, 112.685, None, C_IMR)]),   # aviso «Bellowing Roar!» en 1433,9
    "scene-168": ("lava", IMR, [("old", 5.169), ("src", IMR, 117.39, None, C_IMR)]),      # la lava sale de las grietas
    "scene-146": ("V4j", DR, [("src", DR, 83.49, None, C_DR)]),
    "scene-147": ("V4j+V4k", KG, [("src", DR, 83.49 + 241 / FPS, 2.0, C_DR), ("hold", 4.8), ("src", KG, 9.69, 9.5, C_KG),
                                 ("hold", None)]),
}
_URL, _META = {}, None


def url(vid, fresca=False):
    if vid in _URL and not fresca:
        return _URL[vid]
    for fmt in ("bv*[height<=1080][height>=720][vcodec^=avc1]", "bv*[height<=1080][height>=720]"):
        r = subprocess.run(["yt-dlp", "-g", "-f", fmt, "--no-warnings", f"https://www.youtube.com/watch?v={vid}"],
                           capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            _URL[vid] = r.stdout.strip().splitlines()[0]
            return _URL[vid]
    raise SystemExit(f"{vid}: yt-dlp no da formato 720-1080: {r.stderr[-300:]}")


def meta(vid):
    global _META
    ruta = os.path.join(ANTES, "_meta.json")
    if _META is None:
        _META = json.load(open(ruta, encoding="utf-8")) if os.path.exists(ruta) else {}
    if vid not in _META:
        r = subprocess.run(["yt-dlp", "--print", "%(title)s\t%(channel)s\t%(duration)s", "--no-warnings",
                            f"https://www.youtube.com/watch?v={vid}"], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", env=dict(os.environ, PYTHONIOENCODING="utf-8"))
        t, c, d = (r.stdout.strip().split("\t") + ["", "", "0"])[:3]
        _META[vid] = dict(titulo=t, canal=c, dur=float(d or 0))
        json.dump(_META, open(ruta, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return _META[vid]


def cuadros(ruta):
    r = subprocess.run([FP, "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries",
                        "stream=nb_read_frames", "-of", "csv=p=0", ruta], capture_output=True, text=True)
    return int(r.stdout.strip() or 0)


def vf_fuente(rec):
    v = []
    if rec:
        x0, y0, w = rec[:3]
        v.append(f"crop=iw*{w}:ih*{w}:iw*{x0}:ih*{y0}")
        v += list(rec[3:])
    return v + ["scale=1920:1080:force_original_aspect_ratio=increase", "crop=1920:1080"]


def enc(out):
    return ["-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-bf", "0", "-pix_fmt", "yuv420p", "-fps_mode", "passthrough", out]


def tramo(vid, s, n, rec, out):
    """n cuadros reales desde s (seek exacto sobre la URL; reintenta con URL nueva si YouTube da 403)."""
    vf = ",".join([f"fps={FPS}", f"trim=end_frame={n}", ] + vf_fuente(rec) + ["setpts=N/(30*TB)"])
    for k in range(5):
        r = subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{s:.3f}", "-t", f"{n / FPS + 1.0:.3f}",
                            "-i", url(vid, fresca=k > 1), "-vf", vf, "-frames:v", str(n)] + enc(out),
                           capture_output=True, text=True)
        if r.returncode == 0 and cuadros(out) == n:
            return
        time.sleep(2 + k)
    raise SystemExit(f"{vid}@{s}: {cuadros(out) if os.path.exists(out) else 0}/{n} cuadros · {r.stderr[-300:]}")


def congelado(mp4, cual, k, out):
    """k cuadros con el primer (cual=0) o el último (cual=-1) cuadro de mp4."""
    png = out[:-4] + ".png"
    n = cuadros(mp4)
    sel = [] if cual == 0 else ["-vf", f"select=eq(n\\,{n - 1})"]
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", mp4] + sel + ["-frames:v", "1", png], check=True)
    subprocess.run([FF, "-y", "-loglevel", "error", "-loop", "1", "-framerate", str(FPS), "-i", png,
                    "-frames:v", str(k)] + enc(out), check=True)
    os.remove(png)
    assert cuadros(out) == k, f"congelado {out}: {cuadros(out)}/{k}"


def viejo(ruta, f0, f1, out):
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", ruta, "-vf",
                    f"trim=start_frame={f0}:end_frame={f1},setpts=N/(30*TB)", "-frames:v", str(f1 - f0)] + enc(out),
                   check=True)
    assert cuadros(out) == f1 - f0, f"viejo {out}: {cuadros(out)}/{f1 - f0}"


def construir(sid):
    ventana, principal, piezas = PLAN[sid]
    dest = f"medios/{sid}.mp4"
    old = os.path.join(ANTES, sid + ".mp4")
    if not os.path.exists(old):
        shutil.copy2(dest, old)                     # el clip viejo (TAP) se guarda antes de tocar nada
    N = cuadros(old)
    # piezas → tramos [f0, f1) y congelados pegados a su pieza real vecina
    t, segs = 0, []
    for p in piezas:
        hasta = p[3] if p[0] == "src" else p[1]
        f1 = N if hasta is None else min(round(hasta * FPS), N)
        segs.append([p, t, f1])
        t = f1
    assert t == N, f"{sid}: las piezas cubren {t}/{N}"
    os.makedirs(TMP, exist_ok=True)
    lista, usados = [os.path.abspath(os.path.join(TMP, f"{sid}_{k}.mkv")) for k in range(len(segs))], []
    for k, (p, f0, f1) in enumerate(segs):           # 1.º las piezas reales y las viejas
        if p[0] == "src":
            vid, s, rec, n = p[1], p[2], p[4], f1 - f0
            dur = meta(vid)["dur"]
            if dur and s + n / FPS > dur - 0.1:
                raise SystemExit(f"{sid}: {vid} dura {dur} s y la pieza llega a {s + n / FPS:.2f}")
            tramo(vid, s, n, rec, lista[k])
            usados.append(dict(url=f"https://www.youtube.com/watch?v={vid}", desde=round(s - 0.4, 3), de_s=round(s, 3),
                               a_s=round(s + n / FPS, 3), recorte=list(rec[:3]) if rec else None))
        elif p[0] == "old":
            viejo(old, f0, f1, lista[k])
    for k, (p, f0, f1) in enumerate(segs):           # 2.º los congelados: del cuadro vecino real
        if p[0] == "hold":
            if k == 0:
                assert segs[1][0][0] == "src", f"{sid}: un congelado al inicio necesita una pieza real después"
                congelado(lista[1], 0, f1 - f0, lista[k])
            else:
                assert segs[k - 1][0][0] == "src", f"{sid}: el congelado {k} no sigue a una pieza real"
                congelado(lista[k - 1], -1, f1 - f0, lista[k])
    nuevo = os.path.join(TMP, sid + "_nuevo.mp4")       # filtro concat (el demuxer concat perdía 1 cuadro por junta)
    ent = [a for x in lista for a in ("-i", x)]
    fc = "".join(f"[{k}:v]" for k in range(len(lista))) + f"concat=n={len(lista)}:v=1:a=0,setpts=N/(30*TB)[v]"
    subprocess.run([FF, "-y", "-loglevel", "error"] + ent + ["-filter_complex", fc, "-map", "[v]", "-frames:v", str(N),
                    "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-r", str(FPS), nuevo], check=True)
    assert cuadros(nuevo) == N, f"{sid}: {cuadros(nuevo)} cuadros, el viejo tenía {N}"
    for k in range(60):                              # el panel puede tener el medio abierto un momento (WinError 5)
        try:
            os.replace(nuevo, dest)
            break
        except PermissionError:
            if k == 59:
                raise
            time.sleep(1)
    for x in lista:
        os.remove(x)
    # fuentes.json: la entrada nueva con sus piezas; la vieja a _reemplazados_ventanas
    fu = json.load(open("fuentes.json", encoding="utf-8"))
    rep = fu.setdefault("_reemplazados_ventanas", {})
    if sid not in rep:
        rep[sid] = fu.get(sid)
    base = rep[sid] or {}
    if principal:
        m = meta(principal)
        tit = m["titulo"] if any(w in m["titulo"].lower() for w in ("wow", "warcraft")) else \
            m["titulo"] + " [World of Warcraft; revisado a mano]"
        s0 = next(u["de_s"] for u in usados if principal in u["url"])
        e = dict(video=principal, desde=round(s0 - 0.4, 3), titulo=tit, canal=m["canal"],
                 q=f"(hecho a mano: _ventanas_clips.py, ventana {ventana})")
    else:                                            # vecino: sigue con su relleno; solo cambia el borde del fundido
        e = dict(base, q=f"(borde parcheado: _ventanas_clips.py, fundido de {ventana})")
    e.update(ventana=ventana, piezas=usados)
    fu[sid] = e
    tmp = "fuentes.json.tmp"
    json.dump(fu, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for k in range(20):
        try:
            os.replace(tmp, "fuentes.json")
            break
        except PermissionError:
            time.sleep(.5)
    print(f"{sid} [{ventana}] {N} cuadros · " + " + ".join(f"{u['url'][-11:]}@{u['de_s']}-{u['a_s']}" for u in usados))


def control():
    """Cuadros de control (≤ 640 px) de cada ventana: borde del fundido, a+0,15, mitad, b-0,15 y borde del fundido de
    salida, cada uno en el beat que de verdad se ve en ese instante → clips/<V>_<t>_<beat>.jpg + clips/<V>.jpg (tira)."""
    from PIL import Image, ImageDraw, ImageFont
    vj = json.load(open("atlas/_dirigir/ventanas/ventanas.json", encoding="utf-8"))
    bs = json.load(open("beats.json", encoding="utf-8"))
    os.makedirs(CLIPS, exist_ok=True)
    fnt = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 18)
    hecho = {}
    for w in vj["faltan"]:
        a, b, f = w["a"], w["b"], w["fundido"]
        ts = [a - f + 0.06, a + 0.15, (a + b) / 2, b - 0.15, b + f - 0.06]
        fotos = []
        for t in ts:
            bt = next(x for x in bs if x["t0"] <= t < x["t1"])
            ruta = f"medios/{bt['id']}.mp4"
            nc = cuadros(ruta)
            vel = nc / FPS / (bt["t1"] - bt["t0"])
            tf = min((t - bt["t0"]) * vel, (nc - 1.5) / FPS)
            out = f"{CLIPS}/{w['id']}_{t:.2f}_{bt['id'][6:]}.jpg"
            subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{tf:.3f}", "-i", ruta, "-frames:v", "1",
                            "-vf", "scale=640:-2", "-q:v", "3", out], check=True)
            fotos.append((t, bt["id"], tf, out))
        tira = Image.new("RGB", (640 * len(fotos), 360))
        for k, (t, bid, tf, out) in enumerate(fotos):
            tira.paste(Image.open(out), (640 * k, 0))
            d = ImageDraw.Draw(tira)
            d.rectangle([640 * k, 0, 640 * k + 330, 24], fill=(0, 0, 0))
            d.text((640 * k + 4, 2), f"{w['id']} t={t:.2f} {bid[6:]} @{tf:.2f}", fill=(255, 255, 0), font=fnt)
        tira.save(f"{CLIPS}/{w['id']}.jpg", quality=85)
        hecho[w["id"]] = [dict(t=round(t, 2), beat=bid, s_medio=round(tf, 2), cuadro=out) for t, bid, tf, out in fotos]
        print(w["id"], f"{CLIPS}/{w['id']}.jpg")
    json.dump(hecho, open(f"{CLIPS}/_cuadros.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    os.makedirs(ANTES, exist_ok=True)
    if "--cuadros" in sys.argv:
        control()
    else:
        for sid in [a for a in sys.argv[1:] if a.startswith("scene-")] or list(PLAN):
            construir(sid)
