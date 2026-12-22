# -*- coding: utf-8 -*-
"""Ayudante de las CAPAS DE NOVELA (capas_novela.js): escribe tomas actuadas con coordenadas del escenario (x, z del GLB) y tiempos
globales del video, para que voz, boca, acción y cámara usen el mismo reloj. [Ajolote 21-dic-2026]
Ejemplo: videos/_kit_atlas3d/ajolote/2026-12-21_novela_lore/toma.py · doc: docs/atlas3d_capas.md § «Capas de novela»"""
import json

WX = "/videos/_kit_atlas3d/wx/"
MODULOS = [f"/nucleo/atlas3d/{m}.js" for m in ("capas_accion", "capas_novela", "capas_pro")]


def corte(t, fps=30):
    """Los cortes caen en MEDIO cuadro: el obturador de `pro` no mezcla dos planos."""
    return round((round(t * fps) - .5) / fps, 5)


class Escena:
    def __init__(s, gltf, marco, yg, t0, t1, **mundo):
        s.gltf, s.m, s.yg, s.t0, s.t1, s.mundo, s.capas, s.lista = gltf, marco, yg, t0, t1, mundo, [], []

    def uv(s, x, z):
        return round((x - s.m[0]) / (s.m[1] - s.m[0]), 6), round((z - s.m[2]) / (s.m[3] - s.m[2]), 6)

    def _ve(s, d):
        return [*s.uv(d[0], d[1]), d[2]] if isinstance(d, (list, tuple)) else d

    def actor(s, id, modelo, tramos, voz=(), ve=None, **k):
        """tramos: [(desde, (x, z) | [(t, x, z), …], mira, {extras})]; voz: [(t, datos de voz.json)] → boca."""
        T = []
        for de, donde, mira, *ex in tramos:
            d = dict(de=corte(de) if de > s.t0 else -1e6, mira=list(s.uv(*mira)) if isinstance(mira, (list, tuple)) else mira, **(ex[0] if ex else {}))
            if isinstance(donde, list):
                d["camina"] = [[t, *s.uv(x, z)] for t, x, z in donde]
            else:
                d["u"], d["v"] = s.uv(*donde)
            T.append(d)
        if voz:
            n = int((s.t1 - s.t0) * 30) + 40; b = [0.0] * n
            for t, v in voz:
                for i, a in enumerate(v["boca"]):
                    j = round((t - s.t0) * 30) + i
                    if 0 <= j < n:
                        b[j] = a
            k["boca"] = dict(fps=30, de=s.t0, v=b)
        s.capas.append(dict(tipo="actor", id=id, gltf=modelo if modelo.startswith("/") else f"{WX}npc_ok/{modelo}.glb", yg=s.yg, tramos=T,
                            ve=[[t, s._ve(d)] for t, d in ve] if ve else None, **k))

    def adorno(s, *piezas):
        """piezas: (glb, pos, quat, escala) tal como vienen en el WMO del juego (MODD: x, y, z arriba) → ejes del GLB (x, z, -y)."""
        L = []
        for glb, (x, y, z), (a, b, c, w), esc in piezas:
            u, v = s.uv(x, -y); L.append(dict(gltf=glb, u=u, v=v, yg=z, q=[a, c, -b, w], esc=esc))
        s.capas.append(dict(tipo="adornos", lista=L))

    def plano(s, de, a=None, b=None, **k):
        s.lista.append(dict(de=corte(de) if de > s.t0 else s.t0 - 1, **({"a": a} if a else {}), **({"b": b} if b else {}), **k))

    def libre(s, de, x, z, yg, dist, incl, giro, fov=40, hasta=None, **k):
        u, v = s.uv(x, z); h = dict(hasta or {})
        if "x" in h:
            h["u"], h["v"] = s.uv(h.pop("x"), h.pop("z"))
        s.lista.append(dict(de=corte(de) if de > s.t0 else s.t0 - 1, libre=dict(u=u, v=v, yg=yg, dist=dist, incl=incl, giro=giro, fov=fov), hasta=h, **k))

    def json(s, ruta, luz=None, mano=.004, alto=1080, **k):
        """`k` = campos de la toma (sol, luz general, ambientacion, fondo…); `capas_extra` = ambiente, pro, luces_mundo."""
        extra = k.pop("capas_extra", [])
        capas = [dict(tipo="mundo", gltf=s.gltf, marco=s.m, **s.mundo), *s.capas, *extra, dict(tipo="planos", lista=s.lista, luz=luz, mano=mano)]
        d = dict(ancho=alto * 16 // 9, alto=alto, fps=30, de=s.t0, a=s.t1, calidad="aaa", modulos=MODULOS, nearAuto=True, near=.004, curva=False, capas=capas,
                 camara=[dict(t=0, u=.5, v=.5, y=0, dist=10, incl=10, giro=0, fov=40)], **{"luz": k.pop("luzSol", 1.2)}, **k)
        json.dump(d, open(ruta, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
