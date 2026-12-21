# -*- coding: utf-8 -*-
"""[Neon 21-dic-2026] Ensamblador completo para «EL ASEDIO DE CRESTAGRANA» (15.0s · Kit Atlas 3D Ronda 3).

1) Renderiza la toma 3D completa a 1920x1080 30fps (con turno GPU + anclas 2D).
2) Compone el HUD forjado 2D (`mg_atlas.titulo_epico` + `mg_atlas.marcador_tactico` en 2 pasadas con cero colisiones).
3) Mezcla música oficial de WoW («Legends of Azeroth», © Blizzard Entertainment) con fade-in/out limpio.
4) Genera hoja de contacto 4×3, 6 cuadros HD héroe y copia 960×540 para `atlas-visual-critic`.
"""
import json
import os
import subprocess
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", "..", ".."))
sys.path.insert(0, RAIZ)
from nucleo import mg_atlas as mg  # noqa: E402

W, H, FPS, DUR = 1920, 1080, 30, 15.0
JSON_ESCENA = os.path.join(AQUI, "asedio_crestagrana.json")
RAW_MP4 = os.path.join(AQUI, "asedio_crestagrana_3d.mp4")
ANCLAS_JSON = os.path.join(AQUI, "asedio_crestagrana_3d.anclas.json")
FINAL_MP4 = os.path.join(AQUI, "wow_atlas_asedio_crestagrana_15s_neon.mp4")
REVIEW_MP4 = os.path.join(AQUI, "asedio_crestagrana_review.mp4")
HOJA_JPG = os.path.join(AQUI, "wow_atlas_asedio_crestagrana_hoja.jpg")
OST_WAV = os.path.join(RAIZ, "videos", "wow_hardcore_reglas", "audio", "wow", "-ZD81cUBwHo.wav")

HERO_TS = [0.8, 3.2, 5.6, 8.2, 10.6, 14.2]


def interp_ancla(anclas_lista, nombre, t):
    if not anclas_lista:
        return None
    idx = t * FPS
    i0 = max(0, min(len(anclas_lista) - 1, int(idx)))
    i1 = max(0, min(len(anclas_lista) - 1, i0 + 1))
    p0 = anclas_lista[i0].get(nombre)
    p1 = anclas_lista[i1].get(nombre)
    if p0 is None or p1 is None:
        p = p0 or p1
        return (p[0], p[1]) if p else None
    f = idx - int(idx)
    return (p0[0] + (p1[0] - p0[0]) * f, p0[1] + (p1[1] - p0[1]) * f)


