# -*- coding: utf-8 -*-
"""Fase 2 de clips (2-dic-2026): escribe busquedas.json a partir del plan de abajo (tramos MIRADOS en la fase 1:
_candidatos.json / _fuentes_meta.json) y comprueba solapes del mismo video y rótulos prohibidos.
Siembra fuentes.json → _rechazados con las fuentes VETADAS para los beats que buscan por texto.
    python _busquedas.py            (escribe busquedas.json; no toca fuentes.json si ya existe con clips)
"""
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")

def U(v):
    return f"https://www.youtube.com/watch?v={v}"

TR, LO, WF = "SiSLScfbQmQ", "n2Wg46fwmb0", "dvueCoFTkCk"      # tráiler bandas · Launch Overview · What is Forever
P = {
 # ---- intro
 1: (TR, 0), 2: (LO, 1704), 3: (TR, 102), 4: (TR, 42.1), 5: ("84Nyu57rqCc", 230), 6: ("TIuUjzYIdOM", 1663),
 # ---- t_donde / t_lore (Cavernas)
 7: (TR, 32), 13: ("8KI_IolT15k", 202), 15: ("dd5-z7d9X0M", 1692), 16: ("dd5-z7d9X0M", 1756),
 17: ("qzl0dQ_tRR4", 66), 18: ("qzl0dQ_tRR4", 91),
 # ---- voces (Cuna del Invierno / Hyjal, neutros)
 19: ("8KI_IolT15k", 50), 20: ("8KI_IolT15k", 75), 21: ("Q4iLOomvXcM", 1620), 22: ("8KI_IolT15k", 100),
 23: ("Q4iLOomvXcM", 2810), 24: ("8KI_IolT15k", 125), 25: ("84Nyu57rqCc", 25), 26: ("8KI_IolT15k", 145),
 # ---- t_jefes
 27: (LO, 1667.5), 28: (TR, 12), 29: ("qzl0dQ_tRR4", 40), 30: (LO, 1677.8), 31: ("qzl0dQ_tRR4", 75),
 32: ["Molten Core raid no commentary", "Molten Core raid classic"],
 33: ["Blackwing Lair raid no commentary", "Blackwing Lair raid classic"],
 # ---- t_puerta / t_puertab
 34: (WF, 241), 35: (TR, 52.5), 36: (LO, 1658.6), 37: ("Q4iLOomvXcM", 2788), 38: ("qzl0dQ_tRR4", 101),
 39: ("qzl0dQ_tRR4", 50), 40: ("qzl0dQ_tRR4", 16), 41: ("qzl0dQ_tRR4", 26), 42: ("Q4iLOomvXcM", 1640),
 43: ("Q4iLOomvXcM", 2830), 44: ("K-1n7XdafEE", 2335), 45: (LO, 1647), 46: ("qzl0dQ_tRR4", 83.7),
 47: (LO, 1739.3), 48: ("RztAP5jtsSs", 1288), 49: (TR, 63),
 # ---- overgear 50-59: fondo de marca (archivo local, ver OG)
 # ---- relevo_3 / h_donde / h_lore
 60: ("84Nyu57rqCc", 56), 61: ("VKj1kUe_xXA", 30), 62: (TR, 74), 66: (LO, 1627.8), 67: ("8KI_IolT15k", 220),
 68: ("T5-KeKoYGPs", 4), 69: ("T5-KeKoYGPs", 52), 70: ("T5-KeKoYGPs", 76), 71: ("wYUa7c5Yi0A", 3514),
 72: ["Mount Hyjal WoW Forever", "Mount Hyjal Forever no commentary"],
 # ---- relevo_4 / h_jefes / burla1
 73: ("IG-ZNE0Z01Y", 4),
 74: (LO, 1713), 75: (LO, 1722), 76: (LO, 1693), 77: (LO, 1732.5), 78: ("84Nyu57rqCc", 99), 79: ("84Nyu57rqCc", 211),
 80: ("VKj1kUe_xXA", 8), 81: ("84Nyu57rqCc", 155),
 # ---- h_rey / relevo_5 / h_reyb
 82: (TR, 83), 83: ("84Nyu57rqCc", 136), 84: (LO, 1617), 85: (LO, 1757.0),
 86: ["Hyjal Forever no commentary", "Mount Hyjal Forever exploration"],
 87: ["Mount Hyjal Forever exploration", "Mount Hyjal WoW Forever"],
 88: ["Hyjal Summit Forever", "Mount Hyjal WoW Forever"],
 89: ("84Nyu57rqCc", 190),
 90: ["Mount Hyjal Forever questing", "Mount Hyjal WoW Forever"],
 91: ["Nordrassil World Tree", "Nordrassil Hyjal"],
 92: ["Mount Hyjal Forever gameplay", "Mount Hyjal WoW Forever"],
 93: ("sqoLes2qgA4", 155),
 # ---- o_guarida / o_prestor
 94: ("sqoLes2qgA4", 140), 96: (LO, 1764), 97: ("sqoLes2qgA4", 174), 98: ("cULw3cMPvPs", 0),
 99: ("TIuUjzYIdOM", 1900), 100: ("CoFATv1dcrM", 352), 101: (TR, 89.6), 102: ("CoFATv1dcrM", 312),
 103: ("CoFATv1dcrM", 322),
 # ---- o_alianza (104-111 tapados)
 112: ("fP8ukuxpTQw", 17), 116: ("x0AHEGKkgps", 1341), 117: ("CoFATv1dcrM", 0), 118: ("CoFATv1dcrM", 372),
 119: ("CoFATv1dcrM", 400), 120: ("5DZFhW7IDLM", 438), 121: ("yxJOquelkFE", 61), 122: ("CoFATv1dcrM", 96),
 123: ("TIuUjzYIdOM", 2100), 126: ("syt9waYjhCc", 172),
 # ---- gracias1 / o_horda
 127: ("CoFATv1dcrM", 24), 128: ("01bA-I7tnEo", 4), 129: ("Ig_x48bSRAM", 146),
 130: ("gd-Faatwvl0", 27), 131: ("792twKxGAEc", 51.5), 148: ("TQwfdylULYg", 37),
 # ---- burla2 / relevo_9 / o_fases
 149: ("JEgZNLpsJtc", 7), 150: ("KBdXii4Ai4U", 70), 151: ("TQwfdylULYg", 22), 152: ("BiZhwICOcOc", 33),
 153: ("cULw3cMPvPs", 192), 154: ("bYU-3Dv2nm4", 100), 155: ("cULw3cMPvPs", 48), 157: ("cULw3cMPvPs", 352),
 158: ("Ig_x48bSRAM", 46), 159: ("Ig_x48bSRAM", 55), 160: ("1Eb3E24FQ3c", 1754), 161: ("IMRKnrIj8b8", 103),
 162: (TR, 112), 163: ("3Fv45TpyIBI", 8), 164: ("1Eb3E24FQ3c", 1820), 165: ("1Eb3E24FQ3c", 1501),
 166: ("cULw3cMPvPs", 618), 167: ("cULw3cMPvPs", 416), 168: ("bYU-3Dv2nm4", 320),
 # ---- relevo_10 / prep / gracias2 / prep2 / relevo_11 / prep2b
 169: ("cULw3cMPvPs", 715), 170: ("CoFATv1dcrM", 48), 171: ("TIuUjzYIdOM", 2200), 172: ("K-1n7XdafEE", 1500),
 173: ("K-1n7XdafEE", 3000), 174: ("WWUxcpmAexg", 4470), 175: ("HSpOGLNdPkQ", 600), 176: ("RztAP5jtsSs", 586),
 177: ("HSpOGLNdPkQ", 1200), 178: ["Elwynn Forest WoW Forever", "Goldshire WoW Forever"],
 179: ("xFGcTAOoAcM", 20), 180: ("syt9waYjhCc", 132), 181: ("bYU-3Dv2nm4", 30), 182: ("cULw3cMPvPs", 765),
 183: ("CoFATv1dcrM", 240), 184: ("TIuUjzYIdOM", 2400), 185: ("HSpOGLNdPkQ", 1800), 186: ("bYU-3Dv2nm4", 400),
 187: ("HSpOGLNdPkQ", 2400), 188: ("WWUxcpmAexg", 5000), 189: ("RztAP5jtsSs", 2166), 190: ("bYU-3Dv2nm4", 200),
 191: ["Naxxramas raid no commentary", "Naxxramas raid classic"], 192: ("HSpOGLNdPkQ", 2000),
 # ---- cierre
 193: (WF, 230), 194: ("Q4iLOomvXcM", 1597), 195: ("IMRKnrIj8b8", 130), 196: ("8KI_IolT15k", 300),
 197: ("syt9waYjhCc", 330), 198: ("RztAP5jtsSs", 1500), 199: ("RztAP5jtsSs", 235), 200: ("Pwu2f8XxpFw", 200),
 201: (TR, 127.6),
}
# ---- 2.ª vuelta (revisión de hojas, 2-dic): quietos, mapas abiertos, rótulos, webcam, otra zona, sin 720p
P.update({
 5: ("bUUN-RVAgZM", 300), 6: ("HSpOGLNdPkQ", 100), 23: ("bUUN-RVAgZM", 600), 24: ("bUUN-RVAgZM", 1200),
 32: ("zBZ5g4n9BrU", 800), 33: ("ZxO2JbMzVhM", 1500), 48: ("RztAP5jtsSs", 1700), 60: ("cQrWYBvskro", 300),
 61: ("cQrWYBvskro", 900), 72: ("eK06h9XuCvI", 1000), 73: ("cQrWYBvskro", 2500), 76: (LO, 1696.5),
 77: ("eK06h9XuCvI", 600), 81: ("eK06h9XuCvI", 800), 84: ("bUUN-RVAgZM", 2600), 87: ("eK06h9XuCvI", 200),
 88: ("bUUN-RVAgZM", 3000), 89: ("cQrWYBvskro", 1500), 90: ("eK06h9XuCvI", 1400), 91: ("cQrWYBvskro", 2000),
 92: ("bUUN-RVAgZM", 1600), 93: ("_hW5xQMD0gY", 900), 97: ("yuM98Og70LM", 15), 98: ("_hW5xQMD0gY", 1500),
 100: ("jMDtrmb6hf4", 300), 103: ("jMDtrmb6hf4", 560), 120: ("CoFATv1dcrM", 408), 128: ("TIuUjzYIdOM", 1960),
 129: ("Pwu2f8XxpFw", 100), 130: ("gd-Faatwvl0", 45), 155: ("bYU-3Dv2nm4", 60), 158: ("1Eb3E24FQ3c", 1900),
 159: ("Pwu2f8XxpFw", 260), 163: ("1Eb3E24FQ3c", 2000), 170: ("_hW5xQMD0gY", 2000), 178: ("cQrWYBvskro", 3000),
 179: ("bYU-3Dv2nm4", 10), 189: ("RztAP5jtsSs", 2200),
})
# ---- 3.ª vuelta: los ambientes de 1 h (bUUN-RVAgZM, cQrWYBvskro, _hW5xQMD0gY) son casi FIJOS; logo «WM» en bYU@10
P.update({
 23: ("eK06h9XuCvI", 100), 32: ("L2I-UKPWUSc", 4000), 61: ("eK06h9XuCvI", 300), 73: ("eK06h9XuCvI", 500),
 89: ("eK06h9XuCvI", 1100), 91: ("_N2O7T4DkOM", 5000), 92: ("_N2O7T4DkOM", 6000), 93: ("yuM98Og70LM", 35),
 103: ("TIuUjzYIdOM", 2260), 120: ("jMDtrmb6hf4", 600), 178: ("TIuUjzYIdOM", 2050), 179: ("yuM98Og70LM", 44),
})
# ---- 4.ª vuelta: 73 seguía FIJO (libro de misión), 93 casi negro, 179 con el mapa abierto
P.update({73: ("eK06h9XuCvI", 1300), 93: ("IMRKnrIj8b8", 40), 179: ("TIuUjzYIdOM", 2600)})
# beats re-cortados por `beats` (2-dic 19:46): los más largos se encimaban o pisaban rótulos
P.update({2: (LO, 1729.8), 41: ("qzl0dQ_tRR4", 57.0), 46: ("qzl0dQ_tRR4", 32.8), 49: ("HSpOGLNdPkQ", 300),
          96: (LO, 1747.6), 101: ("CoFATv1dcrM", 340)})
