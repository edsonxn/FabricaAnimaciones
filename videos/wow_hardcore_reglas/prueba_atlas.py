# -*- coding: utf-8 -*-
"""[Neon 21-dic-2026] Prueba rápida de 12 segundos (26.4s - 38.4s, G0 + G1) para iteración visual del Kit Atlas 3D
(Crónicas de Warcraft primero; mejoras de núcleo en atlas.js y mg_atlas.py reutilizables en Elden Ring, Tamriel y Yermo).

Uso:
  python videos/wow_hardcore_reglas/prueba_atlas.py base            # extrae 26.4-38.4s del MASTER actual
  python videos/wow_hardcore_reglas/prueba_atlas.py ronda_1         # regenera tomas.py, render 3D (G0+G1 vía turno.py) + 2D mg_atlas + audio
  python videos/wow_hardcore_reglas/prueba_atlas.py comparar A B    # genera antes_vs_despues.mp4 y hoja comparativa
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
OUT_DIR = os.path.join(AQUI, "previews", "mejora_kit")
FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe"
T_INI, T_G1, T_FIN, FPS = 26.4, 28.4, 38.4, 30
# 6 cuadros clave: mesa/velas, cascada Kalimdor, cascada Este+Elwynn, losa 3D cementerio, rasante tumbas, vuelta mundo+sellos
HERO_TS = [27.0, 29.8, 31.6, 33.0, 34.0, 37.2]


def extraer_vistas(mp4_path, prefijo):
    """Genera hoja de contacto 4x3 (1 fps) + 6 cuadros clave HD + review.mp4 960x540 para el agente crítico."""
    os.makedirs(OUT_DIR, exist_ok=True)
    cap = cv2.VideoCapture(mp4_path)
    fps = cap.get(cv2.CAP_PROP_FPS) or FPS
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    def leer_t(dt_rel):
        idx = max(0, min(total - 1, int(round(dt_rel * fps))))
        cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
        ok, fr = cap.read()
        return fr if ok else None

    # 1) Hoja de contacto 4x3 (12 cuadros, 1 por segundo: 26.9 .. 37.9)
    tw, th = 480, 270
    hoja = Image.new("RGB", (tw * 4, th * 3), (10, 8, 7))
    draw = ImageDraw.Draw(hoja)
    try:
        fnt = ImageFont.truetype("C:/Windows/Fonts/bahnschrift.ttf", 22)
    except Exception:
        fnt = ImageFont.load_default()
    for i in range(12):
        fr = leer_t(i + 0.5)
        if fr is None:
            continue
        im = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).resize((tw, th), Image.LANCZOS)
        x, y = (i % 4) * tw, (i // 4) * th
        hoja.paste(im, (x, y))
        lbl = f"t={T_INI + i + 0.5:05.1f}s"
        draw.rectangle((x + 6, y + 6, x + 118, y + 34), fill=(0, 0, 0))
        draw.text((x + 12, y + 8), lbl, fill=(246, 200, 96), font=fnt)
    hoja_path = os.path.join(OUT_DIR, f"{prefijo}_hoja.jpg")
    hoja.save(hoja_path, quality=92)

    # 2) 6 cuadros clave a 1280x720
    rutas_hero = []
    for k, ts in enumerate(HERO_TS, 1):
        fr = leer_t(ts - T_INI)
        if fr is None:
            continue
        im = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).resize((1280, 720), Image.LANCZOS)
        p = os.path.join(OUT_DIR, f"{prefijo}_h{k}_{ts:.2f}s.jpg")
        im.save(p, quality=92)
        rutas_hero.append(p)

    # 3) Copia liviana 960x540 para inspección con read_file
    review_mp4 = os.path.join(OUT_DIR, f"{prefijo}_review.mp4")
    subprocess.run([
        FFMPEG, "-y", "-v", "error", "-i", mp4_path,
        "-vf", "scale=960:540:flags=lanczos",
        "-c:v", "libx264", "-preset", "fast", "-crf", "23", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", review_mp4
    ], check=True)
    cap.release()
    print(f"Vistas listas: {hoja_path} + {len(rutas_hero)} cuadros clave + {review_mp4}")


def hacer_base():
    os.makedirs(OUT_DIR, exist_ok=True)
    master = os.path.join(AQUI, "salida", "wow_hardcore_reglas_MASTER.mp4")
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
    env = os.environ.copy()
    env["PYTHONUTF8"] = "1"

    # 1) Regenerar tomas JSON desde atlas/tomas.py
    subprocess.run([sys.executable, os.path.join(AQUI, "atlas", "tomas.py")], check=True, env=env)

    # 2) Renderizar G0 y G1 con turno.py (respeta la cola GPU si otra sesión renderiza)
    g0_json = os.path.join(AQUI, "atlas", "tomas", "G0.json")
    g1_json = os.path.join(AQUI, "atlas", "tomas", "G1.json")
    g0_mp4 = os.path.join(OUT_DIR, f"{nombre}_G0.mp4")
    g1_mp4 = os.path.join(OUT_DIR, f"{nombre}_G1.mp4")
    render_py = os.path.join(RAIZ, "nucleo", "atlas3d", "render.py")
    turno_py = os.path.join(RAIZ, "nucleo", "atlas3d", "turno.py")
    cmd_g0 = f'"{sys.executable}" -X utf8 "{render_py}" "{g0_json}" "{g0_mp4}" --fps {FPS}'
    cmd_g1 = f'"{sys.executable}" -X utf8 "{render_py}" "{g1_json}" "{g1_mp4}" --fps {FPS}'
    subprocess.run([sys.executable, "-X", "utf8", turno_py, "--yo", "wow_atlas_kit", cmd_g0, cmd_g1], check=True, env=env)

    # 3) Componer G0 (0..2s) + G1 (2..12s, con transición suave si aplica) + capa 2D anclada (_g1 de efectos.py)
    os.chdir(AQUI)
    sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
    sys.path.insert(0, AQUI)
    import efectos as EF

    an_data = json.load(open(g1_mp4[:-4] + ".anclas.json", encoding="utf-8"))
    an_list, an_fps = an_data["anclas"], an_data["fps"]

    def leer_frames(path):
        cap = cv2.VideoCapture(path)
        frs = []
        while True:
            ok, fr = cap.read()
            if not ok:
                break
            frs.append(fr)
        cap.release()
        return frs

    f_g0 = leer_frames(g0_mp4)
    f_g1 = leer_frames(g1_mp4)
    w, h = 1920, 1080
    total_f = int(round((T_FIN - T_INI) * FPS))
    n_g0 = int(round((T_G1 - T_INI) * FPS))
    xfade = 10  # 0.33s de fundido suave al entrar G1 (elimina corte seco mesa -> mapa)

    dst_sin_audio = os.path.join(OUT_DIR, f"{nombre}_video.mp4")
    ff = subprocess.Popen([
        FFMPEG, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24",
        "-s", f"{w}x{h}", "-framerate", str(FPS), "-i", "-",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", dst_sin_audio
    ], stdin=subprocess.PIPE)

    for i in range(total_f):
        if i < n_g0:
            fr = f_g0[min(i, len(f_g0) - 1)].copy()
            # Fundido final de G0 hacia el primer cuadro de G1 para transición orgánica
            rem = n_g0 - i
            if rem <= xfade and f_g1:
                alpha = 1.0 - rem / (xfade + 1.0)
                fr = cv2.addWeighted(fr, 1.0 - alpha, f_g1[0], alpha, 0)
        else:
            j = i - n_g0
            fr = f_g1[min(j, len(f_g1) - 1)].copy()
            dt = j / FPS
            k = min(max(int(round(dt * an_fps)), 0), len(an_list) - 1)

            def Q(aid):
                v = an_list[k].get(aid)
                return (v[0], v[1]) if v and v[2] and 0 <= v[0] < w and 0 <= v[1] < h else None

            im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            EF._g1(im, dt, Q)
            ov = np.asarray(im)
            al = (ov[..., 3:4].astype(np.float32)) / 255.0
            if al.max() > 0.001:
                ov_bgr = ov[..., [2, 1, 0]].astype(np.float32)
                fr = np.clip(fr.astype(np.float32) * (1.0 - al) + ov_bgr * al, 0, 255).astype(np.uint8)
        ff.stdin.write(fr.tobytes())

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
    fc = (
        "[0:v]scale=960:540,drawbox=x=0:y=0:w=220:h=44:color=black@0.75:t=fill,"
        "drawtext=text='ANTES (BASE)':fontcolor=white:fontsize=26:x=16:y=10[v0];"
        "[1:v]scale=960:540,drawbox=x=0:y=0:w=290:h=44:color=black@0.75:t=fill,"
        "drawtext=text='DESPUES (KIT PRO)':fontcolor=0xf6c860:fontsize=26:x=16:y=10[v1];"
        "[v0][v1]hstack=inputs=2[v]"
    )
    subprocess.run([
        FFMPEG, "-y", "-v", "error", "-i", pa, "-i", pb,
        "-filter_complex", fc, "-map", "[v]", "-map", "1:a:0?",
        "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst
    ], check=True)
    cw, ch = 640, 360
    hoja = Image.new("RGB", (cw * 2, ch * len(HERO_TS)), (10, 8, 7))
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
