"""MP4 de prueba de una toma con su voz: python voz_toma.py T2 p25_1 p25_2 … → _prueba/<T>_voz.mp4 (cada wav en su F(k))."""
import os, subprocess, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import tomas as T
n, ks = sys.argv[1], sys.argv[2:]
g0 = T.LISTA[n][0] if n in T.LISTA else json.load(open(os.path.join(T.AQUI, "tomas", "_lista.json")))[n][0]
V = T.V
args = ["C:/ffmpeg/bin/ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(T.AQUI, "final", n + ".mp4")]
fil = []
for i, k in enumerate(ks):
    args += ["-i", os.path.join(V, "voz", "final", k + ".wav")]
    ms = int(round((T.F(k) - g0) * 1000))
    fil.append(f"[{i + 1}:a]adelay={ms}|{ms}[a{i}]")
fil.append("".join(f"[a{i}]" for i in range(len(ks))) + f"amix=inputs={len(ks)}:normalize=0,apad[a]")
args += ["-filter_complex", ";".join(fil), "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
         os.path.join(T.AQUI, "_prueba", n + "_voz.mp4")]
subprocess.run(args, check=True)
print("OK", n)
