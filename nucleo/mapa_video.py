"""`python fab.py <v> mapa` — índice de UNA página del video, para no recorrer el código con grep/sed/Read (9-dic-2026).

Medido en wow_oro_60 (8-9 dic): ~65 % de lo que llenaba el hilo era releer código (efectos.py 279 veces, tomas.py 232,
guion.py 147 en 18 h). Este comando da lo mismo en ~1-3 mil tokens: escenas con su tiempo, tomas Atlas y su estado,
efectos por tipo, y con --en el detalle de un tramo (frases, beats con su clip, efectos con su LÍNEA en efectos.py).

Uso (desde fab.py, que corre en la carpeta del video):
    python fab.py <v> mapa                    resumen: escenas, Atlas, efectos por tipo, cobertura
    python fab.py <v> mapa --en 830-900       detalle del tramo: frases, beats/clips, efectos y rótulos con su línea
    python fab.py <v> mapa --buscar texto     frases, beats y efectos que mencionan «texto»
    python fab.py <v> mapa --frases           todas las frases (clave, segundo, inicio del texto)
Solo lee; nunca escribe ni renderiza.
"""
import glob
import json
import os
import re
import sys
import unicodedata

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def mmss(t):
    t = float(t)
    return f"{int(t // 60)}:{t % 60:04.1f}"


