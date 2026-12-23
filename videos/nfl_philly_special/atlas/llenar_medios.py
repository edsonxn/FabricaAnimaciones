"""Llena medios/scene-NNN.mp4 (1920x1080, 30 fps) para los 127 beats de nfl_philly_special.
Snap Theory no usa metraje: cada beat sale del 3D.
  - beat dentro de una toma (atlas/tomas/_lista.json) -> su tramo de atlas/render/<T>.mp4
  - beat en un hueco de MG -> tramo de B-roll (atlas/render/broll/brNN*.mp4) según HUECOS, sin repetir segundos.
Uso:  python atlas/llenar_medios.py [--solo-tomas] [--seco]
"""
import json, os, subprocess, sys

AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(AQUI)
SECO = "--seco" in sys.argv
SOLO_TOMAS = "--solo-tomas" in sys.argv

beats = json.load(open("beats.json", encoding="utf-8"))
beats = beats if isinstance(beats, list) else beats["beats"]
tomas = json.load(open("atlas/tomas/_lista.json", encoding="utf-8"))

# huecos de MG (segundos globales) -> B-roll que cuenta algo en ese tramo
HUECOS = [
    ((42.0, 42.7), ["br07"]),                               # cola de la frase tras la T1
    ((468.0, 471.9), ["br06"]),                             # «And failed. Same game»: la banda de NE, tras la T5
    ((69.5, 79.2), ["br07", "br02"]),                     # habla del 15-12 (2:04): sin el tablero 3D de 0:38 4TH & GOAL
    ((42.5, 79.2), ["br02", "br04", "br07"]),
    ((88.0, 96.0), ["br03"]),
    ((96.0, 109.0), ["br01"]),              # 4.ª y gol, 38 s: marcador, línea de gol
    ((109.0, 133.0), ["br05"]),                             # Pederson + «Philly Philly?» (121-129): SIEMPRE la banda de PHI, nunca la de NE
    ((133.0, 150.0), ["br15"]),                             # el huddle: Foles canta «Philly Special» y Torrey Smith no lo oye
    ((79.2, 150.0), ["br05", "br06", "br04", "br01"]),   # T6 (79,2-88,4) tapa su parte si existe
    ((409.0, 444.0), ["br12", "br07", "br11"]),
    ((502.5, 507.5), ["br14"]),                             # strip-sack de Graham (la voz lo dice a 502,8)
    ((507.5, 514.4), ["br10"]),                             # «Philadelphia won 41-33»: el marcador final
    ((531.0, 543.5), ["br13"]),                             # la estatua (la voz la nombra al final de scene-114)
    ((603.0, 999.0), ["br03"]),                             # «waiting for fourth and goal»: la línea de gol
    ((567.5, 603.0), ["br12", "br07", "br06", "br01"]),   # cierre: por qué funcionó (pizarra, línea)
    ((514.4, 567.5), ["br10", "br09", "br02", "br11"]),     # después de ganar: marcador final sí
    ((468.6, 999.0), ["br09", "br08", "br11", "br02"]),     # ANTES del 41-33: sin br10 (marcador FINAL adelantado)
]
DIR_BR = "atlas/broll"
TOPE = {k: 14.0 for k in ("br04", "br05", "br06", "br07")} if "--tope14" in sys.argv else {}


def dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                       capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


def br_ruta(k):
    if not os.path.isdir(DIR_BR):
        return None
    for f in sorted(os.listdir(DIR_BR)):
        if f.startswith(k) and f.endswith(".mp4"):
            return os.path.join(DIR_BR, f)
    return None


def cortar(src, desde, largo, dst):
    if SECO:
        return
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{desde:.3f}", "-i", src, "-t", f"{largo:.3f}", "-an",
                    "-vf", "scale=1920:1080:flags=lanczos,fps=30,setsar=1,tpad=stop_mode=clone:stop_duration=3", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "18", "-pix_fmt", "yuv420p", dst], check=True)


def unir(partes, dst):
    """23-dic: el beat que la toma no cubre entero = [toma][B-roll] (o al revés) con corte seco; antes se repetía la toma por debajo."""
    if SECO:
        return
    tmp = []
    for i, (src, desde, largo) in enumerate(partes):
        tmp.append(f"{dst}.p{i}.mp4"); cortar(src, desde, largo, tmp[-1])
    con = "".join(f"[{i}:v]" for i in range(len(tmp))) + f"concat=n={len(tmp)}:v=1:a=0"
    subprocess.run(["ffmpeg", "-y", "-v", "error"] + sum((["-i", p] for p in tmp), []) + ["-filter_complex", con, "-c:v", "libx264", "-preset",
                    "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", dst], check=True)
    for p in tmp:
        os.remove(p)


