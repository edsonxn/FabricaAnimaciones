# -*- coding: utf-8 -*-
"""Une las 12 escenas → salida/una_mas_y_me_duermo_MASTER.mp4 + .srt. python une.py [borrador|en] (en = solo la pista de audio en inglés, con las mismas ganancias → salida/audio_en.m4a) (dentro de carril_cpu.py). Empareja a medias el volumen entre escenas y deja el color en bt709."""
import json, os, re, subprocess, sys
import numpy as np, soundfile as sf
B = "borrador" in sys.argv; EN = "en" in sys.argv; AV = sys.argv; sys.argv = sys.argv[:1] + ["-"]
import planos
E = [f"render/escena{n}{'_borrador' if B else ''}.mp4" for n in range(1, 13)]
def nc(p): return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().strip(","))
N = [nc(p) for p in E]; R = 48000; T = [sum(N[:i]) / 30 for i in range(13)]; print("cuadros", N, "=", sum(N), f"{sum(N) / 30:.1f} s")
def lufs(x):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", "48000", "-ac", "2", "-i", "-", "-af", "ebur128=peak=true", "-f", "null", "-"], input=x.astype("<f4").tobytes(), capture_output=True).stderr.decode(errors="replace"); return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1])
A = []
for n, k in zip(range(1, 13), N):
    x, sr = sf.read(f"audio/mezcla{n}.wav", dtype="float32", always_2d=True); assert sr == R; m = round(k * R / 30); x = np.pad(x, ((0, max(0, m - len(x))), (0, 0)))[:m]; i, _ = lufs(x); g = float(np.clip((-15.2 - i) * .6, -2, 1.6))
    if EN: x, sr = sf.read(f"audio/en/mezcla{n}.wav", dtype="float32", always_2d=True); assert sr == R; x = np.pad(x, ((0, max(0, m - len(x))), (0, 0)))[:m]; i, _ = lufs(x)
    A.append(x * 10 ** (g / 20)); print(f"escena {n}: {i:.1f} LUFS, {g:+.1f} dB")
x = np.concatenate(A); import scipy.ndimage as nd
lim = 10 ** (-1.5 / 20); e = nd.maximum_filter1d(np.abs(x).max(1), 480); red = nd.uniform_filter1d(nd.minimum_filter1d(np.minimum(1, lim / np.maximum(e, 1e-6)), 480), 480); x = np.clip(x * red[:, None], -lim, lim); W_ = "audio/en/mezcla_MASTER.wav" if EN else "audio/mezcla_MASTER.wav"; sf.write(W_, x, R, subtype="PCM_24"); print("todo:", lufs(x), "LUFS y pico")
if EN: subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", W_, "-c:a", "aac", "-b:a", "320k", "salida/audio_en.m4a"], check=True); print("salida/audio_en.m4a", len(x) / R, "s · FIN"); sys.exit()
# subtítulos: cada frase en su segundo real
P = json.load(open("audio/lineas/plan.json", encoding="utf-8")); S = []; limpio = lambda s: re.sub(r"^[A-ZÁÉÍÓÚÑÜ0-9 ]+:\s*", "", s).strip()
W = json.load(open("tiempos_voz.json", encoding="utf-8"))
for n in range(1, 13):
    for a, d, t in W[str(n)]: S.append([T[n - 1] + a, T[n - 1] + a + d + .25, limpio(t)])
S.sort(); S = [x for i, x in enumerate(S) if not any(y[2] == x[2] and 0 <= x[0] - y[0] < .12 for y in S[:i])]; h = lambda t: f"{int(t // 3600):02d}:{int(t // 60) % 60:02d}:{int(t) % 60:02d},{int(round(t % 1 * 1000)) % 1000:03d}"
for a, b in zip(S, S[1:]): a[1] = min(a[1], max(a[0] + .3, b[0] - .02))
O = "salida/una_mas_y_me_duermo" + ("_borrador" if B else "_MASTER"); os.makedirs("salida", exist_ok=True)
open(O + ".srt", "w", encoding="utf-8").write("\n".join(f"{i}\n{h(a)} --> {h(b)}\n{t}\n" for i, (a, b, t) in enumerate(S, 1))); print(len(S), "subtítulos")
q = []; [q.extend(["-i", p]) for p in E]
f = "".join(f"[{i}:v]" for i in range(12)) + "concat=n=12:v=1:a=0,scale=in_color_matrix=bt601:in_range=tv:out_color_matrix=bt709:out_range=tv,setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv,format=yuv420p[v]"
subprocess.run(["ffmpeg", "-y", "-v", "error", *q, "-i", "audio/mezcla_MASTER.wav", "-filter_complex", f, "-map", "[v]", "-map", "12:a", "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", O + ".mp4"], check=True); print(O + ".mp4", nc(O + ".mp4"), "cuadros · FIN")
