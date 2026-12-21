# -*- coding: utf-8 -*-
"""Tomas Atlas de gaia_arenas_jugadas (Gaia Eterna, vertical) — sesión Gavilán, 20-dic-2026.

REPETICIONES que nacen del gameplay (concepto del usuario por el hilo director): el cuadro del juego se congela, la cámara
«se despega» con la MISMA pose que la del juego (resuelta contra el GLB de la arena: atlas/pose/, render/Rn.json), vuela a
un aéreo que explica la jugada con fichas de los jugadores, líneas y etiquetas, y vuelve a la MISMA pose. El director hace
la conversión video⇄3D (0,8 s antes y después, fuera de la toma), la pausa y las etiquetas sobre el gameplay (montar.py).

Cada Rn: 2880×1620 (16:9; el director recorta la franja 4:5 en coordenadas 1920: x 451-1315 R1/R3, 528-1392 R2), 7,0 s a
30 fps = 0,4 quieto + 1,8 vuelo + 2,8 explica + 1,8 vuelta + 0,2 quieto. Primer y último cuadro = pose del juego.

Choque con el kit (anotado en ESTADO.md § Atlas, decisión de la sesión): aquí TODO es «mundo real» (3D grande) y sin `mapa`
de papel, porque la toma nace del cuadro del juego; el desenfoque arranca y acaba en 0 para que el cuadro calce al píxel.
"""
import json
import math
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
W_, H_, DUR = 2880, 1620, 7.0
T_QUIETO, T_VUELO, T_EXPL = 0.4, 1.8, 2.8
T_A = T_QUIETO + T_VUELO                 # 2,2: llega al aéreo
T_B = T_A + T_EXPL                       # 5,0: empieza la vuelta
T_C = T_B + T_VUELO                      # 6,8: de vuelta en la pose
ALIADO, RIVAL = "#35d6e8", "#ff3b30"
ICO = "/videos/gaia_arenas_jugadas/atlas/iconos/{}_x4.jpg"
MUNDO = "/videos/_kit_atlas3d/wx/mundo/"


def lee(n):
    return json.load(open(os.path.join(AQUI, "render", n + ".json"), encoding="utf-8"))


def cam_pose(R, t):
    A = R["pose"]["atlas"]
    return dict(t=round(t, 3), u=A["u"], v=A["v"], dist=A["dist"], incl=A["incl"], giro=A["giro"], fov=A["fov"],
                ppx=A["ppx"], yg=A["y_glTF"])


def uv(R, x, z):
    M = R["marco"]
    return [round((x - M[0]) / (M[1] - M[0]), 5), round((z - M[2]) / (M[3] - M[2]), 5)]


def ficha(R, nombre, sub, icono, bando, yg, t0, t1, dy=0.0, **kw):
    j = R["jugadores"][nombre]
    kw.setdefault("alto", round(7.2 * 100 / (R["marco"][1] - R["marco"][0]), 3))   # ~7 yardas de pieza a cualquier escala
    return dict(tipo="ficha_arena", u=j["uv"][0], v=j["uv"][1], yg=yg, dy=dy, nombre=nombre.upper(), sub=sub,
                icono=ICO.format(icono), color=ALIADO if bando == "aliado" else RIVAL, alto=kw.pop("alto"),
                t0=round(t0, 3), t1=round(t1, 3), **kw)


def toma(nombre, capas, camara, **EX):
    EX.update(ancho=W_, alto=H_, de=0, a=DUR, capas=capas, camara=camara)
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("✔", nombre)


# ======================================================================= R1 · Lordaeron, C 494.2
# Gaia despega con Penitencia definitiva; Chonn (Monje Viajero del viento) abajo con Blowëd (Furia, no cura) pegado y
# Fatemonk encima; el sanador rival (Ïtachï) NO sale en el cuadro (no se inventa su sitio). Remate: Chonn muere (497).
R1 = lee("R1")
PISO1 = 34.0                                # piso del patio (altura del GLB)
P1 = cam_pose(R1, 0)
g, ch = R1["jugadores"]["Gaia"], R1["jugadores"]["Chonn"]
J1 = R1["jugadores"]
CU1 = list(J1.values()) + [g]          # Gaia cuenta doble: es quien hace la jugada y no debe quedar en la orilla (revisor §R78)
cx = sum(j["x"] for j in CU1) / len(CU1); cz = sum(j["z"] for j in CU1) / len(CU1)
U1, V1 = uv(R1, cx, cz)
# giro del aéreo: Gaia ABAJO y Chonn/Fatemonk ARRIBA en la franja vertical (pantalla arriba = de Gaia hacia Fatemonk)
fx_, fz_ = J1["Fatemonk"]["x"] - g["x"], J1["Fatemonk"]["z"] - g["z"]
GIRO1 = round(math.degrees(math.atan2(-fx_, -fz_)), 1)
AER1 = dict(u=U1, v=V1, dist=18.7, incl=60, giro=GIRO1, fov=40, ppx=-0.04, yg=PISO1 + 1)
cam_R1 = [dict(P1, t=0), dict(P1, t=T_QUIETO),
          dict(AER1, t=T_QUIETO + T_VUELO * .55, dist=14, incl=52, giro=(P1["giro"] + GIRO1) / 2 - 3),
          dict(AER1, t=T_A), dict(AER1, t=T_B, giro=GIRO1 - 6, dist=17.2),
          dict(AER1, t=T_B + T_VUELO * .45, dist=14, incl=50, giro=(P1["giro"] + GIRO1) / 2 + 3),
          dict(P1, t=T_C), dict(P1, t=DUR)]