# 5.ª vuelta (hojas tras el re-corte): 038 acababa fuera del mapa (morado); 060/078/090 casi fijos
P.update({38: ("Q4iLOomvXcM", 3300), 60: ("84Nyu57rqCc", 160), 78: ("84Nyu57rqCc", 60), 90: ("84Nyu57rqCc", 175)})
# ---- RENUMERADO (2-dic, pausa de 3,6 s para la cita «MANY WHELPS! HANDLE IT!»): 202 beats. 164-165 iguales;
# 166 = la cita (clip CON AUDIO, hecho a mano: ver CITA); viejo 166 → 167, viejo 167 → 168; viejo ≥ 168 → +1.
_viejo = dict(P)
for n in [k for k in P if k >= 166]:
    del P[n]
for n, v in _viejo.items():
    if n == 166 or n == 167:
        P[n + 1] = v
    elif n >= 168:
        P[n + 1] = v
# CITA: l7GoGIwLvhg («onyxia wipe 3.2.2», 720p, audio original de la grabación de 2005): «Many@45.40 whelps!
# Now, handle it!@47.84»; el clip se arma con ffmpeg (_cita_whelps.py) desde 43.35 s, audio solo 45.15-48.45.
P[166] = ("l7GoGIwLvhg", 43.048)
OVERGEAR = range(50, 60)
# Beats TAPADOS por tomas 3D (> 85 %): clip barato del mismo largo de DankeyKong (Roca Negra, sin comentario)
TAP = [8, 9, 10, 11, 12, 14, 63, 64, 65, 95, 104, 105, 106, 107, 108, 109, 110, 111, 113, 114, 115, 124, 125,
       132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 156]
