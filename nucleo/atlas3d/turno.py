# -*- coding: utf-8 -*-
"""Turno de GPU compartido entre sesiones (regla de coordinación, 2-dic-2026): espera a que no corra ningún render del
kit (atlas3d/render.py), `fab.py … video/final/voz/todo/seleccionar` (y tts_select, 3-dic), montaje de un video (videos/<v>/montaje.py), reescalar ni
whisper de OTRA sesión, y entonces corre los comandos dados, uno tras otro. Nunca mata nada: solo espera.

  python nucleo/atlas3d/turno.py --yo <video> "<comando 1>" ["<comando 2>" ...]

--yo <video>: no cuenta como «ocupado» lo que lleve ese nombre en su línea de comandos (lo propio).
Cede el paso: exige 15 s seguidos de GPU libre.
Cola visible (3-dic-2026): anota su estado en nucleo/datos/maquina/cola/turno_<pid>.json (qué comando corre, cuáles
esperan y a quién) para la pestaña «⚡ Máquina» del panel (nucleo/maquina.py); lo borra al terminar. Solo escribe ahí.
Orden de llegada (3-dic-2026): además de la GPU libre, espera a todo turno vivo que llegó ANTES (`inicio` de su archivo
en la cola) y sigue «esperando», aunque lo que ese otro espera sea «lo suyo» de este (--yo). Antes ganaba el primero que
viera la GPU libre: Radio Yermo, con su propio idioma_voz corriendo, se coló delante de Expediente 141, que esperaba desde
una hora antes. Una cadena (video → final → verificar) conserva su lugar entre comandos porque su `inicio` no cambia.
Un turno lanzado DENTRO de un proceso que ya tiene la GPU (un python de PATRON o otro turno.py entre sus padres) no
hace cola: es parte de ese trabajo, y esperar a los de detrás lo trabaría para siempre.
10-dic-2026 (el usuario): la GPU también cuenta como ocupada si corre `blender.exe` (de quien sea: antes solo se miraban
los python y un `verificar` arrancó ENCIMA del Blender de huanusco_diorama, con la VRAM a 7,7 de 8 GB) o cualquier
proceso hijo de OTRO turno.py en estado «corriendo» (su cmd.exe, Blender, ffmpeg…). Lo propio no cuenta: lo que lleve
--yo en su línea o en la de un padre, y los padres de este turno. Los turnos en espera revisan cada 30 s (antes 10 s:
con 11 en fila eran ~66 PowerShell por minuto, un núcleo entero solo preguntando).
10-dic-2026, «sin excepciones» (el usuario): un turno de primer nivel ya NO se salta lo de su mismo --yo (solo sus
padres); la excepción por --yo queda para los turnos anidados. Cada turno arranca además nucleo/atlas3d/guardian_gpu.py
si no está vivo: congela (sin matar) todo trabajo de GPU que corra a la vez que el que llegó antes a la fila, también los
de turno.py viejos que se formaron antes de estos cambios y lo que se lance sin turno.py.
10-dic-2026, PRIORIDAD (el usuario: «si es el más urgente por publicar, adelántalo»): nucleo/datos/maquina/prioridad.json
= {"<video>": {"hasta": "<ISO>", "motivo": "…"}}. Mientras no venza `hasta`, los turnos de ese video van delante de
todos los demás en la fila (entre prioritarios, orden de llegada) y el guardián le da la GPU a él. No mata ni interrumpe
lo que ya corre: solo ordena lo que espera. Los turno.py viejos no lo leen; si uno arranca a la vez, el guardián lo congela.
16-dic-2026, TOPE DE MEMORIA (Windows se colgó a las 09:49: un python hijo de un turno — hud.py tras el render de T2_fiel de
er_bayle — llegó a 62 GB de memoria virtual en ~2 min; Windows se quedó sin memoria comprometida, adb, dwm, Defender y la
GPU dejaron de arrancar y la PC se reinició sola): el comando corre vigilado. Si un proceso de SU árbol pasa de
FAB_TOPE_MEM_GB (24 por defecto) de memoria privada, o la memoria comprometida libre del sistema baja de 6 GB y el mayor
del árbol pasa de 6 GB, se mata ESE árbol (solo lo propio) y el turno sale con código 137 y «MATADO POR MEMORIA».
30-dic-2026, PASMADOS (el usuario: «asegúrate que no pase eso de nuevo, que se quede atorado algo»): el guardián suelta el
comando que pasa 10 min sin CPU, disco ni red. Este turno lo dice («SOLTADO POR PASMADO …») y sale con 138 para que quien
lo lanzó repita ese paso; los turnos en espera revisan cada ~10 min que el guardián siga dando vueltas.
28-dic-2026, ORDEN A MANO (el usuario: «arrastrar procesos de la fila… ponerlos en la posición que yo quiera»): el orden
de los que esperan lo da orden_fila.py: primero lo que él acomodó en el panel (datos/maquina/orden_fila.json, paso por
paso), luego prioridad.json y la hora de llegada. Se relee en cada vuelta. `orden_v` en el archivo del turno = ya lo entiende.
"""
import collections
import json
import os
import re
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orden_fila  # noqa: E402