ent = T_A - .5                               # las fichas brotan cuando la cámara ya se despegó
sal = T_B + .25
capas_R1 = [
    dict(tipo="mundo", gltf=MUNDO + "lordaeron_ruinas.glb", marco=R1["marco"], anexos=["/videos/gaia_arenas_jugadas/atlas/peste_R1.glb"],
         recorte=[[1659, 1674, 1273, 1283, 40.5]]),   # agujas de la tumba: en la captura no están (ahí se ve peste)
    ficha(R1, "Gaia", "PENITENCIA DEFINITIVA", "disc", "aliado", PISO1, ent, sal, dy=(g.get("y", 40.5) - PISO1) / 3, ancla="gaia"),
    ficha(R1, "Chonn", "MONJE VIAJERO", "viajero", "rival", PISO1, ent + .25, sal,
          golpes=[T_A + .3, T_A + .9, T_A + 1.4, T_A + 1.8], ancla="chonn"),   # sin «muere»: la muerte (497) cae fuera de la pausa y dejaba una base caída (revisor)
    ficha(R1, "Blowëd", "GUERRERO FURIA", "furia", "rival", PISO1, ent + .45, sal, ancla="blowed"),
    ficha(R1, "Fatemonk", "MONJE VIAJERO", "viajero", "aliado", PISO1, ent + .6, sal, ancla="fatemonk"),
    dict(tipo="linea_vision", de=uv(R1, g["x"], g["z"]), a=uv(R1, ch["x"], ch["z"]), ygDe=PISO1, ygA=PISO1,
         dyDe=(40.5 - PISO1) / 3 + .9, dyA=.9, t0=T_A - .1, t1=T_A + 2.2, color="#fff2b0", ancho=.09),
]
toma("R1", capas_R1, cam_R1, poseJuego=True, fondo="#07080a", nearAuto=True, sol=[-70, 34, -45], luz=.8,   # la captura es de noche
     ambientacion=dict(ao=.7, bruma=.05, brumaColor="#1a1426", vineta=0, sat=1.0, contraste=1.0),
     estrella="«Penitencia definitiva» → Gaia flota sobre Chonn y el haz de luz lo remata (se vuelca) → principio 1: lo que dice la voz se ve", desenfoque=[[0, 0], [T_QUIETO, 0], [T_A, 3], [T_B, 3], [T_C, 0]])

# ======================================================================= R2 · Coliseo de Maldraxxus, B 439.0
# ¿El pilar le tapaba a Jw? NO: la línea Gaia→Jw (16 m) no toca nada y el pilar queda 14 yd detrás de ella. Forma: la cámara
# BAJA A RAS DEL PISO del lado del juego y hace un travelling lateral: el pilar se ve DETRÁS de la línea con paralaje.
R2 = lee("R2")
PISO2 = 3260.0
E2 = 100 / (R2["marco"][1] - R2["marco"][0])
P2 = cam_pose(R2, 0)
J2 = R2["jugadores"]
g2, j2 = J2["Gaia"], J2["Jwsinglemalt"]
CU2 = [J2[k] for k in ("Gaia", "Jwsinglemalt", "Hagarth", "Peanutmage")]   # los cuatro dentro de la franja (revisor)
U2, V2 = uv(R2, sum(j["x"] for j in CU2) / 4, sum(j["z"] for j in CU2) / 4 + 3)   # cargado hacia Jw: entra entero (revisor)   # un poco hacia el pilar: entra en cuadro
G2 = P2["giro"]
A2 = round(6.5 * E2, 3)
RAS = dict(u=U2, v=V2, dist=round(54 * E2, 2), incl=22, fov=40, ppx=0.0, yg=PISO2 + 1.2)
cam_R2 = [dict(P2, t=0), dict(P2, t=T_QUIETO),
          dict(RAS, t=T_QUIETO + T_VUELO * .5, dist=round(52 * E2, 2), incl=34, giro=G2 + 14, fov=46),
          dict(RAS, t=T_A, giro=G2 + 24), dict(RAS, t=T_B, giro=G2 + 6),   # sin que Peanutmage tape a Jw (revisor 2.ª)
          dict(RAS, t=T_B + T_VUELO * .5, dist=round(52 * E2, 2), incl=34, giro=G2 + 4, fov=46),
          dict(P2, t=T_C), dict(P2, t=DUR)]
