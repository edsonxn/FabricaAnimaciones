# -*- coding: utf-8 -*-
"""Mete en el MASTER las tomas del kit nuevo (atlas/final_v2/) que YA tienen el visto del revisor. SIEMPRE dentro de turno.py:
  python videos/er_fia_atrocidades/_integra_v2.py T2_pasillo T1_recibo ...     (--seco = solo comprueba y dice los tramos)
Guarda la toma vieja en atlas/final_v1/, comprueba mismo largo y tamano, rehace fx + mezcla + solo esos tramos + final + verificar.
Lo que no se nombre se queda con la toma vieja. El MASTER de respaldo (salida/respaldo/) no se toca."""
import json, os, shutil, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(os.path.dirname(A)); V = os.path.basename(A)
os.environ.update(PYTHONIOENCODING="utf-8", PYTHONUTF8="1", FAB_WHISPER_INT8="1")
seco = "--seco" in sys.argv; T = [a for a in sys.argv[1:] if a[0] != "-"]
L = json.load(open(os.path.join(A, "atlas", "tomas", "_lista.json"), encoding="utf-8")) if os.path.exists(os.path.join(A, "atlas", "tomas", "_lista.json")) else None
def ficha(r):
    s = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=width,height,r_frame_rate,nb_read_packets", "-of", "csv=p=0", r], capture_output=True, text=True, check=True)
    return s.stdout.strip()
def corre(*a, cwd=RAIZ, ok=False):
    print(">>", *a, flush=True); r = subprocess.run([sys.executable, *a], cwd=cwd).returncode
    if r and not ok: raise SystemExit(f"FALLO {a}: {r}")
    return r
p = lambda d, n: os.path.join(A, "atlas", d, n + ".mp4")
if not T: raise SystemExit("di que tomas (solo las que tengan el visto del revisor)")
R = []
for n in T:
    if n not in L: raise SystemExit(f"{n} no esta en la lista de tomas")
    if not os.path.exists(p("final_v2", n)): raise SystemExit(f"{n}: no ha caido en final_v2")
    vieja = p("final_v1", n) if os.path.exists(p("final_v1", n)) else p("final", n); a, b = ficha(p("final_v2", n)), ficha(vieja)
    if a != b: raise SystemExit(f"{n}: DISTINTA de la vieja: {a} contra {b}")
    t0, t1 = L[n]; R.append(f"{max(0, t0 - .2):.2f}-{t1 + .2:.2f}"); print(n, a, "igual ·", R[-1])
if seco: sys.exit(corre("nucleo/rehacer_tramos.py", V, *R, "--seco", ok=True))
os.makedirs(os.path.join(A, "atlas", "final_v1"), exist_ok=True)
for n in T:
    if not os.path.exists(p("final_v1", n)): shutil.copy2(p("final", n), p("final_v1", n))
    shutil.copy2(p("final_v2", n), p("final", n))
corre("fab.py", V, "fx", "--sin-montaje"); corre("fab.py", V, "mezcla"); corre("_nivel_citas.py", "audio/final.wav", cwd=A)
corre("nucleo/rehacer_tramos.py", V, *R, "--n", "2"); corre("fab.py", V, "final"); r = corre("fab.py", V, "verificar", ok=True)
corre("_nivel_citas.py", f"salida/{V}_MASTER.mp4", cwd=A); print("INTEGRADAS", *T, "· verificar", r)
