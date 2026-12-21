# -*- coding: utf-8 -*-
"""Kit NFL del Atlas 3D (20-dic-2026, Snap Theory; docs/estilo_atlas3d.md §13) — lado Python.

Arma la escena JSON que lee atlas.js + nucleo/atlas3d/nfl/nfl.js (gancho `modulos`). Unidades = YARDAS:
x a lo largo (yarda 50 en x = 0, líneas de gol en ±50, fondo en ±60), z a lo ancho (bandas ±26,667), y arriba.
La ofensiva ataca hacia +x salvo que la toma diga otra cosa: su derecha = +z, su izquierda = −z.

    from nucleo.atlas3d.nfl.nfl import Toma, EQUIPOS, yarda
    T = Toma("T1", 0, 17)
    T.cam(0, x=47, z=0, y=1, dist=16, incl=12, giro=90)
    T.capa(T.estadio(zonas=…))
    T.capa(dict(tipo="jugadores_nfl", equipos=…, jugadores=[…], balon=[…], reloj=[[t, tj], …]))
    T.capa(dict(tipo="holo_nfl", items=[…]))
    T.guarda("videos/<v>/atlas/tomas/T1.json")

Cámara del motor: objetivo (x, y, z) y la cámara a `dist` con `incl` (grados sobre el suelo) y `giro` (0 = la cámara en z+
mirando hacia −z; 90 = en x+ mirando hacia −x; 180 = en z−; −90/270 = en x−). Los giros SÍ pasan de ±35°: el campo no es un
mapa de juego (la regla U20 es para mapas originales) y la órbita alrededor de la jugada es parte del estilo del canal.
"""
import json
import os

MAPA, D = 100.0, 66.7          # atlas.js: 100 unidades de ancho; profundidad sin capa «mapa» = 66,7
MODULO = "/nucleo/atlas3d/nfl/nfl.js"
CIAN, NARANJA = "#29d3ff", "#ff7a1a"

# Uniformes (SIN logos: ni alas en el casco de PHI ni «Flying Elvis» en el de NE; colores oficiales de cada club).
EQUIPOS = {
    # Super Bowl LII: Eagles de verde medianoche con pantalón blanco [F2][F12 de investigacion_jugada.md]
    "PHI_verde": dict(camiseta="#004c54", numero="#ffffff", contorno="#0c0c0c", franjaManga="#a5acaf", pantalon="#eef0ee",
                      casco="#004c54", cascoMetal=.45, mascara="#161616", medias="#004c54", guantes="#101010", tacos="#0e0e0e",
                      acento="#a5acaf", pantalonFranja="#004c54", camisetaK=1.55),
    # Patriots de BLANCO con pantalón azul marino y casco plateado [F12]
    "NE_blanco": dict(camiseta="#f4f5f2", numero="#0b2347", contorno="#c8102e", franjaManga="#0b2347", pantalon="#0b2347",
                      casco="#b0b7bc", cascoMetal=.65, mascara="#0b2347", franjaCasco=None, medias="#0b2347", guantes="#f0f0f0", tacos="#0e0e0e",
                      acento="#0b2347", pantalonFranja="#ffffff"),
    # oficiales: camisa a rayas blanco/negro, pantalón blanco, gorra negra (el árbitro principal la lleva blanca)
    "REF": dict(camiseta="#f2f2f2", rayas="#111111", numero="#111111", contorno=None, pantalon="#f2f2f2", gorra="#141414",
                medias="#111111", guantes="#b07a58", tacos="#0e0e0e"),
}
PIELES = ["#5e3b26", "#7a4e33", "#8a5a3c", "#a87454", "#c79a7a", "#e0b896", "#4a2e1e"]


def yarda(lado, n):
    """x de la yarda n del lado dado: yarda('NE', 1) con la ofensiva atacando +x = 49 (la NE es la meta de x = +50)."""
    return 50 - n if lado == "+" else -50 + n


def uv(x, z):
    return .5 + x / MAPA, .5 + z / D


class Toma:
    def __init__(self, nombre, de, a, ancho=1920, alto=1080):
        self.nombre, self.de, self.a = nombre, de, a
        self.E = dict(de=de, a=a, ancho=ancho, alto=alto, modulos=[MODULO], camara=[], capas=[], anclas={},
                      sol=[-18, 90, 14], fondo="#04060a", far=900, near=.05)

    def cam(self, t, x, z, y=1.0, dist=20, incl=30, giro=0, fov=35, **kw):
        u, v = uv(x, z)
        self.E["camara"].append(dict(t=t, u=round(u, 5), v=round(v, 5), y=y, dist=dist, incl=incl, giro=giro, fov=fov, **kw))

    def capa(self, c):
        if c.get("tipo") == "holo_nfl" and FOTOS:
            c.setdefault("fotos", FOTOS)          # globos con la foto real (20-dic)
        self.E["capas"].append(c)
        return c

    def escena(self, **kw):
        self.E.update(kw)

    @staticmethod
    def estadio(**kw):
        c = dict(tipo="estadio_nfl")
        c.update(kw)
        return c

    def guarda(self, ruta):
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        self.E["camara"].sort(key=lambda k: k["t"])
        json.dump(self.E, open(ruta, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        return ruta


FOTOS = None            # carpeta servida de las fotos de los globos (la fija cada video: «/videos/<v>/atlas/fotos/»)
MODELO_JUGADOR = "/videos/nfl_philly_special/atlas/modelos/jugador_22654.glb"   # Hikky, CC-BY (BlendSwap #22654); crédito en youtube.json


def jugador(id, eq, num, nombre, pos, ruta, poses=None, mira=None, **kw):
    """ruta: [[t, x, z], …] (t de la JUGADA, yardas) · poses: [[t, 'pose', {dur, mano, mezcla, quieto}], …] ·
    mira: [[t, grados | [x, z] | None], …] (None = mira hacia donde va)."""
    j = dict(id=id, eq=eq, num=num, nombre=nombre, pos=pos, ruta=ruta, poses=poses or [[-99, "erguido"]])
    if mira:
        j["mira"] = mira
    j.update(kw)
    return j
