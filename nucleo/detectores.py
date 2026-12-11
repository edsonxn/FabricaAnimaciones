"""Detectores baratos (sin tokens, solo ffmpeg en CPU): NEGRO, IMAGEN CONGELADA y BARRAS NEGRAS.

4-dic-2026 (RGC §R52): reemplazan a las revisiones multiagente en lo que más re-renders costó (Villanos: banda negra de
310 px y 3 s congelados; Mojave: barras en 47 clips). Solo AVISAN; mirar el cuadro antes de cambiar nada.

  python nucleo/detectores.py <video>            clips de medios/ (lo llama `fab.py <v> chequeo`); caché en previews/detectores.json
  python nucleo/detectores.py <video> --master   el MASTER de salida/ (lo llama `fab.py <v> verificar` al terminar)
  opciones: -j N (procesos ffmpeg a la vez, 4 por defecto)
"""
import concurrent.futures as cf
import glob
import json
import os
import re
import shutil
import subprocess
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FFMPEG = shutil.which("ffmpeg") or r"C:\ffmpeg\bin\ffmpeg.exe"
NEGRO_MIN = .3        # s de negro seguido que cuenta
CONGELADO_MIN = 1.5   # s de imagen quieta que cuenta
BARRA_MIN = .08       # franjas PAREJAS (arriba ≈ abajo o izq. ≈ der.) que suman esta fracción = letterbox / pillarbox
BANDA_MIN = .20       # una sola banda negra de este tamaño (clip mal puesto; Villanos 3-dic: 310 px arriba)
CONGELADO_CLIP = 2.5  # en clips sueltos, un plano quieto corto puede ser a propósito
VERSION = 2           # cambia si cambia lo que se guarda en la caché
MUESTRAS_SEG = 2      # cuadros por segundo para buscar barras


