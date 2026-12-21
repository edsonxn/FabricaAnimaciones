# -*- coding: utf-8 -*-
"""[Neon 21-dic-2026] Escena nueva de 15 segundos: «EL ASEDIO DE CRESTAGRANA» (Kit Atlas 3D · Ronda 1 + 2 + 3).

Demuestra TODAS las mejoras del Kit Atlas 3D sobre el mapa 4K real de Crestagrana (Reinos del Este):
  • Relieve geográfico real esculpido (lago hundido + meseta de Villa del Lago + risco de Petravista + picacho de Ilgalar + cordilleras)
  • Ronda 1: cúpula atmosférica 360°, PBR de pergamino, rim light, sombras de contacto automáticas, paleta natural sobria sin sobresaturar rojo
  • Ronda 2: escritorio de cartógrafo en los 4 bordes (brújula, pergaminos, botella de vidrio, monedas, tachuelas, velas AAA),
             luces prácticas en edificios/faroles, anillos rúnicos, almas/magia ascendente, horizonte 360°
  • Ronda 3 (NUEVO):
      1. `capaAgua`: Lago Sempiterno animado (ondas fBm, cáusticas, reflejo solar especular y espuma orgánica en toda la orilla)
      2. `capaAves`: bandadas de cuervos/aves 3D con alas articuladas planeando sobre Petravista e Ilgalar
      3. `capaRayos`: andanadas parabólicas incendiarias de balistas con estela, chispas y explosión + tormenta arcana de Morganth
      4. `capaHumoColumna`: columnas volumétricas de humo con brasas y viento en Estepas Ardientes y el asedio
      5. `capaNubesMapa`: velo de nubes atmosféricas deslizándose sobre los picos + HUD heráldico (`titulo_epico` + `marcador_tactico`)

Uso:
  PYTHONUTF8=1 python videos/wow_hardcore_reglas/atlas/asedio_crestagrana/escena.py
"""
import json
import math
import os
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", "..", ".."))
sys.path.insert(0, RAIZ)
from nucleo.atlas3d.biblioteca import modelos  # noqa: E402

W_, H_ = 1920, 1080
DUR = 15.0


def disco(u, v, r, n=20, D=66.7):
    return [[round(u + r * math.cos(a) / 100, 4), round(v + r * math.sin(a) / D, 4)]
            for a in [i * 2 * math.pi / n for i in range(n)]]


def verificar_ruta(url):
    rel = url.lstrip("/").replace("/", os.sep)
    abs_p = os.path.join(RAIZ, rel)
    assert os.path.exists(abs_p), f"Falta asset en disco: {abs_p}"
    return url


# Polígono ceñido al contorno exacto de Lago Sempiterno (cero invasión sobre la ladera norte)
LAGO_POL = [
    [0.174, 0.516], [0.214, 0.492], [0.262, 0.494], [0.298, 0.510],
    [0.318, 0.508], [0.356, 0.498], [0.390, 0.464], [0.410, 0.438],
    [0.445, 0.440], [0.474, 0.480], [0.508, 0.512], [0.554, 0.522],
    [0.594, 0.534], [0.613, 0.564], [0.608, 0.594], [0.582, 0.576],
    [0.548, 0.610], [0.518, 0.654], [0.484, 0.668], [0.454, 0.648],
    [0.424, 0.688], [0.394, 0.688], [0.382, 0.640], [0.362, 0.570],
    [0.326, 0.560], [0.286, 0.576], [0.242, 0.560], [0.200, 0.542],
]


