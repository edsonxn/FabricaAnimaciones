# -*- coding: utf-8 -*-
"""Guardián de la GPU (10-dic-2026, pedido del usuario): «todo trabajo que use la GPU espera su turno en la fila, sin
excepciones, también los que se formaron antes del arreglo».

turno.py decide ANTES de arrancar un trabajo; este guardián vigila lo que YA corre. Cada ~8 s mira la máquina: la GPU es
del trabajo que llegó ANTES a la fila (`inicio` de su turno en nucleo/datos/maquina/cola/; sin turno, la hora en que
arrancó) y todo otro trabajo de GPU que esté corriendo se CONGELA (se suspenden sus procesos: no se mata nada ni se
pierde lo avanzado). Cuando el dueño termina, el siguiente en la fila se descongela. Así quedan en fila también los
turno.py viejos que ya esperaban con el código de antes, lo que se lance sin turno.py (el panel, una terminal) y Blender.

Qué es «un trabajo de GPU»:
  - cada comando que corre un turno.py (el hijo cmd.exe/python de un turno.py, con todo lo que cuelga de él);
  - fuera de un turno: un blender.exe o un python de turno.PATRON (render, video, voz, whisper, verificar…).
  Un turno.py lanzado DENTRO de otro trabajo es parte de ese trabajo (no compite con él).

  python nucleo/atlas3d/guardian_gpu.py            vigila (lo arranca solo cada turno.py si no está vivo)
  python nucleo/atlas3d/guardian_gpu.py --seco     una vuelta: dice qué haría, sin congelar nada
  python nucleo/atlas3d/guardian_gpu.py --estado   qué tiene congelado ahora
  python nucleo/atlas3d/guardian_gpu.py --soltar   descongela todo y sale (emergencia)

ABRAZO MORTAL (19-dic): si el dueño de la GPU pasa 5 min sin gastar CPU mientras hay otros trabajos de GPU (congelados o
por congelar), esos quedan exentos y se sueltan: el dueño los está esperando. Queda «ABRAZO MORTAL» en guardian.log.

PASMADOS (30-dic-2026, el usuario: «asegúrate que no pase eso de nuevo, que se quede atorado algo»; mide_choque.py de
novela_vancleef: su Edge se pasmó y Python lo esperó 70 min con toda la fila parada). Un trabajo que pasa PASMADO_S (10 min)
sin CPU, sin disco ni red y sin lanzar nada nuevo está muerto en vida: se mata SOLO su comando de más adentro (el python
sin otro python debajo, con sus hijos), para que el script que lo lanzó siga con lo demás; si sigue quieto, otros 10 min y
el de más arriba. No cuenta el congelado, el que espera a otro trabajo (abrazo mortal, turno anidado, _espera_ram) ni el
rato en que la PC estuvo suspendida. Queda «PASMADO» en guardian.log y una línea en pasmados.jsonl; turno.py lo dice al
terminar y sale con 138. Un trabajo que da vueltas gastando CPU NO se detecta.

DESCARGAS (31-dic-2026): un yt-dlp suelto que no avanza también se suelta (vigia_bajadas); queda «DESCARGA COLGADA».

Estado en nucleo/datos/maquina/guardian.json (lo que está congelado) y bitácora en guardian.log.
"""
import json
import os
import re
import subprocess
import sys
import time
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import turno  # noqa: E402

import psutil  # noqa: E402