capas_R2 = [
    dict(tipo="mundo", gltf=MUNDO + "maldraxxus_coliseo.glb", marco=R2["marco"]),
    ficha(R2, "Gaia", "SACERDOTE DISC.", "disc", "aliado", PISO2, ent, sal, ancla="gaia", alto=A2),
    ficha(R2, "Jwsinglemalt", "GUERRERO FURIA", "furia", "rival", PISO2, ent + .2, sal, ancla="jw", alto=A2,
          golpes=[T_A + .3, T_A + .8, T_A + 1.4, T_A + 2.0]),
    ficha(R2, "Hagarth", "PALADÍN", "ret", "aliado", PISO2, ent + .35, sal, ancla="hagarth", alto=A2),
    ficha(R2, "Peanutmage", "BLOQUE DE HIELO", "mago_escarcha", "aliado", PISO2, ent + .45, sal, ancla="peanut", alto=A2,
          cc=[dict(t0=ent + .6, t1=sal, color="#8fd8ff", forma="jaula")]),
    # cámara a ras (§R73 ingrediente 6): cielo verde oscuro y niebla del coliseo tapan el vacío de fuera del GLB
    dict(tipo="ambiente", cielo=dict(arriba="#0c1610", abajo="#3a5a3e", op=[[T_QUIETO, 0], [T_QUIETO + .8, 1], [T_B + .6, 1], [T_C - .2, 0]]),
         niebla=dict(color="#3a5a3e", densidad=[[T_QUIETO, 0], [T_QUIETO + .8, .012], [T_B + .6, .012], [T_C - .2, 0]])),
    dict(tipo="linea_vision", de=g2["uv"], a=j2["uv"], ygDe=PISO2, ygA=PISO2, dyDe=round(1.8 * E2, 2), dyA=round(1.8 * E2, 2),
         t0=T_A - .2, t1=T_B + .2, color="#7dffa0", ancho=round(.22 * E2, 3), ancla="vision"),
]
toma("R2", capas_R2, cam_R2, poseJuego=True, fondo="#2c3f2e", nearAuto=True, sol=[60, 34, -45], luz=2.3,
     ambientacion=dict(ao=.45, bruma=.22, brumaColor="#4f7a52", tinte=[.9, 1.3, .9], relleno=1.0, sol=1.0, vineta=0, sat=1.0, contraste=1.0),
     estrella="«¿el pilar le tapaba?» → a ras de piso, la línea Gaia→Jw pasa LIMPIA y el pilar se desliza DETRÁS de ella con el travelling",
     desenfoque=[[0, 0], [T_QUIETO, 0], [T_A, 2.5], [T_B, 2.5], [T_C, 0]])

