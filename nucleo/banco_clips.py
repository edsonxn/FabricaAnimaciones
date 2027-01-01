# -*- coding: utf-8 -*-
"""Banco de clips por canal (Edson, 1-ene-2027). Los clips de cada video se guardan para videos futuros.

  python fab.py banco guardar [<v> …]        copia al banco lo que falte (sin nombres: todos los videos con clips en disco)
                                              (--desde <raíz de videos>: recoge clips de otro disco, p. ej. E:)
  python fab.py banco buscar <texto> [--canal <alias>] [--todo]   busca en frase, nota, título y canal de origen
                                              (--todo: también los que ya no están en disco pero se pueden volver a bajar)
  python fab.py banco estado

Lugar: FAB_BANCO o X:\\BancoClips (X: es interno y está sano; E: pierde archivos). Índice: nucleo/datos/banco_clips/<alias>.json
Guarda los tramos enteros (bodega/_crudo; si no hay, bodega/) y los ya montados (medios/). No guarda fotos (FOTO_*).
Ojo al reutilizar: §R28 (con medida), solo gameplay puro (§R71) y nitidez (§R92).
"""
import contextlib, datetime, glob, io, json, os, re, runpy, shutil, sys, unicodedata

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VIDEOS = os.path.join(RAIZ, "videos")
BANCO = os.environ.get("FAB_BANCO", r"X:\BancoClips")
INDICES = os.path.join(RAIZ, "nucleo", "datos", "banco_clips")
PREFIJO = {"wow": "cronicas_warcraft", "tes": "cronicas_tamriel", "fo": "radio_yermo", "er": "runa_caida", "cod": "cronicas_cod",
           "mc": "mapped_in_blocks", "gta": "neon_swamp_files", "novela": "nadie_lee_la_mision", "fls": "full_loot_stories",
           "nfl": "snap_theory", "mpm": "mil_por_minuto", "lol": "cronicas_lol", "cfo": "cronicas_lol", "t1": "cronicas_lol",
           "ig": "cronicas_lol", "oot": "cronicas_gaming", "bt": "cronicas_gaming", "zelda": "cronicas_gaming", "jch": "juchipila"}