for k, n in enumerate(TAP):
    P[n] = ("WWUxcpmAexg", 5050 + 30 * k)
# VENTANAS U13 (3-dic): estos beats se ven por las ventanas de las tomas 3D → clip REAL de lo que dice la voz, hecho a
# mano con _ventanas_clips.py (recorte de interfaz, congelados y, en 136/137/142/147, dos fuentes; las piezas están en
# fuentes.json). Aquí va solo la pieza principal (desde = su 1.er segundo − 0,4) para el índice de tramos usados.
# NO `bajar`/`--rehacer` estos beats: volver a correr _ventanas_clips.py. Siguen en TAP solo para el control de solapes.
VENT = {8: ("qzl0dQ_tRR4", 28.45), 11: ("RztAP5jtsSs", 943.28), 63: ("84Nyu57rqCc", 94.9), 64: ("84Nyu57rqCc", 104.067),
        65: ("55HBXBVUhn0", 61.6), 66: ("84Nyu57rqCc", 78.8), 105: ("Nca2CgA66J8", 121.9), 106: ("Nca2CgA66J8", 139.28),
        109: ("BYqTE1Fki1A", 71.31), 111: ("cbcazfrlwsw", 25.1), 133: ("C6PnfpkFFd0", 180.02),
        134: ("gd-Faatwvl0", 24.71), 136: ("gd-Faatwvl0", 39.69), 137: ("JEgZNLpsJtc", 52.06),
        138: ("yxJOquelkFE", 7.6), 139: ("JEgZNLpsJtc", 60.533), 142: ("yxJOquelkFE", 81.28),
        143: ("VQsnCCUFuWQ", 15.79), 145: ("JxiBhtlEwCA", 13.73), 146: ("6DesVGRMsKQ", 83.09), 147: ("_7dPcK7jHug", 9.29)}
