# -*- coding: utf-8 -*-
"""Prueba rápida de 15 segundos (10.0s - 25.0s) para iteración visual de nfl_philly_special.

Uso:
  python videos/nfl_philly_special/prueba_15s.py base            # extrae 10-25s del MASTER actual
  python videos/nfl_philly_special/prueba_15s.py ronda_1         # regenera tomas.py, render 3D + efectos.py + audio
  python videos/nfl_philly_special/prueba_15s.py comparar A B    # genera antes_vs_despues.mp4 y hoja comparativa
"""
import json
import os
import subprocess
import sys
import time

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", ".."))
OUT_DIR = os.path.join(AQUI, "previews", "mejora_15s")
FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe"
T_INI, T_FIN, FPS = 10.0, 25.0, 30
HERO_TS = [10.4, 11.5, 13.8, 16.5, 19.2, 22.95]  # pre-snap, snap, reverse, throw, freeze-orbit, catch+TD


def extraer_vistas(mp4_path, prefijo):
    """Genera hoja de contacto 5x3 (1 fps) + 6 cuadros clave 1080p (con timestamp estampado)."""
    os.makedirs(OUT_DIR, exist_ok=True)
    cap = cv2.VideoCapture(mp4_path)
    fps = cap.get(cv2.CAP_PROP_FPS) or FPS
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    def leer_t(dt_rel):
        idx = max(0, min(total - 1, int(round(dt_rel * fps))))
        cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
        ok, fr = cap.read()
        return fr if ok else None

    # 1) Hoja de contacto 5x3 (15 cuadros, 1 por segundo: 10.5 .. 24.5)
    tw, th = 480, 270
    hoja = Image.new("RGB", (tw * 5, th * 3), (8, 10, 14))
    draw = ImageDraw.Draw(hoja)
    try:
        fnt = ImageFont.truetype("C:/Windows/Fonts/bahnschrift.ttf", 22)
    except Exception:
        fnt = ImageFont.load_default()
    for i in range(15):
        fr = leer_t(i + 0.5)
        if fr is None:
            continue
        im = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).resize((tw, th), Image.LANCZOS)
        x, y = (i % 5) * tw, (i // 5) * th
        hoja.paste(im, (x, y))
        lbl = f"t={T_INI + i + 0.5:05.1f}s"
        draw.rectangle((x + 6, y + 6, x + 115, y + 34), fill=(0, 0, 0))
        draw.text((x + 12, y + 8), lbl, fill=(41, 211, 255), font=fnt)
    hoja_path = os.path.join(OUT_DIR, f"{prefijo}_hoja.jpg")
    hoja.save(hoja_path, quality=92)

    # 2) 6 cuadros clave a 1280x720 (nítidos y ligeros para inspección visual)
    rutas_hero = []
    for k, ts in enumerate(HERO_TS, 1):
        fr = leer_t(ts - T_INI)
        if fr is None:
            continue
        im = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).resize((1280, 720), Image.LANCZOS)
        p = os.path.join(OUT_DIR, f"{prefijo}_h{k}_{ts:.2f}s.jpg")
        im.save(p, quality=92)
        rutas_hero.append(p)
    # 3) Copia liviana 720p (~3-5 MB) para que el agente crítico pueda ver el .mp4 completo con read_file [Neon 21-dic-2026]
    review_mp4 = os.path.join(OUT_DIR, f"{prefijo}_review.mp4")
    subprocess.run([
        FFMPEG, "-y", "-v", "error", "-i", mp4_path,
        "-vf", "scale=960:540:flags=lanczos",
        "-c:v", "libx264", "-preset", "fast", "-crf", "24", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", review_mp4
    ], check=True)
    cap.release()
    print(f"Vistas listas: {hoja_path} + {len(rutas_hero)} cuadros clave + {review_mp4}")


def hacer_base():
    os.makedirs(OUT_DIR, exist_ok=True)
    master = os.path.join(AQUI, "salida", "nfl_philly_special_MASTER.mp4")
    dst = os.path.join(OUT_DIR, "ronda_0_base.mp4")
    subprocess.run([
        FFMPEG, "-y", "-v", "error",
        "-ss", f"{T_INI:.3f}", "-i", master, "-t", f"{T_FIN - T_INI:.3f}",
        "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst
    ], check=True)
    extraer_vistas(dst, "ronda_0_base")
    print(f"Base lista: {dst}")


