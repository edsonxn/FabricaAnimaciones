# -*- coding: utf-8 -*-
"""Calendario para la app del celular (31-dic-2026, el usuario: «una pestaña de calendario como lo que tengo en la PC para ver bien
cómo están las fechas de cada canal y cuándo les toca video»). Los MISMOS datos que la pestaña Canales de la PC
(estadisticas.datos_panel), recortados. Sale por /api/v2/carrusel?ver=calendario, que el tablero y la puerta remota ya dejan pasar.

{ahora, datos, canales: [{alias, nombre, logo, baja, ciclo, vacio, ultimo: {t, titulo}, sin_fecha, cosas: [{t, tipo, titulo, …}]}]}
tipo: salio (últimos 7 días) · programado · obra (en producción) · hueco (nadie lo está haciendo)
"""
import importlib
import os
import time


def _mini(ruta):                                          # /media/<video>/salida/x.jpg → la reducida
    return "/v2/mini/" + ruta[len("/media/"):] + "?w=480" if ruta else ""


def datos(P):
    import estadisticas as ES
    t = os.path.getmtime(ES.__file__)
    if getattr(ES, "_cargado", t) != t:
        ES = importlib.reload(ES)
    ES._cargado = t
    ts = lambda iso: ES._f(iso).timestamp()              # noqa: E731
    d, ahora, out = ES.datos_panel(P.estado_cache(30)["proyectos"]), time.time(), []
    for c in d["canales"]:
        if not c["seguimiento"]:
            continue
        k, minis, cosas, vistos = c["cal"], c["minis"], [], set()

        def pon(v, tipo):
            if v["id"] in vistos:
                return
            vistos.add(v["id"])
            cosas.append(dict(t=ts(v["fecha"]), tipo=tipo, titulo=v["titulo"], id=v["id"],
                              mini=_mini(minis.get(v["id"])) or ("" if tipo == "programado" else f"https://i.ytimg.com/vi/{v['id']}/mqdefault.jpg")))
        for v in k["programados"]:
            pon(v, "programado")
        for v in c["videos"]:
            if v.get("fecha") and v.get("estado") in ("public", "programado") and not v.get("short") \
                    and "#shorts" not in (v.get("titulo") or "").lower() and ahora - 7 * 86400 < ts(v["fecha"]) <= ahora:
                pon(v, "salio")
        if k["ultimo"] and ts(k["ultimo"]["fecha"]) > ahora - 7 * 86400:
            pon(k["ultimo"], "salio")
        for p in c["prod"]:
            cosas.append(dict(t=ts(p["sale"]), tipo="obra", titulo=p["titulo"], video=p["video"], p=p["progreso"], etapa=p.get("etapa_n") or "",
                              tarde=bool(p.get("atrasado")), plan=bool(p.get("plan")), mini=_mini(p.get("mini"))))
        for x in c["libres"]:
            cosas.append(dict(t=ts(x["sale"]), tipo="hueco", titulo=x.get("titulo") or "", tarde=bool(x.get("atrasado")), plan=bool(x.get("plan"))))
        cosas.sort(key=lambda x: x["t"])
        out.append(dict(alias=c["alias"], nombre=c["nombre"], logo=c.get("logo") or "", baja=c["prioridad"] == "baja", ciclo=k["ciclo"], vacio=ts(k["vacio"]),
                        ultimo=dict(t=ts(k["ultimo"]["fecha"]), titulo=k["ultimo"]["titulo"]) if k["ultimo"] else None,
                        sin_fecha=len(k["sin_fecha"]), cosas=cosas))
    out.sort(key=lambda c: next((x["t"] for x in c["cosas"] if x["t"] > ahora), 9e12))
    return dict(ahora=ahora, datos=max((c.get("actualizado") or "" for c in d["canales"]), default=""), canales=out)
