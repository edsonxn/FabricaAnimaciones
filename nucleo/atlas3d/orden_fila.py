# -*- coding: utf-8 -*-
"""El ORDEN de la fila de la máquina (28-dic-2026, el usuario: «arrastrar procesos de la fila para darles prioridad,
ponerlos en la posición que yo quiera»). Un solo criterio para los tres que lo usan: turno.py (quién pasa), guardian_gpu.py
(de quién es la GPU) y maquina.py (cómo se dibuja la cola). Si cada uno ordenara a su modo, dos turnos se esperarían
el uno al otro para siempre.

Archivo: nucleo/datos/maquina/orden_fila.json = {"t": …, "lista": [{"k": "<pid>-<inicio>:<paso>", "yo": "<video>"}, …]}
  - lo que está en la lista va en ese orden, por encima de prioridad.json y de la hora de llegada;
  - lo que llega después y no está en la lista va detrás, salvo un video con prioridad.json vigente, que entra detrás del
    último prioritario de la lista (o al frente si no hay ninguno);
  - sin archivo, todo queda como siempre: prioridad.json y luego orden de llegada.
Nunca interrumpe lo que ya corre: solo decide quién sigue.
"""
import datetime as dt
import json
import os
import time

MAQ = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "datos", "maquina")
ORDEN = os.path.join(MAQ, "orden_fila.json")
PRIORIDAD = os.path.join(MAQ, "prioridad.json")
FIN = float("inf")


def prioritarios(ruta=None):
    """Videos con prioridad vigente en la fila (prioridad.json; `hasta` vencido = ya no cuenta)."""
    try:
        with open(ruta or PRIORIDAD, encoding="utf-8") as f:
            d = json.load(f)
    except (OSError, ValueError):
        return set()
    out, ahora = set(), time.time()
    for v, e in (d.items() if isinstance(d, dict) else []):
        try:
            hasta = dt.datetime.fromisoformat(str((e or {}).get("hasta", "")).replace("Z", "+00:00")).timestamp()
        except ValueError:
            hasta = ahora + 1                               # sin fecha válida: vigente hasta que se borre
        if hasta > ahora:
            out.add(v)
    return out


def ident(pid, inicio, paso):
    """Nombre de un paso de un turno. Lleva el inicio porque Windows recicla los pid."""
    return f"{int(pid)}-{int(inicio or 0)}:{int(paso or 0)}"


def leer(ruta=None):
    """La lista puesta a mano: [{k, yo}, …] ([] si no hay)."""
    try:
        with open(ruta or ORDEN, encoding="utf-8") as f:
            ls = json.load(f).get("lista")
        return [x for x in ls if isinstance(x, dict) and x.get("k")] if isinstance(ls, list) else []
    except (OSError, ValueError, AttributeError):
        return []


def guardar(lista, ruta=None):
    """Escribe la lista de una sola vez (nunca a medias); vacía = se quita el orden a mano."""
    ruta = ruta or ORDEN
    if not lista:
        try:
            os.remove(ruta)
        except FileNotFoundError:
            pass
        return
    with open(ruta + ".tmp", "w", encoding="utf-8") as f:
        json.dump(dict(t=time.time(), lista=lista), f, ensure_ascii=False, indent=1)
    for i in range(10):                                     # en Windows falla si alguien lo está leyendo justo ahora
        try:
            os.replace(ruta + ".tmp", ruta)
            return
        except PermissionError:
            if i == 9:
                raise
            time.sleep(0.05)


def criterio(lista=None, prio=None):
    """Función clave(pid, inicio, paso, yo) para ordenar. La clave más chica pasa primero."""
    lista = leer() if lista is None else lista
    prio = prioritarios() if prio is None else prio
    pos = {x["k"]: n for n, x in enumerate(lista)}
    ult = max([n for n, x in enumerate(lista) if x.get("yo") in prio], default=-1)

    def clave(pid, inicio, paso, yo):
        n = pos.get(ident(pid, inicio, paso))
        if n is None:
            n = ult + 0.5 if yo and yo in prio else FIN
        return (float(n), inicio or 0, int(pid), int(paso or 0))
    clave.a_mano = lambda pid, inicio, paso: ident(pid, inicio, paso) in pos
    return clave


def mover(orden, movidos, antes):
    """Cambia de lugar los pasos `movidos` (claves) para que queden justo antes de `antes` (None = al final).
    Los pasos de un mismo turno nunca se cruzan: si uno sube por delante de sus pasos anteriores, los trae consigo; si baja
    por detrás de los que le siguen, se los lleva. Devuelve (orden nuevo, los que se movieron con él)."""
    turno = lambda k: k.rsplit(":", 1)[0]                   # noqa: E731
    paso = lambda k: int(k.rsplit(":", 1)[1])               # noqa: E731
    mv = [k for k in orden if k in set(movidos)]
    if not mv or antes in mv:
        return list(orden), []
    viejo = {k: n for n, k in enumerate(orden)}
    resto = [k for k in orden if k not in mv]
    donde = resto.index(antes) if antes in resto else len(resto)
    con = []
    for k in resto:                                         # hermanos que quedarían cruzados
        for m in mv:
            if turno(k) == turno(m) and ((paso(k) < paso(m) and resto.index(k) >= donde) or
                                         (paso(k) > paso(m) and resto.index(k) < donde)):
                con.append(k)
                break
    delante = [k for k in resto[:donde] if k not in con]
    detras = [k for k in resto[donde:] if k not in con]
    grupo = sorted(mv + con, key=lambda k: (viejo[k]))
    return delante + grupo + detras, con