def hacer_ronda(nombre):
    t0 = time.time()
    os.makedirs(OUT_DIR, exist_ok=True)
    # 1) Regenerar tomas JSON desde tomas.py
    env = os.environ.copy()
    env["PYTHONUTF8"] = "1"
    subprocess.run([sys.executable, os.path.join(AQUI, "atlas", "tomas.py")], check=True, env=env)
    # 2) Cortar T1_philly.json al tramo exacto [T_INI, T_FIN]
    src_json = os.path.join(AQUI, "atlas", "tomas", "T1_philly.json")
    test_json = os.path.join(AQUI, "atlas", "tomas", "T1_prueba15.json")
    E = json.load(open(src_json, encoding="utf-8"))
    E["de"] = T_INI
    E["a"] = T_FIN
    json.dump(E, open(test_json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # 3) Render 3D de 15s (450 cuadros)
    mp4_3d = os.path.join(OUT_DIR, f"{nombre}_3d.mp4")
    subprocess.run([
        sys.executable, "-X", "utf8",
        os.path.join(RAIZ, "nucleo", "atlas3d", "render.py"),
        test_json, mp4_3d, "--fps", str(FPS)
    ], check=True, env=env)
    # 4) Componer efectos.py (mg_nfl + post-FX) + audio mezcla.wav
    os.chdir(AQUI)
    sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
    sys.path.insert(0, AQUI)
    import secuencia_fx as SFX
    capa = SFX.cargar()
    if capa is not None:
        # [Neon 21-dic-2026] Quitar la capa `video` (TOMAS viejas de atlas/render/) para componer FX/MG sobre nuestro 3D recién renderizado
        capa.fx = [d for d in capa.fx if not (d.get("tipo") == "video" and str(d.get("nombre", "")).startswith("toma 3D"))]
    cap = cv2.VideoCapture(mp4_3d)
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)) or 1920
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)) or 1080
    dst_sin_audio = os.path.join(OUT_DIR, f"{nombre}_video.mp4")
    ff = subprocess.Popen([
        FFMPEG, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
        "-s", f"{w}x{h}", "-framerate", str(FPS), "-i", "-",
        "-c:v", "libx264", "-preset", "fast", "-crf", "20", "-pix_fmt", "yuv420p", dst_sin_audio
    ], stdin=subprocess.PIPE)
    i = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        t_global = T_INI + i / FPS
        if capa is not None:
            fr = capa.aplicar(fr, t_global)
        ff.stdin.write(fr.tobytes())
        i += 1
    cap.release()
    ff.stdin.close()
    ff.wait()
    if ff.returncode != 0:
        raise RuntimeError(f"ffmpeg falló con código {ff.returncode}")

    audio_wav = os.path.join(AQUI, "audio", "mezcla.wav")
    dst_final = os.path.join(OUT_DIR, f"{nombre}.mp4")
    if os.path.exists(audio_wav):
        subprocess.run([
            FFMPEG, "-y", "-v", "error",
            "-i", dst_sin_audio,
            "-ss", f"{T_INI:.3f}", "-t", f"{T_FIN - T_INI:.3f}", "-i", audio_wav,
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
            "-movflags", "+faststart", dst_final
        ], check=True)
        os.remove(dst_sin_audio)
    else:
        os.replace(dst_sin_audio, dst_final)
    extraer_vistas(dst_final, nombre)
    print(f"Ronda {nombre} lista en {time.time() - t0:.1f} s -> {dst_final}")


def comparar(a, b):
    pa = os.path.join(OUT_DIR, f"{a}.mp4")
    pb = os.path.join(OUT_DIR, f"{b}.mp4")
    dst = os.path.join(OUT_DIR, "antes_vs_despues.mp4")
    lbl_b = "DESPUES (RONDA 6 - NEON)" if "6" in b else f"DESPUES ({b.upper()})"
    fc = (
        "[0:v]scale=960:540,drawbox=x=0:y=0:w=220:h=44:color=black@0.75:t=fill,"
        "drawtext=text='ANTES (BASE)':fontcolor=white:fontsize=26:x=16:y=10[v0];"
        "[1:v]scale=960:540,drawbox=x=0:y=0:w=360:h=44:color=black@0.75:t=fill,"
        f"drawtext=text='{lbl_b}':fontcolor=0x29d3ff:fontsize=26:x=16:y=10[v1];"
        "[v0][v1]hstack=inputs=2[v]"
    )
    subprocess.run([
        FFMPEG, "-y", "-v", "error", "-i", pa, "-i", pb,
        "-filter_complex", fc, "-map", "[v]", "-map", "1:a:0?",
        "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst
    ], check=True)
    # También hoja comparativa de los 6 cuadros clave (izq = base, der = final)
    cw, ch = 640, 360
    hoja = Image.new("RGB", (cw * 2, ch * len(HERO_TS)), (8, 10, 14))
    for k, ts in enumerate(HERO_TS, 1):
        ia = Image.open(os.path.join(OUT_DIR, f"{a}_h{k}_{ts:.2f}s.jpg")).resize((cw, ch), Image.LANCZOS)
        ib = Image.open(os.path.join(OUT_DIR, f"{b}_h{k}_{ts:.2f}s.jpg")).resize((cw, ch), Image.LANCZOS)
        hoja.paste(ia, (0, (k - 1) * ch))
        hoja.paste(ib, (cw, (k - 1) * ch))
    hoja.save(os.path.join(OUT_DIR, "antes_vs_despues_hoja.jpg"), quality=92)
    print(f"Comparativa lista: {dst}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "base"
    if cmd == "base":
        hacer_base()
    elif cmd == "comparar":
        comparar(sys.argv[2], sys.argv[3])
    else:
        hacer_ronda(cmd)
