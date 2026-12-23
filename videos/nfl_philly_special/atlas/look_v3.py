# -*- coding: utf-8 -*-
"""MOLDE «ATARDECER» v3 [Tlacuache 21-dic-2026]: pasa una toma ya coreografiada al look de la escena de 10 s que Edson aprobó
(«Sí, rehazlo»): bustos con casco real, sol bajo, pasto que reacciona, público vivo y obturador de cine. NO toca rutas, reloj
ni tiempos (casados con la voz). Uso: `V.aplica(T, piso=…, …)` justo antes de guardar.
"""
AT = "/videos/nfl_philly_special/atlas/"
ORO = "#ffc24a"


def _esc(v, k):
    return [[t, round(x * k, 3)] for t, x in v] if isinstance(v, list) else round(v * k, 3)


def hilos(*vuelos):
    """un hilo de luz por VUELO del balón (de, a = t de jugada): sin rizos en la mano; se apaga solo al llegar (o en `t1`)."""
    return [dict(tipo="hilo", de=v[0], a=v[1], color=ORO, t0=0, t1=v[2] if len(v) > 2 else None, sale=.3, cola=.75) for v in vuelos]


def _llega(reloj, tj):
    """primer segundo de ESCENA en que la jugada llega a tj."""
    for (a, ja), (b, jb) in zip(reloj, reloj[1:]):
        if ja <= tj <= jb and jb > ja:
            return a + (tj - ja) / (jb - ja) * (b - a)
    return reloj[-1][0]


def aplica(T, piso=((30, 62), (-20, 22)), briznas=None, n=8, euforia=None, ondas=(), pintura=(), golpes=(), alabeo=None, mano=.5, items=(), separa=None,
           fs=46, k_etq=1.12, sin=("onda",), publico=None, zonas=None, sol=(62.0, 52.0, -70.0), salto=None):
    (x0, x1), (z0, z1) = piso
    (bx0, bx1), (bz0, bz1) = briznas or ((x0 - 2, min(x1 + 1, 62)), (z0 - 4, z1 + 4))
    area = (bx1 - bx0) * (bz1 - bz0)
    hay, reloj = False, next((c.get('reloj') for c in T.E['capas'] if c['tipo'] == 'jugadores_nfl'), None) or [[0, 0], [999, 999]]
    for c in T.E["capas"]:
        if c["tipo"] == "estadio_nfl":
            c.update(dia=True, tarde=True, pisoVivo=dict(x=[x0, x1], z=[z0, z1]), pasto=["#3a7a30", "#4c9140"], pastoFuera="#356a2c",
                     zonas=zonas or dict(der=dict(color="#12418c", color2="rgba(255,255,255,.05)"), izq=dict(color="#00616a", color2="rgba(255,255,255,.05)")),
                     publico=dict(dict(densidad=.94, vivo=True, flashes=False, euforia=euforia or [[0, .1], [T.E["a"], .1]]), **(publico or {})),
                     solColor="#ffd09a", solK=7.0, cieloColor="#b9cdf6", sueloColor="#8a7a4a", rellenoK=.95, entornoK=.75,
                     niebla=dict(color="#f2d9bd", densidad=.0008), solDirRayos=list(sol), rayosK=.022, flareK=.9,
                     lucesExtra=[[-60, 34, 30, .95, "#cfdcff"]], capasPasto=dict(n=22, alto=.10, dens=40, lejos=44),
                     briznas=dict(n=int(min(520000, max(200000, area * 215))), x=[bx0, bx1], z=[bz0, bz1]), polvoAire=False,
                     camaraViva=dict(mano=mano, golpes=[list(g) for g in golpes], **({"alabeo": alabeo} if alabeo else {})))
        elif c["tipo"] == "jugadores_nfl" and c.get("fichas") is not False:
            c.update(pieza="busto", casco=AT + "modelos/casco_13688.glb", balonNFL=True, estela=False, anillos=False,
                     ondas=[dict(o) for o in ondas], pintura=[dict(p) for p in pintura])
            c.pop("modelo", None)
            if separa:                             # ids que no se mueven (los que llevan el balón)
                import encuadre
                encuadre.separa(c["jugadores"], separa, t1=max(q[1] for q in reloj) + .5)
            if salto:
                c["saltoAtrapa"] = salto
        elif c["tipo"] == "holo_nfl":
            hay = True
            c["items"] = [i for i in c["items"] if i["tipo"] not in sin] + [dict(i) for i in items]
            for i in c["items"]:
                if i["tipo"] == "hilo" and i.get("t1") is None:
                    i["t1"] = round(_llega(reloj, i["a"]) + .06, 2)
                if i["tipo"] == "etiqueta":
                    i["fs"] = fs
                    i["alto"] = round(i.get("alto", .085) * k_etq, 4)
    if items and not hay:
        T.capa(dict(tipo="holo_nfl", items=[dict(i) for i in items]))
    am = T.E.get("ambientacion") or {}
    T.E["sol"] = list(sol)
    T.escena(ambientacion=dict(ao=.75, aoRadio=.8, bruma=0, tinte=[1.03, 1.0, .965], sat=_esc(am.get("sat", 1.1), 1.16 / 1.1), contraste=1.14, vineta=.22, sol=1.0, solTinte=0),
             focoRango=.16, sombra={"min": 8, "lejos": 60}, bloom=.45, bloomRadio=34, bloomUmbral=.86, tonemap=True, dofSano=True, brumaCielo=False,
             topeBrillo=1.4, dofMip=True, obturador=dict(n=n, angulo=.5, sol=.014))
    return T


def acerca(T, k=.85, piso=8.0):
    """cámaras más cerca (los bustos lucen de cerca), sin pasar de `piso` yardas las que ya eran cercanas."""
    for c in T.E["camara"]:
        if c["dist"] > piso:
            c["dist"] = round(max(piso, c["dist"] * k), 2)
    return T