# 13-dic-2026 (el usuario): `(?<!revisar)_voz\.py` = los revisar_voz.py NO ocupan la GPU (los de videos/ solo leen JSON;
# el del curso, D:\CursoFabrica, corre Whisper con device="cpu") y su nombre trababa la fila del Atlas.
PATRON = re.compile(r"atlas3d[\\/]render\.py|fab\.py\s+\S+\s+(video|final|voz|todo|seleccionar)\b|tts_select|reescalar\.py|(?<!revisar)_voz\.py|[\\/]voz\.py"
                    r"|whisper|videos[\\/][^\\/\s\"]+[\\/]montaje\.py|videos[\\/][^\\/\s\"]+[\\/]codigo[\\/]render\.py"
                    # 9-dic-2026 (dos videos a la vez, hook_candado_turno.py): también la CPU a tope y el Whisper de los chequeos
                    r"|video_paralelo\.py|rehacer_tramos\.py|texto_clips\.py|idioma_voz\.py|ost_canto\.py|demucs|fab\.py\s+\S+\s+(verificar|chequeo|fx)\b(?!.*--seco)",
                    re.I)
GPU_EXE = re.compile(r"^blender(\.exe)?$", re.I)          # 10-dic-2026: ejecutables que SIEMPRE ocupan la GPU
PYTHON_EXE = re.compile(r"^pythonw?(3(\.\d+)?)?(\.exe)?$", re.I)
INOCUOS = re.compile(r"^conhost(\.exe)?$", re.I)           # la consola de un hijo no es trabajo
ESPERA_S = 4                                               # cada cuánto revisa un turno en espera (30-dic: 30 s; mirar ya cuesta 0.02 s)
COLA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "datos", "maquina", "cola")
_ESTADO = os.path.join(COLA, f"turno_{os.getpid()}.json")
PRIORIDAD = os.path.join(os.path.dirname(COLA), "prioridad.json")


def _commit_libre_gb():
    """memoria comprometida libre del sistema (RAM + archivo de paginación) en GB; None si no se puede leer."""
    try:
        import ctypes

        class _M(ctypes.Structure):
            _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong), ("ullTotalPhys", ctypes.c_ulonglong),
                        ("ullAvailPhys", ctypes.c_ulonglong), ("ullTotalPageFile", ctypes.c_ulonglong),
                        ("ullAvailPageFile", ctypes.c_ulonglong), ("ullTotalVirtual", ctypes.c_ulonglong),
                        ("ullAvailVirtual", ctypes.c_ulonglong), ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
        m = _M(); m.dwLength = ctypes.sizeof(_M)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
        return m.ullAvailPageFile / 2 ** 30
    except Exception:                                    # noqa: BLE001
        return None