def corto(s, n=70):
    s = re.sub(r"\s+", " ", str(s or "")).strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def norm(s):
    s = unicodedata.normalize("NFD", str(s).lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def cargar_json(ruta):
    try:
        return json.load(open(ruta, encoding="utf-8"))
    except Exception:
        return None


# ------------------------------------------------------------------ guion / timeline
def escenas():
    tl = cargar_json("timeline.json")
    return (tl or {}).get("escenas", []), (tl or {}).get("total")


def frases(esc):
    for e in esc:
        for fr in e.get("frases", []):
            yield e["id"], fr


# ------------------------------------------------------------------ efectos (resueltos a segundos con secuencia_fx)
_LINEAS = None


def lineas_efectos():
    global _LINEAS
    if _LINEAS is None:
        _LINEAS = open("efectos.py", encoding="utf-8").read().splitlines() if os.path.exists("efectos.py") else []
    return _LINEAS


def linea_de(d):
    """Mejor esfuerzo: la línea de efectos.py donde aparece el ancla o el nombre de este efecto."""
    cand = []
    for k in ("en", "de", "nombre", "titulo", "texto", "slug"):
        v = d.get(k)
        if isinstance(v, (tuple, list)) and v and isinstance(v[0], str):
            v = v[0]
        if isinstance(v, str) and len(v) >= 6:
            cand.append(v[:40])
    r = d.get("ruta")
    if isinstance(r, str):
        cand.append(os.path.splitext(os.path.basename(r))[0])
    for c in cand:
        for i, ln in enumerate(lineas_efectos(), 1):
            if c in ln:
                return i
    return None


def describe(d):
    for k in ("nombre", "titulo", "texto", "slug", "pieza"):
        if d.get(k):
            return corto(d[k], 48)
    if d.get("ruta"):
        return os.path.basename(str(d["ruta"]))
    fn = d.get("fn")
    if callable(fn):
        return getattr(fn, "__name__", "fn")
    return ""


def capa():
    if not os.path.exists("efectos.py"):
        return None, "sin efectos.py"
    try:
        import secuencia_fx
        c = secuencia_fx.cargar()
        return c, None
    except SystemExit as e:
        return None, f"efectos.py no carga: {e}"
    except Exception as e:  # noqa: BLE001 — el mapa nunca debe tumbar el flujo
        return None, f"efectos.py no carga: {type(e).__name__}: {e}"


# ------------------------------------------------------------------ Atlas
def atlas():
    lista = cargar_json(os.path.join("atlas", "tomas", "_lista.json")) or {}
    out = []
    for n, rango in lista.items():
        a, b = (rango + [None, None])[:2] if isinstance(rango, list) else (None, None)
        hecha = os.path.exists(os.path.join("atlas", "render", n + ".mp4"))
        spec = os.path.exists(os.path.join("atlas", "tomas", n + ".json")) or os.path.exists(os.path.join("atlas", "tomas", n + ".py"))
        out.append((n, a, b, hecha, spec))
    return out


# ------------------------------------------------------------------ vistas
def resumen(esc, total, c, err):
    print(f"MAPA {os.path.basename(os.getcwd())} · duración {mmss(total) if total else '?'}"
          f" · {len(esc)} escenas · {sum(len(e.get('frases', [])) for e in esc)} frases")
    print("\nESCENAS (id  inicio-fin  frases  primera frase)")
    for e in esc:
        fr = e.get("frases", [])
        print(f"  {e['id']:<10} {mmss(e['t0']):>7}-{mmss(e['t1']):<7} {len(fr):>2}  {corto(fr[0]['texto'] if fr else '', 60)}")

    at = atlas()
    if at:
        seg = sum((b - a) for _, a, b, _, _ in at if a is not None and b is not None)
        hechos = sum((b - a) for _, a, b, h, _ in at if h and a is not None and b is not None)
        print(f"\nATLAS 3D: {len(at)} tomas en la lista · {seg:.0f} s planeados · {hechos:.0f} s renderizados"
              + (f" · {100 * seg / total:.0f} % del video" if total else ""))
        for n, a, b, h, s in at:
            est = "RENDER ✓" if h else ("spec" if s else "falta")
            print(f"  {n:<14} {mmss(a) if a is not None else '?':>7}-{mmss(b) if b is not None else '?':<7} {est}")
        try:   # RGC §R64: cuota ≤ 30 % (Expediente 141: 10 %), cargado al inicio, nada en el último 30 %
            from atlas3d import cuota
            for nivel, txt in cuota.revisar(os.getcwd()):
                print(f"  {nivel:5s} {txt}")
        except Exception as e:  # noqa: BLE001
            print(f"  (cuota del Atlas: {e})")

    if c is None:
        print(f"\nEFECTOS: {err}")
        return
    tipos = {}
    for d in c.fx:
        tipos[d["tipo"]] = tipos.get(d["tipo"], 0) + 1
    print(f"\nEFECTOS: {len(c.fx)} FX · {len(c.rot)} rótulos · {len(c.pistas)} pistas · {len(c.sfx)} SFX")
    print("  " + " · ".join(f"{k} {v}" for k, v in sorted(tipos.items(), key=lambda x: -x[1])))
    # huecos sin efecto visual de más de 8 s (donde el espectador ve solo el clip)
    tramos = sorted((d["de"], d["a"]) for d in c.fx if d["tipo"] not in ("abre", "cierra", "cortina"))
    huecos, fin = [], 0.0
    for a, b in tramos:
        if a - fin > 8:
            huecos.append((fin, a))
        fin = max(fin, b)
    if total and total - fin > 8:
        huecos.append((fin, total))
    if huecos:
        print(f"  huecos > 8 s sin efecto ({len(huecos)}): " + ", ".join(f"{mmss(a)}-{mmss(b)}" for a, b in huecos[:12])
              + (" …" if len(huecos) > 12 else ""))
    print("\nDetalle de un tramo: `fab.py <v> mapa --en A-B` (segundos) · buscar: `--buscar texto`")


def tramo(esc, c, a, b, filtro=None):
    def dentro(t0, t1):
        return t1 >= a and t0 <= b

    def pasa(*txt):
        return filtro is None or any(filtro in norm(t) for t in txt if t)

    print(f"TRAMO {mmss(a)}-{mmss(b)}" + (f" · filtro «{filtro}»" if filtro else ""))
    print("\nFRASES")
    for eid, fr in frases(esc):
        if dentro(fr["t0"], fr["t1"]) and pasa(fr["texto"], fr.get("key")):
            print(f"  {fr.get('key', eid):<9} {mmss(fr['t0']):>7}  {corto(fr['texto'], 90)}")
    bs = cargar_json("beats.json") or []
    if bs:
        print("\nBEATS (id  inicio-fin  tipo  clip)")
        for x in bs:
            if dentro(x["t0"], x["t1"]) and pasa(x.get("texto"), x["id"]):
                clip = glob.glob(os.path.join("medios", x["id"] + ".*"))
                print(f"  {x['id']:<10} {mmss(x['t0']):>7}-{mmss(x['t1']):<7} {x.get('tipo', ''):<6} "
                      f"{os.path.basename(clip[0]) if clip else 'SIN CLIP'}")
    if c is None:
        return
    print("\nEFECTOS (tipo  inicio-fin  qué  línea efectos.py)")
    for d in sorted(c.fx, key=lambda d: d["de"]):
        if dentro(d["de"], d["a"]) and pasa(describe(d), d["tipo"]):
            ln = linea_de(d)
            print(f"  {d['tipo']:<9} {mmss(d['de']):>7}-{mmss(d['a']):<7} {describe(d):<48} {('L' + str(ln)) if ln else ''}")
    rs = [d for d in c.rot if dentro(d["de"], d["a"]) and pasa(describe(d))]
    if rs:
        print("\nRÓTULOS")
        for d in rs:
            ln = linea_de(d)
            print(f"  {mmss(d['de']):>7}-{mmss(d['a']):<7} {describe(d):<48} {('L' + str(ln)) if ln else ''}")


def main(args):
    esc, total = escenas()
    if not esc:
        sys.exit("mapa: falta timeline.json (corre antes `fab.py <v> tiempo`)")
    if "--frases" in args:
        for eid, fr in frases(esc):
            print(f"{fr.get('key', eid):<9} {mmss(fr['t0']):>7}  {corto(fr['texto'], 80)}")
        return
    c, err = capa()
    if "--en" in args:
        m = re.match(r"([\d.]+)-([\d.]+)$", args[args.index("--en") + 1] if len(args) > args.index("--en") + 1 else "")
        if not m:
            sys.exit("mapa --en A-B (segundos, p. ej. --en 830-900)")
        tramo(esc, c, float(m.group(1)), float(m.group(2)))
        return
    if "--buscar" in args:
        i = args.index("--buscar")
        q = norm(" ".join(args[i + 1:]))
        if not q:
            sys.exit("mapa --buscar <texto>")
        tramo(esc, c, 0, total or 1e9, filtro=q)
        return
    resumen(esc, total, c, err)


if __name__ == "__main__":
    main(sys.argv[1:])
