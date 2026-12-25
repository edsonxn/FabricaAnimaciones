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
OSCURO = {"metro_viaje_1", "metro_vagon_1", "metro_vagon_2", "metro_estacion_1", "metro_estacion_2", "metro_anden_2", "metro_salida_adams", "nv_dm_boveda_1", "nv_dm_boveda_2", "gnr_estudio_2", "nv_goodsprings_cine_1"}


# YouTube 24-dic: (tamaño, y, x) — iglesia: fuera la cámara del jugador (abajo a la derecha); Rockopolis: fuera barras y HUD en polaco
ZOOM = {"saqueadores_1": (.56, .115, .09), "fakFWfaFkx0": (.78, .05, .015), "R2CVHCSn2ik": (.76, .035, .10), "xmrShjp57rM": (.80, .02, .02), "cvKpgDQ-6bk": (.80, .06, .05), "_Wi7ns5botw": (.80, .08, .08),
        "_mdvSD8pMPI": (.96, .02, .02)}
TRAMO = {("saqueadores_1", 0, 5.9): (.64, .07, .18), ("_mdvSD8pMPI", 536, 570): (.62, .10, .25), ("_Wi7ns5botw", 100, 195): (.60, .12, .215), ("_mdvSD8pMPI", 72, 700): (.80, .02, .10), ("cvKpgDQ-6bk", 237, 275): (.56, .12, .22)}   # terminal de cerca; mira telescópica


def FIL(a, t=0):
    n = a[3:] if a.startswith("ia_") else a; z = ""
    c = next((v for (m, x, y), v in TRAMO.items() if m == n and x <= t < y), ZOOM.get(n))
    if c:
        k, y, x = c; z = f"crop=iw*{k}:ih*{k}:iw*{x}:ih*{y},"
    elif n in RUSO:
        k, y = CAJA.get(n) or (.70, .01)
        z = f"crop=iw*{k}:ih*{k}:iw*{(1 - k) / 2:.3f}:ih*{y},"
    z += "scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080"
    if n in VERDE: z += ",eq=saturation=0.5"
    if n in OSCURO: z += ",eq=gamma=1.35:contrast=1.05"
    if n in ("cvKpgDQ-6bk", "R2CVHCSn2ik", "_Wi7ns5botw"): z += ",eq=gamma=1.25"
    return z


BEATS = json.load(open("beats.json", encoding="utf-8")) if os.path.exists("beats.json") else []; NB = {int(b["id"][-3:]): b for b in BEATS}
META = json.load(open("bodega/_meta.json", encoding="utf-8"))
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
    dst = f"medios/scene-{k:03d}.mp4"; firma = json.dumps([list(t[:2]) + [round(t[2], 2)] for t in tr])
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
