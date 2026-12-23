# -*- coding: utf-8 -*-
"""KIT DE ARENAS del Atlas 3D (21-dic-2026): arenas exportadas + un modelo por clase, listos para armar una toma sin medir nada.

    from arenas import Arena, ALIADO, RIVAL
    A = Arena("lordaeron")
    capas = [A.mundo(), A.luces(max=8), A.jugador("sanador", "sacerdote", "aliado", [(0, 1675, 1279), (2, 1664, 1269)], mira="rival")]
    camara = [A.cam(0, 1651, 1281, dist=26, incl=10, giro=262)]            # todo en YARDAS y coordenadas del GLB

Capas en `capas_accion.js` (docs/atlas3d_capas.md §14). Otra arena = otra entrada en ARENAS; otra clase = otra en CLASES.
"""
import json
import math
import os

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."))
WX = "/videos/_kit_atlas3d/wx/"
ICO = "/videos/gaia_arenas_jugadas/atlas/iconos/{}_x4.jpg"
ALIADO, RIVAL = "#38e06a", "#ff3b30"          # el usuario, 20-dic-2026: verde nosotros, rojo el enemigo
MODULOS = ["/nucleo/atlas3d/capas_pro.js", "/nucleo/atlas3d/capas_accion.js"]

ARENAS = {
    # marco [x0, x1, z0, z1] del GLB; piso = altura del suelo; busca = objetos que arden; centro = de ahí hacia afuera se encienden
    "lordaeron": dict(nombre="Ruinas de Lordaeron", gltf="mundo/lordaeron_ruinas.glb", marco=[1502, 1802, 1142, 1442], piso=35.0, busca="brazier|^candle|torch", centro=(1666, 1282),
                      luz=dict(color="#ff9a3c", llama=.8, int=5)),
    "maldraxxus": dict(nombre="Coliseo de Maldraxxus", gltf="mundo/maldraxxus_coliseo.glb", marco=[2179, 2329, 2757, 2907], piso=3260.0, busca="brazier|torch|lamppost", salvo="unlit|destroyed",
                       centro=(2252, 2818), luz=dict(color="#58ff9a", llama=.9, int=4)),
}
# Las otras 14 arenas de Retail (12.1.7, 22-dic-2026; nombres oficiales en español de Map.db2), armadas con wowexport/arenas_glb.py. Centro y
# piso medidos con wowexport/medir_arena.py. `techo` = altura desde la que se corta lo de arriba (arenas techadas o bajo árboles).
def _a(nombre, clave, cx, cz, piso, busca, color="#ff9a3c", medio=100, techo=None, **kw):
    m = [cx - medio, cx + medio, cz - medio, cz + medio]
    if techo is not None:
        kw["recorte"] = [[cx - 400, cx + 400, cz - 400, cz + 400, techo]]
    return dict(nombre=nombre, gltf=f"mundo/arena_{clave}.glb", marco=m, piso=piso, busca=busca, centro=(cx, cz), luz=dict(color=color, llama=.8, int=5), **kw)


ARENAS.update({
    "dalaran": _a("Cloacas de Dalaran", "dalaran", 788.5, 1301.4, 3.0, "torch", techo=40, oculta="karazahnweb"),
    "nagrand": _a("Arena de Nagrand", "nagrand", 6654.4, -2043.6, 12.0, "torch|brazier|bonfire|streetlamp|lamppost", oculta="dust_fx|lightshaft"),
    "filospada": _a("Arena Filospada", "filospada", 6005.0, 2787.0, -4.0, "torch|bonfire", oculta="dust_fx|fallingembers"),
    "tolviron": _a("Arena Tol'viron", "tolviron", 426.7, -10714.7, 24.4, "torch"),
    "pico_tigre": _a("La Cima del Tigre", "pico_tigre", 640.0, 586.7, 380.9, "brazier|campfire"),
    "torre_grajo": _a("Arena del Fuerte Torre Oscura", "torre_grajo", 1247.0, 1421.0, 33.2, "torch", salvo="unlit", color="#7dc8ff", techo=64),
    "ashamane": _a("Caída de Ashamane", "ashamane", 5542.4, 3548.8, 323.9, "brazier", salvo="wrecked|water", color="#8fd0ff"),
    "punta_gancho": _a("Punta Garfio", "punta_gancho", -341.3, 1013.3, .5, "torch|lantern|brazierlarge|lamppost|walllamp"),
    "mugambala": _a("Mugambala", "mugambala", 1301.3, -1925.3, 34.0, "brazier|torch|walllamp", oculta="canopy"),
    "robodromo": _a("El Robódromo", "robodromo", -279.0, -282.0, 70.5, "hazardlight|lamppost02", color="#ffcf5a", techo=100, oculta="yellowglow|lowmist|scale_obj|sun_beam"),
    "empireo": _a("Dominio Empíreo", "empireo", 729.7, -1250.0, 7249.0, "brazier", color="#8fd8ff", oculta="_col_|collision|runedisplay"),
    "enigma": _a("Crisol Enigmático", "enigma", 266.7, 266.7, 89.8, None, oculta="collision"),
    "nokhudon": _a("Terreno de Pruebas Nokhudon", "nokhudon", 4176.0, -533.3, 380.6, "torch|streetlight"),
    "carniceria": _a("Jaula de Carnicería", "carniceria", 380.5, 445.0, -42.4, "streetlight|walllight|lantern", color="#ffd27a", techo=120, medio=130, oculta="spotlight01|expeditionexplosives|grounddecal"),
})