# ======================================================================= R3 · Coliseo de Maldraxxus, B 212.5
# Gaia en rana (Maleficio de Vibrationz). Jwsinglemalt al 52 %→44 % con Hagarth (~9 m) y Peanutmage (~13 m) encima. La
# pregunta de la voz: ¿su chamán lo cura? Vibrationz a ~17 m, campo abierto (pilares móviles ABAJO en 212.5), vida llena,
# pero con un control (borde rojo en su marco) hasta ~212.9 y sin lanzar nada hasta 214.5 → jaula sobre él + línea limpia.
R3 = lee("R3")
PISO3 = 3260.0
E3 = 100 / (R3["marco"][1] - R3["marco"][0])
P3 = cam_pose(R3, 0)
J3 = R3["jugadores"]
cx3 = sum(j["x"] for j in J3.values()) / len(J3); cz3 = sum(j["z"] for j in J3.values()) / len(J3)
U3, V3 = uv(R3, cx3, cz3)
# R3 NO repite el aéreo de R1: la cámara se va «por encima del hombro» del chamán (detrás de Vibrationz, baja) mirando a su
# guerrero: se VE que no hay nada entre los dos. Objetivo = 60 % del camino de Vibrationz a Jw.
vb, jw0 = J3["Vibrationz"], J3["Jwsinglemalt"]
CU3 = [J3[k] for k in ("Vibrationz",) * 4 + ("Jwsinglemalt", "Gaia", "Hagarth")]   # los 4 que cuentan la jugada, dentro de la franja
tx3, tz3 = sum(j["x"] for j in CU3) / len(CU3), sum(j["z"] for j in CU3) / len(CU3)
GIRO3 = math.degrees(math.atan2(vb["x"] - jw0["x"], vb["z"] - jw0["z"]))   # cámara del lado de Vibrationz
while GIRO3 - P3["giro"] > 180: GIRO3 -= 360
while GIRO3 - P3["giro"] < -180: GIRO3 += 360
GIRO3 = round(GIRO3, 1)
U3, V3 = uv(R3, tx3, tz3)
AER3 = dict(u=U3, v=V3, dist=round(56 * E3, 2), incl=58, giro=GIRO3, fov=42, ppx=0.0, yg=PISO3 + 1)
mid3 = round((P3["giro"] + GIRO3) / 2, 1)
cam_R3 = [dict(P3, t=0), dict(P3, t=T_QUIETO),
          dict(AER3, t=T_QUIETO + T_VUELO * .5, dist=round(60 * E3, 2), incl=56, giro=mid3, fov=50),
          dict(AER3, t=T_A, giro=GIRO3 - 25), dict(AER3, t=T_B, giro=GIRO3 - 33,   # −25°: Vibrationz no tapa a Peanutmage (revisor 2.ª)
          dist=round(52 * E3, 2), incl=54),
          dict(AER3, t=T_B + T_VUELO * .5, dist=round(60 * E3, 2), incl=56, giro=mid3, fov=50),
          dict(P3, t=T_C), dict(P3, t=DUR)]
v_, jw = J3["Vibrationz"], J3["Jwsinglemalt"]
A3 = round(7 * E3, 3)   # fichas de ~5 yd: seis jugadores en 20 m no caben a 7
capas_R3 = [
    dict(tipo="mundo", gltf=MUNDO + "maldraxxus_coliseo.glb", marco=R3["marco"], oculta="largepillar"),
    ficha(R3, "Gaia", "EN RANA", "disc", "aliado", PISO3, ent, sal, ancla="gaia", alto=A3,
          cc=[dict(t0=ent + .4, t1=sal, color="#7dff4a", forma="jaula")]),
    ficha(R3, "Jwsinglemalt", "GUERRERO FURIA", "furia", "rival", PISO3, ent + .2, sal, ancla="jw", alto=A3,
          golpes=[T_A + .2, T_A + .55, T_A + .9, T_A + 1.3, T_A + 1.7, T_A + 2.1]),
    ficha(R3, "Hagarth", "PALADÍN", "ret", "aliado", PISO3, ent + .35, sal, ancla="hagarth", alto=A3),
    ficha(R3, "Peanutmage", "MAGA ESCARCHA", "mago_escarcha", "aliado", PISO3, ent + .45, sal, ancla="peanut", alto=A3),
    ficha(R3, "Kåpucchi", "DRUIDA FERAL", "feral", "rival", PISO3, ent + .55, sal, ancla="kapucchi", alto=A3),
    ficha(R3, "Vibrationz", "SANADOR", "resto_chaman", "rival", PISO3, ent + .7, sal, ancla="vibrationz", alto=A3,
          cc=[dict(t0=T_A + .5, t1=T_A + 2.2, color="#ff3b30", forma="jaula")]),
    dict(tipo="linea_vision", de=v_["uv"], a=jw["uv"], ygDe=PISO3, ygA=PISO3, dyDe=round(5 * E3, 2), dyA=round(5 * E3, 2),
         t0=T_A + .5, t1=T_B + .1, color="#9dffb8", ancho=round(.27 * E3, 3), ancla="vision"),
]
# luz: el Coliseo del juego tiene un ambiente verde fuerte (piso ~rgb 65,88,60 contra 21,21,19 del render sin ajustar)
toma("R3", capas_R3, cam_R3, poseJuego=True, fondo="#2c3f2e", nearAuto=True, sol=[-70, 34, -45], luz=2.3,
     ambientacion=dict(ao=.45, bruma=.22, brumaColor="#4f7a52", tinte=[.9, 1.3, .9], relleno=1.0, sol=1.0, vineta=0, sat=1.0, contraste=1.0),
     estrella="«¿su chamán lo curó?» → línea de visión LIMPIA de Vibrationz a Jw y la jaula roja de su control → principio 1: lo que dice la voz se ve",
     desenfoque=[[0, 0], [T_QUIETO, 0], [T_A, 3], [T_B, 3], [T_C, 0]])

if __name__ == "__main__":
    pass