P.update(VENT)

PROHIBIDO = {TR: [(27.8, 32.0), (69.9, 74.0), (97.6, 102.0), (141.0, 999)],
             LO: [(1640.8, 1644.6), (1688.8, 1692.6), (1773.5, 9999)]}
VETADAS = ["1DMUqFK4Bag", "AvYpOvrEDqA", "nE1D_Q0y_is", "JoQdop4vg9Q", "RRvgRBA0zRg", "bJRRGOAxaLA", "YAF0ACoC0z4",
           "T2CHQFws4EQ", "_r_TqtE2XlI", "KYduJrqzN6U", "vUPCogMQxJc", "VB_GfsSOkm4", "cOYpERsgOzA", "bXQoO9mu_Hk",
           "WVWXIx7ORiI", "slCPddt5YsQ", "OEX-i55We5c", "bsg2HmvLT-A", "nQPS_QSOYCU", "NPbTAXZL_2A", "mg0MhIbc8xU",
           "nzJlJRFEGlI", "ktyMy6STAd0", "qMoQXGzcBQA", "JMB6EaBRxP4", "CP17vgMIPm0", "VXDllv9mS0E", "uQuKE0KDgiM",
           "xXaXYxcbA6A", "Cxpj_8bf6O4", "3ve6XZ_71b0", "vwuMM7hZswM", "V8UF2oirMkM", "fdOZDwNiRRg", "L89IAImdJ88",
           "dZ11nyF6fAI", "wY9kfXYhnd8", "SAV-IFZc9DE", "cuFZxBk-BPk", "faMCkBxUK3c", "i8cQMNuZLVU", "iUpF8Y9ABLw",
           "pwWw_0IL-l8", "RlLl6bBq584", "F6US--kP-Nk", "HRL5jk-8aag", "DPHokH4RKOk", "x0z4kGmneDU",
           TR, LO, WF, "84Nyu57rqCc", "8KI_IolT15k", "Q4iLOomvXcM", "qzl0dQ_tRR4"]