# Un personaje de Retail por clase, con su ropa y sus armas (22-dic-2026, exportados con nucleo/atlas3d/wowexport/criaturas.py; los puntos
# de anclaje de verdad van en <modelo>.adj.json). «clase_raza» = la misma clase con otra raza, para que se parezca al jugador real.
def _c(modelo, alto, icono, reposo="Ready1H", **kw):
    return dict(gltf=f"npc_ok/{modelo}.glb", altoYd=alto, icono=icono, reposo=reposo, **kw)


CLASES = {
    "guerrero": _c("ar_guerrera_orca", 2.2, "furia"),
    "guerrero_tauren": _c("ar_guerrero_tauren", 2.7, "furia"),
    "paladin": _c("ar_paladin_humano", 2.15, "ret", "Ready2H"),
    "sacerdote": _c("ar_sacerdotisa_sangre", 2.05, "disc", "Stand"),
    "mago": _c("ar_maga_sangre", 2.05, "mago_escarcha", "ReadySpellDirected"),
    "caballero_muerte": _c("ar_caballero_muerte", 2.15, "clase_deathknight", "Ready2H"),
    "druida": dict(gltf="creature/druidcat/druidcatskinblack.glb", altoYd=1.35, icono="feral", reposo="Stand"),          # forma felina
    "picaro": dict(gltf="npc_ok/trol_ejecutor_furiarena.glb", altoYd=2.2, icono="clase_rogue"),
    "cazador": _c("ar_cazador", 2.25, "clase_hunter", "Stand"),                     # elfo de sangre con arco
    "chaman": _c("ar_chaman_enana", 1.5, "resto_chaman", "ReadySpellDirected"),    # enana Hierro Negro
    "brujo": _c("ar_brujo_orco", 2.2, "destro", "ReadySpellDirected"),
    "monje": _c("ar_monje_pandaren", 2.25, "viajero", "ReadyUnarmed"),
    "monje_humano": _c("ar_monje_humano", 2.1, "viajero", "ReadyUnarmed"),
    "monje_tejedor": _c("ar_monje_elfa", 2.2, "tejedor", "ReadyUnarmed"),          # elfa de la noche, la que cura
    "cazador_demonios": _c("ar_cazador_demonios", 2.3, "clase_demonhunter"),
    "evocador": _c("ar_evocador", 2.6, "clase_evoker", "Stand"),
    "rana": _c("ar_rana", .95, "disc", "Stand"),                                    # quien está convertido en rana (Maleficio); el ícono es el de su clase
}


class Arena:
    def __init__(self, nombre):
        self.d = ARENAS[nombre]
        self.m = self.d["marco"]
        self.e = 100 / (self.m[1] - self.m[0])            # unidades del motor por yarda

    def uv(self, x, z):
        return [round((x - self.m[0]) / (self.m[1] - self.m[0]), 5), round((z - self.m[2]) / (self.m[3] - self.m[2]), 5)]

    def mundo(self, **kw):
        return dict(tipo="mundo", gltf=WX + self.d["gltf"], marco=self.m, **{**{q: self.d[q] for q in ("oculta", "recorte") if q in self.d}, **kw})

    def luces(self, **kw):                                # las arenas sin nada que arda (Crisol Enigmático) no tienen `busca`
        r = dict(tipo="luces_mundo", busca=self.d["busca"], centro=self.uv(*self.d["centro"]), **self.d["luz"])
        if "salvo" in self.d:
            r["salvo"] = self.d["salvo"]
        return {**r, **kw}

    def jugador(self, id, clase, bando, camina, **kw):
        r = dict(tipo="jugador", id=id, color=ALIADO if bando == "aliado" else RIVAL, yg=self.d["piso"], **CLASES[clase])
        adj = os.path.join(RAIZ, WX.strip("/"), r["gltf"][:-4] + ".adj.json")
        if os.path.exists(adj):
            r["adjuntos"] = json.load(open(adj, encoding="utf-8"))
        r["gltf"] = WX + r["gltf"]
        if "icono" in r:
            r["icono"] = ICO.format(r["icono"])
        r["camina"] = [[t, *self.uv(x, z)] for t, x, z in camina]
        return {**r, **kw}

    def cam(self, t, x, z, dist, incl, giro, fov=38, alto=1.6):
        u, v = self.uv(x, z)
        return dict(t=t, u=u, v=v, yg=self.d["piso"] + alto, dist=round(dist * self.e, 3), incl=incl, giro=giro, fov=fov)
