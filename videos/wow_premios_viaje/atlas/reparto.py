# -*- coding: utf-8 -*-
"""Reparto de las tomas sobre el guion:  python videos/wow_premios_viaje/atlas/reparto.py
Cada toma = (nombre, frase inicial, s que se saltan de ella, frase final, s que se dejan al clip al final). Duraciones: timeline.json si existe;
si no, los WAV de voz/cands (provisionales: si Whisper rechaza una frase, cambia) + 0,39 s entre frases y 2,6 s entre puestos (medido en wow_16dic). Comprueba: suma, piso 45 % / meta 50 %, 90 %, tramos seguidos de Atlas <= 20 s y clip >= 3 s entre tramos."""
import ast, json, os, re, wave
A = os.path.dirname(os.path.abspath(__file__))
TOMAS = [("G", "gancho_3", 0, "gancho_4", 0), ("P10A", "p10_1", 0, "p10_2", 4), ("P10B", "p10_3", 0, "p10_4", 0), ("P9A", "p9_0", 4, "p9_2", 0), ("P9B", "p9_3", 4, "p9_4", 0),
         ("P8A", "p8_1", 0, "p8_1", 0), ("P8B", "p8_2", 4, "p8_3", 0), ("P8C", "p8_5", 0, "p8_5", 0), ("P7C", "p7_0", 1, "p7_0", 0), ("P7A", "p7_2", 0, "p7_2", 0), ("P7B", "p7_3", 4, "p7_4", 0),
         ("P6D", "p6_0", 0, "p6_0", -1.2), ("P6A", "p6_1", 4.7, "p6_2", 6), ("P6B", "p6_2", 10, "p6_3", 0), ("P6C", "p6_5", 0, "p6_5", 0), ("P5C", "p5_0", 3, "p5_0", 0), ("P5A", "p5_2", 0, "p5_3", 3), ("P5B", "p5_4", 0, "p5_5", -1.9),
         ("P4E", "p4_0", 0, "p4_0", 0), ("P4C", "p4_1", 0, "p4_1", 0), ("P4A", "p4_2", 4, "p4_2", 0), ("P4B", "p4_3", 0, "p4_3", 0), ("P4D", "p4_5", 2, "p4_5", 0), ("P3E", "p3_0", 0, "p3_0", 0), ("P3A", "p3_1", 4, "p3_2", 0), ("P3B", "p3_3", 4, "p3_4", 3),
         ("P3C", "p3_5", 0, "p3_5", 0), ("P3D", "p3_6", 3, "p3_6", 0), ("P2D", "p2_0", 0, "p2_0", 0), ("P2A", "p2_1", 4, "p2_2", 0), ("P2B", "p2_3", 4, "p2_4", 1), ("P2C", "p2_5", 3, "p2_5", 0), ("P1A", "p1_1", 0, "p1_2", 5)]


def frases():
    s = open(os.path.join(A, "..", "guion.py"), encoding="utf-8").read()
    ES = ast.literal_eval(s[s.index("ESCENAS = [") + 10:s.index("\nTRANSICIONES")].strip())
    F, V = {}, os.path.join(A, "..")
    if os.path.exists(os.path.join(V, "timeline.json")):
        T = json.load(open(os.path.join(V, "timeline.json"), encoding="utf-8"))
        t, de = T["total"], "timeline.json"
        for e in T["escenas"]:
            for f, g in zip(e["frases"], e["frases"][1:] + [None]):
                F[f["key"]] = (f["t0"], g["t0"] if g else f["t1"])
    else:
        t, de = .55, "WAV de voz/cands (provisional)"
        for e in ES:
            for k in range(len(e["frases"])):
                w = wave.open(os.path.join(V, "voz", "cands", f"{e['id']}_{k}_s1.wav"))
                d, ult = w.getnframes() / w.getframerate(), k == len(e["frases"]) - 1
                F[f"{e['id']}_{k}"] = (t, t + d + (0 if ult else .39))
                t += d + (2.6 if ult else .39)
    return F, t, de


def segundos():
    F = frases()[0]
    return {n: (F[a][0] + q, F[b][1] - z) for n, a, q, b, z in TOMAS}


def main():
    F, t, de = frases()
    print("duraciones de", de)
    suma, fin, ini_run = 0, -99, 0
    for n, a, q, b, z in TOMAS:
        x, y = F[a][0] + q, F[b][1] - z
        suma += y - x
        if x - fin > .5:
            ini_run = x
        nota = (f"  <- clip de solo {x - fin:.1f} s" if .5 < x - fin < 3 else "") + (f"  <- {y - ini_run:.0f} s seguidos de Atlas" if y - ini_run > 20 else "") + ("  <- pasa del 90 %" if y > .9 * t else "")
        fin = y
        print(f"{n:5}{x:6.0f} - {y:4.0f}  {y - x:4.1f} s{nota}")
    print(f"video ~{t:.0f} s · Atlas {suma:.0f} s = {100 * suma / t:.0f} % · piso 45 % = {.45 * t:.0f} · 50 % = {.5 * t:.0f}")


if __name__ == "__main__":
    main()