def construir_relieve():
    """Mapa de alturas geográfico real (1024x683): cordilleras altas, valle navegable, riscos en Petravista/Ilgalar y cuenca hundida en Lago Sempiterno."""
    W, H = 1024, 683
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    u = xx / W
    v = yy / H

    def ridge(ux, vy, fx, fy, ph):
        s = np.sin(ux * fx + ph) * np.cos(vy * fy - ph * .7) + .5 * np.sin((ux * fx * 1.7 - vy * fy * 1.3) + ph * 1.9)
        return np.abs(s) / 1.5

    n_mont = (
        0.52 * ridge(u, v, 24.0, 18.0, 1.1) +
        0.30 * ridge(u, v, 48.0, 38.0, 3.7) +
        0.18 * ridge(u, v, 92.0, 72.0, 6.2)
    )

    alt = np.full((H, W), 0.16, dtype=np.float32)

    # Cordillera Norte (Estepas Ardientes — alta y dramática, con paso central en u=0.455)
    m_norte = np.clip((0.36 - v) / 0.28, 0.0, 1.0) ** 1.45
    paso_n = np.exp(-((u - 0.455) / 0.055) ** 2) * np.clip((v - 0.18) / 0.18, 0.0, 1.0)
    alt += m_norte * (1.0 - 0.72 * paso_n) * (0.48 + 0.46 * n_mont)

    # Cordilleras Sur, Oeste y Este
    alt += (np.clip((v - 0.73) / 0.20, 0.0, 1.0) ** 1.4) * (0.42 + 0.42 * n_mont)
    alt += (np.clip((0.18 - u) / 0.16, 0.0, 1.0) ** 1.5) * (0.42 + 0.36 * n_mont)
    alt += (np.clip((u - 0.84) / 0.14, 0.0, 1.0) ** 1.45) * (0.45 + 0.38 * n_mont)

    # Colina al norte del lago
    alt += 0.18 * np.exp(-(((u - 0.515) / 0.065) ** 2 + ((v - 0.455) / 0.045) ** 2)) * (0.65 + 0.5 * n_mont)

    # Meseta elevada de Fuerte de Petravista (plana arriba para que el complejo de la fortaleza apoye sin hundirse)
    r_pet = np.clip(np.exp(-(((u - 0.668) / 0.056) ** 2 + ((v - 0.525) / 0.052) ** 2)) * 1.4, 0.0, 1.0)
    alt = np.maximum(alt, 0.16 + 0.20 * r_pet)

    # Picacho de Torre de Ilgalar
    r_ilg = np.clip(np.exp(-(((u - 0.788) / 0.046) ** 2 + ((v - 0.470) / 0.048) ** 2)) * 1.35, 0.0, 1.0)
    alt = np.maximum(alt, 0.16 + 0.30 * r_ilg)

    # Meseta suave de Villa del Lago
    r_vil = np.exp(-(((u - 0.255) / 0.078) ** 2 + ((v - 0.435) / 0.055) ** 2))
    alt = alt * (1.0 - 0.60 * r_vil) + 0.16 * (0.60 * r_vil)

    # Cuenca hundida de Lago Sempiterno (un poco más estrecha en desenfoque para borde nítido)
    mask_im = Image.new("L", (W, H), 0)
    dr = ImageDraw.Draw(mask_im)
    dr.polygon([(p[0] * W, p[1] * H) for p in LAGO_POL], fill=255)
    dr.line([(0.60 * W, 0.58 * H), (0.64 * W, 0.63 * H), (0.68 * W, 0.71 * H), (0.74 * W, 0.68 * H), (0.72 * W, 0.61 * H), (0.78 * W, 0.60 * H)], fill=200, width=12)
    mask_im = mask_im.filter(ImageFilter.GaussianBlur(radius=6))
    m_lago = np.asarray(mask_im, dtype=np.float32) / 255.0
    alt = alt * (1.0 - m_lago)

    # Estribo suave del Puente de Villa del Lago
    m_puente = np.exp(-(((u - 0.323) / 0.012) ** 2 + ((v - 0.525) / 0.045) ** 2))
    alt = np.maximum(alt, 0.08 * m_puente)

    arr = np.clip(alt * 255.0, 0, 255).astype(np.uint8)
    out = Image.fromarray(arr, mode="L").filter(ImageFilter.GaussianBlur(radius=2.0))
    ruta = os.path.join(AQUI, "crestagrana_relieve_pro.png")
    out.save(ruta)
    return "/videos/wow_hardcore_reglas/atlas/asedio_crestagrana/crestagrana_relieve_pro.png"


