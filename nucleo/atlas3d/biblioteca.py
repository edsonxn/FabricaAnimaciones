"""Biblioteca de árboles y utilería DEL JUEGO para el Kit Atlas 3D (8-dic-2026).

Regla del usuario: «los árboles y objetos que uses en las escenas 3D tienen que ser del mismo juego». Nada de copas
procedurales cuando hay un modelo de wow.export del bioma: esta biblioteca los indexa por bioma y tipo, los pasa a GLB
(Blender sin ventana + complemento de wow.export, `mundo_glb.py --doodads`) y se los da a las tomas.

    python nucleo/atlas3d/biblioteca.py indexar              # barre wowexport/world → nucleo/datos/wow_utileria/indice.json
    python nucleo/atlas3d/biblioteca.py convertir [bioma]    # OBJ sin .glb → GLB (Blender), y reindexa
    python nucleo/atlas3d/biblioteca.py bioma ungoro [tipo]  # lista lo que hay (rutas web para tomas.py)
    python nucleo/atlas3d/biblioteca.py biomas               # resumen: bioma → árboles/arbustos/rocas/utilería

Desde un tomas.py:
    from nucleo.atlas3d.biblioteca import modelos, poblado
    dict(tipo="arboles", modelos=modelos("ungoro", "arbol"), poligono=..., huecos=..., n=60, alto=2.4)
    capas += poblado("ungoro", poligono, huecos=[...], semilla=7, crecer=[t, t + 1.5])   # zona en foco DENSA (8-dic)

Biomas = carpeta de zona de wow.export (`world/azeroth/elwynn` → «elwynn», `world/kalimdor/ungoro` → «ungoro»);
lo genérico del continente o de una raza queda como «kalimdor_generic», «generic_orc», etc.
Para sumar un bioma: wow.export (CDN «World of Warcraft Forever 1.60.1.71309») → Models → filtro
`world/kalimdor/<zona>/passivedoodads` → seleccionar todos (clic en el primero + Shift+↓) → Export GLB (deja la
misma ruta en E:/FabricaAnimaciones/wowexport) → `biblioteca.py indexar`. Si exportaste OBJ: `convertir <zona>`.
Exportados el 8-dic: los passivedoodads de casi todo Kalimdor, todo Lordaeron y parte de Azeroth/Khaz Modan.
"""
import json
import os
import re
import subprocess
import sys

RAIZ = "E:/FabricaAnimaciones/wowexport"
WEB = "/videos/_kit_atlas3d/wx"            # cómo la ve atlas.js (wx = junction a RAIZ)
INDICE = os.path.join(os.path.dirname(__file__), "..", "datos", "wow_utileria", "indice.json")
BLENDER = "C:/Program Files/Blender Foundation/Blender 4.2/blender.exe"
CONVERSOR = os.path.join(os.path.dirname(__file__), "mundo_glb.py")

TIPOS = [   # (tipo, patrón en el nombre del archivo); el primero que coincide gana
    ("arbol", r"tree|canopy|palm|pine|oak|willow|trunk|redwood|cedar|stump|log|fallen"),
    ("arbusto", r"bush|shrub|fern|plant|flower|grass|weed|vine|cactus|mushroom|shroom|reed|thorn|bramble|kelp|ivy|lily"),
    ("roca", r"rock|boulder|stone|cliff|crystal|pebble|spike|crag"),
    ("cerca", r"fence|wall|post|gate|rail"),
]


def tipo_de(nombre, carpeta):
    n = (carpeta + "/" + nombre).lower()
    for t, pat in TIPOS:
        if re.search(pat, nombre.lower()):
            return t
    sub = "/".join(carpeta.replace("\\", "/").lower().split("/")[-2:])   # solo …/trees/ o …/bushes/, nunca el nombre
    for t, pat in TIPOS:                     # de la zona («stranglethorn» no es arbusto por su «thorn»)
        if re.search(pat, sub.replace("passivedoodads", "")):
            return t
    return "utileria"


