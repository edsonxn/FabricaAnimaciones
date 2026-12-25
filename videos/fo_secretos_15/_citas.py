"""previews/citas_audio.mp3: lo que la voz cita o manda oír, recortado del MASTER final (R04-10). El MASTER ya pasó Whisper en `verificar`/_oir.py."""
import json, os, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
CITAS = ["p13_2", "p11_4", "p9_3", "subs_0", "p4_4"]   # pintadas del remolque · susurros de la tumba · Margaret · mensaje a Styr · última cinta
tl = json.load(open("timeline.json", encoding="utf8")); L = tl if isinstance(tl, list) else next(v for v in tl.values() if isinstance(v, list))
F = {f["key"]: f for p in L for f in p["frases"]}
fil = "".join(f"[0:a]atrim={F[k]['t0'] - .4}:{F[k]['t1'] + .6},asetpts=PTS-STARTPTS[a{i}];" for i, k in enumerate(CITAS))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "salida/fo_secretos_15_MASTER.mp4", "-filter_complex", fil + "".join(f"[a{i}]" for i in range(len(CITAS))) + f"concat=n={len(CITAS)}:v=0:a=1[o]", "-map", "[o]", "-q:a", "3", "previews/citas_audio.mp3"], check=True)
print("citas_audio.mp3:", ", ".join(f"{k} {F[k]['t0']:.1f}" for k in CITAS))
