# -*- coding: utf-8 -*-
"""Carril de PROCESADOR (30-dic-2026, Edson: «pongamos a trabajar a máxima potencia»): trabajos que NO usan la tarjeta de
video corren A LA VEZ que la fila de la GPU, sin formarse en turno.py.

Por qué: las mediciones de VanCleef (mide_*.py, Edge con --disable-gpu) gastan ~1 núcleo de 16 y ocupaban el único lugar de
la fila; los renders esperaban con la GPU desocupada.

  python nucleo/atlas3d/carril_cpu.py --yo <video> "<comando 1>" ["<comando 2>" ...]     (en segundo plano, sin vigilar)

- Los comandos de UNA llamada van uno tras otro; llamadas distintas, a la vez: máx. FAB_CARRIL_N (3).
- Cada comando espera a que haya FAB_CARRIL_RAM (6) GB libres de RAM (una medición ocupa ~2,5 GB); si van muchos, hace cola.
- Corre con prioridad baja: el render de la GPU siempre gana el procesador.
- Tope de memoria por comando 8 GB y del sistema 6 GB (sale 137); 10 min sin CPU, disco ni red = pasmado (sale 138: REPETIR).
- Rechaza lo que sí es de la fila (render.py, Blender, video, voz, whisper, verificar…): eso sigue en turno.py, uno a la vez.
NO metas aquí nada que abra Edge/Chrome CON tarjeta de video (cuadros o tiras de atlas3d/render.py): eso es de turno.py.
"""
import json
import os
import re
import subprocess
import sys
import time

import psutil

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import guardian_gpu as G  # noqa: E402
import turno  # noqa: E402

N = int(os.environ.get("FAB_CARRIL_N", "3"))
RAM = float(os.environ.get("FAB_CARRIL_RAM", "6"))
TOPE = float(os.environ.get("FAB_CARRIL_TOPE", "8"))
QUIETO = float(os.environ.get("FAB_CARRIL_QUIETO", "600"))
CARRIL = os.path.join(os.path.dirname(turno.COLA), "carril_cpu")
MIO = os.path.join(CARRIL, f"{os.getpid()}.json")
BLENDER = re.compile(r"\bblender(\.exe)?\b", re.I)
D = {}


def anotar(**k):
    D.update(k)
    os.makedirs(CARRIL, exist_ok=True)
    tmp = MIO + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(D, f, ensure_ascii=False)
    os.replace(tmp, MIO)


def otros():
    """Los demás del carril que siguen vivos (el archivo de uno muerto se borra)."""
    out = []
    for n in os.listdir(CARRIL):
        if not n.endswith(".json") or n == os.path.basename(MIO):
            continue
        p = os.path.join(CARRIL, n)
        try:
            with open(p, encoding="utf-8") as f:
                d = json.load(f)
            if abs(psutil.Process(d["pid"]).create_time() - d["nacio"]) < 2:
                out.append(d)
                continue
            os.remove(p)
        except psutil.NoSuchProcess:
            try:
                os.remove(p)
            except OSError:
                pass
        except (OSError, ValueError, KeyError, psutil.Error):
            pass
    return out


def esperar_lugar():
    """Entra por orden de llegada, con lugar y RAM; el que acaba de entrar cuenta 25 s como si ya ocupara la suya."""
    dicho = ""
    while True:
        o = otros()
        corren = [d for d in o if d.get("estado") == "corriendo"]
        antes = [d for d in o if d.get("estado") == "esperando" and (d["inicio"], d["pid"]) < (D["inicio"], D["pid"])]
        libre = psutil.virtual_memory().available / 2 ** 30
        libre -= 2.5 * sum(time.time() - d.get("desde", 0) < 25 for d in corren)
        por = (f"{len(corren)} corriendo (máx. {N})" if len(corren) >= N else f"va antes {antes[0]['yo']}" if antes
               else f"RAM libre {libre:.1f} GB (pide {RAM:g})" if libre < RAM else "")
        if not por:
            return
        if por.split()[0] != dicho:
            print("  carril: espero,", por, flush=True)
            dicho = por.split()[0]
        time.sleep(3)


def arbol(raiz):
    try:
        return [raiz] + raiz.children(recursive=True)
    except psutil.Error:
        return []


def matar(ps):
    for q in reversed(ps):
        try:
            q.kill()
        except psutil.Error:
            pass


def correr(cmd):
    pr = subprocess.Popen(cmd, shell=True, creationflags=0x00004000)          # BELOW_NORMAL: los hijos la heredan
    raiz = psutil.Process(pr.pid)
    g, t_g, quieto = {}, time.time(), 0.0
    while True:
        try:
            return pr.wait(2)
        except subprocess.TimeoutExpired:
            pass
        ps = arbol(raiz)
        mayor = 0.0
        for q in ps:
            try:
                m = q.memory_info()
                mayor = max(mayor, (getattr(m, "private", 0) or m.vms) / 2 ** 30)
            except psutil.Error:
                pass
        libre = turno._commit_libre_gb()
        if mayor > TOPE or (libre is not None and libre < 6 and mayor > 1):
            print(f"MATADO POR MEMORIA {time.strftime('%H:%M:%S')}: {mayor:.1f} GB (tope {TOPE:g}; libre {libre or 0:.1f})", flush=True)
            matar(ps)
            return 137
        dt = time.time() - t_g
        if dt < min(60, QUIETO / 2):
            continue
        h = G.gasto_de([q.pid for q in ps])
        cpu, byt, nuevos = G.gastado(g, h)
        quieto = quieto + dt if (g and dt < 180 and cpu < G.TRAMO_CPU and byt < G.TRAMO_IO and not nuevos) else 0.0
        g, t_g = h, time.time()
        if quieto >= QUIETO:
            print(f"SOLTADO POR PASMADO ({quieto / 60:.0f} min sin hacer nada), REPETIR: {cmd[:220]}", flush=True)
            matar(ps)
            return 138


def main():
    a, yo = sys.argv[1:], ""
    if a[:1] == ["--yo"]:
        yo, a = a[1], a[2:]
    if not a:
        print(__doc__)
        return 2
    malos = [c for c in a if turno.PATRON.search(c) or BLENDER.search(c)]
    if malos:
        print("ESTO ES DE LA FILA (turno.py), no del carril de procesador:", malos[0][:200], flush=True)
        return 2
    try:
        for i, cmd in enumerate(a):
            anotar(pid=os.getpid(), nacio=psutil.Process().create_time(), yo=yo, comandos=a, actual=i, estado="esperando",
                   inicio=D.get("inicio") or time.time())
            esperar_lugar()
            anotar(estado="corriendo", desde=time.time())
            print(">>", time.strftime("%H:%M:%S"), cmd, flush=True)
            rc = correr(cmd)
            if rc:
                print("FALLÓ", rc, cmd, flush=True)
                return rc
        print("LISTO", time.strftime("%H:%M:%S"), flush=True)
        return 0
    finally:
        try:
            os.remove(MIO)
        except OSError:
            pass


if __name__ == "__main__":
    sys.exit(main())