def bioma_de(rel):
    p = rel.replace("\\", "/").lower().split("/")
    # world/<continente>/<zona>/...  ·  world/generic/<raza>/...  ·  world/critter/...
    if len(p) >= 3 and p[0] == "world":
        if p[1] in ("azeroth", "kalimdor", "khazmodan", "lordaeron", "outland", "northrend", "expansion01", "expansion02"):
            return p[2] if p[2] not in ("generic", "passivedoodads") else f"{p[1]}_generic"
        if p[1] == "generic":
            return f"generic_{p[2]}"
        return p[1]
    return p[0]


def indexar():
    filas = []
    base = os.path.join(RAIZ, "world")
    for d, _, fs in os.walk(base):
        rel_d = os.path.relpath(d, RAIZ).replace("\\", "/")
        if "/wmo/" in "/" + rel_d + "/" or rel_d.startswith("world/maps"):
            continue                          # los edificios WMO y los mapas tienen su propio flujo
        noms = {}                             # nombre → {obj, glb}: wow.export da GLB directo o OBJ para convertir
        for f in fs:
            ext = f[-4:].lower()
            if ext in (".obj", ".glb"):
                noms.setdefault(f[:-4], {})[ext[1:]] = f"{rel_d}/{f}"
        for nom, r in noms.items():
            filas.append(dict(nombre=nom, bioma=bioma_de(rel_d), tipo=tipo_de(nom, rel_d), obj=r.get("obj"),
                              glb=r.get("glb")))
    filas.sort(key=lambda x: (x["bioma"], x["tipo"], x["nombre"]))
    os.makedirs(os.path.dirname(INDICE), exist_ok=True)
    json.dump(dict(raiz=RAIZ, web=WEB, modelos=filas), open(INDICE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return filas


def cargar():
    if not os.path.exists(INDICE):
        return indexar()
    return json.load(open(INDICE, encoding="utf-8"))["modelos"]


def convertir(bioma=None):
    pend = [x for x in indexar() if not x["glb"] and (bioma is None or x["bioma"] == bioma)]
    print(f"[biblioteca] {len(pend)} OBJ por convertir" + (f" en {bioma}" if bioma else ""))
    por_dir = {}
    for x in pend:
        por_dir.setdefault(os.path.dirname(x["obj"]), []).append(x["obj"])
    for d, objs in por_dir.items():
        for i in range(0, len(objs), 25):     # tandas: Blender se abre una vez por tanda
            tanda = [os.path.join(RAIZ, o) for o in objs[i:i + 25]]
            r = subprocess.run([BLENDER, "-b", "-P", CONVERSOR, "--", "--doodads", os.path.join(RAIZ, d)] + tanda,
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
            ok = r.stdout.count("[mundo_glb]")
            print(f"  {d}: {ok}/{len(tanda)}" + ("" if r.returncode == 0 else f"  ERROR {r.stderr[-300:]}"))
    return indexar()


def modelos(bioma, tipo="arbol", incluir=None, excluir=None):
    """Rutas web (para atlas.js) de los GLB de un bioma y tipo. `incluir`/`excluir` = regex sobre el nombre."""
    biomas = [bioma] if isinstance(bioma, str) else list(bioma)
    tipos = [tipo] if isinstance(tipo, str) else list(tipo)
    out = [f"{WEB}/{x['glb']}" for x in cargar() if x["glb"] and x["bioma"] in biomas and x["tipo"] in tipos
           and (not incluir or re.search(incluir, x["nombre"], re.I)) and not (excluir and re.search(excluir, x["nombre"], re.I))]
    if not out:
        raise SystemExit(f"[biblioteca] no hay {tipos} del bioma {biomas} en GLB: exporta con wow.export y "
                         f"`python nucleo/atlas3d/biblioteca.py convertir {biomas[0]}` (nunca de otro bioma, U16)")
    return out


UTIL_FIJA = r"footprint|bubble|puddle|tar|archway|gate|portal|geyser|corpse|banner|flag|sign|statue|pylon"


def _area(pol):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pol, pol[1:] + pol[:1]))) / 2


