# -*- coding: utf-8 -*-
"""Reparto de las tomas sobre el guion v1:  python -X utf8 videos/wow_oro_1_30/atlas/reparto.py
(nombre, frase inicial, s que se saltan, frase final, s que se dejan al clip). Las frases se cuentan desde 0, como en timeline.json.
Sin timeline.json: estimado a 13,4 caracteres/s. Reglas: 20-30 % del video, >= 60 % en el primer 35 %, nada desde p4, <= 20 s seguidos, clip >= 3 s."""
import importlib.util, json, os, re
A = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(A, "..")
TOMAS = [("G1", "gancho_2", 0, "gancho_3", 0),
         ("P15A", "p15_1", 2.0, "p15_2", .6), ("P15B", "p15_4", 0, "p15_5", 0), ("P15C", "p15_7", 0, "p15_8", 0),
         ("P14A", "p14_1", 0, "p14_2", 0), ("P14B", "p14_5", 0, "p14_6", 0), ("P14C", "p14_7", 3.1, "p14_7", 0),
         ("P13A", "p13_2", .95, "p13_4", .6), ("P13B", "p13_6", 0, "p13_6", 0), ("P13C", "p13_7", 0, "p13_7", 0),
         ("P12A", "p12_1", 0, "p12_2", 0), ("P12B", "p12_4", 0, "p12_4", 0), ("P12C", "p12_6", 0, "p12_6", 0),
         ("P11A", "p11_1", 0, "p11_1", 0), ("P11B", "p11_4", 0, "p11_5", 3.1), ("P11D", "p11_6", 0, "p11_6", 0), ("P11C", "p11_8", 0, "p11_8", 0),
         ("P10A", "p10_1", 0, "p10_2", 0), ("P10B", "p10_6", 0, "p10_6", 0), ("P10C", "p10_9", 0, "p10_9", 0),
         ("P9A", "p9_1", 0, "p9_2", 0), ("P9B", "p9_7", 0, "p9_8", 0),
         ("P8A", "p8_1", 0, "p8_2", 0), ("P8B", "p8_6", 0, "p8_7", 0),
         ("P7A", "p7_1", 0, "p7_2", 0), ("P7B", "p7_4", 0, "p7_5", 0), ("P7C", "p7_8", 0, "p7_8", 0)]
def frases():
    F, T = {}, os.path.join(V, "timeline.json")
    if os.path.exists(T):
        T = json.load(open(T, encoding="utf-8"))
        for e in T["escenas"]:
            for f, g in zip(e["frases"], e["frases"][1:] + [None]): F[f["key"]] = (f["t0"], g["t0"] if g else f["t1"])
        return F, T["total"], "timeline.json"
    s = importlib.util.spec_from_file_location("g", os.path.join(V, "guion.py")); g = importlib.util.module_from_spec(s); s.loader.exec_module(g); t = .3
    for e in g.ESCENAS:
        for k, f in enumerate(e["frases"]):
            d = len(re.sub(r"\[.*?\]", "", f)) / 13.4 + .35; F[f"{e['id']}_{k}"] = (t, t + d); t += d
        t += e.get("post", 0)
    return F, t, "estimado por letras"
def segundos():
    F = frases()[0]; return {n: (F[a][0] + q, F[b][1] - z) for n, a, q, b, z in TOMAS}
def main():
    F, t, de = frases(); print("duraciones de", de); suma = antes = 0; fin = ini = -99
    for n, a, q, b, z in TOMAS:
        x, y = F[a][0] + q, F[b][1] - z; suma += y - x; antes += max(0, min(y, .35 * t) - x)
        if x - fin > .5: ini = x
        print(f"{n:5}{x:6.0f} - {y:4.0f}  {y - x:4.1f} s" + (f"  <- clip de solo {x - fin:.1f} s" if .5 < x - fin < 3 else "") + (f"  <- {y - ini:.0f} s seguidos" if y - ini > 20 else "") + ("  <- ULTIMO 30 %" if y > .7 * t else "")); fin = y
    print(f"video {t:.0f} s · {len(TOMAS)} tomas · Atlas {suma:.0f} s = {100 * suma / t:.1f} % (tope {.3 * t:.0f}) · en el primer 35 %: {100 * antes / suma:.0f} %")
if __name__ == "__main__": main()
