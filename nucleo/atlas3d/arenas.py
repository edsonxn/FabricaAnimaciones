# -*- coding: utf-8 -*-
"""KIT DE ARENAS del Atlas 3D (21-dic-2026): arenas exportadas + un modelo por clase, listos para armar una toma sin medir nada.

    from arenas import Arena, ALIADO, RIVAL
    A = Arena("lordaeron")
    capas = [A.mundo(), A.luces(max=8), A.jugador("sanador", "sacerdote", "aliado", [(0, 1675, 1279), (2, 1664, 1269)], mira="rival")]
    camara = [A.cam(0, 1651, 1281, dist=26, incl=10, giro=262)]            # todo en YARDAS y coordenadas del GLB

Capas en `capas_accion.js` (docs/atlas3d_capas.md §14). Otra arena = otra entrada en ARENAS; otra clase = otra en CLASES.
"""
import math

WX = "/videos/_kit_atlas3d/wx/"
ICO = "/videos/gaia_arenas_jugadas/atlas/iconos/{}_x4.jpg"
ALIADO, RIVAL = "#38e06a", "#ff3b30"          # el usuario, 20-dic-2026: verde nosotros, rojo el enemigo
MODULOS = ["/nucleo/atlas3d/capas_pro.js", "/nucleo/atlas3d/capas_accion.js"]

ARENAS = {
    # marco [x0, x1, z0, z1] del GLB; piso = altura del suelo; busca = objetos que arden; centro = de ahí hacia afuera se encienden
    "lordaeron": dict(gltf="mundo/lordaeron_ruinas.glb", marco=[1502, 1802, 1142, 1442], piso=35.0, busca="brazier|^candle|torch", centro=(1666, 1282),
                      luz=dict(color="#ff9a3c", llama=.8, int=5)),
    "maldraxxus": dict(gltf="mundo/maldraxxus_coliseo.glb", marco=[2179, 2329, 2757, 2907], piso=3260.0, busca="brazier|torch|lamppost", salvo="unlit|destroyed",
                       centro=(2252, 2818), luz=dict(color="#58ff9a", llama=.9, int=4)),
}
# un modelo del juego por clase (los del kit de hoy; `ropa` recolorea). Cazador, chamán, brujo y monje son PROVISIONALES (el PNJ del disco que más se parece); faltan de exportar cazador de demonios y evocador
CLASES = {
    "guerrero": dict(gltf="npc_ok/grunt.glb", altoYd=2.35, icono="furia"),
    "paladin": dict(gltf="npc_ok/bolvar.glb", altoYd=2.25, icono="ret"),
    "sacerdote": dict(gltf="npc_ok/solomon.glb", altoYd=2.1, icono="disc", reposo="Stand", ropa=dict(sat=.04, tinte="#dbe8ff", luz=4.2)),
    "mago": dict(gltf="npc_ok/morganth.glb", altoYd=2.1, icono="mago_escarcha", reposo="Stand"),
    "caballero_muerte": dict(gltf="npc_ok/enano_sobrestante_yunque_colerico.glb", altoYd=1.75, icono="clase_deathknight"),
    "druida": dict(gltf="creature/druidcat/druidcatskinblack.glb", altoYd=1.35, icono="feral", reposo="Stand"),
    "picaro": dict(gltf="npc_ok/trol_ejecutor_furiarena.glb", altoYd=2.2, icono="clase_rogue"),
    "cazador": dict(gltf="npc_ok/pv_raene.glb", altoYd=2.3, icono="clase_hunter"),                    # Raene Correlobos, centinela elfa
    "chaman": dict(gltf="npc_ok/gath.glb", altoYd=2.35, icono="resto_chaman"),                        # orco con hacha
    "brujo": dict(gltf="npc_ok/pv_sarilus.glb", altoYd=1.95, icono="destro"),                         # no-muerto de morado
    "monje": dict(gltf="npc_ok/pv_pirata_espadachin.glb", altoYd=2.1, icono="viajero"),               # humano a puño limpio
}


class Arena:
    def __init__(self, nombre):
        self.d = ARENAS[nombre]
        self.m = self.d["marco"]
        self.e = 100 / (self.m[1] - self.m[0])            # unidades del motor por yarda

    def uv(self, x, z):
        return [round((x - self.m[0]) / (self.m[1] - self.m[0]), 5), round((z - self.m[2]) / (self.m[3] - self.m[2]), 5)]

    def mundo(self, **kw):
        return dict(tipo="mundo", gltf=WX + self.d["gltf"], marco=self.m, **kw)

    def luces(self, **kw):
        r = dict(tipo="luces_mundo", busca=self.d["busca"], centro=self.uv(*self.d["centro"]), **self.d["luz"])
        if "salvo" in self.d:
            r["salvo"] = self.d["salvo"]
        return {**r, **kw}

    def jugador(self, id, clase, bando, camina, **kw):
        r = dict(tipo="jugador", id=id, color=ALIADO if bando == "aliado" else RIVAL, yg=self.d["piso"], **CLASES[clase])
        r["gltf"] = WX + r["gltf"]
        if "icono" in r:
            r["icono"] = ICO.format(r["icono"])
        r["camina"] = [[t, *self.uv(x, z)] for t, x, z in camina]
        return {**r, **kw}

    def cam(self, t, x, z, dist, incl, giro, fov=38, alto=1.6):
        u, v = self.uv(x, z)
        return dict(t=t, u=u, v=v, yg=self.d["piso"] + alto, dist=round(dist * self.e, 3), incl=incl, giro=giro, fov=fov)