def _ffmpeg(ruta, fps_barras):
    vf = (f"[0:v]scale=320:-2,split=2[a][b];[a]blackdetect=d={NEGRO_MIN}:pix_th=0.10,freezedetect=n=-60dB:d={CONGELADO_MIN}[o1];"
          f"[b]fps={fps_barras},cropdetect=limit=24:round=2:reset=1,metadata=print[o2]")
    # metadata=print deja en el log (stderr) pts_time + lavfi.cropdetect.* de cada muestra
    p = subprocess.run([FFMPEG, "-hide_banner", "-nostats", "-i", ruta, "-filter_complex", vf,
                        "-map", "[o1]", "-f", "null", "-", "-map", "[o2]", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.stdout + "\n" + p.stderr


def analizar(ruta, fps_barras=MUESTRAS_SEG):
    txt = _ffmpeg(ruta, fps_barras)
    negros = [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", txt)]
    fz_ini = [float(x) for x in re.findall(r"lavfi\.freezedetect\.freeze_start: ([\d.]+)", txt)]
    fz_dur = [float(x) for x in re.findall(r"lavfi\.freezedetect\.freeze_duration: ([\d.]+)", txt)]
    congelados = [(a, a + d) for a, d in zip(fz_ini, fz_dur)]
    # sin fin (congelado hasta el final del archivo): queda solo el inicio
    congelados += [(a, None) for a in fz_ini[len(fz_dur):]]
    tam = re.search(r"Stream.*Video.*?(\d{2,5})x(\d{2,5})", txt)
    W, H = 320, int(320 * int(tam.group(2)) / int(tam.group(1))) if tam else 180
    muestras = []   # (t, arriba, abajo, izq, der) en fracción del cuadro, del log de cropdetect: «x1:0 x2:319 y1:22 y2:157 … t:1.0»
    for x1, x2, y1, y2, t in re.findall(r"Parsed_cropdetect.*? x1:(\d+) x2:(\d+) y1:(\d+) y2:(\d+) .*? t:([\d.]+)", txt):
        x1, x2, y1, y2 = int(x1), int(x2), int(y1), int(y2)
        muestras.append((float(t), y1 / H, max(0, H - 1 - y2) / H, x1 / W, max(0, W - 1 - x2) / W))
    return {"negros": negros, "congelados": congelados, "barras": muestras}


def franjas(m):
    """Fracción de franjas parejas (letterbox/pillarbox) de una muestra; 0 si no las hay."""
    _, a, b, i, d = m
    lb = a + b if a >= .03 and b >= .03 and abs(a - b) <= .025 else 0
    pb = i + d if i >= .03 and d >= .03 and abs(i - d) <= .025 else 0
    return max(lb, pb)


def mala(m):
    """Fracción mala de una muestra del MASTER: franjas parejas o una banda grande sola."""
    f = franjas(m)
    banda = max(m[1:])
    return max(f if f >= BARRA_MIN else 0, banda if banda >= BANDA_MIN else 0)


def _tramos(muestras, min_s):
    """Une muestras seguidas malas y del MISMO tamaño (±2 %) en tramos de al menos min_s segundos: una franja o banda
    de verdad no cambia de tamaño; una escena oscura sí."""
    out, ini, ult, ref, peor = [], None, None, 0, 0
    paso = 1 / MUESTRAS_SEG + .01
    for t, f in [(m[0], mala(m)) for m in muestras] + [(1e9, 0)]:
        sigue = ini is not None and f > 0 and t - ult <= paso * 1.5 and abs(f - ref) <= .02
        if sigue:
            ult, peor = t, max(peor, f)
            continue
        if ini is not None and ult - ini + 1 / MUESTRAS_SEG >= min_s:
            out.append((ini, ult, peor))
        ini, ult, ref, peor = (t, t, f, f) if f > 0 else (None, None, 0, 0)
    return out


def clips(carpeta, j=4):
    archivos = sorted(glob.glob(os.path.join(carpeta, "medios", "scene-*.mp4")) +
                      glob.glob(os.path.join(carpeta, "medios", "extra_*.mp4")))
    if not archivos:
        return None
    cache_p = os.path.join(carpeta, "previews", "detectores.json")
    cache = json.load(open(cache_p, encoding="utf-8")) if os.path.exists(cache_p) else {}
    firma = lambda f: f"{os.path.getsize(f)}:{int(os.path.getmtime(f))}"
    faltan = [f for f in archivos if cache.get(os.path.basename(f), {}).get("firma") != f"{VERSION}:{firma(f)}"]
    if faltan:
        print(f"  analizando {len(faltan)} clip(s) con ffmpeg ({j} a la vez) …", flush=True)
        with cf.ThreadPoolExecutor(j) as ex:
            for f, r in zip(faltan, ex.map(analizar, faltan)):
                cache[os.path.basename(f)] = {"firma": f"{VERSION}:{firma(f)}", **r}
        os.makedirs(os.path.dirname(cache_p), exist_ok=True)
        json.dump(cache, open(cache_p, "w", encoding="utf-8"))
    recortados = _recortados(carpeta)
    avisos = []
    for f in archivos:
        k = os.path.basename(f)
        r = cache[k]
        fr = [franjas(m) for m in r["barras"]]
        con = [x for x in fr if x >= BARRA_MIN]
        # franja de cine = parejas en casi todo el clip y del mismo tamaño (las escenas oscuras dan franjas que cambian)
        if fr and len(con) >= .8 * len(fr) and max(con) - min(con) <= .04 and k[:-4] not in recortados:
            avisos.append((f"{k}: FRANJAS de cine en {len(con)}/{len(fr)} muestras ({min(con):.0%} del cuadro) → recorte_por o otra fuente",
                           f, 1.0, f"{k[:-4]} franjas"))
        for a, b in r["negros"]:
            avisos.append((f"{k}: NEGRO {a:.1f}-{b:.1f} s", f, max(0, a - .4), f"{k[:-4]} antes del negro {a:.1f}"))
        for a, b in r["congelados"]:
            if b is None or b - a >= CONGELADO_CLIP:
                avisos.append((f"{k}: CONGELADO desde {a:.1f} s" + (f" hasta {b:.1f} s" if b else " hasta el final"),
                               f, a + .5, f"{k[:-4]} congelado {a:.1f}"))
    return avisos


def _recortados(carpeta):
    """Clips que ya llevan recorte (recorte_por en guion.py o _recorte.json): sus franjas ya no se ven."""
    ids = set()
    g = os.path.join(carpeta, "guion.py")
    if os.path.exists(g):
        for bloque in re.findall(r"recorte_por\s*=\s*\{([^}]*)\}", open(g, encoding="utf-8").read()):
            ids |= set(re.findall(r"['\"](scene-\d+|extra_\w+)['\"]", bloque))
    j = os.path.join(carpeta, "_recorte.json")
    if os.path.exists(j):
        try:
            ids |= set(json.load(open(j, encoding="utf-8")))
        except Exception:
            pass
    return ids


def master(carpeta):
    ms = sorted(glob.glob(os.path.join(carpeta, "salida", "*_MASTER.mp4")), key=os.path.getmtime)
    if not ms:
        print("  (no hay salida/*_MASTER.mp4)")
        return None
    print(f"  analizando {os.path.basename(ms[-1])} con ffmpeg (CPU, unos minutos) …", flush=True)
    m = ms[-1]
    r = analizar(m)
    avisos = [(f"NEGRO {a:.2f}-{b:.2f} s ({b - a:.2f} s)", m, (a + b) / 2, f"negro {a:.1f}") for a, b in r["negros"]]
    avisos += [(f"CONGELADO {a:.2f}" + (f"-{b:.2f} s ({b - a:.1f} s)" if b else " s hasta el final"), m, a + .5, f"congelado {a:.1f}")
               for a, b in r["congelados"] if b is None or b - a >= CONGELADO_CLIP]   # < 2,5 s suele ser una tarjeta fija a propósito
    avisos += [(f"BARRAS/BANDA negra {a:.1f}-{b:.1f} s (hasta {f:.0%} del cuadro)", m, (a + b) / 2, f"franja {a:.1f}-{b:.1f}")
               for a, b, f in _tramos(r["barras"], 2.0)]
    return avisos


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    args = [a for a in sys.argv[1:]]
    j = 4
    if "-j" in args:
        i = args.index("-j"); j = int(args[i + 1]); del args[i:i + 2]
    es_master = "--master" in args
    args = [a for a in args if a != "--master"]
    informe(os.path.join(RAIZ, "videos", args[0]) if args else os.getcwd(), es_master, j)


def hoja(destino, cuadros):
    """cuadros = [(ruta_video, segundo, rótulo)] → una hoja JPG de 320 px por cuadro, 4 por fila, con el rótulo encima."""
    import tempfile
    from PIL import Image, ImageDraw
    if not cuadros:
        return None
    ims = []
    with tempfile.TemporaryDirectory() as tmp:
        for n, (ruta, t, rot) in enumerate(cuadros[:24]):
            out = os.path.join(tmp, f"{n}.jpg")
            subprocess.run([FFMPEG, "-v", "error", "-y", "-ss", f"{max(0, t):.2f}", "-i", ruta, "-frames:v", "1",
                            "-vf", "scale=320:-2", out], capture_output=True)
            im = Image.open(out).convert("RGB") if os.path.exists(out) else Image.new("RGB", (320, 180), "gray")
            ImageDraw.Draw(im).rectangle([0, 0, 320, 14], fill="white")
            ImageDraw.Draw(im).text((3, 1), rot[:52], fill="black")
            ims.append(im.copy())
    cols = min(4, len(ims)); filas = (len(ims) + cols - 1) // cols; h = max(i.height for i in ims)
    o = Image.new("RGB", (cols * 330, filas * (h + 10)), "white")
    for n, im in enumerate(ims):
        o.paste(im, ((n % cols) * 330, (n // cols) * (h + 10)))
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    o.save(destino, quality=82)
    return destino


def informe(carpeta, es_master=False, j=4):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    print("\n== 7. NEGROS, CONGELADOS Y BARRAS " + ("EN EL MASTER ==" if es_master else "EN LOS CLIPS (ffmpeg) =="))
    avisos = master(carpeta) if es_master else clips(carpeta, j)
    if avisos is None:
        return
    if not avisos:
        print("  OK sin negros ≥ %.1f s, congelados ni franjas" % NEGRO_MIN)
        return
    for a in avisos:
        print("  ⚠ " + a[0])
    h = hoja(os.path.join(carpeta, "previews", "detectores_master.jpg" if es_master else "detectores_clips.jpg"),
             [(ruta, t, rot) for _, ruta, t, rot in avisos])
    if h:
        print(f"  → hoja con un cuadro por aviso: {os.path.relpath(h, RAIZ)} (mírala: una imagen basta para decidir)")
    print("  ⚠ Mirar el cuadro antes de decidir: un fundido a negro buscado, una pausa o un plano quieto a propósito valen. "
          + ("Arreglar con `fab.py <v> video --rehacer a-b` (en secuencia lo hace `nucleo/rehacer_tramos.py <v> a-b`: solo ese tramo"
                " desde el MASTER) dentro de turno.py, y luego `final`." if es_master
             else "Clip malo → `bajar N --rehacer` (otro tramo u otra fuente) o recorte_por; así no se re-renderiza después."))


if __name__ == "__main__":
    main()