MAQ = os.path.dirname(turno.COLA)
ESTADO = os.path.join(MAQ, "guardian.json")
LOG = os.path.join(MAQ, "guardian.log")
PIDF = os.path.join(MAQ, "guardian.pid")
CADA_S = 8
QUIETO_S = 300          # 19-dic: el dueño de la GPU que pasa 5 min sin gastar CPU está esperando a otro (abrazo mortal)
QUIETO_CPU = 3.0        # segundos de CPU de todo su árbol en esa ventana que cuentan como «quieto»
PASMADO_S = float(os.environ.get("FAB_PASMADO_S", "600"))   # 30-dic: sin CPU, disco, red ni procesos nuevos = pasmado
PASMADOS = os.path.join(MAQ, "pasmados.jsonl")
TRAMO_S = min(60.0, PASMADO_S / 2)                     # la actividad se junta por tramos de 1 min
TRAMO_CPU, TRAMO_IO = 0.6, 256 * 1024                  # menos que esto en un tramo = quieto (medido: 0.00 s y ~2 KB)
ESPERAS = re.compile(r"_espera_ram|espera_gpu|atlas3d[\\/]guardian_gpu", re.I)   # esperan a propósito
CASCARAS = re.compile(r"^(cmd|bash|sh|powershell|pwsh|conhost)(\.exe)?$", re.I)
SONDEOS = re.compile(r"^(powershell|pwsh|conhost)(\.exe)?$", re.I)   # lo que un turno en espera lanza para mirar


def log(msg):
    linea = time.strftime("%d-%m %H:%M:%S ") + msg
    print(linea, flush=True)
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(linea + "\n")
    except OSError:
        pass


