# -*- coding: utf-8 -*-
"""Beats NUEVOS de las escenas `humano` (el Humano tras el Telón) e `intruso` (Oliver se cuela), 3-dic-2026.
Tras `tiempo` + `reajustar`, el beat que cubría el final de `voces` (scene-025) y el de `relevo_1` (scene-027) se estiran
sobre las escenas nuevas: aquí se cortan donde empieza la escena nueva y se meten beats con ids nuevos (scene-301…),
anclados a las PALABRAS de la voz (timeline.json).
Fuente: emotes REALES de WoW Forever (raza Skyborne), nqeHbtz6OkM «All Skyborne Emotes and Voice Emotes | World of Warcraft
Forever» (Aevintyrius MMO, 4K): recorte 2150x1210 en (1040, 850) del cuadro 3840x2160 (→ 1920x1080) = sin el rótulo del autor,
sin sus cajas negras, sin la cámara ni la interfaz (dos íconos sueltos se borran con delogo). Tramos bajados con yt-dlp a medios/_skyborne/sky_<inicio>.mp4.
NO pasar `bajar`/`video --rehacer` sobre estos beats: volver a correr este script.
  python _beats_oliver.py            muestra el plan
  python _beats_oliver.py --aplicar  corta los beats, escribe beats.json y medios/scene-3xx.mp4 + previews/_beats_oliver.jpg
(se puede repetir: si beats.json ya tiene los scene-30x parte de _antes_oliver_3dic/beats_reajustado_sin_partir.json)
scene-301: la cámara del original se mueve desde 98,8 s → la pieza acaba en 98,7 y el resto queda en la pose dormida"""
import io
import json
import os
import re
import subprocess
import sys
import unicodedata

os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
FF = r"C:\ffmpeg\bin\ffmpeg.exe"
APLICAR = "--aplicar" in sys.argv
SRC = {k: f"medios/_skyborne/sky_{k}.mp4" for k in (20, 94, 346)}   # tiempo 0 del archivo = segundo k del video original
X0, Y0, CW, CH = 1040, 850, 2150, 1210   # recorte del 4K (x 0,27-0,83 · y 0,39-0,95), luego a 1920x1080
# íconos de la interfaz que caen dentro del recorte (coordenadas del recorte): «Middle» (los dos) y el verde (solo ella)
DELOGO = "delogo=x=1878:y=962:w=102:h=102,delogo=x=1976:y=1152:w=102:h=56"
FPS = 30

# (id, ancla de inicio (texto, desfase) | None = inicio de la escena, piezas [(archivo, desde, hasta, qué)] en s del original)
# tiempos de cada emote medidos en hojas de cuadros cada 0,5 s (3-dic): la animación dura 1,5-3 s y luego queda quieto;
# la última pieza de un beat se alarga con el reposo vivo (respira) que sigue al emote, en vez de congelar el cuadro
PLAN = {
    "humano": [
        ("scene-301", None, [(94, 94.0, 98.7, "Sit → Sleep (ella): «les da pereza»")]),
        ("scene-302", ("Pero nos quitaron", -.25), [(20, 21.6, 25.6, "Cry (ella): «secarnos las lágrimas»")]),
        ("scene-303", ("toca elegir", -.2), [(346, 358.1, 361.6, "Cry (él): «toca elegir»"),
                                             (346, 415.3, 419.0, "Salute: «la que gane se queda»")]),
    ],
    "intruso": [
        ("scene-304", None, [(346, 407.2, 409.0, "Roar: «No, no, no, espérate»"),
                             (346, 402.7, 405.6, "Point: «¿Esa es la voz de siempre?»")]),
        ("scene-305", ("siempre|fin", .12), [(346, 398.0, 401.6, "Laugh: «GPS con gripa»")]),
        ("scene-306", ("Mira, mejor", -.2), [(346, 441.9, 443.6, "Talk: «Mira»"), (346, 380.3, 382.9, "Flex: «mejor hablo yo por ti»"),
                                             (346, 410.7, 413.0, "Rude: «contestador descompuesto»")]),
        ("scene-307", ("Mucho gusto", -.2), [(346, 349.4, 351.4, "Bow: «Mucho gusto, soy Oliver»"),
                                             (346, 384.6, 389.0, "Flex: «sigo yo»")]),
    ],
}


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9ñ ]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


TL = json.load(open("timeline.json", encoding="utf-8"))
ESC = {e["id"]: e for e in TL["escenas"]}
BS = json.load(open("beats.json", encoding="utf-8"))
if any(b["id"] in {x[0] for v in PLAN.values() for x in v} for b in BS):   # ya aplicado: partir de la copia sin partir
    BS = json.load(open("_antes_oliver_3dic/beats_reajustado_sin_partir.json", encoding="utf-8"))


def ancla(esc, a):
    texto, d = a
    fin = texto.endswith("|fin")
    objetivo = _n(texto.replace("|fin", "")).split()
    for f in ESC[esc]["frases"]:
        ws = f["words"]
        for i in range(len(ws) - len(objetivo) + 1):
            if all(_n(ws[i + j]["w"]).strip() == objetivo[j] for j in range(len(objetivo))):
                return (ws[i + len(objetivo) - 1]["e"] if fin else ws[i]["s"]) + d
    raise SystemExit(f"no encuentro «{texto}» en {esc}")


