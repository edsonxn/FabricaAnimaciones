# -*- coding: utf-8 -*-
"""Redibuja SOLO unos tramos de un final y los empalma sin tocar lo demás (30-dic):
  python tramos.py <escena> <c1>-<c2> [<c3>-<c4> …] [--toma toma/_x.json]    cuadros del final, c2 sin incluir; cada orilla debe ser un corte (cuadro clave del mp4)
Congela la toma en toma/_tr_<e>.json, mide foco y revelado de la escena completa (así la luz por número de plano no cambia), forma UN turno y deja
render/_<e>_empalme.mp4 + previews/tr_<e>.jpg (orillas y tramos). El render/<e>.mp4 vigente no se toca: se cambia a mano cuando haya ✔."""
import json, math, os, shutil, subprocess as sp, sys, tempfile
sys.stdout.reconfigure(encoding="utf8", errors="replace"); A = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"); R = os.path.dirname(os.path.dirname(A)); D = "videos/novela_vancleef"; a = sys.argv[1:]; os.environ.update(PYTHONUTF8="1", PYTHONIOENCODING="utf8")
def corre(*c, cwd=A): r = sp.run(c, cwd=cwd, capture_output=True, text=True, encoding="utf8", errors="replace"); assert r.returncode == 0, (c[:4], r.stderr[-600:]); return r.stdout
def cuenta(v): return int(corre("ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", v).strip().strip(","))
def claves(v): return [round(float(l.split(",")[0]) * 30) for l in corre("ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "packet=pts_time,flags", "-of", "csv=p=0", v).split() if "K" in l]
if a[0] == "--corta":      # dentro del turno: la toma ya revelada se parte en tramos
    q = json.load(open(f"{A}/toma_final/_tr_{a[1]}.json", encoding="utf8")); I = q["de"]
    for k, x in enumerate(a[2:]): c, d = map(int, x.split("-")); json.dump(dict(q, de=I + c / 30, a=I + d / 30), open(f"{A}/toma_final/_tr_{a[1]}_{k}.json", "w", encoding="utf8"))
    sys.exit()
e = a[0]; T = sorted((tuple(map(int, x.split("-"))) for x in a[1:] if x[0].isdigit())); src = a[a.index("--toma") + 1] if "--toma" in a else f"toma/{e}.json"; V = f"{A}/render/{e}.mp4"; N = cuenta(V); K = claves(V)
for c, d in T: assert c in K and (d in K or d == N), f"{c}-{d}: no son orillas de corte; las hay en {K} y {N}"
shutil.copy(f"{A}/{src}", f"{A}/toma/_tr_{e}.json"); shutil.copy(f"{A}/{src}", f"{A}/toma_final/_tr_{e}.json"); f = f"{D}/toma_final/_tr_{e}"
for k in range(len(T)): (os.path.exists(p := f"{A}/render/_tr_{e}_{k}.mp4") and os.remove(p))
O = [f"python {D}/mide_foco.py {e} .3 {f}.json", f"python {D}/revelado.py {e} {f}.json {f}.json", f"python {D}/tramos.py --corta {e} " + " ".join(f"{c}-{d}" for c, d in T)] + [f"python videos/novela_ermitano/reintenta.py {f}_{k}.json {D}/render/_tr_{e}_{k}.mp4" for k in range(len(T))]
r = sp.run([sys.executable, "nucleo/atlas3d/turno.py", "--yo", "novela_vancleef", *O], cwd=R, stdout=open(f"{A}/_tramos_{e}.log", "w", encoding="utf8"), stderr=sp.STDOUT); assert r.returncode == 0, f"falló el turno: mira _tramos_{e}.log"
w = tempfile.mkdtemp(dir=f"{A}/render").replace("\\", "/"); B = sorted({x for t in T for x in t} - {0, N}); corre("ffmpeg", "-y", "-v", "error", "-i", V, "-c", "copy", "-f", "segment", "-segment_times", ",".join(f"{b / 30 - .004:.4f}" for b in B), "-reset_timestamps", "1", w + "/o%d.mp4"); L = []
for i, (c, d) in enumerate(zip([0] + B, B + [N])):
    k = next((k for k, t in enumerate(T) if t[0] <= c < t[1]), None); g = f"{A}/render/_tr_{e}_{k}.mp4" if k is not None else f"{w}/o{i}.mp4"; assert cuenta(g) == d - c, (g, cuenta(g), d - c); L.append(f"file {g}")
open(w + "/l.txt", "w").write("\n".join(L)); S = f"{A}/render/_{e}_empalme.mp4"; corre("ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", w + "/l.txt", "-c", "copy", "-video_track_timescale", "15360", S); shutil.rmtree(w)
n = cuenta(S); assert n == N, (n, N); Q = sorted({q for c, d in T for q in ([c - 1, c, d - 1, d] + list(range(c, d, max(1, (d - c) // 14)))) if 0 <= q < N}); tx = "drawtext=fontfile='C\\:/Windows/Fonts/arialbd.ttf':text='%{eif\\:t*30+.01\\:d}':fontsize=26:fontcolor=white:box=1:boxcolor=black:x=6:y=6"
corre("ffmpeg", "-y", "-v", "error", "-i", S, "-vf", f"select='{'+'.join(f'eq(n,{q})' for q in Q)}',scale=640:-1,{tx},tile=5x{math.ceil(len(Q) / 5)}", "-frames:v", "1", "-q:v", "3", f"{A}/previews/tr_{e}.jpg")
print(f"{e}: {n} cuadros OK · tramos {T} · render/_{e}_empalme.mp4 · previews/tr_{e}.jpg")
