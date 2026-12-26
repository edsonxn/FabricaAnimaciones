# -*- coding: utf-8 -*-
"""Avance de «Siete costillas» (Edson, 26-dic): 42 s del capítulo: choza2 («Me falta una cosita… Siete costillas» → «Está en el papel») + alcaldía («¿Qué le llevaste?» → «Eso… nadie lo lee»), con su propio audio.
  python arma.py avance   → avance.mp4 + ../sfx/avance_costillas.mp3 (del capítulo v2 terminado; si aún no existe, de las escenas sueltas + _mzp = PROVISIONAL)
  python arma.py final    → pantalla_final.mp4 (la del canal con los letreros CAPÍTULO COMPLETO / ORO DEL 30 AL 50)
Solo LEE videos/novela_ermitano."""
import json, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D); N = "../../novela_ermitano"
ff = lambda *a: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *map(str, a)], check=True)
TT = json.load(open(N + "/tiempos.json", encoding="utf8")); T, S = TT["voz"], TT["esc"]
Q = lambda x: round(x * 30) / 30
TR = [("choza2", Q(T["d9"] - .35), Q(T["d14"] + 4.25)), ("alcaldia", Q(T["a4"] - .45), Q(S["alcaldia"][1]))]      # el papel → «¿Qué le llevaste?» … «Eso… nadie lo lee.» y el rugido
L = round(sum(b - a for _, a, b in TR), 4); CORTE = TR[0][2] - TR[0][1]
def avance():
    ep = N + "/salida/siete_costillas_v2.mp4"; mz = N + "/audio/mezcla.wav"; nuevo = os.path.exists(ep) and os.path.getsize(ep) > 1e9 and "sueltas" not in sys.argv
    if nuevo: vs = [(ep, a) for _, a, _ in TR]; au, q = ep, "CAPÍTULO v2"
    else: vs = [(f"{N}/render/{e}.mp4", a - S[e][0]) for e, a, _ in TR]; au = mz if os.path.getmtime(mz) > 1798261200 else N + "/_mzp/mezcla.wav"; q = "ESCENAS v2 + " + au[len(N):]
    ent = sum((["-ss", f"{t:.4f}", "-i", p] for p, t in vs), []); n = [round((b - a) * 30) for _, a, b in TR]
    ff(*ent, "-filter_complex", "".join(f"[{i}:v]fps=30,scale=1920:1080,trim=end_frame={n[i]},setpts=PTS-STARTPTS[v{i}];" for i in (0, 1)) + f"[v0][v1]concat=n=2:v=1,fade=in:st=0:d=0.35,fade=out:st={L - .4:.3f}:d=0.35[v]", "-map", "[v]", "-c:v", "libx264", "-preset", "veryfast", "-crf", 14, "-pix_fmt", "yuv420p", "-r", 30, "avance.mp4")
    ent = sum((["-ss", f"{a:.4f}", "-t", f"{b - a + .15:.4f}", "-i", au] for _, a, b in TR), [])
    ff(*ent, "-filter_complex", f"[0:a]atrim=0:{CORTE:.4f},afade=in:d=0.3,afade=out:st={CORTE - .12:.4f}:d=0.12[a];[1:a]atrim=0:{TR[1][2] - TR[1][1]:.4f},afade=in:d=0.05,afade=out:st={TR[1][2] - TR[1][1] - .5:.4f}:d=0.5[b];[a][b]concat=n=2:v=0:a=1[o]", "-map", "[o]", "-ar", 48000, "-b:a", "320k", "../sfx/avance_costillas.mp3")
    json.dump(dict(fuente=q, tramos=TR, dur=L, corte=CORTE), open("avance.json", "w", encoding="utf8"), ensure_ascii=False); print(q, TR, L)
def final():
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGBA", (1920, 1080)); d = ImageDraw.Draw(im); f = ImageFont.truetype("../../../nucleo/face3d/LuckiestGuy-Regular.ttf", 40)
    for cx, t in ((512, "CAPÍTULO COMPLETO"), (1408, "ORO DEL 30 AL 50")):
        w = max(500, d.textlength(t, font=f) + 70); d.rounded_rectangle((cx - w / 2, 802, cx + w / 2, 884), 16, fill=(30, 20, 12, 255), outline=(214, 170, 74, 255), width=5); d.text((cx, 843), t, font=f, fill=(255, 246, 222), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
    im.save("_placas.png"); o = r"C:\FabricaPesados\pantallas_finales\cronicas_warcraft.mp4"
    ff("-i", o, "-loop", 1, "-i", "_placas.png", "-filter_complex", "[0:v]scale=1920:1080,fps=30[b];[1:v]fade=in:st=0.3:d=0.4:alpha=1[p];[b][p]overlay=shortest=1", "-c:v", "libx264", "-crf", 14, "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", "pantalla_final.mp4")
    for t, n in ((1, "a"), (12, "b")): ff("-ss", t, "-i", "pantalla_final.mp4", "-frames:v", 1, "-vf", "scale=960:-1", f"_pf_{n}.jpg")
{"avance": avance, "final": final}[sys.argv[1]]()