def cargar():
    try:
        with open(ESTADO, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {"congelados": {}}


def guardar(st):
    try:
        os.makedirs(MAQ, exist_ok=True)
        with open(ESTADO + ".tmp", "w", encoding="utf-8") as f:
            json.dump(st, f, ensure_ascii=False, indent=1)
        os.replace(ESTADO + ".tmp", ESTADO)
    except OSError:
        pass


def creado(pid):
    try:
        return psutil.Process(pid).create_time()
    except (psutil.Error, OSError):
        return None


def foto():
    """Los trabajos de GPU vivos: {raiz: dict(pids, inicio_fila, arranque, desc, yo)}."""
    todos = turno.procesos("ProcessId > 0", nombre=True)
    d = {p: (pp, n, c) for p, pp, n, c in todos}
    hijos = defaultdict(list)
    for p, (pp, n, c) in list(d.items()):
        # 17-dic-2026 (tes_parejas_nunca): PID RECICLADO. Windows reusa el número de un padre muerto: espejo_guardia.py
        # (de las 10:07) quedó «hijo» del turno de wow_hardcore_reglas (pid 2732, de las 20:34); como era más viejo, el
        # guardián lo hizo dueño de la GPU y congeló 10 h el render P6 y todo lo de la fila. Un hijo que nació ANTES que
        # su «padre» no es su hijo: queda huérfano.
        if pp in d:
            cp, cpp = creado(p), creado(pp)
            if cp and cpp and cp + 1 < cpp:
                d[p] = (0, n, c)
                continue
        hijos[pp].append(p)
    yo = set()
    p = os.getpid()
    while p and p in d and p not in yo:                   # este guardián y sus padres no son trabajo
        yo.add(p)
        p = d[p][0]

    def arbol(r):
        out, pila = [], [r]
        while pila:
            h = pila.pop()
            if h in out or h not in d:
                continue
            out.append(h)
            pila.extend(hijos.get(h, []))
        return out

    def es_turno(p):
        return p in d and "turno.py" in d[p][2] and turno.PYTHON_EXE.match(d[p][1])

    def padres(p):
        out = []
        p = d[p][0] if p in d else 0
        while p and p in d and p not in out:
            out.append(p)
            p = d[p][0]
        return out

    cola = turno._estados_cola()
    raices = {}                                            # raiz -> pid del turno (0 = sin turno)
    for t in [p for p in d if es_turno(p)]:
        for h in hijos.get(t, []):
            if h not in yo and not SONDEOS.match(d[h][1]):
                raices[h] = t
    for p, (_, n, c) in d.items():
        if p in yo or p in raices:
            continue
        gpu = turno.GPU_EXE.match(n) or (turno.PYTHON_EXE.match(n) and turno.PATRON.search(c)
                                         and "turno.py" not in c and "guardian_gpu" not in c)
        if gpu and not any(es_turno(a) for a in padres(p)):
            raices[p] = 0
    # un trabajo dentro de otro (turno heredado, blender hijo de un render suelto) es parte del de fuera
    for r in list(raices):
        if any(a in raices for a in padres(r)):
            del raices[r]
    # 11-dic-2026: Git bash (MSYS) pierde la cadena de padres: un turno corre `bash x.sh`, que lanza `bash y.sh` →
    # render.py, y el bash intermedio muere; el render queda «sin turno» y el guardián lo congelaba mientras su propio
    # turno lo esperaba (tes_dialogos_cambian, 2 h atorado). Si la cadena está ROTA (un padre que ya no existe) y la línea
    # nombra el --yo de un turno que está «corriendo», es parte de ese turno, no un trabajo aparte.
    def cadena_rota(p):
        ps = padres(p)
        ult = ps[-1] if ps else p
        return bool(d[ult][0]) and d[ult][0] not in d
    corriendo = {}                                         # yo -> raíz (hijo del turno) que lo corre
    for r, t in raices.items():
        e = cola.get(t) or {}
        if t and e.get("estado") == "corriendo" and e.get("yo"):
            corriendo.setdefault(e["yo"], r)
    extra = defaultdict(list)
    for r in [r for r, t in raices.items() if not t]:
        # 21-dic-2026: el --yo puede venir solo en un padre vivo (`sh videos/_jch_semana/selec.sh` → `fab.py jch_qc_50 …`):
        # se mira toda la cadena, y ese padre debe haber nacido después que el trabajo del turno
        cads = [d[x][2] or "" for x in [r] + padres(r)]
        dueno = next((raiz for yo_, raiz in corriendo.items() if (creado(raiz) or 0) <= (creado(r) or 0) + 1 and any(
            re.search(rf"(?<![A-Za-z0-9]){re.escape(yo_)}(?![A-Za-z0-9_])", c) for c in cads)), None)
        if dueno is not None and cadena_rota(r):
            extra[dueno].extend(arbol(r))
            del raices[r]
    out = {}
    for r, t in raices.items():
        ct = creado(r)
        if ct is None:
            continue
        e = cola.get(t) or {}
        out[r] = dict(pids=arbol(r) + extra.get(r, []), arranque=ct, inicio_fila=e.get("inicio") or ct,
                      turno=t if e else 0, paso=e.get("actual") or 0, yo=e.get("yo") or "", desc=(d[r][2] or d[r][1])[:200])
    return out


def suspender(pids, congelar=True):
    hechos = 0
    for p in pids:
        try:
            pr = psutil.Process(p)
            pr.suspend() if congelar else pr.resume()
            hechos += 1
        except (psutil.Error, OSError):
            pass
    return hechos


def cpu_de(pids):
    tot = 0.0
    for p in pids:
        try:
            c = psutil.Process(p).cpu_times()
            tot += c.user + c.system
        except (psutil.Error, OSError):
            pass
    return tot


def gasto_de(pids):
    """{pid: (arranque, segundos de CPU, bytes de disco+red)} de los que se dejen leer."""
    out = {}
    for p in pids:
        try:
            q = psutil.Process(p)
            if SONDEOS.match(q.name()):
                continue
            t, b = q.cpu_times(), q.io_counters()
            out[p] = (q.create_time(), t.user + t.system, b.read_bytes + b.write_bytes + b.other_bytes)
        except (psutil.Error, OSError):
            pass
    return out


def gastado(antes, ahora):
    """(CPU, bytes, procesos nuevos) entre dos gasto_de(). Un proceso que terminó no resta (antes daba CPU negativa)."""
    cpu = byt = nuevos = 0
    for p, (ct, c, b) in ahora.items():
        v = antes.get(p)
        if not v or v[0] != ct:
            nuevos += 1
            v = (ct, 0, 0)
        cpu, byt = cpu + max(0, c - v[1]), byt + max(0, b - v[2])
    return cpu, byt, nuevos


def espera_a_proposito(t):
    """El trabajo tiene dentro algo que espera adrede: un turno.py anidado en «esperando» o un _espera_*.py."""
    cola = turno._estados_cola()
    for p in t["pids"]:
        if (cola.get(p) or {}).get("estado") == "esperando":
            return True
        try:
            if ESPERAS.search(" ".join(psutil.Process(p).cmdline())):
                return True
        except (psutil.Error, OSError):
            pass
    return False


def soltar_pasmado(raiz, t, minutos):
    """Mata solo el comando de más adentro del trabajo (y sus hijos). Devuelve su línea de comandos."""
    vivos = {}
    for p in t["pids"]:
        try:
            q = psutil.Process(p)
            vivos[p] = (q, q.ppid(), q.name(), " ".join(q.cmdline()))
        except (psutil.Error, OSError):
            pass

    def baja(p):
        out, pila = [], [p]
        while pila:
            h = pila.pop()
            if h in out:
                continue
            out.append(h)
            pila += [x for x in vivos if vivos[x][1] == h and vivos[x][0].create_time() + 1 >= vivos[h][0].create_time()]
        return out

    pys = [p for p in vivos if turno.PYTHON_EXE.match(vivos[p][2])]
    hoja = next((p for p in reversed(pys) if not any(x in pys for x in baja(p)[1:])), None)
    if hoja is None:                                       # sin python: el programa que haya, y si solo queda la cáscara, todo
        hoja = next((p for p in vivos if not CASCARAS.match(vivos[p][2])), raiz)
    if hoja not in vivos:
        return ""
    desc = vivos[hoja][3] or vivos[hoja][2]
    for p in reversed(baja(hoja)):
        try:
            vivos[p][0].kill()
        except (psutil.Error, OSError):
            pass
    log(f"PASMADO {t['yo'] or 'sin turno'}: {minutos:.0f} min sin CPU, disco ni red → SUELTO (pid {hoja}): {desc[:200]}")
    try:
        with open(PASMADOS, "a", encoding="utf-8") as f:
            f.write(json.dumps(dict(t=time.time(), turno=t["turno"], yo=t["yo"], pid=hoja, minutos=round(minutos, 1),
                                    comando=desc[:400]), ensure_ascii=False) + "\n")
    except OSError:
        pass
    return desc


_quietos = {}                                              # raíz:arranque -> dict(t, g, quieto) (solo en memoria)


def vigia_pasmados(trab, cong, dueno, seco=False):
    """30-dic-2026: suelta el trabajo que lleva PASMADO_S sin hacer NADA (ver arriba)."""
    ahora = time.time()
    claves = {f"{r}:{trab[r]['arranque']:.0f}": r for r in trab}
    for k in [k for k in _quietos if k not in claves]:
        del _quietos[k]
    for k, r in claves.items():
        t = trab[r]
        espera_otro = r == dueno and len(trab) > 1          # congelados o exentos vivos: puede estar esperándolos (abrazo)
        v = _quietos.get(k)
        if str(r) in cong or espera_otro or v is None or ahora - v["visto"] > 180:   # >180 s sin mirar = PC suspendida
            _quietos[k] = dict(t=ahora, visto=ahora, g=gasto_de(t["pids"]), quieto=0.0)
            continue
        v["visto"] = ahora
        if ahora - v["t"] < TRAMO_S:
            continue
        g = gasto_de(t["pids"])
        cpu, byt, nuevos = gastado(v["g"], g)
        quieto = cpu < TRAMO_CPU and byt < TRAMO_IO and not nuevos
        v.update(quieto=v["quieto"] + ahora - v["t"] if quieto else 0.0, t=ahora, g=g)
        if v["quieto"] >= PASMADO_S:
            if espera_a_proposito(t):
                v["quieto"] = 0.0
            elif seco:
                log(f"[seco] PASMADO {t['yo'] or r}: {t['desc'][:110]}")
            else:
                soltar_pasmado(r, t, v["quieto"] / 60)
                v["quieto"] = 0.0


_bajadas = {}                                              # pid:arranque -> dict(t, visto, g, quieto) de cada yt-dlp suelto
_bajadas_t = 0.0
ES_BAJADA = re.compile(r'(^|[\\/\s"])yt[-_]dlp(\.exe|\.py|\.cmd)?("|\s|$)', re.I)
BAJADA_LENTA_S, BAJADA_LENTA_B = 1800, 30 * 1024 * 1024    # 30 min de vida y menos de 30 MB movidos = no avanza


def vigia_bajadas(trab, seco=False):
    """31-dic-2026 (Edson: «cuida esos procesos que solo estorban o ocupan cosas»; un yt-dlp de wow_premios_ocultos llevaba
    1 h 20 min sin bajar nada). Las descargas no usan GPU y nadie las vigilaba: la que pasa PASMADO_S sin CPU, disco ni red,
    o vive 30 min sin mover 30 MB, se mata SOLA ella con sus hijos; el script que la lanzó sigue con la que sigue."""
    global _bajadas_t
    ahora = time.time()
    if ahora - _bajadas_t < TRAMO_S:
        return
    _bajadas_t = ahora
    ajenos = {x for t in trab.values() for x in t["pids"]}  # lo de la fila ya lo mira vigia_pasmados
    son = {}
    for q in psutil.process_iter(["name"]):
        try:
            n = q.info["name"] or ""
            if q.pid in ajenos or not (n.lower().startswith("yt-dlp") or turno.PYTHON_EXE.match(n)):
                continue
            c = q.cmdline()
            if ES_BAJADA.search(" ".join(c[:4])) and "--wait-for-video" not in c:
                son[q.pid] = (q, " ".join(c))
        except (psutil.Error, OSError):
            pass
    vistas = set()
    for p, (q, desc) in son.items():
        try:
            if q.ppid() in son:                            # yt-dlp.exe lanza su propio python: cuenta el de afuera
                continue
            arbol = [q] + q.children(recursive=True)
            nac = q.create_time()
        except (psutil.Error, OSError):
            continue
        k = f"{p}:{nac:.0f}"
        vistas.add(k)
        g, v = gasto_de([x.pid for x in arbol]), _bajadas.get(k)
        if v is None or ahora - v["visto"] > 180:           # nueva, o la PC estuvo suspendida
            _bajadas[k] = dict(visto=ahora, g=g, quieto=0.0, vida=0.0, movido=0)
            continue
        cpu, byt, nuevos = gastado(v["g"], g)
        dt = ahora - v["visto"]
        v.update(visto=ahora, g=g, vida=v["vida"] + dt, movido=v["movido"] + byt,
                 quieto=v["quieto"] + dt if cpu < TRAMO_CPU and byt < TRAMO_IO and not nuevos else 0.0)
        lenta = v["vida"] >= BAJADA_LENTA_S and v["movido"] < BAJADA_LENTA_B
        if v["quieto"] < PASMADO_S and not lenta:
            continue
        por = f"{v['quieto'] / 60:.0f} min sin hacer nada" if not lenta else f"{v['movido'] / 1e6:.0f} MB en {v['vida'] / 60:.0f} min"
        log(f"{'[seco] ' if seco else ''}DESCARGA COLGADA ({por}) → SUELTA (pid {p}): {desc[:200]}")
        if seco:
            continue
        for x in reversed(arbol):
            try:
                x.kill()
            except (psutil.Error, OSError):
                pass
    for k in [k for k in _bajadas if k not in vistas]:
        del _bajadas[k]


_abrazo = {}                                               # gasto del dueño en la vuelta anterior


def vigia_abrazo(st, trab, dueno, seco=False):
    """19-dic-2026 (jch_qc_antojos, 30 min atorado; pedido del usuario: «mete un guardián también para esas cosas»).
    ABRAZO MORTAL: el dueño de la GPU espera a un trabajo que el guardián le congeló (un script de su turno lanzó otro
    video sin turno y luego se queda esperando el candado de voz que tiene ese congelado). Si el dueño pasa QUIETO_S sin
    gastar CPU y hay otros trabajos de GPU, esos quedan EXENTOS (se descongelan y no se vuelven a congelar) mientras el
    dueño siga siendo el mismo. Devuelve {str(pid): arranque} exentos."""
    v = st.setdefault("vigia", {})
    ex = st.setdefault("exentos", {})
    ahora = time.time()
    clave = f"{dueno}:{trab[dueno]['arranque']:.0f}"
    g = gasto_de(trab[dueno]["pids"])
    cpu = v.get("acum", 0.0) + (gastado(_abrazo[clave], g)[0] if clave in _abrazo else 0.0)
    _abrazo.clear()
    _abrazo[clave] = g
    if v.get("dueno") != clave or "acum" not in v:         # dueño nuevo: ventana nueva y nadie exento
        v.clear()
        v.update(dueno=clave, cpu=cpu, t=ahora)
        ex.clear()
    v["acum"] = cpu
    for k in [k for k in ex if int(k) not in trab or abs(trab[int(k)]["arranque"] - ex[k]) > 1]:
        del ex[k]                                          # exentos que ya terminaron
    otros = [r for r in trab if r != dueno and str(r) not in ex]
    if v.get("abrazo") and otros and not seco:             # abrazo en curso: los pasos nuevos tampoco se congelan
        for r in otros:
            ex[str(r)] = trab[r]["arranque"]
            log(f"ABRAZO sigue ({trab[dueno]['yo'] or dueno} quieto) → exento {trab[r]['yo'] or r}: {trab[r]['desc'][:100]}")
        otros = []
    if ahora - v["t"] >= QUIETO_S:
        quieto = cpu - v["cpu"] < QUIETO_CPU
        if not seco:
            v["abrazo"] = quieto and (bool(otros) or bool(ex))
        if quieto and otros:
            for r in otros:
                if not seco:
                    ex[str(r)] = trab[r]["arranque"]
                log(f"{'[seco] ' if seco else ''}ABRAZO MORTAL: {trab[dueno]['yo'] or dueno} lleva "
                    f"{(ahora - v['t']) / 60:.0f} min sin gastar CPU ({cpu - v['cpu']:.1f} s) → exento "
                    f"{trab[r]['yo'] or r}: {trab[r]['desc'][:100]}")
        v.update(cpu=cpu, t=ahora)
    return ex


def vuelta(st, seco=False):
    trab = foto()
    cong = st["congelados"]
    for k in list(cong):                                   # congelados que ya no existen (o el pid es de otro)
        r = int(k)
        if r not in trab or abs(trab[r]["arranque"] - cong[k]["arranque"]) > 1:
            de = next((x for x in trab if r in trab[x]["pids"]), None)
            if de is not None and not seco:                # 11-dic: ahora es parte de otro trabajo → descongelarlo
                n = suspender(cong[k].get("pids", []), False)
                log(f"SUELTO {cong[k]['yo'] or r} (pid {r}, {n} procesos): es parte del turno de {trab[de]['yo'] or de}")
            else:
                log(f"se fue el congelado {cong[k]['yo'] or r}: {cong[k]['desc'][:90]}")
            del cong[k]
    activos = sorted((r for r in trab if str(r) not in cong), key=lambda r: trab[r]["arranque"])
    acciones = []
    if trab:                                               # la GPU es del que llegó ANTES a la fila; los demás, congelados
        # 10-dic: video con prioridad (prioridad.json) primero; 28-dic: antes que eso, el orden puesto a mano (orden_fila.py)
        clave = turno.orden_fila.criterio(prio=turno.prioritarios())
        dueno = min(trab, key=lambda r: (clave(trab[r]["turno"] or r, trab[r]["inicio_fila"], trab[r]["paso"], trab[r]["yo"]),
                                         trab[r]["arranque"]))
        exentos = vigia_abrazo(st, trab, dueno, seco)
        acciones = [("congelar", r) for r in activos if r != dueno and str(r) not in exentos]
        for r in [dueno] + [int(k) for k in exentos]:
            if str(r) in cong and r in trab:
                acciones.append(("soltar", r))
    for acc, r in acciones:
        t = trab[r]
        quien = t["yo"] or "sin turno"
        if seco:
            log(f"[seco] {acc} {quien} (pid {r}): {t['desc'][:110]}")
            continue
        if acc == "congelar":
            n = suspender(t["pids"], True)
            cong[str(r)] = dict(t, desde=time.time())
            log(f"CONGELO {quien} (pid {r}, {n} procesos; la GPU es de {trab[dueno]['yo'] or dueno}): {t['desc'][:110]}")
        else:
            pids = set(t["pids"]) | set(cong[str(r)].get("pids", []))
            n = suspender(pids, False)
            espero = (time.time() - cong[str(r)].get("desde", time.time())) / 60
            del cong[str(r)]
            log(f"SUELTO {quien} (pid {r}, {n} procesos, congelado {espero:.0f} min): {t['desc'][:110]}")
    if trab:
        vigia_pasmados(trab, cong, dueno, seco)
    vigia_bajadas(trab, seco)
    if not seco:
        guardar(st)
    return trab, activos


def vivo():
    """pid del guardián vivo, o 0."""
    try:
        with open(PIDF, encoding="utf-8") as f:
            pid = int(f.read().strip() or 0)
        if pid and psutil.pid_exists(pid) and "guardian_gpu" in " ".join(psutil.Process(pid).cmdline()):
            return pid
    except (OSError, ValueError, psutil.Error):
        pass
    return 0


def asegurar():
    """Arranca el guardián en segundo plano, suelto de quien lo llama, si no está vivo. Nunca falla hacia fuera."""
    try:
        pid = vivo()
        if pid:                                            # 30-dic: vivo pero sin dar vueltas hace 10 min = pasmado él mismo
            if time.time() - max(os.path.getmtime(ESTADO), creado(pid) or 0) < 600:
                return
            time.sleep(45)                                 # recién despierta la PC: dale tiempo de dar una vuelta
            if vivo() != pid or time.time() - os.path.getmtime(ESTADO) < 600:
                return
            psutil.Process(pid).kill()
            log(f"el guardián {pid} no daba vueltas: se cambia por otro")
        exe = os.path.join(os.path.dirname(sys.executable), "pythonw.exe")
        exe = exe if os.path.exists(exe) else sys.executable
        base = 0x00000008 | 0x00000200                     # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
        for flags in (base | 0x01000000, base):            # + CREATE_BREAKAWAY_FROM_JOB si el trabajo lo permite
            try:
                subprocess.Popen([exe, os.path.abspath(__file__)], creationflags=flags, close_fds=True,
                                 cwd=os.path.dirname(os.path.dirname(MAQ)), stdin=subprocess.DEVNULL,
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                return
            except OSError:
                continue
    except Exception:                                      # noqa: BLE001
        pass


def main():
    a = sys.argv[1:]
    st = cargar()
    if "--estado" in a:
        for k, c in st["congelados"].items():
            print(f"{c['yo'] or k}: congelado hace {(time.time() - c['desde']) / 60:.0f} min · {c['desc'][:120]}")
        print(f"{len(st['congelados'])} congelados · guardián vivo: {vivo() or 'no'}")
        return
    if "--soltar" in a:
        for k, c in list(st["congelados"].items()):
            suspender(c.get("pids", []) + [int(k)], False)
            log(f"SUELTO a mano {c['yo'] or k}: {c['desc'][:110]}")
        st["congelados"] = {}
        guardar(st)
        return
    if "--seco" in a:
        trab, activos = vuelta(st, seco=True)
        for r, t in sorted(trab.items(), key=lambda x: x[1]["arranque"]):
            marca = "congelado" if str(r) in st["congelados"] else "corriendo"
            print(f"  {marca:9} {t['yo'] or 'sin turno':22} desde {time.strftime('%H:%M', time.localtime(t['arranque']))}"
                  f" · {len(t['pids'])} procesos · {t['desc'][:90]}")
        return
    if vivo() and vivo() != os.getpid():
        print("ya hay un guardián vivo:", vivo())
        return
    os.makedirs(MAQ, exist_ok=True)
    with open(PIDF, "w", encoding="utf-8") as f:
        f.write(str(os.getpid()))
    log(f"guardián arriba (pid {os.getpid()}, {len(st['congelados'])} congelados heredados)")
    while True:
        try:
            vuelta(st)
        except Exception as e:                             # noqa: BLE001  (una vuelta mala no tumba al guardián)
            log(f"error en la vuelta: {e!r}")
        time.sleep(CADA_S)


if __name__ == "__main__":
    main()
