"python corre_1.py [alto] e1 → render/3<x>_p.mp4 (dentro de turno.py)"
import subprocess, sys, os; al, *L = sys.argv[1:]; su = "_p" if al == "540" else ""; env = dict(os.environ, PYTHONIOENCODING="utf-8")
for x in L:
    subprocess.run([sys.executable, "toma1.py", al], check=True, env=env); r = subprocess.run([sys.executable, "../../nucleo/atlas3d/render.py", f"toma/{x}{su}.json", f"render/{x}{su}.mp4"], capture_output=True, text=True, encoding="utf-8", errors="replace", env=env); print(x, r.returncode, "\n".join(l for l in (r.stdout + r.stderr).splitlines() if any(k in l for k in ("rror", "cuadros en")))[-600:], flush=True)
[subprocess.run([sys.executable, *c], check=True, env=env) for c in (["mezcla_1.py"], ["post_1.py", su or "-"])]
# lo que se entiende de la mezcla, oído por la máquina
import faster_whisper as F; m = F.WhisperModel("small", device="cpu", compute_type="int8"); [print("FRASE", g, [x.text.strip() for x in m.transcribe(f"audio/guia/{g}.wav", language="es")[0]], flush=True) for g in ("g1", "g2", "g3", "g4")]; print("SE OYE:", [(round(a.start, 1), a.text.strip()) for a in m.transcribe("audio/mezcla1.wav", language="es", vad_filter=True)[0]], flush=True); print("FIN", flush=True)