def de_hueco(t, L):
    """(k, src, desde) del B-roll que toca en el segundo t, y avanza su cursor."""
    lista = next(l for (h0, h1), l in HUECOS if h0 - .01 <= t < h1)
    k = lista[0]; src = br_ruta(k); c = usado.get(k, 0.0); usado[k] = c + L
    return k, src, c


FUN = .4                                   # lo que dura el fundido de entrada/salida de la capa de tomas (efectos.py)
orden_src = []                             # (beat, primera fuente, última fuente): uniones sin empuje
os.makedirs("medios", exist_ok=True)
usado = {"br14": 5.5}      # br -> segundo donde va el cursor (br14: el golpe de Graham cae a ~7,5 s → con la voz «stripped»)
largos = {}
faltan, hechos = [], 0
for b in beats:
    t0, t1 = b["t0"], b["t1"]
    L = t1 - t0
    dst = os.path.join("medios", b["id"] + ".mp4")
    # 1) toma que cubre la mayor parte del beat
    mejor = None
    for k, (de, a) in tomas.items():
        sol = min(a, t1) - max(de, t0)
        if sol > L * .5 and (mejor is None or sol > mejor[1]):
            mejor = (k, sol, de, a)
    if mejor:
        k, _, de, a = mejor
        src = f"atlas/render/{k}.mp4"
        if not os.path.exists(src):
            faltan.append((b["id"], k)); continue
        D = largos.setdefault(src, dur(src))
        otra = lambda x0, x1: any(q != k and d2 < x1 - .05 and a2 > x0 + .05 for q, (d2, a2) in tomas.items())  # noqa: E731
        fin = min(a, de + D)
        cabeza, cola = de - t0, t1 - fin
        partes, pri, ult = [], k, k
        x0, x1 = t0, t1
        if cabeza > .5 and not otra(t0, de):
            x0 = de + FUN; kb, sb, c = de_hueco(t0, x0 - t0); partes.append((sb, c, x0 - t0)); pri = kb
        if cola > .5 and not otra(fin, t1):
            x1 = fin - FUN
        partes.append((src, max(0.0, x0 - de), x1 - x0))
        if x1 < t1:
            kb, sb, c = de_hueco(x1, t1 - x1); partes.append((sb, c, t1 - x1)); ult = kb
        if len(partes) == 1:
            cortar(src, min(max(0.0, t0 - de), D - .1), L, dst)
        else:
            unir(partes, dst)
        hechos += 1; orden_src.append((b["id"], pri, ult))
        print(f"{b['id']} {t0:7.2f}-{t1:7.2f}  toma {k} @{max(0.0, t0 - de):.2f}" + ("  + " + str([(os.path.basename(p[0]), round(p[1], 2), round(p[2], 2)) for p in partes]) if len(partes) > 1 else ""))
        continue
    if SOLO_TOMAS:
        continue
    # 2) B-roll del hueco
    lista = next((l for (h0, h1), l in HUECOS if h0 - .01 <= t0 < h1), None)
    if not lista:
        faltan.append((b["id"], "sin hueco")); continue
    hecho = False
    for i in range(len(lista)):
        k = lista[(b["_i"] if "_i" in b else int(t0)) % len(lista) - i]
        src = br_ruta(k)
        if not src:
            continue
        D = min(largos.setdefault(src, dur(src)), TOPE.get(k, 1e9))
        c = usado.get(k, 0.0)
        if c + L <= D + .1:
            cortar(src, c, L, dst); usado[k] = c + L; hechos += 1; hecho = True; orden_src.append((b["id"], k, k))
            print(f"{b['id']} {t0:7.2f}-{t1:7.2f}  {k} @{c:.2f}")
            break
    if not hecho:
        faltan.append((b["id"], f"B-roll agotado/ausente {lista}"))

print(f"\nhechos {hechos}/{len(beats)}  faltan {len(faltan)}")
for f in faltan[:40]:
    print("  FALTA", f)
print("B-roll usado:", {k: round(v, 1) for k, v in usado.items()})
# Uniones sin empuje: el mismo plano que sigue, o la frase donde entra una toma (la capa ya la trae): efectos.py -> FUNDIDO
sin = [i for (_, _, u), (i, p, _) in zip(orden_src, orden_src[1:]) if u == p or p.startswith("T")]
json.dump(sin, open("atlas/continuos.json", "w", encoding="utf-8"))
print("uniones sin empuje:", len(sin), "de", len(orden_src) - 1)
