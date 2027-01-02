# -*- coding: utf-8 -*-
"""Pone en youtube.json (todos los idiomas) los canales cuyos clips SÍ salen en el video, leídos de sus cortes.
Uso: python nucleo/creditos.py <video> "<canal que ya está en el renglón de créditos>"
1-ene-2027: la descripción de cod_armas_secretas traía «https://youtu.be/FOTO_…» y canales de menos."""
import json
import os
import re
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(R, "videos")


def _j(p):
    try:
        return json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _ids(f):
    """[(id, renglón de fuentes)] de cada trozo puesto."""
    for x in f.values():
        if isinstance(x, dict):
            c = x.get("_corte")
            for k in (json.loads(c) if c else [[x.get("video") or ""]]):
                yield re.split(r"[|@]", str(k[0]))[0], x


def canales(v):
    f, nom, falta = _j(f"{V}/{v}/fuentes.json"), {}, set()
    for k, x in _j(f"{V}/{v}/bodega/_crudo/_meta.json").items():
        nom[k.split("@")[0]] = x.get("canal")
    for x in f.values():
        if isinstance(x, dict) and x.get("canal"):
            nom.setdefault(x.get("video"), x["canal"])
    for k, x in _j(f"{V}/{v}/_banco_ids.json").items():   # clips del banco: nombre local → (id, segundo, canal)
        if x[2]:
            nom[k] = x[2]
    de = {k: x[0] for k, x in _j(f"{V}/{v}/_banco_ids.json").items()}
    out = set()
    for i, _ in _ids(f):
        i = i if nom.get(i) else de.get(i, i)
        if re.match(r"(FOTO|BANDA|ia)_", i) or not i:
            continue
        if i.startswith("L:"):        # clip prestado de otro video nuestro: «L:<video>/…/scene-NNN[_respaldo]»
            o = i[2:].split("/")[0]; e = re.search(r"scene-\d+", i)
            x = (_j(f"{V}/{o}/fuentes.json").get(e[0]) if e else None) or {}
            if x.get("canal"):
                out.add(x["canal"])
        elif nom.get(i):
            out.add(nom[i])
        else:
            falta.add(i)
    return out, falta


def main(v, pista):
    c, falta = canales(v)
    if falta:
        sys.path.insert(0, os.path.join(R, "nucleo"))
        import urllib.request
        for i in falta:
            try:
                u = f"https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={i}"
                c.add(json.load(urllib.request.urlopen(u, timeout=15))["author_name"])
            except Exception as ex:
                print("  sin canal:", i, str(ex)[:60])
    c = {re.sub(r"^(.+) \(\1\)$", r"\1", x) for x in c}      # «X (X)» → «X»
    linea = " · ".join(sorted(c, key=str.lower))
    p = f"{V}/{v}/youtube.json"; j = _j(p); n = 0
    for d in [j] + list(j.get("idiomas", {}).values()):
        L = d["descripcion"].split("\n")
        for k, x in enumerate(L):
            if pista in x and " · " in x:
                m = re.match(r"(.*?[:：] ?)(.*?)((?<=\w)\. \D[^·]*)?$", x)
                L[k] = m[1] + linea + (m[3] or ""); n += 1
        d["descripcion"] = "\n".join(L)
        b = len(d["descripcion"].encode("utf-8"))
        if b > 4990:
            print("  ✗ pasa de 5 000 bytes:", b)
    json.dump(j, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"{v}: {len(c)} canales en {n} idiomas\n  {linea}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
