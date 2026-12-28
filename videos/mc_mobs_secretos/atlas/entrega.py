# -*- coding: utf-8 -*-
"""Render + comprobación + entrega de UNA toma (desde la raíz, por turno.py): python videos/mc_mobs_secretos/atlas/entrega.py T6
Sin su «revisión pre-render ✔ Tn» en atlas/REVISION.md no arranca (§R78). Al terminar escribe tomas/_lista.json (lo lee efectos.py)."""
import json, os, re, subprocess, sys, time
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, "..", "..", ".."))
if len(sys.argv) > 2: sys.exit(max(subprocess.call([sys.executable, '-X', 'utf8', os.path.abspath(__file__), q]) for q in sys.argv[1:]))      # varias tomas, una tras otra
t = sys.argv[1]
if not re.search(rf"^revisión pre-render ✔ .*\b{t}\b", open(os.path.join(A, "REVISION.md"), encoding="utf-8").read(), re.M):
    sys.exit(f"{t}: falta «revisión pre-render ✔ {t}» en atlas/REVISION.md")
js, mp4 = os.path.join(A, "tomas", t + ".json"), os.path.join(A, "render", t + ".mp4")
J = json.load(open(js, encoding="utf-8")); a = time.time()
rc = subprocess.call([sys.executable, "-X", "utf8", "nucleo/atlas3d/render.py", js, mp4], cwd=R); seg = time.time() - a
if rc: sys.exit(f"{t} render rc {rc}")
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4], text=True))
log = subprocess.run(["ffmpeg", "-hide_banner", "-i", mp4, "-vf", "blackdetect=d=0.05,freezedetect=n=0.001:d=0.5", "-an", "-f", "null", "-"], capture_output=True, text=True, errors="ignore").stderr
raro = [l.strip()[-110:] for l in log.splitlines() if "black_start" in l or "freeze_start" in l or "freeze_duration" in l]
n = int(dur) + 1; pas = max(1, n / 24)
subprocess.call(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-vf", f"fps=1/{pas:.3f},scale=480:270,tile=5x5", "-frames:v", "1", os.path.join(A, "..", "previews", "atlas", f"_{t}_mp4.jpg")])
bien = abs(dur - (J["a"] - J["de"])) < .1
if bien:
    p = os.path.join(A, "tomas", "_lista.json"); L = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    sys.path.insert(0, A); from tomas_def import TOMAS             # ventanas en segundos DEL VIDEO: el JSON de la toma va en tiempo local (de = 0)
    L = {k: [round(q, 3) for q in TOMAS[k]] for k in sorted({*L, t}, key=lambda k: TOMAS[k][0])}
    json.dump(L, open(p, "w", encoding="utf-8"), indent=1)
print(f"{t} ENTREGA {'ok' if bien else 'DURACIÓN MAL'} · {dur:.2f} s de {J['a'] - J['de']:.2f} · render {seg:.0f} s · negros/congelados: {raro or 'ninguno'}")