def _correr_vigilado(cmd):
    """subprocess.run(cmd, shell=True) con TOPE DE MEMORIA (16-dic): mata solo su propio árbol si se dispara."""
    try:
        import psutil
    except ImportError:
        return subprocess.run(cmd, shell=True)
    tope = float(os.environ.get("FAB_TOPE_MEM_GB", "24"))
    pr = subprocess.Popen(cmd, shell=True)
    raiz = psutil.Process(pr.pid)
    while pr.poll() is None:
        time.sleep(2)
        try:
            arbol = [raiz] + raiz.children(recursive=True)
        except psutil.Error:
            continue
        uso = []
        for q in arbol:
            try:
                mi = q.memory_info()
                uso.append((getattr(mi, "private", 0) or mi.vms, q))
            except psutil.Error:
                pass
        if not uso:
            continue
        gb, mayor = max(uso, key=lambda x: x[0])
        gb /= 2 ** 30
        libre = _commit_libre_gb()
        if gb > tope or (libre is not None and libre < 6 and gb > 6):
            try:
                nombre = " ".join(mayor.cmdline())[:160]
            except psutil.Error:
                nombre = "?"
            print(f"MATADO POR MEMORIA {time.strftime('%H:%M:%S')}: {gb:.1f} GB (tope {tope:g}; libre del sistema "
                  f"{'?' if libre is None else f'{libre:.1f}'} GB) · {nombre}", flush=True)
            for q in reversed(arbol):
                try:
                    q.kill()
                except psutil.Error:
                    pass
            pr.wait()
            return subprocess.CompletedProcess(cmd, 137)
    return subprocess.CompletedProcess(cmd, pr.returncode)


def pasmados_de(t0):
    """Comandos de este turno que el guardián soltó por pasmados desde t0 (30-dic-2026)."""
    out = []
    try:
        with open(os.path.join(os.path.dirname(COLA), "pasmados.jsonl"), encoding="utf-8") as f:
            for l in f:
                d = json.loads(l)
                if d.get("turno") == os.getpid() and d.get("t", 0) >= t0:
                    out.append(d)
    except (OSError, ValueError):
        pass
    return out


def _guardian():
    try:                                                 # 10-dic-2026: el guardián congela al que se cuele (guardian_gpu.py)
        import guardian_gpu
        guardian_gpu.asegurar()
    except Exception:                                    # noqa: BLE001  (sin guardián, la fila sigue igual)
        pass


def prioritarios():
    """Videos con prioridad vigente en la fila (prioridad.json); la cuenta vive en orden_fila.py (28-dic-2026)."""
    return orden_fila.prioritarios(PRIORIDAD)


def rango(yo, prio=None):
    """0 = video prioritario, 1 = el resto (para ordenar la fila)."""
    return 0 if yo and yo in (prioritarios() if prio is None else prio) else 1


def anotar(**k):
    """Guarda el estado del turno para el panel. Un fallo aquí nunca detiene el turno."""
    anotar.d.update(k)
    try:
        os.makedirs(COLA, exist_ok=True)
        with open(_ESTADO + ".tmp", "w", encoding="utf-8") as f:
            json.dump(anotar.d, f, ensure_ascii=False)
        os.replace(_ESTADO + ".tmp", _ESTADO)
    except OSError:
        pass


anotar.d = {}


_LINEA = {}                                                # (pid, nacimiento) -> línea: no cambia en la vida del proceso