def _json(ruta, falta=None):
    try:
        with open(ruta, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return falta


def canales():
    d = {}
    for f in glob.glob(os.path.join(RAIZ, "canales", "*.json")):
        j = _json(f)
        for p in (j.get("publicados") or []) if isinstance(j, dict) else []:
            if isinstance(p, dict) and p.get("video"):
                d[p["video"]] = os.path.basename(f)[:-5]
    return d


def canal_de(v, mapa):
    return PREFIJO.get(v.split("_")[0]) or mapa.get(v) or "otros"


def _ruta_indice(alias):
    return os.path.join(INDICES, alias + ".json")


def _notas(v):
    """{(id): [(ini, fin, nota)]} del plan de clips del video, si lo tiene."""
    p = os.path.join(VIDEOS, v, "_plan_clips.py")
    r = {}
    if not os.path.isfile(p):
        return r
    antes, ruta = os.getcwd(), list(sys.path)
    try:
        os.chdir(os.path.dirname(p)); sys.path.insert(0, os.path.dirname(p))
        with contextlib.redirect_stdout(io.StringIO()):
            plan = runpy.run_path(p).get("PLAN") or {}
        for filas in plan.values():
            for x in filas:
                if len(x) >= 4 and isinstance(x[0], str) and isinstance(x[3], str):
                    r.setdefault(x[0], []).append((float(x[1]), float(x[2]), x[3].replace("POR MIRAR: ", "")))
    except (Exception, SystemExit):
        pass
    finally:
        os.chdir(antes); sys.path[:] = ruta
    return r


def _textos(v):
    b = _json(os.path.join(VIDEOS, v, "beats.json"), [])
    if isinstance(b, dict):
        b = b.get("beats") or []
    return {x["id"]: x.get("texto", "") for x in b if isinstance(x, dict) and "id" in x}


def _mp4(d):
    try:
        return sorted(e.name for e in os.scandir(d) if e.name.endswith(".mp4") and e.is_file() and not e.name.startswith("FOTO_")
                      and e.stat().st_size > 20000)
    except OSError:
        return []


def _copiar(de, a):
    """Mismo disco = enlace duro (no ocupa más); otro disco = copia con tamaño comprobado."""
    t = os.path.getsize(de)
    if os.path.isfile(a) and os.path.getsize(a) == t:
        return 0
    os.makedirs(os.path.dirname(a), exist_ok=True)
    tmp = a + ".tmp"
    if os.path.exists(tmp):
        os.remove(tmp)
    try:
        os.link(os.path.realpath(de), tmp)
    except OSError:
        shutil.copy2(de, tmp)
    if os.path.getsize(tmp) != t:
        os.remove(tmp)
        raise OSError("copia incompleta: " + de)
    os.replace(tmp, a)
    return t


def guardar(vs=None, desde=None):
    """`desde`: otra raíz de videos con los clips (p. ej. E:\\FabricaAnimaciones\\videos); los textos y fuentes salen siempre de aquí."""
    if not os.path.isdir(os.path.splitdrive(BANCO)[0] + os.sep):
        print("banco: no está el disco de", BANCO); return 1
    mapa, hoy = canales(), datetime.date.today().isoformat()
    nuevos = bytes_ = fallas = 0
    for v in vs or sorted(os.listdir(VIDEOS)):
        base = os.path.join(VIDEOS, v)
        crudo, bodega, medios = (os.path.join(desde or VIDEOS, v, *s) for s in (("bodega", "_crudo"), ("bodega",), ("medios",)))
        lotes = [("tramo", crudo, _mp4(crudo)) if _mp4(crudo) else ("bodega", bodega, _mp4(bodega)), ("montado", medios, _mp4(medios))]
        if not any(l[2] for l in lotes):
            continue
        if shutil.disk_usage(os.path.splitdrive(BANCO)[0] + os.sep).free < 25 * 2**30:
            print("banco: quedan menos de 25 GB en", BANCO[:2], "— paro aquí, hay que decidir"); break
        alias = canal_de(v, mapa)
        ind = _json(_ruta_indice(alias), {}) or {}
        notas, textos = _notas(v), _textos(v)
        fuentes = _json(os.path.join(base, "fuentes.json"), {}) or {}
        nv = 0
        for tipo, d, L in lotes:
            for n in L:
                rel = f"{alias}/{v}/{tipo}/{n}"
                try:
                    b = _copiar(os.path.join(d, n), os.path.join(BANCO, *rel.split("/")))
                except OSError as e:
                    fallas += 1; print("  falla:", e); continue
                bytes_ += b
                x = {"video": v, "tipo": tipo, "bytes": os.path.getsize(os.path.join(d, n)), "fecha": (ind.get(rel) or {}).get("fecha", hoy)}
                m = re.match(r"(.+?)@([\d.]+)-([\d.]+)", n[:-4])
                if m:
                    x.update(yt=m[1], ini=float(m[2]), fin=float(m[3]))
                    x["ve"] = sorted({z[2] for z in notas.get(m[1], []) if z[0] < x["fin"] and z[1] > x["ini"]})
                elif tipo == "montado":
                    i, f = n[:-4], fuentes.get(n[:-4]) or {}
                    x.update(frase=textos.get(i, ""), yt=f.get("video", ""), ini=f.get("desde"), titulo=f.get("titulo", ""), canal=f.get("canal", ""))
                if rel not in ind:
                    nv += 1
                ind[rel] = x
        os.makedirs(INDICES, exist_ok=True)
        tmp = _ruta_indice(alias) + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(ind, f, ensure_ascii=False, indent=0)
        os.replace(tmp, _ruta_indice(alias))
        nuevos += nv
        if nv:
            print(f"  {alias}: {v} +{nv} clips", flush=True)
    print(f"BANCO: {nuevos} clips nuevos, {bytes_ / 1e9:.1f} GB" + (f", {fallas} FALLAS" if fallas else ""))
    return 1 if fallas else 0


def guardado(ruta):
    """True si ese clip de videos/<v>/… ya tiene copia del mismo tamaño en el banco."""
    p = os.path.relpath(ruta, VIDEOS).split(os.sep)
    tipo = {"medios": "montado"}.get(p[1]) or ("tramo" if "_crudo" in p else "bodega")
    alias = canal_de(p[0], canales())
    d = os.path.join(BANCO, alias, p[0], tipo, p[-1])
    return os.path.isfile(d) and os.path.getsize(d) == os.path.getsize(ruta)


def _llano(s):
    return "".join(c for c in unicodedata.normalize("NFD", str(s).lower()) if unicodedata.category(c) != "Mn")


def buscar(texto, alias=None, todo=False, tope=40):
    pal = _llano(texto).split(); r = []
    for f in sorted(glob.glob(os.path.join(INDICES, (alias or "*") + ".json"))):
        for rel, x in _json(f, {}).items():
            s = _llano(" ".join([rel, x.get("frase", ""), x.get("titulo", ""), x.get("canal", ""), *x.get("ve", [])]))
            if all(p in s for p in pal):
                r.append(("DISCO", os.path.join(BANCO, *rel.split("/")), x.get("yt", ""), x.get("ini"), "; ".join(x.get("ve", [])[:4]) or x.get("frase", "")))
    if todo:
        mapa = canales()
        for v in sorted(os.listdir(VIDEOS)):
            if alias and canal_de(v, mapa) != alias:
                continue
            fu = _json(os.path.join(VIDEOS, v, "fuentes.json"))
            if not isinstance(fu, dict) or _mp4(os.path.join(VIDEOS, v, "medios")):
                continue
            tx = _textos(v)
            for i, x in fu.items():
                if isinstance(x, dict) and x.get("video") and all(p in _llano(" ".join([tx.get(i, ""), str(x.get("titulo")), str(x.get("q"))])) for p in pal):
                    r.append(("BAJAR", f"{v}/{i}", x["video"], x.get("desde"), tx.get(i, "") or x.get("titulo", "")))
    for x in r[:tope]:
        print(f"{x[0]} {x[1]} · {x[2]} {x[3]} · {x[4][:110]}")
    print(len(r), "resultados" + (f" (salen {tope})" if len(r) > tope else ""))


def estado():
    for f in sorted(glob.glob(os.path.join(INDICES, "*.json"))):
        d = _json(f, {})
        print(f"  {os.path.basename(f)[:-5]:22s} {len(d):5d} clips · {len({x['video'] for x in d.values()}):3d} videos · {sum(x['bytes'] for x in d.values()) / 1e9:5.1f} GB")


def main(a):
    if a and a[0] == "guardar":
        d = a[a.index("--desde") + 1] if "--desde" in a else None
        return guardar([x for x in a[1:] if x not in ("--desde", d)], d)
    if a and a[0] == "buscar" and len(a) > 1:
        alias = a[a.index("--canal") + 1] if "--canal" in a else None
        buscar(" ".join(x for x in a[1:] if not x.startswith("--") and x != alias), alias, "--todo" in a); return 0
    estado(); return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
