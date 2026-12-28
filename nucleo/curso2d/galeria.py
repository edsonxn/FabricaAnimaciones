# -*- coding: utf-8 -*-
"""Copias ligeras de los ejemplos para la página del curso (D:/CursoFabrica/web). 27-dic-2026, Ajolote.
  python nucleo/curso2d/galeria.py            todas las piezas con MASTER
  python nucleo/curso2d/galeria.py kurz …     solo esas
Por pieza: video/<n>.mp4 (720p), <n>.jpg (póster), <n>.vtt y ej/<n>_<k>.webp (una por escena).
Deja web/video/ejemplos.json con las cifras REALES (duración, escenas, frases, efectos, tamaño): la página se arma con eso."""
import importlib.util, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
FF = r"C:\ffmpeg\bin\ffmpeg.exe"; R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); WEB = "D:/CursoFabrica/web"
# nombre: (pieza, segundo del póster, [(inicio, segundo de la miniatura, letrero)…] = una por ESCENA real)
G = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "galeria.json"), encoding="utf-8"))


def ff(*a): subprocess.run([FF, "-y", "-v", "error", *map(str, a)], check=True)


def hms(s): return f"{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{s % 60:06.3f}"


def vtt(T, sal):
    """Subtítulos por trozos de hasta ~42 letras por línea, 2 líneas, cortados en las palabras reales."""
    out = ["WEBVTT", ""]
    for e in T["escenas"]:
        for f in e["frases"]:
            P = f.get("words") or []; txt = f["texto"].split()
            t0, t1 = f["t0"], f["t1"]; trozos, act = [], []
            for w in txt:
                act.append(w)
                L = len(" ".join(act))
                if (L > 34 and re.search(r"[.,:;?!»]$", w)) or L > 66: trozos.append(act); act = []
            if act:
                if trozos and len(" ".join(act)) < 14: trozos[-1] += act
                else: trozos.append(act)
            n = len(txt); k = 0; ini = t0
            for i, z in enumerate(trozos):
                k += len(z)
                if i == len(trozos) - 1: fin = t1
                elif len(P) == n: fin = P[k]["s"] - .03
                else: fin = t0 + (t1 - t0) * len(" ".join(txt[:k])) / len(" ".join(txt))
                out += [f"{hms(ini)} --> {hms(fin)}", " ".join(z), ""]; ini = fin + .01
    open(sal, "w", encoding="utf-8").write("\n".join(out))


def efectos(v):
    r = subprocess.run([sys.executable, "-X", "utf8", os.path.join(R, "nucleo", "curso2d", "suena.py"), v, "--cuenta"], capture_output=True, text=True, encoding="utf-8", cwd=R)
    m = re.search(r"(\d+) efectos", r.stdout)
    if not m: raise SystemExit(v + ": no pude contar efectos\n" + r.stdout[-300:] + r.stderr[-600:])
    return int(m.group(1))


def pieza(n):
    d = G[n]; v = d["pieza"]; m = f"{R}/videos/{v}/salida/{v}_MASTER.mp4"
    if not os.path.exists(m): print("falta MASTER de", v); return None
    T = json.load(open(f"{R}/videos/{v}/timeline.json", encoding="utf-8")); s = f"{WEB}/video/{n}"
    ff("-i", m, "-vf", "scale=1280:-2:flags=lanczos", "-c:v", "libx264", "-preset", "slow", "-crf", d.get("crf", 25), "-maxrate", "2600k", "-bufsize", "5200k", "-pix_fmt", "yuv420p", "-threads", 3, "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", s + ".mp4")
    ff("-ss", d["poster"], "-i", m, "-frames:v", 1, "-vf", "scale=1280:-2:flags=lanczos", "-q:v", 4, s + ".jpg"); ff("-i", s + ".jpg", "-vf", "scale=320:-2:flags=lanczos", "-quality", 78, s + "_mini.webp")
    os.makedirs(WEB + "/img/ej", exist_ok=True)
    for k, (_, t, _l) in enumerate(d["escenas"]): ff("-ss", t, "-i", m, "-frames:v", 1, "-vf", "scale=400:-2:flags=lanczos", "-quality", 74, f"{WEB}/img/ej/{n}_{k}.webp")
    vtt(T, s + ".vtt")
    return n, dict(titulo=T["titulo"].replace("AZUL", "azul"), corto=d["corto"], dura=round(T["total"], 2), escenas=len(d["escenas"]), frases=sum(len(e["frases"]) for e in T["escenas"]), efectos=efectos(v), mb=round(os.path.getsize(s + ".mp4") / 1e6, 1), tira=[[a, c] for a, _, c in d["escenas"]])


if __name__ == "__main__":
    q = sys.argv[1:] or list(G); f = WEB + "/video/ejemplos.json"; D = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else {}
    with ThreadPoolExecutor(3) as ex: D.update(x for x in ex.map(pieza, q) if x)
    D = {k: D[k] for k in G if k in D}; json.dump(D, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    p = WEB + "/index.html"; h = open(p, encoding="utf-8").read(); a, b = h.index("/*EJ*/"), h.index("/*FIN*/")   # cifras dentro de la página: sin peticiones de más
    open(p, "w", encoding="utf-8").write(h[:a] + "/*EJ*/const EJ=" + json.dumps(D, ensure_ascii=False, separators=(",", ":")) + ";" + h[b:])
    for k, x in D.items(): print(f"{k:9} {x['dura']:6.1f} s  {x['escenas']} escenas  {x['frases']} frases  {x['efectos']} efectos  {x['mb']} MB")
