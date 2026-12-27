# -*- coding: utf-8 -*-
"""Beats armados con varios planos LIMPIOS de los videos oficiales (_fuentes/of_<id>.mp4): sin cara, sin letreros, sin barras.
  python monta.py            todos · python monta.py 010 023   solo esos
Si los planos suman hasta un 6 % menos que el beat, se ralentizan; más que eso = error."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

AQ = os.path.dirname(os.path.abspath(__file__))
ID = dict(u="uTWYIXPgtLI", e="eBU_Fxd0Jf4", h="HKb8NPs5YDY", v="1EvSkwrsGXk", c="54OBbmUfBP4", a="aVU4upHCGbc")
P = {4: "e46-50 e50.3-52.8 c37.2-41.4", 5: "c12.2-15.3 c9.8-12 c18.3-20.9 c102.5-103.5", 8: "u221.8-231.1", 10: "c2-4.4 c21.1-23.3 c15.7-18.1 c5-9.5",
     15: "u90.4-101.9", 19: "u147.3-152.9", 20: "u367.9-374.4 u400-405.3", 21: "a21.5-23.5 a55.4-58.4 u28.5-33.7", 22: "c75.1-83.1", 23: "v13.22-17.1 u417.65-420.05", 24: "v70.2-73.8 v68.3-70 e12.1-15 c18.3-18.8",
     25: "c50.5-58.7", 26: "u202.4-205 u349.2-354.3", 27: "e89.3-91.3 e92.7-97.4 u207.9-211", 28: "u42.75-45.35 c113.95-117.15 v61.15-61.95 u396.5-397.3", 29: "e45.2-50.05 e56.45-58.65 c35.25-37.05",
     31: "u359-364.95", 32: "u426.3-429.9 e127.7-134.8 e139.9-141.2", 34: "e76-77.7 e77.9-78.9 e80-82.2 e109-112.8 u171-172.7", 35: "u286-292.7", 36: "u315.9-320.4 u257.3-262.6",
     39: "e18.7-21.6 e35.3-37.9 e50.4-52.2", 40: "u267.4-276.2", 41: "c28.7-34.7 e83.9-88.1", 42: "e38.1-42.8 h5-7.3", 45: "u71.6-80.8", 47: "e58.8-62.7 c85.4-87.85", 60: "e134.95-137.1 h66.35-67.75 e3-8.5",
     61: "u168.3-170.8 u384.3-390", 62: "u18.4-24.4 u115.7-117.8", 63: "e97.8-108.7"}
LUZ = {25: 1.35, 26: 1.25, 27: 1.3, 31: 1.3, 35: 1.25, 36: 1.25, 40: 1.3, 61: 1.3}      # v2: planos de noche, aclarados
BARRAS = {"e": "crop=1920:718:0:181"}


def corre(a):
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-xerror", *a], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-600:]


def haz(n):
    k = f"scene-{n:03d}"
    L = BE[k]["t1"] - BE[k]["t0"] + .3
    segs = [(s[0], *map(float, s[1:].split("-"))) for s in P[n].split()]
    tot = sum(b - a for _, a, b in segs)
    m = max(1.0, L / tot)
    assert m <= 1.06, f"{k}: faltan {L - tot:.2f} s de {L:.2f}"
    ent, fil = [], []
    for i, (s, a, b) in enumerate(segs):
        ent += ["-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", os.path.join(AQ, "_fuentes", ("of_" if s in "ea" else "hls_") + ID[s] + ".mp4")]
        rec = BARRAS[s] + "," if s in BARRAS else ""
        fil.append(f"[{i}:v]{rec}setpts=(PTS-STARTPTS)*{m:.5f},fps=30,scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,setsar=1[v{i}]")
    fil.append("".join(f"[v{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1" + (f",eq=gamma={LUZ[n]}:saturation=1.06" if n in LUZ else "") + "[o]")
    corre([*ent, "-filter_complex", ";".join(fil), "-map", "[o]", "-t", f"{L:.3f}", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
           "-pix_fmt", "yuv420p", os.path.join(AQ, "medios", k + ".mp4")])
    d = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0",
                        os.path.join(AQ, "medios", k + ".mp4")], capture_output=True, text=True).stdout.strip(" ,\n")
    assert d.isdigit() and abs(int(d) / 30 - L) < .1, f"{k}: salió con {d or 0} cuadros de {L * 30:.0f}"
    return n, segs, round(L, 2), round(m, 3)


BE = {b["id"]: b for b in json.load(open(os.path.join(AQ, "beats.json"), encoding="utf-8"))}
if __name__ == "__main__":
    ns = [int(a) for a in sys.argv[1:]] or list(P)
    p = os.path.join(AQ, "fuentes.json"); fu = json.load(open(p, encoding="utf-8"))
    with ThreadPoolExecutor(3) as ex:
        for n, segs, L, m in ex.map(haz, ns):
            print(f"ok {n:03d} {L} s x{m}", flush=True)
            fu[f"scene-{n:03d}"] = dict(video=ID[segs[0][0]], desde=segs[0][1], titulo="Planos oficiales: " + P[n], canal="Albion Online", q="")
    json.dump(fu, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
