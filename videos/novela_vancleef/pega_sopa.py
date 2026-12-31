"""pega_sopa.py corta | pega — rehace solo los dos tramos de manos de sopa (26-dic) y los mete en render/sopa.mp4 sin mover cortes ni duración.
corta: escribe toma_final/_sopa_t1.json y _t2.json (mismos cuadros que los planos originales) · pega: guarda render/_sopa_v1.mp4 y arma la nueva."""
import json, math, os, shutil, subprocess, sys
V = os.path.dirname(os.path.abspath(__file__)); R = lambda *p: os.path.join(V, *p); FPS = 30
j = json.load(open(R("toma/sopa.json"), encoding="utf8")); P = [c for c in j["capas"] if c["tipo"] == "planos"][0]["lista"]
def tramo(cerca):
    i = max(k for k, p in enumerate(P) if p["de"] <= cerca); return math.ceil(P[i]["de"] * FPS - 1e-3), math.ceil(P[i + 1]["de"] * FPS - 1e-3)
T = [tramo(2.0), tramo(29.8)]; print("tramos en cuadros:", T, [(a / FPS, b / FPS) for a, b in T])
if sys.argv[1] == "corta":
    for n, (a, b) in enumerate(T, 1): json.dump({**j, "de": a / FPS, "a": b / FPS}, open(R(f"toma_final/_sopa_t{n}.json"), "w", encoding="utf8"))
else:
    v1 = R("render/_sopa_v1.mp4"); shutil.copy2(R("render/sopa.mp4"), v1) if not os.path.exists(v1) else None
    (a, b), (c, d) = T; tr = lambda q, s, e=None: f"[{q}:v]trim=start_frame={s}" + (f":end_frame={e}" if e else "") + ",setpts=PTS-STARTPTS"
    fc = f"{tr(0, 0, a)}[a];{tr(1, 0)}[b];{tr(0, b, c)}[c];{tr(2, 0)}[d];{tr(0, d)}[e];[a][b][c][d][e]concat=n=5:v=1:a=0[v]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v1, "-i", R("render/_sopa_t1.mp4"), "-i", R("render/_sopa_t2.mp4"), "-filter_complex", fc, "-map", "[v]", "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "13", "-pix_fmt", "yuvj420p", "-color_range", "pc", "-movflags", "+faststart", R("render/_sopa_nueva.mp4")], check=True)
    n = [int(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", x], capture_output=True, text=True).stdout.strip().strip(",")) for x in (v1, R("render/_sopa_nueva.mp4"))]
    print("cuadros antes y después:", n); assert n[0] == n[1]; os.replace(R("render/_sopa_nueva.mp4"), R("render/sopa.mp4"))
