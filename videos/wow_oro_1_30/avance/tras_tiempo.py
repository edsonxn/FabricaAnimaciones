# -*- coding: utf-8 -*-
"""Tras `tiempo` (26-dic): beats nuevos y clips renumerados. Todo lo anterior al avance queda igual; se comprueba.
Uso (desde la carpeta del video): python avance/tras_tiempo.py  — idempotente: parte de _antes_avance/ y de los clips viejos guardados en avance/clips_viejos/"""
import json, os, shutil, subprocess, sys
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D); J = lambda p: json.load(open(p, encoding="utf8"))
B0, B1 = J("_antes_avance/beats.json"), J("beats.json"); T0, T1 = J("_antes_avance/timeline.json"), J("timeline.json"); N = "../novela_ermitano/render/"
E0 = {e["id"]: e for e in T0["escenas"]}; E1 = {e["id"]: e for e in T1["escenas"]}
malos = [k for k in E0 if k != "cierre" and abs(E0[k]["t0"] - E1[k]["t0"]) + abs(E0[k]["t1"] - E1[k]["t1"]) > .002]; assert not malos, f"se movieron escenas: {malos}"
n = sum(b["t0"] < E1["trailer"]["t0"] - .01 for b in B1); v = sum(b["t0"] < E0["cierre"]["t0"] - .01 for b in B0); assert n == v, (n, v)
for a, b in zip(B0[:n], B1[:n]): assert a["id"] == b["id"] and abs(a["t0"] - b["t0"]) < .002, (a, b)
C = "avance/clips_viejos"; os.makedirs(C, exist_ok=True)
for b in B0[n:]:
    if not os.path.exists(f"{C}/{b['id']}.mp4"): shutil.copy2(f"medios/{b['id']}.mp4", C)
tr = [b for b in B1 if E1["trailer"]["t0"] - .01 <= b["t0"] < E1["trailer"]["t1"] - .01]; iv = [b for b in B1 if E1["invita"]["t0"] - .01 <= b["t0"] < E1["invita"]["t1"] - .01]; ci = [b for b in B1 if b["t0"] >= E1["cierre"]["t0"] - .01]
print("beats", len(B1), "· trailer", len(tr), "· invita", len(iv), "· cierre", len(ci), "de", len(B0) - n); assert len(ci) == len(B0) - n
for b in B1[n:]:
    p = f"medios/{b['id']}.mp4"
    if os.path.exists(p): os.remove(p)
for i, b in enumerate(tr): shutil.copy2(f"_trailer_guardado/medios/scene-{181 + min(i, 3)}.mp4", f"medios/{b['id']}.mp4")
for a, b in zip(B0[n:], ci): shutil.copy2(f"{C}/{a['id']}.mp4", f"medios/{b['id']}.mp4")
F = [("plaza.mp4", 1.0), ("choza1.mp4", 4.0), ("plaza.mp4", 30.0), ("choza1.mp4", 34.6), ("plaza.mp4", 40.0), ("choza1.mp4", 30.0)]      # planos del propio capítulo, sin nada pasado el minuto 3
for i, b in enumerate(iv): f, t = F[i % len(F)]; subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t), "-i", N + f, "-t", f"{b['t1'] - b['t0'] + .6:.3f}", "-an", "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", f"medios/{b['id']}.mp4"], check=True)
q = J("_antes_avance/busquedas.json"); m = {a["id"]: b["id"] for a, b in zip(B0[n:], ci)}; q2 = {m.get(k, k): x for k, x in q.items()} if isinstance(q, dict) else q
json.dump(q2, open("busquedas.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
for x in ("total",): print(x, T0[x], "→", T1[x]); 
print("trailer", E1["trailer"]["t0"], E1["trailer"]["t1"], "invita", E1["invita"]["t0"], E1["invita"]["t1"], "cierre", E1["cierre"]["t0"], E1["cierre"]["t1"])
