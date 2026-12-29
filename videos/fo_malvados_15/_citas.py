"""previews/citas_audio.mp3: lo que la voz cita o manda oír, recortado del MASTER final (R04-10)."""
import json, os, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open("timeline.json", encoding="utf8"))["escenas"]
F = {f["key"]: f for p in L for f in p["frases"]}
C = [(F[k]["t0"] - .4, F[k]["t1"] + .6) for k in ("p13_3", "p12_4", "p10_1")] + [(F["p1_4"]["t0"] - .4, F["p1b_0"]["t1"] + .6)]   # radio de Picus · Big Sal · Eden · la respuesta del Maestro (voz del juego) entera
fil = "".join(f"[0:a]atrim={a:.2f}:{b:.2f},asetpts=PTS-STARTPTS[a{i}];" for i, (a, b) in enumerate(C))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "salida/fo_malvados_15_MASTER.mp4", "-filter_complex", fil + "".join(f"[a{i}]" for i in range(len(C))) + f"concat=n={len(C)}:v=0:a=1[o]", "-map", "[o]", "-q:a", "3", "previews/citas_audio.mp3"], check=True)
print("citas_audio.mp3:", [round(b - a, 1) for a, b in C])