def _tabla():
    """[(pid, padre, ejecutable, nacimiento)] de TODOS los procesos en una sola foto de Windows (~10 ms)."""
    import ctypes
    import struct
    nt, n = ctypes.windll.ntdll, ctypes.c_ulong(2 << 20)
    while True:
        b = ctypes.create_string_buffer(n.value)
        e = nt.NtQuerySystemInformation(5, b, n.value, ctypes.byref(n)) & 0xffffffff
        if e == 0:
            break
        if e != 0xC0000004:                                # 0xC0000004 = no cabe: se pide más grande
            raise OSError("NtQuerySystemInformation %x" % e)
        n = ctypes.c_ulong(n.value + (1 << 20))
    raw, o, out = b.raw, 0, []
    while True:
        sig, = struct.unpack_from("<I", raw, o)
        nace, = struct.unpack_from("<q", raw, o + 32)
        ln, _, ptr = struct.unpack_from("<HHxxxxQ", raw, o + 56)
        pid, pp = struct.unpack_from("<QQ", raw, o + 80)
        if pid:
            out.append((pid, pp, ctypes.wstring_at(ptr, ln // 2) if ptr and ln else "", nace))
        if not sig:
            return out
        o += sig


def _procesos_rapido(filtro="Name='python.exe'", nombre=False):
    """Como la de PowerShell, sin abrir PowerShell (30-dic-2026: 11 turnos en espera gastaban 10 % del procesador en eso)."""
    import psutil
    solo = re.fullmatch(r"Name='([^']+)'", filtro.strip())
    r, vivos = [], set()
    for pid, pp, n, nace in _tabla():
        k = (pid, nace)
        vivos.add(k)
        if solo and n.lower() != solo.group(1).lower():
            continue
        if k not in _LINEA:
            try:
                c = subprocess.list2cmdline(psutil.Process(pid).cmdline())
                if not c:                                  # recién nacido: todavía sin línea; se vuelve a leer
                    r.append((pid, pp, n, "") if nombre else (pid, pp, ""))
                    continue
                _LINEA[k] = c.splitlines()[0]              # solo el primer renglón, como la de PowerShell
            except psutil.AccessDenied:                    # protegido: sin línea, igual que lo da WMI
                _LINEA[k] = ""
            except (psutil.Error, OSError):                # se está muriendo o apenas nace: no se guarda
                r.append((pid, pp, n, "") if nombre else (pid, pp, ""))
                continue
        r.append((pid, pp, n, _LINEA[k]) if nombre else (pid, pp, _LINEA[k]))
    for k in [k for k in _LINEA if k not in vivos]:
        del _LINEA[k]
    return r


def procesos(filtro="Name='python.exe'", nombre=False):
    """[(pid, pid del padre, línea de comandos)] de los procesos (por defecto, los python vivos);
    con nombre=True, [(pid, pid del padre, nombre del ejecutable, línea de comandos)]."""
    if not os.environ.get("FAB_PROCESOS_PS"):              # FAB_PROCESOS_PS=1 = como antes, con PowerShell
        try:
            return _procesos_rapido(filtro, nombre)
        except Exception:                                  # noqa: BLE001  (si Windows no la da, la de siempre)
            pass
    out = subprocess.run(["powershell", "-NoProfile", "-Command",
                          f"Get-CimInstance Win32_Process -Filter \"{filtro}\" | ForEach-Object "
                          "{ [string]$_.ProcessId + [char]9 + [string]$_.ParentProcessId + [char]9 + $_.Name + [char]9 + $_.CommandLine }"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace",
                         creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)).stdout   # 11-dic: desde pythonw (guardián) abría una ventana cada 8 s
    r = []
    for l in out.splitlines():
        p = l.split("\t", 3)
        if len(p) == 4 and p[0].strip().isdigit():
            pid, pp = int(p[0]), int(p[1]) if p[1].strip().isdigit() else 0
            r.append((pid, pp, p[2].strip(), p[3].strip()) if nombre else (pid, pp, p[3].strip()))
    return r


def ocupado(yo, procs=None, todos=None, anidado=False):
    """Lo que tiene la GPU y no es de este turno. procs = python vivos (pid, padre, línea); todos = TODOS los procesos
    (pid, padre, ejecutable, línea), para Blender y los hijos de otros turnos (10-dic-2026).
    10-dic-2026, «sin excepciones»: un turno de primer nivel ya no se salta lo de su mismo video (--yo); solo lo propio
    de verdad = sus padres. La excepción por --yo queda para un turno ANIDADO (dentro de un trabajo que ya tiene la
    GPU), donde sus hermanos del mismo trabajo (p. ej. los obreros de video_paralelo) se trabarían esperándose."""
    procs = procesos() if procs is None else procs
    if todos is None:                                      # sin la lista completa: la regla de antes
        return [c for _, _, c in procs if PATRON.search(c) and "turno.py" not in c and not (yo and yo in c)]
    mios = _padres({p: (pp, n, c) for p, pp, n, c in todos}, os.getpid())
    o = [c for p, _, c in procs if PATRON.search(c) and "turno.py" not in c and p not in mios
         and not (anidado and yo and yo in c)]
    return o + gpu_extra(yo, todos, anidado)


def _padres(d, pid):
    """pid y sus padres, del más cercano al más lejano, según {pid: (padre, ejecutable, línea)}."""
    out, p = [], pid
    while p and p in d and p not in out:
        out.append(p)
        p = d[p][0]
    return out


def _estados_cola():
    """{pid: datos} de los turnos anotados en la cola (vivos o no; quien llama decide)."""
    out = {}
    try:
        nombres = os.listdir(COLA)
    except OSError:
        return out
    for n in nombres:
        m = re.match(r"^turno_(\d+)\.json$", n)
        if not m:
            continue
        try:
            with open(os.path.join(COLA, n), encoding="utf-8") as f:
                out[int(m.group(1))] = json.load(f)
        except (OSError, ValueError):
            continue
    return out


def gpu_extra(yo, todos, anidado=False):
    """10-dic-2026: Blender corriendo (de quien sea) e hijos de OTRO turno en estado «corriendo» = GPU ocupada.
    Lo propio no cuenta: este turno y sus padres (y lo que cuelga de un turno padre). Lo del mismo --yo solo se salta
    si este turno es ANIDADO (ver ocupado)."""
    d = {p: (pp, n, c) for p, pp, n, c in todos}
    hijos = collections.defaultdict(list)
    for p, (pp, _, _) in d.items():
        hijos[pp].append(p)

    def padres(pid):
        return _padres(d, pid)

    mios = set(padres(os.getpid()))
    cola = _estados_cola()
    del_yo = bool(anidado and yo)

    def propio(pid):
        """Es de este turno: él mismo es padre de este turno, o el turno.py del que cuelga es un padre de este turno
        (anidado: también lo del mismo --yo). Los padres lejanos (la app de Claude, explorer) NO cuentan: los
        comparten todos los procesos de la máquina."""
        if pid in mios or (del_yo and yo in d[pid][2]):
            return True
        for p in padres(pid)[1:]:
            if "turno.py" in d[p][2] and PYTHON_EXE.match(d[p][1]):
                return p in mios or (del_yo and ((cola.get(p) or {}).get("yo") == yo or yo in d[p][2]))
        return False

    out = []
    for p, (_, n, c) in d.items():                         # 1) Blender, lo lance quien lo lance
        if GPU_EXE.match(n) and not propio(p):
            out.append("blender: " + (c or n))
    for p, (_, n, c) in d.items():                         # 2) hijos de otro turno que está corriendo
        if p in mios or "turno.py" not in c or not PYTHON_EXE.match(n):
            continue
        e = cola.get(p) or {}
        if e.get("estado") != "corriendo" or (del_yo and e.get("yo") == yo):
            continue
        pila, vistos = list(hijos.get(p, [])), set()
        while pila:
            h = pila.pop()
            if h in vistos or h not in d:
                continue
            vistos.add(h)
            if h not in mios and not INOCUOS.match(d[h][1]):
                out.append("turno de {}: {}".format(e.get("yo") or "otra sesión", d[h][2] or d[h][1]))
                break
            pila.extend(hijos.get(h, []))
    return out


def delante(procs):
    """Turnos vivos que llegaron antes que este y siguen esperando (orden de llegada), del más antiguo al más nuevo."""
    vivos = {p for p, _, c in procs if "turno.py" in c}
    clave = orden_fila.criterio(prio=prioritarios())
    mio = clave(os.getpid(), anotar.d.get("inicio"), anotar.d.get("actual"), anotar.d.get("yo"))
    out = []
    try:
        nombres = os.listdir(COLA)
    except OSError:
        return out
    for n in nombres:
        m = re.match(r"^turno_(\d+)\.json$", n)
        pid = int(m.group(1)) if m else 0
        if not m or pid == os.getpid() or pid not in vivos:          # archivo de un turno muerto: no cuenta
            continue
        try:
            with open(os.path.join(COLA, n), encoding="utf-8") as f:
                d = json.load(f)
        except (OSError, ValueError):
            continue
        ini = d.get("inicio")
        if d.get("estado") == "esperando" and isinstance(ini, (int, float)) and clave(pid, ini, d.get("actual"), d.get("yo")) < mio:
            out.append(dict(d, pid=pid))
    return sorted(out, key=lambda d: clave(d["pid"], d["inicio"], d.get("actual"), d.get("yo")))


def heredado():
    """True si este turno corre dentro de un trabajo que ya tiene la GPU (un python de PATRON u otro turno.py entre sus
    padres). Solo cuentan los procesos cuyo EJECUTABLE es python: la línea de bash/cmd/PowerShell con que Claude Code
    lanza el turno lleva «python … turno.py» dentro y no es un trabajo (4-dic: por mirar la línea y no el ejecutable,
    los turnos lanzados desde la herramienta Bash se saltaban la fila)."""
    try:
        todos = {p: (pp, n, c) for p, pp, n, c in procesos("ProcessId > 0", nombre=True)}
    except Exception:                                    # noqa: BLE001  (sin lista de procesos: hace cola como siempre)
        return False
    p, vistos = todos.get(os.getpid(), (0, "", ""))[0], set()
    while p and p in todos and p not in vistos:
        vistos.add(p)
        pp, n, c = todos[p]
        if re.fullmatch(r"pythonw?(3(\.\d+)?)?(\.exe)?", n, re.I) and ("turno.py" in c or PATRON.search(c)):
            return True
        p = pp
    return False


def esperar(yo, fila=True):
    libres = vueltas = 0
    while libres < 5:
        vueltas += 1
        if vueltas % 150 == 0:                           # 30-dic: que el guardián siga vivo mientras se espera
            _guardian()
        try:                                             # 10-dic-2026: UNA consulta con todos los procesos por vuelta
            todos = procesos("ProcessId > 0", nombre=True)
        except Exception:                                # noqa: BLE001  (sin lista completa: como antes, solo python)
            todos = None
        procs = ([(p, pp, c) for p, pp, n, c in todos if n.lower() == "python.exe"] if todos is not None
                 else procesos())
        o = ocupado(yo, procs, todos, anidado=not fila)
        antes = delante(procs) if fila and not o else []
        if o or antes:
            motivo = o[0] if o else "turno de {} (llegó {}, {})".format(
                antes[0].get("yo") or "otra sesión", time.strftime("%H:%M", time.localtime(antes[0]["inicio"])),
                "antes que este" if antes[0]["inicio"] <= (anotar.d.get("inicio") or 0) else "va antes en la fila")
            if libres or not esperar.dicho or esperar.ultimo != motivo[:300]:
                print("  espero GPU:", motivo[:140], flush=True)
                esperar.dicho = True
            esperar.ultimo = motivo[:300]
            if anotar.d.get("espera_a") != motivo[:300]:
                anotar(espera_a=motivo[:300])
            libres = 0
            time.sleep(ESPERA_S)
        else:
            libres += 1
            time.sleep(1)


esperar.dicho = False
esperar.ultimo = ""

if __name__ == "__main__":
    a = sys.argv[1:]
    yo = ""
    if a[:1] == ["--yo"]:
        yo, a = a[1], a[2:]
    anotar(pid=os.getpid(), yo=yo, comandos=a, inicio=time.time(), hechos=[], orden_v=1)
    fila = not heredado()
    anotar(fila=fila)
    if not fila:
        print("  turno dentro de un trabajo que ya tiene la GPU: no hago cola por orden de llegada", flush=True)
    _guardian()
    try:
        for i, cmd in enumerate(a):
            anotar(actual=i, estado="esperando", desde_espera=time.time(), espera_a="")
            esperar(yo, fila)
            t0 = time.time()
            anotar(estado="corriendo", desde=t0, espero_s=round(t0 - anotar.d["desde_espera"], 1))
            print(">>", time.strftime("%H:%M:%S"), cmd, flush=True)
            r = _correr_vigilado(cmd)
            for d in pasmados_de(t0):
                print(f"SOLTADO POR PASMADO ({d['minutos']:.0f} min sin hacer nada), REPETIR: {d['comando'][:220]}", flush=True)
                r.returncode = r.returncode or 138
            anotar(hechos=anotar.d["hechos"] + [dict(i=i, ini=t0, fin=time.time(), rc=r.returncode)])
            if r.returncode:
                print("FALLÓ", r.returncode, cmd, flush=True)
                sys.exit(r.returncode)
        print("LISTO", time.strftime("%H:%M:%S"), flush=True)
    finally:
        try:
            os.remove(_ESTADO)
        except OSError:
            pass
