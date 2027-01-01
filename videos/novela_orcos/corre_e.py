"python corre_e.py <escena> <alto> [a b c…] [junta] → render/e<N><x>[_p].mp4 (dentro de turno.py) y, con junta, sonido + letreros (carril_cpu.py)"
import subprocess, sys, os, time; n, al, *L = sys.argv[1:]; su = "_p" if al == "540" else ""; env = dict(os.environ, PYTHONIOENCODING="utf-8"); J = "junta" in L
for x in [x for x in L if x != "junta"]:
    subprocess.run([sys.executable, f"toma{n}.py", x, al], check=True, env=env); t = time.time(); r = subprocess.run([sys.executable, "../../nucleo/atlas3d/render.py", f"toma/e{n}{x}{su}.json", f"render/e{n}{x}{su}.mp4"], capture_output=True, text=True, encoding="utf-8", errors="replace", env=env); print(x, r.returncode, f"{time.time() - t:.0f} s", "\n".join(l for l in (r.stdout + r.stderr).splitlines() if any(k in l for k in ("rror", "cuadros en")))[-600:], flush=True)
if J:
    subprocess.run([sys.executable, f"suena{n}.py"], check=True, env=env); subprocess.run([sys.executable, "post_g.py", n, *([su] if su else [])], check=True, env=env)
print("FIN", flush=True)
