"python corre_o.py [alto] a b c → render/3<x>_p.mp4 (dentro de turno.py)"
import subprocess, sys, os; al, *L = sys.argv[1:]; su = "_p" if al == "540" else ""; env = dict(os.environ, PYTHONIOENCODING="utf-8")
J = "junta" in L; L = [x for x in L if x != "junta"]
for x in L:
    subprocess.run([sys.executable, "toma3.py", x, al], check=True, env=env); r = subprocess.run([sys.executable, "../../nucleo/atlas3d/render.py", f"toma/{x}{su}.json", f"render/{x}{su}.mp4"], capture_output=True, text=True, encoding="utf-8", errors="replace", env=env); print(x, r.returncode, "\n".join(l for l in (r.stdout + r.stderr).splitlines() if any(k in l for k in ("rror", "cuadros en")))[-600:], flush=True)
if J:   # sonido, efectos y qué se entiende
    subprocess.run([sys.executable, "mezcla_o.py"], check=True, env=env); subprocess.run([sys.executable, "post_o.py", su], check=True, env=env)
    from faster_whisper import WhisperModel; m = WhisperModel("small", device="cpu", compute_type="int8"); print("SE OYE:", [(round(x.start, 1), x.text.strip()) for x in m.transcribe("render/escena3_borrador.mp4", language="es")[0]], flush=True)
print("FIN", flush=True)