bs = json.load(open("beats.json", encoding="utf-8"))
out, tramos, malos = {}, {}, []
for b in bs:
    n = int(b["id"][6:])
    L = round(b["t1"] - b["t0"] + 0.3, 3)
    if n in OVERGEAR:
        out[b["id"]] = {"q": "overgear background",
                        "_archivo": "medios/_overgear/background/Background.mp4 (fondo de marca de Overgear; sin gameplay; NO --rehacer)"}
        continue
    v = P.get(n)
    if v is None:
        malos.append(f"{b['id']}: sin plan")
        continue
    if isinstance(v, list):
        out[b["id"]] = v
        continue
    vid, d = v
    a, z = d + 0.4, d + 0.4 + L
    for p0, p1 in PROHIBIDO.get(vid, []):
        if z > p0 and a < p1:
            malos.append(f"{b['id']}: {vid}@{d} [{a:.1f}-{z:.1f}] pisa rótulo/fin {p0}-{p1}")
    for (m, a2, z2) in tramos.get(vid, []):
        if z > a2 + 0.05 and a < z2 - 0.05 and not (m in TAP or n in TAP):
            malos.append(f"{b['id']}: {vid} [{a:.1f}-{z:.1f}] se encima con scene-{m:03d} [{a2:.1f}-{z2:.1f}]")
    tramos.setdefault(vid, []).append((n, a, z))
    out[b["id"]] = {"url": U(vid), "desde": d}

for m in malos:
    print("  ✗", m)
json.dump(out, open("busquedas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"busquedas.json: {len(out)} beats · fijos {sum(isinstance(x, dict) and 'url' in x for x in out.values())}"
      f" · por texto {sum(isinstance(x, list) for x in out.values())} · problemas {len(malos)}")
uso = {}
for vid, t in tramos.items():
    uso[vid] = len([x for x in t if x[0] not in TAP])
print("fuentes:", sorted(uso.items(), key=lambda x: -x[1])[:15])

if not os.path.exists("fuentes.json"):
    rech = {b["id"]: list(VETADAS) for b in bs if isinstance(out.get(b["id"]), list)}
    json.dump({"_busquedas": {}, "_rechazados": rech}, open("fuentes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"fuentes.json sembrado: vetadas en {len(rech)} beats por texto")
