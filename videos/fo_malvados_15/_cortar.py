"""Corta de bodega/ el clip de cada beat → medios/scene-NNN.mp4 (1920x1080, 30 fps, sin audio) y llena fuentes.json.
  python _cortar.py            los que falten o hayan cambiado
  python _cortar.py 12 13      solo esos
  python _cortar.py hoja       previews/clips_N.jpg: 4 cuadros por beat con su frase, para mirarlos uno por uno
CORTES[beat] = (archivo de bodega sin .mp4, segundo)  o  [(archivo, segundo, duración), …] para varios tramos."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
CORTES = {}
if os.path.exists("cortes.json"):
    CORTES = {int(k): v for k, v in json.load(open("cortes.json", encoding="utf-8")).items()}
# Internet Archive: partida de FO4 con HUD y subtítulos en RUSO → se recorta el borde de abajo y los lados; texto quemado aparte
RUSO = set("""deacon_2 deacon_3 deacon_1 deacon_disfraz_1 ferrocarril_1 ferrocarril_cuartel_1 piper_alcalde_1 piper_alcalde_2 kleo_1 guarida_recuerdos_1
guarida_recuerdos_2 diamond_puerta_1 diamond_mercado_1 diamond_mercado_2 instituto_1 instituto_2 instituto_padre_1 mar_resplandeciente_1
mar_resplandeciente_3 sanguinario_1 crater_atom_1 necrofagos_fo4_1 necrofagos_fo4_2 esqueletos_fo4_1 tunel_fo4_1 industrial_fo4_2 terminal_fo4_1
boston_vuelo_1 bunker_hill_1 bunker_hill_2 saqueadores_1 lago_fo4_1""".split())


CAJA = {"sanguinario_1": (.70, .10), "necrofagos_fo4_2": (.70, .10), "saqueadores_1": (.64, .07), "mar_resplandeciente_2": None}   # (tamaño, y): nombres en ruso ARRIBA
VERDE = {"deacon_1", "deacon_disfraz_1", "industrial_fo4_2", "esqueletos_fo4_1", "tunel_fo4_1"}          # luz del Pip-Boy: se baja el verde chillón
OSCURO = {"qwi6Bv6WhIg", "EjZ6JZh0cAw", "X4d9Z6Xm0m0", "metro_viaje_1", "metro_vagon_1", "metro_vagon_2", "metro_estacion_1", "metro_estacion_2", "metro_anden_2", "metro_salida_adams", "nv_dm_boveda_1", "nv_dm_boveda_2", "gnr_estudio_2", "nv_goodsprings_cine_1"}


# YouTube 28-dic: id → (tamaño, y, x) para dejar fuera subtítulos, nombre y HUD del juego. TRAMO[(id, desde, hasta)] gana a ZOOM; una 4.ª cifra = alto (videos 4:3)
ZOOM = {"rIzaGBFA0o8": (.64, .04, .13), "UJW4fqvpTbE": (.62, .04, .14), "7uTKeK0XnRc": (.70, .02, .15), "B00dy2uy_a8": (.64, .04, .14),
        "d10gMWTwGI4": (.62, .04, .14), "VqqgtQR6AtU": (.62, .02, .16), "dUb9tpcOWrA": (.66, .04, .15), "utsJ5YYIiKI": (.66, .04, .15),
        "qwi6Bv6WhIg": (.66, .04, .17), "EjZ6JZh0cAw": (.60, .04, .20), "s29GiGj3P48": (.78, .02, .10), "f7epxfdkvPk": (.62, .05, .16),
        "RmlBL6xd438": (.66, .04, .12), "X4d9Z6Xm0m0": (.80, .05, .10), "Cs7F9iJLTcg": (.66, .02, .18), "TRpipZWeOrI": (.76, .0, .12),
        "JeasQhmirn0": (.44, .0, .27), "ouYsDgA8vKo": (.44, .0, .27), "TZmVzpePdyc": (.70, .0, .15), "lF5Ul7fQN2s": (.84, .02, .08),
        "WlxO7u3QBG0": (.88, .0, .06), "TT9DmP4IZUA": (.84, .02, .08), "ZTPZT3ocgK0": (.76, .0, .12), "4Ep2kJHSuYk": (.76, .0, .12),
        "e1YZ6UHR6Zg": (.70, .0, .28), "xd5pAsB6d2M": (.42, .02, .305), "V_CoZ8IzKpI": (.72, .0, .28), "qB07u4zJ5BU": (.72, .0, .24),
        "HMXdux5jRo8": (.72, .0, .14), "6-UUTGamYp8": (.58, .02, .21, .435), "RaJ9RI1xDDU": (.58, .02, .21, .435), "MwsQ0rp31oA": (.58, .02, .205, .435),
        "hHfu5ZPvMBI": (.78, .04, .11), "Y-3w3D_Os-c": (.60, .03, .12), "zFUF0gYs2-A": (.70, .06, .15), "1hVLOzic9Vo": (.62, .03, .19), "UGVSbV0fJzk": (.74, .02, .13), "OAru_uY8noo": (.64, .02, .10), "9fhwbWyPd0o": (.60, .03, .27), "mk1HQNvYG5c": (.70, .0, .15), "threedog_1": (.62, .02, .20), "megaton_bomba_3": (.72, .0, .14), "megaton_pueblo_1": (.72, .06, .16),
        "nv_strip_e3_1": (.74, .02, .13), "nv_strip_e3_2": (.74, .02, .13), "nv_strip_6": (.70, .06, .15), "nv_mojave_e3_1": (.70, .08, .15), "nv_mojave_e3_2": (.74, .02, .13), "nv_mojave_e3_3": (.76, .02, .12),
        "yermo_fo3_1": (.76, .0, .12), "yermo_fo3_2": (.76, .0, .12), "yermo_fo3_3": (.76, .0, .12), "diamond_mercado_1": (.80, .02, .20),
        "77R5p2jOKkU": (.74, .0, .13), "MP_0xf2nJ5Q@0-600": (.76, .04, .06), "-EUgb1u81nQ": (.60, .16, .30), "diamond_puerta_2": (.64, .0, .18), "epOrYksZ8ao": (.62, .12, .15), "xCjOuDI03jE": (.60, .0, .20), "cpIFjRJU73g": (.66, .04, .15), "AgzFESlmEDY": (.70, .12, .12), "x3xLocKhi9w": (1, .06, .0, .76), "QTQ2BwChL4w": (.62, .02, .30), "aLGPsDAhQXA": (.78, .0, .11)}
TRAMO = {("TRpipZWeOrI", 64, 74): (.60, .13, .12), ("epOrYksZ8ao", 205, 220): (.62, .16, .15), ("X4d9Z6Xm0m0", 565, 567.5): (.60, .04, .12), ("ZTPZT3ocgK0", 416, 424): (.60, .0, .02), ("megaton_explosion_1", 16, 25): (.60, .16, .385), ("1hVLOzic9Vo", 7, 10.2): (.36, .17, .0), ("1hVLOzic9Vo", 12, 15.5): (.36, .14, .12), ("cpIFjRJU73g", 336, 354): (.56, .03, .29), ("s29GiGj3P48", 0, 69): (.72, .02, .13), ("OAru_uY8noo", 165, 210): (.60, .0, .10), ("EjZ6JZh0cAw", 53, 61): (.60, .14, .24), ("e1YZ6UHR6Zg", 494, 502): (.60, .0, .22), ("TRpipZWeOrI", 80, 95): (.66, .0, .18), ("X4d9Z6Xm0m0", 24, 45): (.68, .06, .14),
         ("e1YZ6UHR6Zg", 484, 572): (.66, .02, .10), ("HMXdux5jRo8", 460, 1070): (.60, .05, .02), ("lF5Ul7fQN2s", 390, 408): (.66, .17, .12), ("TT9DmP4IZUA", 291, 302.5): (.60, .02, .22),
         ("X4d9Z6Xm0m0", 188, 205): (.72, .08, .10), ("mk1HQNvYG5c", 0, 35): (.92, .0, .04), ("mk1HQNvYG5c", 83, 101): (.60, .02, .14), ("euoHJqgEGjM", 0, 14): (.70, .0, .14, .70), ("6-UUTGamYp8", 198, 204.9): (.44, .04, .28, .33),
         ("hHfu5ZPvMBI", 38, 91): (.62, .04, .20), ("hHfu5ZPvMBI", 188, 226.5): (.62, .04, .20), ("hHfu5ZPvMBI", 116, 122): (.70, .02, .15), ("hHfu5ZPvMBI", 128, 134): (.62, .04, .20),
         ("Y-3w3D_Os-c", 157, 204): (.74, .04, .13), ("Y-3w3D_Os-c", 222, 238): (.74, .04, .13), ("RaJ9RI1xDDU", 0, 11.5): (1, .0, .0, .75), ("RaJ9RI1xDDU", 196.8, 200): (1, .0, .0, .75), ("MwsQ0rp31oA", 0, 2): (1, .0, .0, .75),
         ("QTQ2BwChL4w", 8, 13.5): (.60, .10, .16), ("QTQ2BwChL4w", 840, 895): (.80, .04, .10), ("aLGPsDAhQXA", 126, 134): (.60, .18, .40),
         ("VqqgtQR6AtU", 326, 345): (.60, .0, .38), ("d10gMWTwGI4", 66.5, 100): (.62, .06, .18), ("d10gMWTwGI4", 224, 239): (.62, .06, .18)}


def FIL(a, t=0):
    n = a[3:] if a.startswith("ia_") else a; z = ""
    c = next((v for (m, x, y), v in TRAMO.items() if m == n and x <= t < y), ZOOM.get(n))
    if c:
        k, y, x, kh = (*c, c[0])[:4]; z = f"crop=iw*{k}:ih*{kh}:iw*{x}:ih*{y},"
    elif n in RUSO:
        k, y = CAJA.get(n) or (.70, .01)
        z = f"crop=iw*{k}:ih*{k}:iw*{(1 - k) / 2:.3f}:ih*{y},"
    z += "scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080"
    if n in VERDE: z += ",eq=saturation=0.5"
    if n in OSCURO: z += ",eq=gamma=1.35:contrast=1.05"
    if n in ("UJW4fqvpTbE", "QTQ2BwChL4w"): z += ",eq=gamma=1.6"
    if n in ("7uTKeK0XnRc", "B00dy2uy_a8") or n == "Y-3w3D_Os-c" and not 130 <= t < 145 or n == "hHfu5ZPvMBI" and 38 <= t < 91: z += ",eq=gamma=1.3"   # muy oscuros
    if n in ("EjZ6JZh0cAw", "qwi6Bv6WhIg") and not (n[0] == "E" and 53 <= t < 61): z += ",eq=gamma=1.35:contrast=1.12"   # Lanius
    return z


BEATS = json.load(open("beats.json", encoding="utf-8")) if os.path.exists("beats.json") else []; NB = {int(b["id"][-3:]): b for b in BEATS}
META = json.load(open("bodega/_meta.json", encoding="utf-8"))
if os.path.exists("bodega/_meta_banco.json"): META.update(json.load(open("bodega/_meta_banco.json", encoding="utf-8")))   # los ia_* del banco
os.makedirs("medios", exist_ok=True)
FU = json.load(open("fuentes.json", encoding="utf-8")) if os.path.exists("fuentes.json") else {}


def _ini(n):   # segundo del video original en que empieza el tramo id@ini-fin
    if "@" not in n: return 0.0
    s = 0.0
    for p in n.split("@")[1].split("-")[0].split(":"): s = s * 60 + float(p)
    return s


def corta(k):
    b = NB[k]; dur = b["t1"] - b["t0"] + 0.4; c = CORTES[k]
    tr = [(c[0], c[1], dur)] if isinstance(c[0], str) else [(a, s, (d if i < len(c) - 1 else dur - sum(x[2] for x in c[:-1]))) for i, (a, s, d) in enumerate(c)]
    dst = f"medios/scene-{k:03d}.mp4"; firma = json.dumps([list(t[:2]) + [round(t[2], 2), FIL(t[0], t[1])] for t in tr])
    if os.path.exists(dst) and FU.get(b["id"], {}).get("_corte") == firma and not sys.argv[1:]: return
    ent, fil = [], []
    for i, (a, s, d) in enumerate(tr):
        ent += ["-ss", f"{s:.2f}", "-t", f"{d:.2f}", "-i", f"bodega/{a}.mp4"]
        fil.append(f"[{i}:v]{FIL(a, s)},fps=30,setsar=1[v{i}]")
    fil.append("".join(f"[v{i}]" for i in range(len(tr))) + f"concat=n={len(tr)}:v=1:a=0[v]")
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-threads", "4", *ent, "-filter_complex", ";".join(fil), "-map", "[v]", "-an",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", dst], capture_output=True, text=True)
    if r.returncode: print("MAL", k, r.stderr[-200:]); return
    a, s, _ = tr[0]; m = META.get(a, {})
    FU[b["id"]] = {"video": a.split("@")[0], "desde": round(_ini(a) + s, 1), "titulo": m.get("titulo", ""), "canal": m.get("canal", ""), "q": "a mano (bodega)", "_corte": firma}


def hoja():
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 15); ks = [k for k in sorted(NB) if os.path.exists(f"medios/scene-{k:03d}.mp4")]
    for n in range(0, len(ks), 12):
        H = Image.new("RGB", (1320, 12 * 206)); d = ImageDraw.Draw(H)
        for r, k in enumerate(ks[n:n + 12]):
            b = NB[k]; L = b["t1"] - b["t0"]
            d.text((4, r * 206 + 2), f"{k} · {b['t0']:.0f}-{b['t1']:.0f}s · {b['texto'][:150]}", font=f, fill="yellow")
            for c in range(4):
                p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{L * (c + .5) / 4:.2f}", "-i", f"medios/scene-{k:03d}.mp4", "-frames:v", "1", "-vf", "scale=328:184", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
                if len(p) == 328 * 184 * 3: H.paste(Image.frombytes("RGB", (328, 184), p), (c * 330, r * 206 + 20))
        H.save(f"previews/clips_{n // 12 + 1}.jpg", quality=86); print("hoja", n // 12 + 1)


if __name__ != "__main__": pass
elif sys.argv[1:2] == ["hoja"]: hoja()
else:
    ks = [int(a) for a in sys.argv[1:]] or sorted(CORTES)
    with ThreadPoolExecutor(3) as ex: list(ex.map(corta, ks))
    json.dump(FU, open("fuentes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("cortados", len(ks), "· sin corte:", [k for k in NB if k not in CORTES])