def dibujar_hud(img, t, anclas):
    # 1) Cartela heráldica de apertura (0.35 → 3.65s) y cierre épico (12.4 → 14.95s)
    if 0.35 <= t <= 3.70:
        mg.titulo_epico(img, t - 0.35, "EL ASEDIO DE CRESTAGRANA", "REINOS DEL ESTE · HORDA ROCA NEGRA vs. ALIANZA", dur=3.35, pos="arriba")
    elif 12.40 <= t <= 14.95:
        mg.titulo_epico(img, t - 12.40, "VILLA DEL LAGO RESISTE", "CRÓNICAS DE WARCRAFT · KIT ATLAS 3D", dur=2.55, pos="abajo")

    # 2) Marcadores tácticos anclados al 3D (2 pasadas: primero líneas guía + pins, luego placas; cero colisiones ni encimados)
    marcas = []
    if 2.2 <= t <= 4.3 or 12.2 <= t <= 14.7:
        xy = interp_ancla(anclas, "villa_lago", t)
        if xy and 140 < xy[0] < W - 140 and 110 < xy[1] < H - 110:
            t_loc = (t - 2.2) if t <= 4.3 else (t - 12.2)
            dur_m = 2.1 if t <= 4.3 else 2.5
            marcas.append(dict(xy=(xy[0] - 115, xy[1] - 115), ancla=xy, titulo="VILLA DEL LAGO", sub="DEFENSA · ALIANZA", faccion="alianza", t=t_loc, dur=dur_m, w=260, h=62))
    if 4.4 <= t <= 7.8 or 12.2 <= t <= 14.7:
        xy = interp_ancla(anclas, "petravista", t)
        if xy and 140 < xy[0] < W - 140 and 110 < xy[1] < H - 110:
            t_loc = (t - 4.4) if t <= 7.8 else (t - 12.2)
            dur_m = 3.4 if t <= 7.8 else 2.5
            off_p = (45, -135) if t <= 7.8 else (-105, -105)
            marcas.append(dict(xy=(xy[0] + off_p[0], xy[1] + off_p[1]), ancla=xy, titulo="FUERTE DE PETRAVISTA", sub="GATH'ILZOGG · ROCA NEGRA", faccion="horda", t=t_loc, dur=dur_m, w=335, h=62))
    if 7.0 <= t <= 9.7 or 12.4 <= t <= 14.7:
        xy = interp_ancla(anclas, "ilgalar", t)
        if xy and 140 < xy[0] < W - 140 and 110 < xy[1] < H - 110:
            t_loc = (t - 7.0) if t <= 9.7 else (t - 12.4)
            dur_m = 2.7 if t <= 9.7 else 2.3
            off_i = (55, -165) if t <= 9.7 else (105, -175)
            marcas.append(dict(xy=(xy[0] + off_i[0], xy[1] + off_i[1]), ancla=xy, titulo="TORRE DE ILGALAR", sub="MAGO OSCURO MORGANTH", faccion="arcano", t=t_loc, dur=dur_m, w=305, h=62))
    if 10.1 <= t <= 12.1:
        xy = interp_ancla(anclas, "puente", t)
        if xy and 140 < xy[0] < W - 140 and 110 < xy[1] < H - 110:
            marcas.append(dict(xy=(xy[0] + 295, xy[1] - 245), ancla=xy, titulo="PUENTE DE VILLA DEL LAGO", sub="ALTO SEÑOR BOLVAR FORDRAGON", faccion="alianza", t=t - 10.1, dur=2.0, w=340, h=62))

    if marcas:
        cajas = [(m["xy"][0], m["xy"][1], m["w"], m["h"]) for m in marcas]
        fijas = []
        if 0.35 <= t <= 3.70:
            fijas.append((W // 2 - 460, 18, W // 2 + 460, 148))
        elif 12.40 <= t <= 14.95:
            fijas.append((W // 2 - 460, H - 150, W // 2 + 460, H - 18))
        pos_ok = mg.resolver_colisiones(cajas, fijas=fijas, limites=(70, 110, W - 70, H - 125))
        for m, p in zip(marcas, pos_ok):
            mg.marcador_tactico(img, m["t"], p, m["titulo"], sub=m["sub"], faccion=m["faccion"], ancla_xy=m["ancla"], dur=m["dur"], solo="linea")
        for m, p in zip(marcas, pos_ok):
            mg.marcador_tactico(img, m["t"], p, m["titulo"], sub=m["sub"], faccion=m["faccion"], ancla_xy=m["ancla"], dur=m["dur"], solo="placa")


def render_3d():
    print(">> Paso 1: Renderizando 15.0s 3D (1920x1080 30fps) con turno GPU...")
    sub_cmd = f'"{sys.executable}" -u "{os.path.join(RAIZ, "nucleo", "atlas3d", "render.py")}" "{JSON_ESCENA}" "{RAW_MP4}" --fps {FPS}'
    cmd = [sys.executable, "-u", os.path.join(RAIZ, "nucleo", "atlas3d", "turno.py"), "--yo", "wow_hardcore_reglas", sub_cmd]
    subprocess.run(cmd, check=True, cwd=RAIZ)


def componer_hud_y_ost():
    print(">> Paso 2: Componiendo HUD heráldico 2D + OST oficial de WoW...")
    raw_anc = json.load(open(ANCLAS_JSON, encoding="utf-8")) if os.path.exists(ANCLAS_JSON) else {}
    anclas = raw_anc.get("anclas", []) if isinstance(raw_anc, dict) else []
    n_frames = int(round(DUR * FPS))

    dec = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-i", RAW_MP4, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        stdout=subprocess.PIPE
    )
    enc_cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    ]
    if os.path.exists(OST_WAV):
        # Tramo épico de Legends of Azeroth (00:08 → 00:23) con fade in/out suave
        enc_cmd += [
            "-ss", "8.0", "-t", str(DUR), "-i", OST_WAV,
            "-filter:a", f"volume=0.55,afade=t=in:st=0:d=1.2,afade=t=out:st={DUR - 1.6}:d=1.6",
            "-c:a", "aac", "-b:a", "192k", "-shortest",
        ]
    enc_cmd += [
        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        FINAL_MP4,
    ]
    enc = subprocess.Popen(enc_cmd, stdin=subprocess.PIPE)

    frame_bytes = W * H * 3
    for i in range(n_frames):
        buf = dec.stdout.read(frame_bytes)
        if len(buf) < frame_bytes:
            break
        t = i / FPS
        img = Image.frombytes("RGB", (W, H), buf).convert("RGBA")
        dibujar_hud(img, t, anclas)
        enc.stdin.write(img.convert("RGB").tobytes())
        if (i + 1) % 90 == 0 or i == n_frames - 1:
            print(f"   HUD {i + 1}/{n_frames} ({t:.1f}s)")

    enc.stdin.close()
    dec.stdout.close()
    dec.wait()
    if enc.wait() != 0:
        raise RuntimeError("Error codificando video final")
    print(f"OK {FINAL_MP4}")


def extraer_revision():
    print(">> Paso 3: Extrayendo hoja 4×3, 6 héroes HD y clip 960×540 para crítico visual...")
    # 960x540 para el crítico
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", FINAL_MP4,
        "-vf", "scale=960:540", "-c:v", "libx264", "-preset", "fast", "-crf", "22", "-an", REVIEW_MP4
    ], check=True)
    # 6 cuadros HD héroe
    for idx, ts in enumerate(HERO_TS, 1):
        out_h = os.path.join(AQUI, f"asedio_h{idx}_{ts:05.2f}s.jpg")
        subprocess.run([
            "ffmpeg", "-y", "-v", "error", "-ss", f"{ts:.2f}", "-i", FINAL_MP4,
            "-frames:v", "1", "-q:v", "2", out_h
        ], check=True)
    # Hoja de contacto 4×3 (12 tiempos de 0.6s a 14.4s)
    tw, th = 480, 270
    hoja = Image.new("RGB", (tw * 4, th * 3), (12, 10, 8))
    draw = ImageDraw.Draw(hoja)
    ts_12 = [0.6 + i * (13.8 / 11) for i in range(12)]
    tmp_p = os.path.join(AQUI, "_tmp_tile.jpg")
    for idx, ts in enumerate(ts_12):
        subprocess.run([
            "ffmpeg", "-y", "-v", "error", "-ss", f"{ts:.2f}", "-i", FINAL_MP4,
            "-frames:v", "1", "-vf", f"scale={tw}:{th}", "-q:v", "3", tmp_p
        ], check=True)
        tile = Image.open(tmp_p)
        gx, gy = (idx % 4) * tw, (idx // 4) * th
        hoja.paste(tile, (gx, gy))
        draw.rectangle((gx + 6, gy + 6, gx + 78, gy + 28), fill=(16, 12, 9))
        draw.text((gx + 12, gy + 10), f"t={ts:04.1f}s", fill=(242, 214, 152))
    if os.path.exists(tmp_p):
        os.remove(tmp_p)
    hoja.save(HOJA_JPG, quality=90)
    print(f"OK {HOJA_JPG} + {REVIEW_MP4}")


if __name__ == "__main__":
    solo_hud = "--solo-hud" in sys.argv
    if not solo_hud:
        render_3d()
    componer_hud_y_ost()
    extraer_revision()