def beat_en(t):
    return next(b for b in BS if b["t0"] <= t < b["t1"])


nuevos, cortes = [], []
for esc, plan in PLAN.items():
    e = ESC[esc]
    ini = e["frases"][0]["words"][0]["s"] - .35
    viejo = beat_en(ini)                                  # el beat estirado (scene-025 / scene-027)
    sig = next(b for b in BS if b["t0"] >= e["fin_voz"] - 1e-3)   # el primer beat de lo que sigue
    cortes.append((viejo, ini, sig["t0"]))
    t0s = [ini] + [ancla(esc, a) for _, a, _ in plan[1:]] + [sig["t0"]]
    for k, (bid, _, piezas) in enumerate(plan):
        nuevos.append(dict(id=bid, t0=round(t0s[k], 3), t1=round(t0s[k + 1], 3), tipo="video", clip_s=int(t0s[k + 1] - t0s[k]) + 1,
                           _piezas=piezas, _esc=esc))

print("== cortes")
for viejo, ini, fin in cortes:
    print(f"  {viejo['id']}: {viejo['t0']:.2f}-{viejo['t1']:.2f} -> {viejo['t0']:.2f}-{ini:.2f} · nuevo hasta {fin:.2f}")
print("== beats nuevos")
for b in nuevos:
    D = b["t1"] - b["t0"]
    S = sum(h - d for _, d, h, _ in b["_piezas"])
    print(f"  {b['id']} {b['t0']:8.2f}-{b['t1']:8.2f} ({D:4.2f} s) · material {S:4.2f} s · f={D / S:4.2f} · "
          + " + ".join(q for *_, q in b["_piezas"]))


def construir(b):
    """piezas recortadas, a velocidad f = D/S acotada 0,8-1,25; si sobra material se recorta el final de cada pieza en
    proporción; si falta, el último cuadro se congela."""
    D = b["t1"] - b["t0"] + .12
    pz = [(k, d, h) for k, d, h, _ in b["_piezas"]]
    S = sum(h - d for _, d, h in pz)
    f = D / S
    if f < .8:                                            # sobra: recortar cada pieza desde el final
        keep = D / .8 / S
        pz = [(k, d, d + (h - d) * keep) for k, d, h in pz]
        f = .8
    f = min(f, 1.25)
    args, filt = [FF, "-y", "-v", "error"], []
    for i, (k, d, h) in enumerate(pz):
        args += ["-ss", f"{d - k:.3f}", "-t", f"{h - d:.3f}", "-i", SRC[k]]
        filt.append(f"[{i}:v]crop={CW}:{CH}:{X0}:{Y0},{DELOGO},scale=1920:1080:flags=lanczos,fps={FPS},setpts=PTS-STARTPTS,setpts={f:.4f}*PTS[p{i}]")
    filt.append("".join(f"[p{i}]" for i in range(len(pz))) + f"concat=n={len(pz)}:v=1:a=0,tpad=stop_mode=clone:stop_duration=3[v]")
    out = f"medios/{b['id']}.mp4"
    args += ["-filter_complex", ";".join(filt), "-map", "[v]", "-t", f"{D:.3f}", "-r", str(FPS), "-c:v", "libx264",
             "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-an", out]
    subprocess.run(args, check=True)
    return out


if APLICAR:
    for viejo, ini, _ in cortes:
        viejo["t1"] = round(ini, 3)
    pal = [w for e in TL["escenas"] for f in e["frases"] for w in f["words"]]
    for b in nuevos:
        construir(b)
        b["texto"] = " ".join(p["w"] for p in pal if b["t0"] - 0.13 <= p["s"] < b["t1"] - 0.13)
    for viejo, _, _ in cortes:
        viejo["texto"] = " ".join(p["w"] for p in pal if viejo["t0"] - 0.13 <= p["s"] < viejo["t1"] - 0.13)
    limpio = [{k: v for k, v in b.items() if not k.startswith("_")} for b in nuevos]
    BS = sorted(BS + limpio, key=lambda b: b["t0"])
    for a, b in zip(BS, BS[1:]):
        assert abs(a["t1"] - b["t0"]) < 1e-3, (a["id"], a["t1"], b["id"], b["t0"])
    json.dump(BS, open("beats.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # hoja de control: 4 cuadros por beat nuevo
    import cv2
    import numpy as np
    filas = []
    for b in nuevos:
        cap = cv2.VideoCapture(f"medios/{b['id']}.mp4")
        n = cap.get(cv2.CAP_PROP_FRAME_COUNT)
        ims = []
        for x in (.08, .35, .62, .9):
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(n * x))
            ok, fr = cap.read()
            fr = cv2.resize(fr, (320, 180))
            cv2.putText(fr, f"{b['id']} {x:.0%}", (6, 20), 0, .55, (0, 255, 255), 2)
            ims.append(fr)
        filas.append(np.hstack(ims))
    os.makedirs("previews", exist_ok=True)
    cv2.imwrite("previews/_beats_oliver.jpg", np.vstack(filas))
    print(f"beats.json: {len(BS)} beats · medios/scene-301…{nuevos[-1]['id']}.mp4 · previews/_beats_oliver.jpg")
else:
    print("\n(ensayo: nada escrito; --aplicar para escribir)")