def main():
    relieve_url = construir_relieve()

    MAPA_TEX = verificar_ruta("/videos/_kit_atlas3d/mapas/crestagrana_4k.jpg")
    WXU = "/videos/_kit_atlas3d/wx/utileria/"
    WMO = "/videos/_kit_atlas3d/wx/world/wmo/azeroth/buildings/"
    NPC = "/videos/_kit_atlas3d/wx/npc/"
    RED = "/videos/_kit_atlas3d/wx/world/azeroth/redridge/passivedoodads/"
    ELW = "/videos/_kit_atlas3d/wx/world/azeroth/elwynn/passivedoodads/"
    BS  = "/videos/_kit_atlas3d/wx/world/azeroth/burningsteppes/passivedoodads/"
    ORC = "/videos/_kit_atlas3d/wx/world/generic/orc/passivedoodads/"
    HUM = "/videos/_kit_atlas3d/wx/world/generic/human/passivedoodads/"

    # Edificios REALES CON TEXTURA CRISP de WoW (cero bloques grises sin textura!)
    TOWNHALL  = verificar_ruta(WMO + "redridge_townhall/redridge_townhall.glb")
    INN       = verificar_ruta(WMO + "redridge_inn/redridge_inn.glb")
    SMITH     = verificar_ruta(WMO + "redridge_blacksmith/redridge_blacksmith.glb")
    BARRACKS  = verificar_ruta(WMO + "redridge_barracks/redridge_barracks.glb")
    STABLE    = verificar_ruta(WMO + "redridge_stable/redridge_stable.glb")
    LUMBER    = verificar_ruta(WMO + "redridge_lumbermill/redridge_lumbermill.glb")
    MAGETOWER = verificar_ruta(WMO + "redridge_magetower/redridge_magetower.glb")
    CHAPEL    = verificar_ruta(WMO + "chapel/redridgechapel.glb")
    BRIDGE    = verificar_ruta("/videos/_kit_atlas3d/wx/world/wmo/azeroth/collidabledoodads/redridge/redridgedamagedbridge/redridgedamagedbridge.glb")

    # 4 Héroes animados reales de WoW
    BOLVAR    = verificar_ruta(NPC + "bolvar.glb")
    GRUNT     = verificar_ruta(NPC + "grunt.glb")
    GATH      = verificar_ruta(NPC + "gath.glb")
    MORGANTH  = verificar_ruta(NPC + "morganth.glb")

    # Asedio, estandartes, naturaleza con proporciones verificadas
    BALLISTA  = verificar_ruta(ELW + "ballista/ballista.glb")
    BALL_RUIN = verificar_ruta(ELW + "ballistaruined/ballistaruined.glb")
    CAMPFIRE  = verificar_ruta(ELW + "campfire/elwynncampfire.glb")
    FAROL     = verificar_ruta(modelos("elwynn", "cerca", incluir="lamppost")[0])
    SPIKES    = verificar_ruta(RED + "spikewall/battlegladewoodspikesshortrow.glb")
    SPIKES2   = verificar_ruta(ELW + "battlegladewoodspikes/battlegladewoodspikes.glb")
    ROWBOAT   = verificar_ruta(RED + "rowboat/rowboat01.glb")
    DOCK_BW   = verificar_ruta(RED + "dockpieces/redridgedocksboardwalk01.glb")
    BAN_LION  = verificar_ruta(HUM + "banners/stormwindlionbanner.glb")
    BAN_GRIF  = verificar_ruta(HUM + "banners/stormwindgriffonbanner01.glb")
    BAN_CLAN  = verificar_ruta(ORC + "banners/clanbanner.glb")
    BAN_OGRE  = verificar_ruta(ORC + "banners/ogrebannertiger.glb")
    ORC_CRATE = verificar_ruta(ORC + "barrelsandcrates/orccrate01.glb")
    ORC_BARR  = verificar_ruta(ORC + "barrelsandcrates/orcbarrel01.glb")
    ESPADA    = verificar_ruta(ELW + "battlegladesword/battlegladesword.glb")
    ESCUDO    = verificar_ruta(ELW + "battlegladeshield1/battlegladeshield1.glb")

    ARB_RED   = [verificar_ruta(RED + f"trees/redridgetreecanopy0{i}.glb") for i in (1, 2, 3, 4)]
    ARB_BS    = [verificar_ruta(BS  + f"trees/burningmidtree0{i}.glb") for i in (1, 2, 3, 4)]
    BUSH_RED  = [verificar_ruta(RED + f"bush/redridgebush0{i}.glb") for i in (1, 2, 3)]
    ROCK_LOW  = [verificar_ruta(ELW + f"detail/elwynnrock{i}/elwynnrock{i}.glb") for i in (1, 2)]

    # Escritorio de cartógrafo (4 bordes ricos y perfectamente encuadrados en apertura y cierre!)
    MESA_PROPS = [
        dict(gltf=WXU + "generalbookstacktall01.glb", respaldo="libro", u=-.05, v=.24, giro=72, alto=9.5),
        dict(gltf=WXU + "generalbookstackshort01.glb", respaldo="libro", u=-.04, v=.56, giro=125, alto=5.5),
        dict(tipo="pergaminos", u=-.04, v=.80, giro=28, alto=4.0),
        dict(tipo="tintero", u=-.03, v=1.03, alto=4.8),
        dict(tipo="pluma", u=-.03, v=1.03, giro=-65, alto=17, boca=4.0),
        dict(gltf=WXU + "goblet02.glb", respaldo="copa", u=.86, v=-.08, giro=20, alto=6.8),
        dict(tipo="botella", u=1.03, v=.22, giro=15, alto=10.5),
        dict(gltf=WXU + "mug01.glb", respaldo="copa", u=1.03, v=.44, giro=-40, alto=5.4),
        dict(tipo="brujula", u=1.02, v=.66, giro=-22, alto=2.2),
        dict(tipo="monedas", u=1.02, v=.84, giro=18, alto=1.3),
        dict(tipo="tachuela", u=.012, v=.018, alto=1.3, dy=.2),
        dict(tipo="tachuela", u=.988, v=.018, alto=1.3, dy=.2),
        dict(tipo="tachuela", u=.012, v=.982, alto=1.3, dy=.2),
        dict(tipo="tachuela", u=.988, v=.982, alto=1.3, dy=.2),
    ]

    capas = []

    # 1) Escritorio + velas AAA (se ocultan limpiamente con `vis`/`op` en vuelo rasante 4.1..11.6s)
    op_mesa = [[0, 1], [3.7, 1], [4.1, 0], [11.6, 0], [12.1, 1]]
    capas.append(dict(
        tipo="escritorio", semilla=14, vineta=.30, polvo=False, sombraDinamica=True, utileria=MESA_PROPS,
        papel=[[0, 1], [0.7, 1], [1.6, 0]], vis=op_mesa,
    ))
    capas.append(dict(
        tipo="vela", gltf=WXU + "generalcandelabra01.glb", u=-.03, v=-.07, alto=14,
        intensidad=195, op=op_mesa, suave=True
    ))
    capas.append(dict(
        tipo="vela", gltf=WXU + "candle01.glb", u=.12, v=-.09, alto=5.5,
        intensidad=68, op=op_mesa, suave=True
    ))
    capas.append(dict(
        tipo="vela", u=1.02, v=-.08, escala=2.3,
        intensidad=160, op=op_mesa, suave=True
    ))

    # 2) Mapa 4K real de Crestagrana con relieve geográfico esculpido
    capas.append(dict(
        tipo="mapa", textura=MAPA_TEX, altura=relieve_url, segs=220, falda=False, quema=.82,
        relieve=[[0, 0], [0.85, 0], [2.45, 6.2], [15.0, 6.2]],
        gris=.05, tinte="#e2d2b8", tinteK=.05,
    ))

    # 3) [RONDA 3] LAGO SEMPITERNO — Agua cartográfica animada ceñida a la cuenca (dy=.28 para abrazo perfecto de orillas!)
    capas.append(dict(
        tipo="agua", poligono=LAGO_POL, segs=96,
        color="#1a4158", colorClaro="#5a94ae", espuma="#e0ebee",
        dy=[[0, .20], [0.85, .20], [2.45, .29], [15.0, .29]],
        op=[[0, .24], [1.0, .42], [2.4, .60], [15.0, .60]],
        escala=1.15, vel=1.25, brillo=1.05, bordeSuave=1.25,
    ))

    # 4) [RONDA 3] Nubes atmosféricas deslizándose suavemente sobre las cordilleras
    capas.append(dict(
        tipo="nubes_mapa", alto=18.5, escala=2.4, vel=[.026, .010], color="#f4ecd8",
        op=[[0, .06], [1.8, .15], [4.2, .12], [11.5, .10], [13.2, .16]],
    ))

    # 5) Cúpula atmosférica 360° (dusk alpino natural con silueta de cordillera — solo en vuelo rasante 3.8..12.2s)
    capas.append(dict(
        tipo="ambiente",
        cielo=dict(
            arriba="#162133", horizonte="#545c6c", abajo="#23252c",
            nubes=.52, nubeColor="#959fb0",
            astro=dict(dir=[-.48, .24, -1.0], color="#ffe4bc", tam=.07, int=.72),
            horizonteSilueta=dict(estilo="montana", altura=.12, color="#19202b", color2="#2b3444"),
            op=[[0, 0], [3.6, 0], [4.4, 1], [11.4, 1], [12.3, 0]],
        ),
        nieblaBaja=dict(
            u=.45, v=.55, radio=16.0, dy=.38, pasoY=.26, color="#b8c4cf", vel=.75,
            op=[[0, 0], [2.5, .08], [5.5, .12], [10.0, .10], [13.0, .07]],
        ),
        niebla=dict(color="#303846", densidad=[[0, 0], [3.8, 0], [4.6, .010], [11.2, .010], [12.2, 0]]),
    ))

    # Polvo al elevarse las cordilleras
    capas.append(dict(tipo="polvo", t0=.9, dur=1.4, area=[[0.12, 0.16], [0.88, 0.16], [0.88, 0.84], [0.12, 0.84]],
                      n=110, trozos=6, tam=1.4, vel=.9, sube=1.2, vida=1.2, color="#9e8768", op=.42, semilla=11))

    # ------------------------------------------------------------------ BOSQUES REALES DE CRESTAGRANA Y ESTEPAS ARDIENTES
    capas.append(dict(
        tipo="arboles",
        poligono=[[0.14, 0.34], [0.84, 0.34], [0.84, 0.78], [0.14, 0.78]],
        huecos=[
            LAGO_POL,
            disco(0.26, 0.44, 6.2),
            disco(0.323, 0.525, 4.4),
            disco(0.668, 0.540, 7.2),
            disco(0.788, 0.488, 5.4),
            disco(0.455, 0.57, 7.5),
        ],
        n=72, modelos=ARB_RED, alto=1.18, semilla=17, crecer=[1.4, 2.7],
    ))
    capas.append(dict(
        tipo="arboles",
        poligono=[[0.24, 0.14], [0.76, 0.14], [0.76, 0.31], [0.24, 0.31]],
        huecos=[disco(0.455, 0.25, 4.5), disco(0.70, 0.10, 9.0)],
        n=28, modelos=ARB_BS, alto=1.28, semilla=29, crecer=[1.7, 2.9],
    ))

    # ------------------------------------------------------------------ EDIFICIOS REALES CON TEXTURA CRISP DE WOW
    edificios = [
        # A) VILLA DEL LAGO (Alianza — orilla oeste)
        dict(gltf=TOWNHALL,  u=0.255, v=0.402, ancho=3.7, giro=-12, t0=1.55, ancla="villa_lago",
             luz=dict(color="#ffcf88", intensidad=8.5, dist=6.5, decae=1.7, dy=1.4, parpadeo=.05, halo=True, haloTam=.55, haloOp=.38)),
        dict(gltf=INN,       u=0.212, v=0.422, ancho=3.1, giro=22,  t0=1.68,
             luz=dict(color="#ffca7e", intensidad=6.5, dist=5.5, decae=1.7, dy=1.2, parpadeo=.06, halo=True, haloTam=.45, haloOp=.34)),
        dict(gltf=BARRACKS,  u=0.296, v=0.415, ancho=3.2, giro=-28, t0=1.75),
        dict(gltf=SMITH,     u=0.232, v=0.440, ancho=2.4, giro=8,   t0=1.82),
        dict(gltf=STABLE,    u=0.192, v=0.445, ancho=2.5, giro=38,  t0=1.88),
        dict(gltf=LUMBER,    u=0.285, v=0.382, ancho=2.4, giro=-40, t0=1.94),
        # Puente Dañado de Villa del Lago + muelles + botes meciendo en el lago
        dict(gltf=BRIDGE,    u=0.323, v=0.525, ancho=4.7, giro=80,  t0=1.60, dy=.28, ancla="puente"),
        dict(gltf=DOCK_BW,   u=0.268, v=0.496, ancho=1.7, giro=-10, t0=2.05, dy=.10),
        dict(gltf=ROWBOAT,   u=0.252, v=0.515, ancho=1.35, giro=35, t0=2.12, dy=.31, vuela=[.035, 1.8]),
        dict(gltf=ROWBOAT,   u=0.288, v=0.514, ancho=1.25, giro=-25, t0=2.18, dy=.31, vuela=[.030, 2.1]),

        # B) FUERTE DE PETRAVISTA — Complejo fortificado 100% TEXTURIZADO (cuartel central + torreón + forja + capilla + defensas orcas!)
        dict(gltf=BARRACKS,  u=0.674, v=0.520, ancho=4.9, giro=-18, t0=1.68, ancla="petravista",
             luz=dict(color="#ff7a34", intensidad=15.0, dist=10.0, decae=1.6, dy=2.2, parpadeo=.09, halo=True, haloTam=.95, haloOp=.46)),
        dict(gltf=TOWNHALL,  u=0.652, v=0.538, ancho=3.6, giro=32,  t0=1.76),
        dict(gltf=SMITH,     u=0.692, v=0.542, ancho=2.7, giro=-52, t0=1.84,
             luz=dict(color="#ff8c3a", intensidad=8.0, dist=6.0, decae=1.7, dy=1.2, parpadeo=.10, halo=True, haloTam=.65, haloOp=.42)),
        dict(gltf=CHAPEL,    u=0.620, v=0.482, ancho=2.6, giro=28,  t0=1.92),
        dict(gltf=LUMBER,    u=0.688, v=0.494, ancho=2.6, giro=12,  t0=1.98),
        # Empalizadas de pinchos, balistas de asedio Roca Negra, cajas, barriles y fogatas
        dict(gltf=SPIKES,    u=0.625, v=0.535, ancho=2.5, giro=10,  t0=2.05),
        dict(gltf=SPIKES,    u=0.630, v=0.505, ancho=2.5, giro=-18, t0=2.10),
        dict(gltf=SPIKES2,   u=0.642, v=0.468, ancho=2.1, giro=-42, t0=2.14),
        dict(gltf=BALLISTA,  u=0.606, v=0.518, ancho=2.10, giro=178, t0=2.15),
        dict(gltf=BALLISTA,  u=0.614, v=0.552, ancho=2.10, giro=172, t0=2.22),
        dict(gltf=BALL_RUIN, u=0.352, v=0.506, ancho=1.70, giro=15,  t0=2.28),
        dict(gltf=ORC_CRATE, u=0.642, v=0.518, ancho=1.15, giro=20,  t0=2.20),
        dict(gltf=ORC_BARR,  u=0.646, v=0.544, ancho=1.05, giro=-15, t0=2.25),
        dict(gltf=CAMPFIRE,  u=0.634, v=0.526, ancho=1.15, giro=0,   t0=2.18),
        dict(gltf=CAMPFIRE,  u=0.562, v=0.435, ancho=1.10, giro=25,  t0=2.30),
        dict(gltf=CAMPFIRE,  u=0.305, v=0.486, ancho=1.00, giro=0,   t0=2.18),

        # C) TORRE DE ILGALAR (Torre de Mago de Morganth)
        dict(gltf=MAGETOWER, u=0.788, v=0.468, ancho=4.2, giro=-32, t0=1.85, ancla="ilgalar"),

        # D) Rocas bajas bien apoyadas y arbustos de Crestagrana (cero rocas puntiagudas ni flotantes!)
        dict(gltf=ROCK_LOW[0], u=0.644, v=0.560, alto=.62, giro=20,  t0=2.0),
        dict(gltf=ROCK_LOW[1], u=0.755, v=0.492, alto=.68, giro=-40, t0=2.0),
        dict(gltf=ROCK_LOW[0], u=0.438, v=0.268, alto=.78, giro=10,  t0=2.0),
        dict(gltf=ROCK_LOW[1], u=0.492, v=0.275, alto=.72, giro=-25, t0=2.0),
        dict(gltf=BUSH_RED[0], u=0.340, v=0.482, ancho=1.15, giro=20, t0=2.0),
        dict(gltf=BUSH_RED[1], u=0.635, v=0.556, ancho=1.20, giro=-30, t0=2.0),
        dict(gltf=BUSH_RED[2], u=0.764, v=0.456, ancho=1.25, giro=45, t0=2.0),
        # Espada clavada + escudo en el acceso al puente
        dict(gltf=ESPADA,    u=0.312, v=0.492, alto=1.08, giro=-40, t0=2.25),
        dict(gltf=ESCUDO,    u=0.316, v=0.496, ancho=.72, giro=35,  t0=2.28),
    ]
    for ed in edificios:
        capas.append(dict(tipo="modelo", entra="sube", mancha="auto", realce=True, realceK=.14, **ed))

    # Estandartes plantados en el suelo: Alianza (capaBandera azul+león dorado ondeando) + Roca Negra (banners reales clavados)
    for u, v, gir in [(0.305, 0.484, -15), (0.335, 0.486, 20), (0.272, 0.432, 5)]:
        capas.append(dict(tipo="bandera", u=u, v=v, alto=2.15, color="#1f4798", orla="#e2b448",
                          emblema="leon", emblemaColor="#f2ca62", t0=2.05, giro=gir))
    for u, v, g, gir in [
        (0.640, 0.512, BAN_CLAN, 175), (0.645, 0.550, BAN_OGRE, 165), (0.600, 0.485, BAN_CLAN, -155),
    ]:
        capas.append(dict(tipo="modelo", gltf=g, u=u, v=v, alto=2.05, giro=gir, t0=2.05, entra="sube", mancha="auto"))

    for fx, fy, fgir in [(0.308, 0.495, -20), (0.334, 0.498, 25), (0.266, 0.425, 0), (0.242, 0.435, 15)]:
        capas.append(dict(
            tipo="modelo", gltf=FAROL, u=fx, v=fy, alto=1.68, giro=fgir, t0=2.0, entra="sube", mancha="auto",
            luz=dict(color="#ffd086", intensidad=6.8, dist=5.2, decae=1.7, dy=1.25, parpadeo=.06, halo=True, haloTam=.48, haloOp=.48)
        ))

    # ------------------------------------------------------------------ 4 PERSONAJES HÉROES ANIMADOS REALES DE WOW
    capas.append(dict(
        tipo="modelo", gltf=BOLVAR, u=0.316, v=0.492, alto=1.68, giro=92, t0=2.15, entra="sube", mancha="auto",
        realce=True, realceK=.22, ancla="bolvar",
        anims=[[2.15, "Ready2H", .9], [5.8, "BattleRoar", 1.0], [7.8, "Ready2H", .9], [10.4, "Attack2H", .95], [12.4, "Ready2H", .85]],
    ))
    capas.append(dict(
        tipo="modelo", gltf=GATH, u=0.628, v=0.530, alto=1.82, giro=-95, t0=2.15, entra="sube", mancha="auto",
        realce=True, realceK=.24,
        anims=[[2.15, "Ready2H", .9], [4.6, "Attack2H", 1.0], [6.6, "Ready2H", .9], [9.0, "Attack2H", 1.0]],
    ))
    marcha_norte = [[2.6, 0.452, 0.315], [5.5, 0.405, 0.382], [8.5, 0.358, 0.438], [11.6, 0.336, 0.480]]
    capas.append(dict(
        tipo="modelo", gltf=GRUNT, u=0.452, v=0.315, alto=1.58, giro=-90,
        t0=2.4, entra="sube", mancha="auto", realce=True, realceK=.18,
        camina=marcha_norte,
        anims=[[2.4, "Run", 1.05], [11.4, "Attack1H", 1.0]],
    ))
    capas.append(dict(
        tipo="huellas", ruta=[[0.452, 0.315], [0.405, 0.382], [0.358, 0.438], [0.336, 0.480]],
        t0=2.6, dur=8.8, paso=.62, tam=.34, lado=.14, color="#3a1c10", dy=.06,
        op=[[2.6, 0], [3.2, .65], [13.0, .55], [15.0, .4]],
    ))
    capas.append(dict(
        tipo="modelo", gltf=MORGANTH, u=0.764, v=0.478, alto=1.65, giro=-105, t0=2.3, entra="sube", mancha="auto",
        realce=True, realceK=.26,
        anims=[[2.3, "Stand", 1.0], [6.2, "SpecialUnarmed", .9], [9.5, "ReadyUnarmed", 1.0]],
    ))

    # ------------------------------------------------------------------ FLECHAS TÁCTICAS (activas en planos generales Acto I y cierre; se ocultan en close-ups para nunca tapar personajes!)
    op_flecha_g = [[2.5, 0], [3.0, .86], [4.3, .82], [4.9, 0], [11.9, 0], [12.7, .86], [15.0, .86]]
    capas.append(dict(
        tipo="flecha", de=[0.460, 0.255], a=[0.355, 0.455], curva=-.16, ancho=.82, arco=1.5, dy=.55,
        color="#a8281c", brillo="#d85438", oro="#d8a852", borde="#1c0a08",
        t0=2.5, dur=1.4, op=op_flecha_g,
    ))
    capas.append(dict(
        tipo="flecha", de=[0.632, 0.515], a=[0.365, 0.515], curva=.18, ancho=.88, arco=2.1, dy=.60,
        color="#a8281c", brillo="#d85438", oro="#d8a852", borde="#1c0a08",
        t0=2.7, dur=1.4, op=op_flecha_g,
    ))
    capas.append(dict(
        tipo="flecha", de=[0.245, 0.435], a=[0.312, 0.502], curva=-.14, ancho=.74, arco=1.1, dy=.55,
        color="#2a5ea8", brillo="#5e98e8", oro="#e6be64", borde="#0a1222",
        t0=2.8, dur=1.2, op=op_flecha_g,
    ))

    # ------------------------------------------------------------------ [RONDA 3] ANDANADAS DE BALISTA INCENDIARIAS (`capaRayos` proyectil)
    capas.append(dict(
        tipo="rayos", estilo="proyectil", color="#ffb24c", colorCola="#d44218", tam=.78, chispaTam=.36, luzInt=16, luzDist=12,
        disparos=[
            dict(de=[0.606, 0.518], a=[0.330, 0.518], t0=4.2, dur=1.40, cada=2.8, t1=14.8, arco=6.2, dyDe=1.1, dyA=.5, impTam=3.2),
            dict(de=[0.614, 0.552], a=[0.342, 0.542], t0=4.9, dur=1.45, cada=3.0, t1=14.8, arco=6.8, dyDe=1.1, dyA=.5, impTam=3.0),
            dict(de=[0.608, 0.525], a=[0.318, 0.495], t0=5.8, dur=1.35, cada=3.2, t1=14.8, arco=5.6, dyDe=1.1, dyA=.5, impTam=2.9),
            dict(de=[0.612, 0.540], a=[0.355, 0.492], t0=9.2, dur=1.30, cada=3.1, t1=14.8, arco=5.4, dyDe=1.1, dyA=.5, impTam=2.8),
        ],
    ))

    # ------------------------------------------------------------------ [RONDA 3] TORMENTA ARCANA EN TORRE DE ILGALAR (encuadre completo con orbe a alto=4.2!)
    capas.append(dict(
        tipo="rayos", estilo="arcano", u=0.788, v=0.468, dy=.25, color="#9e62f0", nucleo="#f0dcff",
        rayos=6, radio=3.8, alto=4.2, orbeTam=2.4, luzInt=24, luzDist=15, t0=2.4,
        op=[[2.4, 0], [3.2, .75], [7.0, 1.0], [10.0, .92], [15.0, .82]],
    ))
    capas.append(dict(
        tipo="almas", u=0.788, v=0.468, t0=2.5, color="#c89eff", radio=2.1, alto=5.2,
        n=28, tam=.34, haz=True, hazDur=14.0, hazRadio=.09, hazInt=.42, opMax=.76, vel=.48, semilla=88,
        op=[[2.5, 0], [3.3, .75], [7.2, 1.0], [15.0, .78]],
    ))
    capas.append(dict(tipo="nova", u=0.788, v=0.468, radio=6.5, t0=7.2, t1=8.7, cada=1.5, estilo="runa", color="#a870f5", dy=.25, intensidad=22))
    capas.append(dict(tipo="nova", u=0.316, v=0.492, radio=5.0, t0=10.1, t1=11.5, cada=1.4, estilo="runa", color="#5898ee", dy=.25, intensidad=18))

    # ------------------------------------------------------------------ [RONDA 3] BANDADAS DE AVES / CUERVOS 3D (`capaAves`)
    capas.append(dict(tipo="aves", u=0.668, v=0.525, radio=8.5, alto=6.5, n=14, tam=.64, color="#1a1614", ala="#2c2622", vel=.85, aleteo=8.5, semilla=41))
    capas.append(dict(tipo="aves", u=0.788, v=0.468, radio=6.4, alto=6.8, n=10, tam=.58, color="#191422", ala="#2c223a", vel=1.05, aleteo=9.2, semilla=73))
    capas.append(dict(tipo="aves", u=0.320, v=0.505, radio=9.2, alto=7.4, n=9,  tam=.60, color="#24201c", ala="#3e3832", vel=.65, aleteo=7.2, semilla=19))

    # ------------------------------------------------------------------ [RONDA 3] COLUMNAS DE HUMO VOLUMÉTRICO + FUEGO
    capas.append(dict(
        tipo="humo_columna", color="#2a2420", brasaColor="#ff822c", viento=[.75, -.28], alto=8.6,
        capas=18, chispas=16, chispaTam=.22, opMax=.56, semilla=61,
        op=[[1.8, 0], [2.6, 1.0], [15.0, 1.0]],
        puntos=[
            [0.642, 0.525, 1.15, .4],
            [0.415, 0.220, 1.45, .2],
            [0.515, 0.235, 1.35, .2],
            [0.345, 0.518, 0.90, .3],
            [0.562, 0.435, 0.80, .2],
        ],
    ))
    capas.append(dict(
        tipo="fuego", semilla=41, llamas=6, chispas=22, humo=0, luz=1, luzInt=6.5, luzDist=3.4, chispaTam=.09, viento=[.6, -.2],
        op=[[2.0, 0], [2.6, 1], [15.0, 1]],
        puntos=[
            [0.634, 0.526, .82, .05],
            [0.562, 0.435, .68, .05],
            [0.305, 0.486, .64, .05],
            [0.415, 0.220, .95, .10],
        ],
    ))

    # ------------------------------------------------------------------ COREOGRAFÍA DE CÁMARA (15.0s · ENCUADRES HÉROE IMPECABLES)
    cam = [
        # Acto I (0.0 → 4.0s): Mesa del cartógrafo completa (4 bordes) → zoom dinámico al despertar el relieve 3D
        dict(t=0.0,  u=0.500, v=0.515, dist=108, incl=44, giro=0),
        dict(t=1.6,  u=0.495, v=0.510, dist=94,  incl=46, giro=-3),
        dict(t=3.2,  u=0.475, v=0.515, dist=65,  incl=40, giro=-6),
        # Acto II (4.0 → 9.6s): Rasante sobre Lago Sempiterno viendo balistas en llamas → Petravista fortificada → Torre de Ilgalar completa
        dict(t=4.6,  u=0.460, v=0.525, y=1.8, dist=26, incl=19, giro=-15),
        dict(t=6.4,  u=0.610, v=0.522, y=2.5, dist=21, incl=16, giro=-10),
        dict(t=8.2,  u=0.730, v=0.495, y=3.0, dist=22, incl=16, giro=12),
        # Acto III (9.6 → 15.0s): Bolvar en el Puente Dañado + Villa del Lago sin nada tapando → gran grúa final mostrando todo el diorama!
        dict(t=10.4, u=0.315, v=0.500, y=1.8, dist=17, incl=17, giro=16),
        dict(t=11.8, u=0.335, v=0.500, y=2.0, dist=22, incl=24, giro=9),
        dict(t=13.5, u=0.490, v=0.515, y=1.0, dist=76, incl=44, giro=2),
        dict(t=15.0, u=0.500, v=0.515, y=0.0, dist=106, incl=46, giro=0),
    ]

    escena = dict(
        ancho=W_, alto=H_, de=0.0, a=DUR,
        fondo="#15120e",
        sol=[-46, 78, 34],
        calidad="aaa",
        tonemap=True,
        dofSano=True,
        focoRango=.34,
        bloomUmbral=.76,
        bloomRadio=16,
        bloom=[[0, .18], [4.0, .20], [7.5, .26], [11.0, .24], [15.0, .18]],
        noche=[[0, .10], [3.6, .08], [5.0, .18], [8.5, .22], [11.5, .16], [13.5, .10]],
        desenfoque=[[0, 3.0], [3.5, 4.0], [4.6, 3.0], [8.2, 2.8], [10.4, 2.6], [13.0, 4.2], [15.0, 3.2]],
        ambientacion=dict(
            ao=.42,
            brumaColor="#28303e",
            bruma=[[0, 0], [3.8, .02], [4.8, .16], [11.2, .16], [12.4, 0]],
            sol=1.18, relleno=.68, solTinte=.06,
            tinte=[1.0, 1.0, 1.0], sat=.93, contraste=1.03, vineta=.28, tonemap=True,
            rim=dict(color="#b8d0f2", int=[[0, .4], [4.0, 1.6], [8.2, 2.1], [11.5, 1.8], [13.5, .6]], pos=[45, 28, -58]),
        ),
        anclas=dict(
            villa_lago=[0.255, 0.402, 2.8],
            puente=[0.323, 0.525, 2.2],
            petravista=[0.668, 0.525, 4.4],
            ilgalar=[0.788, 0.468, 5.2],
            estepas=[0.465, 0.240, 4.6],
        ),
        capas=capas,
        camara=cam,
    )

    out_json = os.path.join(AQUI, "asedio_crestagrana.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(escena, f, ensure_ascii=False, indent=1)
    print(f"OK {out_json} ({len(capas)} capas, {DUR}s)")


if __name__ == "__main__":
    main()
