"""Pedido de exports POR ZONA, de una sola vez, antes de dirigir las tomas Atlas (el usuario, 9-dic-2026).

Medido en wow_oro_60: la sesión de tomas tardó ~8 h en la primera toma, buena parte yendo y volviendo a wow.export a
clics (~1 300 acciones de computer-use) toma por toma. Regla nueva: al recibir la lista de tomas, UN pedido con todo lo
que falta de TODAS sus zonas, sacado de corrido y guardado por zona en la biblioteca (se reusa en otros videos).

    python nucleo/atlas3d/pedido_exports.py winterspring theblastedlands tanaris --criaturas tiger,carrionbird,ogre
    python nucleo/atlas3d/pedido_exports.py ... --video wow_oro_60     # además escribe videos/<v>/atlas/pedido_exports.md
    python nucleo/atlas3d/pedido_exports.py --zonas                    # nombres de zona que ya tiene la biblioteca

Zona = carpeta de wow.export (`world/<continente>/<zona>`): «winterspring», «theblastedlands», «burningsteppes»…
Si la zona no está exportada aún, escribe `continente/zona` (p. ej. `azeroth/searinggorge`).
Solo lee y escribe el pedido; nunca abre wow.export ni toca la biblioteca.
"""
import collections
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import biblioteca as B  # noqa: E402

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

CONTINENTES = ("kalimdor", "azeroth", "lordaeron", "khazmodan", "outland", "northrend", "expansion01", "expansion02")
MINIMO = dict(arbol=3, roca=2, utileria=4)   # U16: 3-8 elementos del juego en la zona en foco
CDN = "World of Warcraft Forever 1.60.1.71309"


def ubicar(zona):
    if "/" in zona:
        cont, z = zona.split("/", 1)
        return cont, z
    for c in CONTINENTES:
        if os.path.isdir(os.path.join(B.RAIZ, "world", c, zona)):
            return c, zona
    return None, zona


def revisar(zonas, criaturas):
    idx = B.cargar()
    por = collections.defaultdict(collections.Counter)
    obj = collections.Counter()
    for x in idx:
        if x["glb"]:
            por[x["bioma"]][x["tipo"]] += 1
        elif x["obj"]:
            obj[x["bioma"]] += 1
    filas, pedido = [], []
    for zona in zonas:
        cont, z = ubicar(zona)
        cnt = por.get(z, collections.Counter())
        faltan = [t for t, m in MINIMO.items() if cnt[t] < m]
        estado = "OK" if not faltan and not obj[z] else ("CONVERTIR" if not faltan else "EXPORTAR")
        filas.append((z, cont or "?", cnt, obj[z], estado))
        if obj[z]:
            pedido.append(f"- [ ] `python nucleo/atlas3d/biblioteca.py convertir {z}` ({obj[z]} OBJ sin GLB)")
        if faltan:
            ruta = f"world/{cont or '<continente>'}/{z}/passivedoodads"
            pedido.append(f"- [ ] **{z}**: wow.export → Models → filtro `{ruta}` → seleccionar todos (clic + Shift+↓) → Export GLB "
                          f"(faltan {', '.join(faltan)}); el hito del lugar y 1-3 edificios: filtro `world/wmo/{cont or '<continente>'}/` "
                          f"+ nombre del lugar")
    for c in criaturas:
        if not os.path.isdir(os.path.join(B.RAIZ, "creature", c)):
            pedido.append(f"- [ ] criatura **{c}**: wow.export → Models → filtro `creature/{c}/` → Export GLB (con animaciones)")
    return filas, pedido


def main(a):
    if "--zonas" in a:
        c = collections.Counter(x["bioma"] for x in B.cargar() if x["glb"])
        print("Zonas con GLB en la biblioteca: " + ", ".join(f"{k} ({v})" for k, v in sorted(c.items())))
        return
    video = a[a.index("--video") + 1] if "--video" in a else None
    criaturas = []
    if "--criaturas" in a:
        criaturas = [x.strip() for x in a[a.index("--criaturas") + 1].split(",") if x.strip()]
    salta = {"--video", "--criaturas"}
    zonas, i = [], 0
    while i < len(a):
        if a[i] in salta:
            i += 2
            continue
        if not a[i].startswith("--"):
            zonas.append(a[i])
        i += 1
    if not zonas and not criaturas:
        sys.exit(__doc__)
    filas, pedido = revisar(zonas, criaturas)
    lin = [f"# Pedido de exports por zona ({'video ' + video if video else 'sin video'})", "",
           "| zona | continente | árboles | arbustos | rocas | utilería | OBJ sin GLB | estado |", "|---|---|---|---|---|---|---|---|"]
    for z, cont, cnt, n_obj, est in filas:
        lin.append(f"| {z} | {cont} | {cnt['arbol']} | {cnt['arbusto']} | {cnt['roca']} | {cnt['utileria']} | {n_obj} | {est} |")
    lin += ["", f"## Falta (sacar TODO de corrido en wow.export, CDN «{CDN}»; al terminar `biblioteca.py indexar`)"]
    lin += pedido or ["- nada: la biblioteca ya cubre estas zonas; a dirigir las tomas."]
    texto = "\n".join(lin)
    print(texto)
    if video:
        ruta = os.path.join(os.path.dirname(__file__), "..", "..", "videos", video, "atlas", "pedido_exports.md")
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        open(ruta, "w", encoding="utf-8").write(texto + "\n")
        print(f"\n→ {os.path.normpath(ruta)}")


if __name__ == "__main__":
    main(sys.argv[1:])