def poblado(bioma, poligono, huecos=(), densidad=1.0, semilla=1, crecer=None, op=None, prof=None, quitar=(),
            alto_arbol=1.9, utileria=None):
    """Capas `arboles` DENSAS con modelos del juego para una zona (8-dic-2026, el usuario sobre la referencia
    itdCdQPT9ug: «tienen sombra y más ambientación… además de que tienen muchos más elementos»).

    Reparte por área: árboles (≈ 7000 por unidad uv², 60-420), arbustos (×0,6), rocas (×0,3) y utilería (×0,08) del MISMO
    bioma (nunca de otro, U16). `quitar` = tipos que el bioma no tiene o no quieres; `utileria` = regex para elegir la utilería
    (p. ej. «crate|barrel|bone»). `crecer`/`op` como cualquier capa; `semilla` distinta en cada toma (no reciclar el bosque).
    Devuelve una lista de capas para sumar a `capas`.
    """
    a = _area(list(poligono)) * (prof / 100 if prof else 1)
    def encoge(h, k):                      # los huecos (donde pasa la acción) se encogen para lo bajo: arbustos/rocas
        cu, cv = sum(p[0] for p in h) / len(h), sum(p[1] for p in h) / len(h)
        return [[cu + (p[0] - cu) * k, cv + (p[1] - cv) * k] for p in h]
    base = max(60, min(420, round(7000 * a * densidad)))
    plan = [("arbol", base, alto_arbol, None), ("arbusto", round(base * .6), alto_arbol * .32, None),
            ("roca", round(base * .3), alto_arbol * .38, None), ("utileria", max(4, round(base * .08)), alto_arbol * .3, utileria)]
    out = []
    for i, (tipo, n, alto, inc) in enumerate(plan):
        if tipo in quitar:
            continue
        try:     # utilería suelta: nada que se mida mal a lo alto (huellas, charcos de brea) ni hitos únicos (arcos, géiseres)
            ms = modelos(bioma, tipo, incluir=inc, excluir=None if inc else UTIL_FIJA if tipo == "utileria" else None)
        except SystemExit:
            continue                       # el bioma no trae ese tipo: se omite, nunca se rellena con otro bioma
        c = dict(tipo="arboles", modelos=ms, poligono=[list(p) for p in poligono], n=n, alto=alto, semilla=semilla * 31 + i)
        if huecos:
            k = {"arbol": 1.0, "arbusto": .55, "roca": .5, "utileria": .35}[tipo]
            c["huecos"] = [encoge([list(p) for p in h], k) for h in huecos]
        if crecer:
            d = crecer[1] - crecer[0]
            c["crecer"] = [crecer[0] + i * d * .12, crecer[1] + i * d * .12]
        if op is not None:
            c["op"] = op
        out.append(c)
    return out


if __name__ == "__main__":
    a = sys.argv[1:] or ["biomas"]
    if a[0] == "indexar":
        print(f"[biblioteca] {len(indexar())} modelos → {os.path.normpath(INDICE)}")
    elif a[0] == "convertir":
        convertir(a[1] if len(a) > 1 else None)
    elif a[0] == "bioma":
        for x in cargar():
            if x["bioma"] == a[1] and (len(a) < 3 or x["tipo"] == a[2]):
                print(f"{x['tipo']:9} {'GLB' if x['glb'] else 'obj'}  {x['nombre']}")
    else:
        res = {}
        for x in cargar():
            r = res.setdefault(x["bioma"], {})
            r[x["tipo"]] = r.get(x["tipo"], 0) + 1
            r["glb"] = r.get("glb", 0) + (1 if x["glb"] else 0)
        for b, r in sorted(res.items()):
            print(f"{b:22} " + "  ".join(f"{k}={v}" for k, v in sorted(r.items())))
