# -*- coding: utf-8 -*-
"""Monitor de la máquina (3-dic-2026, pedido del usuario): en qué trabajan la CPU y la GPU, qué espera turno, cuándo
termina cada cosa y cuánto tarda cada proceso. Lo muestra la pestaña «⚡ Máquina» del panel clásico (http://127.0.0.1:8765)
y la franja de arriba de todas sus pestañas (`nucleo/panel_maquina.js`).

  /api/v2/maquina[?desde=t][&hist=1][&mini=1]   máquina, trabajos, cola (y con hist=1: línea de tiempo e historial)
  /v2/maquina.js                                 la vista

Lo carga panel_v2.py (`_maquina()`) y se RECARGA SOLO si cambia este archivo: editarlo no exige reiniciar el panel.
Un hilo de fondo mide cada 2 s mientras alguien mira y cada 5 s si no (así el historial no tiene huecos):
  - procesos: UNA instantánea de Windows (panel_v2._instantanea) -> árbol completo. Un TRABAJO = un proceso de la fábrica
    (python, ffmpeg, node, blender…) cuyo padre no es de la fábrica + TODOS sus descendientes (cmd, Edge sin ventana…);
    su CPU es la suma de esos procesos medida entre dos instantáneas;
  - GPU por proceso: `nvidia-smi pmon` (% de SM de cada proceso; en Windows --query-compute-apps no da memoria);
  - la cola: los `nucleo/atlas3d/turno.py` vivos (estado en nucleo/datos/maquina/cola/, lo escribe turno.py; si no
    está, se deduce de sus hijos) y los `fab.py <v> voz|seleccionar` que esperan el candado `voz_gpu.lock`.
Tiempos: el avance MEDIDO del panel (render por segmentos, voz/selección por frases); si no lo hay, la mediana de lo que
tardó lo mismo antes (historial, por segundo de video cuando se puede); sin historial, «a ojo» (DEFECTO). La cola se
simula: la GPU se libera cuando termina lo que la ocupa (regla de turno.py) y cada comando dura lo que suele durar.
Todo texto que sale pasa por agente_vivo.tapar (el panel remoto da a internet): nunca líneas de comandos crudas.
Datos privados (fuera de git): nucleo/datos/maquina/historial.jsonl (un renglón por trabajo terminado) y
uso_AAAA-MM-DD.jsonl (promedios por minuto de CPU, GPU, RAM, VRAM y red).
Prueba sin panel: python nucleo/maquina.py
"""
import collections
import datetime
import json
import os
import re
import statistics
import subprocess
import threading
import time

try:
    import psutil
except ImportError:                    # sin psutil no hay CPU por núcleo ni RAM; lo demás sigue
    psutil = None

P = None                               # panel.py en marcha (lo asigna panel_v2._maquina)
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
DATOS = os.path.join(AQUI, "datos", "maquina")
HISTORIAL = os.path.join(DATOS, "historial.jsonl")
COLA = os.path.join(DATOS, "cola")
JS = os.path.join(AQUI, "panel_maquina.js")
HTML = os.path.join(AQUI, "panel_maquina.html")         # la Máquina sola, para el celular (/v2/maquina; puerta /maquina)
TURNO_PY = os.path.join(AQUI, "atlas3d", "turno.py")
LOCK_VOZ = os.path.join(RAIZ, "voz_gpu.lock")
SIN_VENTANA = getattr(subprocess, "CREATE_NO_WINDOW", 0)
EPOCA_NT = 116444736000000000          # 1601 -> 1970 en unidades de 100 ns
FABRICA = ("python", "pythonw", "ffmpeg", "ffprobe", "yt-dlp", "node", "blender", "realesrgan-ncnn-vulkan")
NO_OTROS = ("", "idle", "system", "registry", "memory compression", "secure system", "system idle process")
MIN_REGISTRO = 8                       # s: lo que dura menos no entra al historial (ffprobe, arranques)
# Sesiones de Claude Code (4-dic-2026, pedido del usuario: «agregar los procesos de claude al panel… ver los cuellos de
# botella»). Cada sesión es un claude.exe que deja su ficha en ~/.claude/sessions/<pid>.json (título, carpeta, busy/idle);
# su historial ~/.claude/projects/<carpeta>/<sessionId>.jsonl da el turno en curso, herramientas, tokens y contexto.
# Solo se leen los .json de fichas (los .key NO) y del historial solo tipos, horas, nombres de herramienta, su
# «description» y el uso de tokens: nunca el texto de la conversación.
CL_DIR = os.path.join(os.path.expanduser("~"), ".claude")
CL_FICHAS = os.path.join(CL_DIR, "sessions")
CL_PROYECTOS = os.path.join(CL_DIR, "projects")
CL_COLA_INICIAL = 6 * 2 ** 20          # la primera vez, del historial solo los últimos 6 MB (los hay de 200 MB)

# (clave, etiqueta, icono, regex). Se busca primero en los HIJOS del trabajo (así `fab.py <v> todo` cambia de tipo
# según la etapa que corre) y luego en el proceso raíz. El orden importa.
TIPOS = (
    # 10-dic-2026: `yt-dlp --print …%(upload_date)s` salía como «Subida a YouTube»: las consultas sin bajar nada van aparte
    ("consulta", "Consulta a YouTube (sin bajar)", "🔎", r"yt[-_]dlp\S*\s.*(--skip-download|--simulate|\s-s\s|ytsearch\d*:|--print\b|--dump-json|\s-j\s|--get-)"),
    ("subida", "Subida a YouTube", "📤", r"fab\.py\s+yt\s+(subir|aplicar|publicar)|\bupload(?!_date)"),
    ("descarga", "Descarga de clips", "📥", r"yt[-_]dlp|fab\.py\s+\S+\s+(bajar|medios|fuentes|ingesta|busquedas)\b|descarg"),
    ("render3d", "Render 3D del Kit Atlas", "🗺️", r"atlas3d[\\/]+render|render3d|tactica3d|mesa3d|blender"),
    ("reescalar", "Reescalado (ESRGAN)", "🔍", r"reescalar|esrgan|upscal"),
    ("seleccion", "Selección de voz", "🎧", r"tts_select|fab\.py\s+\S+\s+seleccionar\b"),
    ("idioma", "Revisión de idioma (Whisper)", "🌐", r"idioma_voz"),
    # 13-dic-2026: `revisar_voz.py` (curso y videos/) salía como «Generación de voz»: solo compara tomas con el texto
    ("revvoz", "Revisión de voz (Whisper, CPU)", "🎧", r"revisar_voz\.py"),
    ("voz", "Generación de voz", "🎙️", r"tts_gen|chatterbox|applio|\brvc\b|fab\.py\s+\S+\s+voz\b|(?<!revisar)_voz\.py|[\\/]voz\.py"),
    ("transcribir", "Transcripción (Whisper)", "📝", r"whisper|transcrib|citas_audio"),
    ("ocr", "Lectura de texto (OCR)", "🔎", r"\bocr|_ocr|ocr_|tesseract|easyocr|paddleocr|rapidocr"),
    ("tiempo", "Línea de tiempo", "⏱️", r"linea_tiempo|fab\.py\s+\S+\s+tiempo\b"),
    ("final", "Final del MASTER", "🏁", r"-m\s+final\b|fab\.py\s+\S+\s+final\b"),
    ("montaje", "Efectos y montaje", "🎞️", r"fab\.py\s+\S+\s+(fx|montaje)\b|[\\/]montaje\.py|video_paralelo"),
    ("render", "Render del video", "🎬", r"-m\s+render\b|render_par|render_seguro|render_parcial|fab\.py\s+\S+\s+(video|todo|escena|prueba)\b|[\\/]render\.py"),
    ("mezcla", "Mezcla de audio", "🎚️", r"-m\s+(mezcla|musica|sfx)\b|fab\.py\s+\S+\s+(mezcla|musica|sfx|ambiente)\b|demucs|armar_(musica|ost)|lyria"),
    ("verificar", "Verificación", "✅", r"-m\s+verificar\b|verificar|comprobar|chequeo|medir_brillo"),
    ("miniatura", "Miniatura", "🖼️", r"miniatura"),
    ("comprimir", "Compresión", "🗜️", r"comprim|libx265|hevc"),
    ("ia", "IA local", "🧠", r"\bwan\b|comfy|flux|ollama"),
    ("ffmpeg", "Codificación (ffmpeg)", "🎥", r"ffmpeg"),
)
_TIPOS_RX = [(k, e, i, re.compile(rx, re.I)) for k, e, i, rx in TIPOS]
ETIQUETA = {k: e for k, e, _, _ in TIPOS}
ICONO = {k: i for k, _, i, _ in TIPOS}
ETIQUETA["claude"], ICONO["claude"] = "Claude leyendo y escribiendo", "🤖"
ETIQUETA["otro"], ICONO["otro"] = "Proceso", "⚙️"
# Lo que vive siempre (no es «trabajo»): sale aparte, con su CPU y RAM.
SERVICIOS = [(re.compile(rx, re.I), n) for rx, n in (
    (r"panel_remoto", "Panel remoto"),
    (r"preview_worker", "Motor de vista previa"),
    (r"[\\/]panel\.py|fab\.py\s+panel\b", "Panel de la fábrica"),
    (r"asistente|profeta", "El Profeta (asistente de voz)"),
    (r"chatterbox_server", "Chatterbox (servidor de voz)"),
    (r"PaginaFace|vigia\.py\s+servicio", "Vigía de Noticias de Juchipila"),
    (r"Camara[\\/]vigia", "Vigía de la cámara"),
    (r"monitor_red", "Monitor de red"),
    (r"monitor_server", "Monitor (CNB)"),
    (r"PuenteTV|tablero[\\/]+servidor", "Puente TV"),
    (r"puente_edson", "Puente (CNB)"),
    (r"baileys|WhatsappBot|wa_bridge|espejo_edson", "Bot de WhatsApp"),   # espejo_edson.js (10-dic): vive siempre, no es «trabajo»
    (r"amaya", "Estudio Amaya"),
    (r"\bmcp\b|modelcontextprotocol|server\.js|server\.mjs", "Servidor MCP"),
    # 12-dic-2026: salían en «trabajando ahora» con «tarda más de lo normal +27 h» y no son trabajo atorado
    (r"gdigrab|CursoFabrica", "Grabadora del curso (pantalla)"),   # ffmpeg de grabar.py vigilar: graba el escritorio hasta 30 h
    (r"cel\.py\s+vigilar", "Vigía del celular"),
    (r"enviar_lote", "Envío por lotes (CNB)"),
    (r"esperar_|vigia_wf|scratchpad|[\\/]Temp[\\/]", "Ayudante de una sesión de Claude"),
)]
# Lo que se usa mientras no hay historial (segundos, «a ojo»); en cuanto algo se mide una vez, manda lo medido.
DEFECTO = dict(consulta=15, subida=300, descarga=180, render3d=600, reescalar=600, seleccion=600, voz=900, idioma=180, transcribir=240, ocr=300,
               tiempo=60, final=600, montaje=1200, render=2400, mezcla=180, verificar=120, miniatura=120, comprimir=600,
               ia=600, ffmpeg=120, otro=300)
POR_DURACION = {"render", "montaje", "final", "voz", "seleccion", "idioma", "transcribir", "mezcla", "verificar", "comprimir"}
GPU_TIPOS = {"voz", "seleccion", "idioma", "transcribir", "render3d", "reescalar", "ia"}
RED_TIPOS = {"subida", "descarga", "consulta"}
AGRUPAR = {"consulta", "descarga", "ffmpeg", "otro", "comprimir", "subida", "miniatura"}    # muchos iguales a la vez: una sola tarjeta «×N»
_PARCIAL = re.compile(r"--(tramo|hasta|rehacer|solo|desde)\s+(\S+)", re.I)


# ======================================================================== estado compartido (sobrevive a las recargas)
def _st():
    return P.__dict__.setdefault("_MAQ", dict(
        cerrojo=threading.Lock(), hilo=None, pedido=0.0, prev=None, cpu_prev=None, red_prev=None, cmd={}, vivos={},
        turnos={}, otros_fijos=set(), serie=collections.deque(maxlen=900), minuto=None, hist=None, recientes=collections.deque(maxlen=30),
        ultimo=None, error=None, gpu=(0.0, None), discos=(0.0, []), videos=(0.0, set()), resp=(0.0, None), cola_vista={}))


def _tapar(texto):
    try:
        return P._v2()._vivo().tapar(texto or "")
    except Exception:                                    # noqa: BLE001
        return re.sub(r"\b(sk|AIza|ya29|gh[pousr])[\w.-]{12,}", "••••", texto or "")


def _videos(st):
    t, s = st["videos"]
    if time.time() - t > 60:
        try:
            s = {d for d in os.listdir(os.path.join(RAIZ, "videos")) if not d.startswith((".", "_"))}
        except OSError:
            s = set()
        st["videos"] = (time.time(), s)
    return s


def _video_de(texto, nombres):
    for rx in (r"fab\.py\s+(?:yt\s+\w+\s+)?([\w\-]+)", r"--yo\s+([\w\-]+)", r"videos[\\/]+([\w\-]+)"):
        for m in re.finditer(rx, texto or "", re.I):
            if m.group(1) in nombres:
                return m.group(1)
    for tok in re.split(r"[\s\"'\\/=,]+", texto or ""):
        if tok in nombres:
            return tok
    return None


def _clasificar(texto_hijos, texto_raiz):
    for texto in (texto_hijos, texto_raiz):
        if not texto:
            continue
        for k, _, _, rx in _TIPOS_RX:
            if rx.search(texto):
                return k
    return None


def _servicio(texto):
    for rx, n in SERVICIOS:
        if rx.search(texto or ""):
            return n
    return None


def _script(texto):
    m = re.search(r"([\w\-]+\.(?:py|js|mjs|cmd|ps1))\b", texto or "")
    if m:
        return m.group(1)
    m = re.search(r"-m\s+([\w\.]+)", texto or "")
    return m.group(1) if m else None


def _sub(texto, tipo):
    """Detalle corto del comando: tramo parcial, toma del atlas, «dentro de todo»."""
    partes = []
    m = re.search(r"tomas[\\/]+([\w\-]+)", texto or "")
    if tipo == "render3d" and m:
        partes.append(f"toma {m.group(1)}")
    for m in _PARCIAL.finditer(texto or ""):
        partes.append(f"{m.group(1)} {m.group(2)[:24]}")
    return " · ".join(partes)


# ======================================================================== mediciones
def _nvidia(st, ahora):
    """Estado de la tarjeta (cada lectura) y % de SM por proceso (`pmon`)."""
    g = None
    try:
        r = subprocess.run(["nvidia-smi", "--query-gpu=name,utilization.gpu,memory.used,memory.total,temperature.gpu,power.draw,"
                            "clocks.sm,clocks.max.sm,fan.speed,utilization.encoder,utilization.decoder",
                            "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=6, creationflags=SIN_VENTANA)
        c = [x.strip() for x in r.stdout.strip().split("\n")[0].split(",")]
        n = lambda s: float(s) if re.match(r"^-?\d+(\.\d+)?$", s or "") else None   # noqa: E731
        g = dict(nombre=c[0], uso=n(c[1]), mem=n(c[2]), mem_total=n(c[3]), temp=n(c[4]), watts=n(c[5]), reloj=n(c[6]),
                 reloj_max=n(c[7]), ventilador=n(c[8]), enc=n(c[9]), dec=n(c[10]))
    except Exception:                                    # noqa: BLE001  (sin nvidia-smi: sin tarjeta)
        g = None
    por = {}
    if g:
        try:
            r = subprocess.run(["nvidia-smi", "pmon", "-c", "1", "-s", "u"], capture_output=True, text=True, timeout=6,
                               creationflags=SIN_VENTANA)
            for linea in r.stdout.splitlines():
                p = linea.split()
                if len(p) >= 5 and not linea.lstrip().startswith("#") and p[1].isdigit():
                    sm = float(p[3]) if re.match(r"^\d+(\.\d+)?$", p[3]) else 0.0
                    enc = float(p[5]) if len(p) > 5 and re.match(r"^\d+$", p[5]) else 0.0
                    if sm or enc:
                        por[int(p[1])] = por.get(int(p[1]), 0.0) + sm + enc
        except Exception:                                # noqa: BLE001
            pass
    return g, por


def _cpu_maquina(st):
    """(% total, [% por núcleo]) desde la lectura anterior de este hilo (no comparte la referencia de psutil.cpu_percent)."""
    if not psutil:
        return None, []
    ct = psutil.cpu_times(percpu=True)
    pc, st["cpu_prev"] = st["cpu_prev"], ct
    if not pc or len(pc) != len(ct):
        return None, []
    nuc, tb, ti = [], 0.0, 0.0
    for a, b in zip(pc, ct):
        tot = sum(b) - sum(a)
        idle = b.idle - a.idle
        nuc.append(round(max(0.0, min(100.0, 100 * (1 - idle / tot))) if tot > 0 else 0.0, 1))
        tb, ti = tb + tot, ti + idle
    if tb > 0:
        ks = lambda nm: sum(getattr(b, nm, 0) - getattr(a, nm, 0) for a, b in zip(pc, ct))    # noqa: E731
        st["cpu_modo"] = dict(nucleo=round(100 * ks("system") / tb, 1), irq=round(100 * (ks("interrupt") + ks("dpc")) / tb, 1))
    return (round(max(0.0, min(100.0, 100 * (1 - ti / tb))), 1) if tb > 0 else None), nuc


def _red(st, ahora):
    if not psutil:
        return None
    r = psutil.net_io_counters()
    pr, st["red_prev"] = st["red_prev"], (ahora, r)
    if not pr or ahora <= pr[0]:
        return None
    dt = ahora - pr[0]
    return dict(baja=round((r.bytes_recv - pr[1].bytes_recv) / dt / 1048576, 2), sube=round((r.bytes_sent - pr[1].bytes_sent) / dt / 1048576, 2))


def _cmd(st, pid, crea):
    k = (pid, crea)
    if k not in st["cmd"]:
        cmd = []
        try:
            cmd = psutil.Process(pid).cmdline() if psutil else []
        except Exception:                                # noqa: BLE001  (protegido o ya terminó)
            cmd = []
        st["cmd"][k] = cmd
    return st["cmd"][k]


def _cwd(st, pid, crea):
    """Carpeta de trabajo (una vez por proceso): dice el video de un `yt-dlp -o archivo` lanzado dentro de videos/<v>/."""
    c = st.setdefault("cwd", {})
    k = (pid, crea)
    if k not in c:
        try:
            c[k] = psutil.Process(pid).cwd() if psutil else ""
        except Exception:                                # noqa: BLE001
            c[k] = ""
    return c[k]


def _leer(ruta, n=300):
    try:
        with open(ruta, encoding="utf-8", errors="replace") as f:
            return "".join(c for c in f.read(n) if c.isprintable()).strip()
    except OSError:
        return ""


# ======================================================================== sesiones de Claude
def _fichas_claude(st):
    """{pid: ficha} de ~/.claude/sessions/<pid>.json, releídas solo si cambian. Nunca abre los .key."""
    cache = st.setdefault("cl_fichas", {})
    out = {}
    try:
        nombres = os.listdir(CL_FICHAS)
    except OSError:
        return out
    for n in nombres:
        m = re.match(r"^(\d+)\.json$", n)
        if not m:
            continue
        ruta = os.path.join(CL_FICHAS, n)
        try:
            mt = os.path.getmtime(ruta)
        except OSError:
            continue
        c = cache.get(n)
        if not c or c[0] != mt:
            try:
                with open(ruta, encoding="utf-8") as f:
                    d = json.load(f)
            except (OSError, ValueError):
                continue
            c = cache[n] = (mt, {k: d.get(k) for k in ("sessionId", "cwd", "startedAt", "procStart", "name", "status",
                                                      "statusUpdatedAt", "kind", "entrypoint")})
        out[int(m.group(1))] = c[1]
    vivos = set(nombres)
    for n in [k for k in cache if k not in vivos]:
        cache.pop(n, None)
    return out


def _ts(s):
    try:
        return datetime.datetime.fromisoformat(str(s).replace("Z", "+00:00")).timestamp()
    except (TypeError, ValueError):
        return None


def _herr_corta(nombre):
    """mcp__ccd_turn__update_plan → update_plan; Bash queda Bash."""
    return nombre.split("__")[-1] if nombre.startswith("mcp__") else nombre


CL_TXT = 6000                                            # lo más que se guarda de cada texto (vista detallada, 4-dic-2026)
_CL_RUIDO = re.compile(r"<(system-reminder|ide_[a-z_]+|local-command-[a-z]+)>.*?</\1>", re.S)


def _texto_user(cont):
    """Lo que escribió el usuario (sin los recordatorios que el sistema mete en el mismo mensaje)."""
    if isinstance(cont, str):
        s = cont
    elif isinstance(cont, list):
        s = "\n".join(str(x.get("text") or "") for x in cont if isinstance(x, dict) and x.get("type") == "text")
    else:
        s = ""
    s = re.sub(r"<command-message>.*?</command-message>", "", _CL_RUIDO.sub("", s), flags=re.S)
    return re.sub(r"</?command-[a-z]+>", " ", s).strip()[:CL_TXT]


_CL_AVISOS = {"task-notification": "terminó un trabajo de fondo", "side-sessions-event": "noticias de otra sesión",
              "ci-monitor-event": "aviso del PR", "scheduled-task": "tarea programada"}


def _que_hace(inp):
    """Una línea de qué hace una herramienta: su descripción, o el archivo, o lo que busca."""
    if not isinstance(inp, dict):
        return ""
    for k in ("description", "action_summary", "title"):
        if inp.get(k):
            return str(inp[k])[:110]
    qs = inp.get("questions")
    if isinstance(qs, list) and qs and isinstance(qs[0], dict):
        return "❓ " + str(qs[0].get("question") or "")[:105]
    for k in ("file_path", "notebook_path", "path"):
        if inp.get(k):
            return os.path.basename(str(inp[k]).rstrip("\\/"))[:110]
    for k in ("pattern", "query", "url", "skill", "recap"):
        if inp.get(k):
            return str(inp[k])[:110]
    if isinstance(inp.get("items"), list):
        return f"plan de {len(inp['items'])} pasos"
    if inp.get("advance"):
        return "siguiente paso"
    return ""


def _plan_cl(c, inp):
    """La lista de pasos que la sesión enseña (update_plan), con advance/done/start aplicados."""
    p = [list(x) for x in (c.get("plan") or [])]
    if isinstance(inp.get("items"), list):
        p = [[str(i.get("content") or "")[:140], str(i.get("status") or "pending")] for i in inp["items"] if isinstance(i, dict)][:14]
    else:
        def poner(k, est):
            if isinstance(k, int) and 0 <= k < len(p):
                p[k][1] = est
        if inp.get("advance"):
            k = next((i for i, x in enumerate(p) if x[1] == "in_progress"), None)
            if k is not None:
                p[k][1] = "completed"
            sig = next((i for i in range((k or 0), len(p)) if p[i][1] == "pending"), None)
            poner(sig, "in_progress")
        for k in inp.get("done") or []:
            poner(int(k) - 1 if str(k).isdigit() else None, "completed")
        if str(inp.get("start") or "").isdigit():
            for x in p:
                if x[1] == "in_progress":
                    x[1] = "pending"
            poner(int(inp["start"]) - 1, "in_progress")
    c["plan"] = p


def _linea_cl(c, d):
    tipo = d.get("type")
    if tipo not in ("user", "assistant") or d.get("isSidechain"):
        return
    t = _ts(d.get("timestamp"))
    if t is None:
        return
    m = d.get("message") or {}
    cont = m.get("content")
    if tipo == "user":
        if d.get("isMeta"):
            return
        real = isinstance(cont, str) or (isinstance(cont, list) and not any(isinstance(x, dict) and x.get("type") == "tool_result" for x in cont))
        if real:
            _cm_cerrar(c)                                # mensaje tuyo: el bloque de «Claude leyendo y escribiendo» acaba aquí
        c["cm_desde"] = t                                # desde aquí Claude lee (tu mensaje o lo que devolvió la herramienta)
        if real:                                         # mensaje nuevo: cierra el turno anterior
            if c["turno_ini"] is not None and c["ult"] and c["ult"] > c["turno_ini"]:
                c["turnos"].append((round(c["turno_ini"]), round(c["ult"]), c["salida"], c["herr"], c["tok"]))
            c.update(turno_ini=t, salida=0, tok=0, herr=0, ids=set(), ahora_h=None)
            txt = _texto_user(cont)
            ev = re.match(r"<([\w-]+)", txt)
            if ev and ev.group(1) in _CL_AVISOS:         # no lo escribió el usuario: va a la actividad
                c["act"].append(("aviso", _CL_AVISOS[ev.group(1)], t))
            elif txt.startswith("This session is being continued from a previous conversation"):
                c["act"].append(("aviso", "compactó el hilo (resumen de lo anterior)", t))
            elif txt:
                c["pidio"] = (txt, t)
        c["ult"] = t
        return
    c["ult"] = t
    c["modelo"] = m.get("model") or c["modelo"]
    u = m.get("usage") or {}
    mid = m.get("id")
    _cm_tramo(c, t, mid)
    if u and mid not in c["ids"]:                        # el mismo mensaje se guarda en varios renglones (uno por bloque)
        c["ids"].add(mid)
        if c.get("cm"):
            c["cm"]["sal"] += int(u.get("output_tokens") or 0)
        c["salida"] += int(u.get("output_tokens") or 0)
        c["ctx"] = sum(int(u.get(k) or 0) for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
        c["tok"] += c["ctx"] + int(u.get("output_tokens") or 0)     # todo lo que procesó el turno (la caché leída incluida)
    if isinstance(cont, list):
        for x in cont:
            if not isinstance(x, dict):
                continue
            k = x.get("type")
            if k == "text" and str(x.get("text") or "").strip():
                txt = str(x["text"]).strip()
                d0 = c.get("dijo")
                if d0 and d0[2] == mid:                  # varios bloques de texto de una misma respuesta: se juntan
                    txt = d0[0] + "\n\n" + txt
                c["dijo"] = (txt[-CL_TXT:] if len(txt) > CL_TXT else txt, t, mid)
            elif k == "thinking" and str(x.get("thinking") or "").strip():
                c["penso"] = (str(x["thinking"]).strip()[:CL_TXT], t)
            elif k == "tool_use":
                c["herr"] += 1
                inp = x.get("input") if isinstance(x.get("input"), dict) else {}
                nom = _herr_corta(str(x.get("name") or ""))
                c["ahora_h"] = (nom, _que_hace(inp), t)
                if nom == "update_plan":
                    _plan_cl(c, inp)
                    c["plan_t"] = t
                elif nom == "wrap_up":
                    # cerrar el turno NO toca los pasos: un video largo cierra turnos a media lista (Runa salía «9 de 9»
                    # a medio video). Si la lista es más vieja que el último cierre, la vista la marca «puede no estar
                    # al día» y Haiku cree lo que la sesión dijo después (Bajo Diseño: video entregado, pasos sin palomear). 4-dic
                    c["recap"] = (str(inp.get("recap") or "")[:1200], str(inp.get("ask") or "")[:300], t)
                else:
                    c["act"].append((nom, _que_hace(inp), t))


# ---------------------------------------------------------------- tiempo de Claude leyendo y escribiendo (4-dic-2026)
# Pedido del usuario: «que en la línea del tiempo y lo demás también se vea cuando el tiempo se va en esperar a que Claude
# termine de leer/escribir, como procesos». Tiempo de MODELO = de tu mensaje (o de lo que devolvió una herramienta) al último
# renglón de su respuesta; lo que corre una herramienta NO cuenta (eso ya sale como su proceso). Respuestas seguidas con
# herramientas cortas (< CM_HUECO) van en un solo bloque; el bloque se guarda en historial.jsonl como tipo «claude».
CM_HUECO = 20                                            # s: una herramienta más larga (o tu silencio) parte el bloque
CM_TOPE = 900                                            # s: un tramo más largo es raro (reloj, cola): no cuenta
CM_ULT = os.path.join(DATOS, "claude_ult.json")          # hasta dónde se registró cada sesión (no repetir al releer)


def _cm_cerrar(c):
    cm = c.get("cm")
    if cm:
        c.setdefault("cm_listos", []).append(cm)
        c["cm"] = None


def _cm_tramo(c, t, mid):
    desde = c.get("cm_desde")
    if desde is None:
        return
    previo = c.get("cm_t") or 0
    ini = max(desde, previo)                             # primer renglón de una respuesta: desde que llegó lo que lee
    seg = t - ini
    c["cm_t"] = t
    if seg < 0 or seg > CM_TOPE:
        return
    cm = c.get("cm")
    if cm and desde > previo and desde - cm["fin"] > CM_HUECO:
        _cm_cerrar(c)
        cm = None
    if not cm:
        cm = c["cm"] = dict(ini=ini, fin=t, pensar=0.0, sal=0, n=0, mids=set())
    cm["fin"] = t
    cm["pensar"] += seg
    if mid not in cm["mids"]:
        cm["mids"].add(mid)
        cm["n"] += 1


def _cm_ult(st):
    if st.get("cm_ult") is None:
        try:
            with open(CM_ULT, encoding="utf-8") as f:
                st["cm_ult"] = json.load(f)
        except (OSError, ValueError):
            st["cm_ult"] = {}
    return st["cm_ult"]


def _cm_registrar(st, sid, c, nombre):
    """Pasa al historial los bloques cerrados (y el abierto si ya no se mueve): una vez cada uno, aunque se relea el historial."""
    cm = c.get("cm")
    if cm and time.time() - max(cm["fin"], c.get("cm_desde") or 0) > 45:
        _cm_cerrar(c)
    listos = c.pop("cm_listos", None)
    if not listos:
        return
    ult = _cm_ult(st)
    hasta = ult.get(sid, 0)
    nuevos = False
    for b in listos:
        if b["ini"] <= hasta + 0.5 or b["pensar"] < MIN_REGISTRO:
            continue
        r = dict(tipo="claude", etiqueta="Claude leyendo y escribiendo", icono="🤖", video=None, sub=_tapar(nombre or ""),
                 parcial=False, ini=round(b["ini"], 1), fin=round(b["fin"], 1), dur=round(b["pensar"], 1), cpu=0.0, gpu=0.0, ram=0,
                 escala=None, espera=None, ses=sid[:8], resp=b["n"], sal=b["sal"])
        _hist(st).append(r)
        st["recientes"].append(r)
        try:
            os.makedirs(DATOS, exist_ok=True)
            with open(HISTORIAL, "a", encoding="utf-8") as f:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        except OSError:
            pass
        ult[sid] = max(ult.get(sid, 0), b["fin"])
        nuevos = True
    if nuevos:
        try:
            with open(CM_ULT, "w", encoding="utf-8") as f:
                json.dump(ult, f)
        except OSError:
            pass


def _cl_nuevo(ruta):
    return dict(ruta=ruta, buscado=time.time(), off=None, turno_ini=None, ult=None, salida=0, tok=0, herr=0, ids=set(),
                ctx=0, modelo=None, ahora_h=None, turnos=collections.deque(maxlen=12), v=8,
                dijo=None, penso=None, pidio=None, plan=[], plan_t=0, recap=None, act=collections.deque(maxlen=24),
                cm=None, cm_desde=None, cm_t=0, cm_listos=[])


PREVIO_MAX = 48 * 2 ** 20                                # tope de lo que se relee hacia atrás (un historial llega a 200 MB)


def _plan_previo(c, hasta):
    """La primera lectura solo toma la cola (6 MB): la lista de pasos y el último cierre suelen estar antes.
    Lee HACIA ATRÁS en trozos de 8 MB, se queda solo con las líneas de update_plan / wrap_up y para en cuanto encuentra
    la última lista completa (`items`), o a los 48 MB. Leerlo todo hacia adelante congeló el panel el 4-dic (~10 s por
    historial de 200 MB, dentro de la petición). Luego repite esas líneas en orden en un borrador."""
    b = _cl_nuevo(c["ruta"])
    hallado, guardadas, pos, resto, leido = False, [], hasta, b"", 0
    try:
        with open(c["ruta"], "rb") as f:
            while pos > 0 and not hallado and leido < PREVIO_MAX:
                ini = max(0, pos - 8 * 2 ** 20)
                f.seek(ini)
                datos = f.read(pos - ini) + resto
                leido += pos - ini
                pos = ini
                if ini > 0:                              # la primera línea va a medias: se completa con el trozo anterior
                    k = datos.find(b"\n")
                    resto, datos = (datos[:k], datos[k + 1:]) if k >= 0 else (datos, b"")
                else:
                    resto = b""
                if b"update_plan" not in datos and b"wrap_up" not in datos:
                    continue
                aqui = [l for l in datos.split(b"\n") if b"update_plan" in l or b"wrap_up" in l]
                hallado = any(b"update_plan" in l and b'"items"' in l for l in aqui)
                guardadas[:0] = aqui
    except OSError:
        return
    for l in guardadas:
        try:
            _linea_cl(b, json.loads(l))
        except ValueError:
            continue
    c["plan"], c["plan_t"], c["recap"] = b["plan"], b["plan_t"], b["recap"]     # (sus bloques de tiempo se tiran)


def _transcripto(st, sid):
    """Estado del historial de una sesión, leído por partes (desde donde se quedó la vez anterior)."""
    tx = st.setdefault("cl_tx", {})
    c = tx.get(sid)
    if c is None or c.get("v") != 8 or (not c["ruta"] and time.time() - c["buscado"] > 60):
        ruta = None
        try:
            for dd in os.listdir(CL_PROYECTOS):
                r = os.path.join(CL_PROYECTOS, dd, f"{sid}.jsonl")
                if os.path.isfile(r):
                    ruta = r
                    break
        except OSError:
            pass
        c = tx[sid] = _cl_nuevo(ruta)
    if not c["ruta"]:
        return c
    try:
        tam = os.path.getsize(c["ruta"])
    except OSError:
        return c
    saltar = False
    if c["off"] is None or tam < c["off"]:
        c["off"] = max(0, tam - CL_COLA_INICIAL)
        saltar = c["off"] > 0                            # empezó a media línea
        if saltar:
            _plan_previo(c, c["off"])
    if tam == c["off"]:
        return c
    with open(c["ruta"], "rb") as f:
        f.seek(c["off"])
        data = f.read(min(tam - c["off"], 16 * 2 ** 20))
    fin = data.rfind(b"\n")
    if fin < 0:
        return c
    c["off"] += fin + 1
    lineas = data[:fin + 1].split(b"\n")
    for l in (lineas[1:] if saltar else lineas):
        if l.strip():
            try:
                _linea_cl(c, json.loads(l))
            except ValueError:
                continue
    return c


def _cachito(txt, n):
    """Las primeras n letras de un texto en una sola línea limpia (sin markdown pesado), para la tarjeta."""
    s = re.sub(r"```.*?```", " [código] ", txt or "", flags=re.S)
    s = re.sub(r"[#*_`>|]+", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + "…"


def _resumen_cl(tx):
    """Lo que dijo, pensó y pidió por última vez, el plan y lo último que hizo: en corto, para cada lectura (1-2 s)."""
    dj, pn, pd, rc = tx.get("dijo"), tx.get("penso"), tx.get("pidio"), tx.get("recap")
    return dict(dijo=(_cachito(dj[0], 300), dj[1]) if dj else None, penso=(_cachito(pn[0], 170), pn[1]) if pn else None,
                pidio=(_cachito(pd[0], 150), pd[1]) if pd else None, plan=[list(p) for p in tx.get("plan") or []], plan_t=tx.get("plan_t") or 0,
                recap=(_cachito(rc[0], 240), _cachito(rc[1], 140), rc[2]) if rc else None, act=list(tx.get("act") or ())[-6:])


def sesion_detalle(sid):
    """Todo lo guardado de una sesión (el cajón «Ver todo» de la tarjeta)."""
    c = (_st().get("cl_tx") or {}).get(sid)
    if not c:
        return dict(ok=False, msg="Esa sesión ya no está abierta")
    dj, pn, pd, rc = c.get("dijo"), c.get("penso"), c.get("pidio"), c.get("recap")
    tp = lambda x: _tapar(x or "")                   # noqa: E731  (llaves que se colaron en un texto, tapadas)
    return dict(ok=True, id=sid, dijo=(tp(dj[0]), dj[1]) if dj else None, penso=(tp(pn[0]), pn[1]) if pn else None,
                pidio=(tp(pd[0]), pd[1]) if pd else None, recap=(tp(rc[0]), tp(rc[1]), rc[2]) if rc else None,
                plan=[[tp(p[0]), p[1]] for p in c.get("plan") or []], plan_t=c.get("plan_t") or 0,
                act=[(a[0], tp(a[1]), a[2]) for a in list(c.get("act") or ())],
                turnos=list(c.get("turnos") or ()), turno_ini=c.get("turno_ini"), ult=c.get("ult"))


# ======================================================================== vista «✨ Visual» de las sesiones (4-dic-2026)
# Pedido del usuario: un resumen más digerible y visual de cada sesión, generado con Claude SOLO cuando él oprime el botón.
# Haiku (claude -p, sin herramientas ni MCP) recibe lo que ya leemos del historial y devuelve un JSON por sesión.
VIS_ARCH = os.path.join(DATOS, "maquina_visual.json")
VIS_TRABAJO = os.path.join(DATOS, "_visual_claude")     # cwd de esos claude -p (sus fichas no salen como sesiones)
VIS_PARALELO = 4
VIS_PROMPT = """Eres el narrador del tablero de la Fábrica de Animaciones de Edson (videos para YouTube, todo local).
Te doy el estado de UNA sesión de Claude Code que trabaja para él. Escribe para que Edson entienda de un vistazo, en
español de México, sin tecnicismos, sin rutas de archivos ni nombres de herramientas.

Devuelve SOLO un JSON de una línea, sin nada más:
{"emoji":"UN emoji del tema","titulo":"2 a 5 palabras","estado":"trabajando|te espera|terminó|en pausa|atorada",
"resumen":"1 o 2 frases cortas: qué hace y cómo va","avance":0-100,"logros":["hasta 3 cosas ya hechas, 6 palabras máx. cada una"],
"siguiente":"lo que sigue, 10 palabras máx.","te_necesita":"qué necesita de Edson en 12 palabras máx., o vacío si nada",
"color":"#rrggbb que vaya con el tema (vivo, no gris)"}

«te espera» = terminó su turno y le hizo una pregunta o le pide algo; «terminó» = cerró sin pendientes;
«atorada» = lleva errores o dice que algo falla. «avance» sale del plan si lo hay.

LA SESIÓN:
{datos}"""


def _vis_leer():
    try:
        with open(VIS_ARCH, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def _vis_guardar(d):
    tmp = VIS_ARCH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False)
    os.replace(tmp, VIS_ARCH)


def _vis_firma(s, c):
    """Cambia cuando la sesión tiene algo nuevo que contar (para saber a quién volver a resumir)."""
    return "|".join(str(round(c[k][i])) if c.get(k) else "0" for k, i in (("dijo", 1), ("penso", 1), ("pidio", 1), ("recap", 2))) + \
        "|" + "".join((p[1] or "?")[0] for p in c.get("plan") or []) + "|" + str(s.get("estado"))


def _vis_datos(s, c):
    pl = c.get("plan") or []
    partes = [f"Título: {s.get('nombre')}", f"Estado ahora: {'trabajando' if s.get('estado') == 'busy' else 'en reposo'}"]
    rc0 = c.get("recap")
    if pl and rc0 and rc0[2] > (c.get("plan_t") or 0) + 1:
        partes.append("Plan (ATENCIÓN: es de un turno que ya cerró y la sesión no lo volvió a actualizar; puede estar viejo: "
                      "si lo que dijo o el cierre cuentan que algo ya se hizo, CRÉELE a eso y no al plan):\n" +
                      "\n".join(f"  [{'x' if p[1] == 'completed' else '>' if p[1] == 'in_progress' else ' '}] {p[0]}" for p in pl))
    elif pl:
        partes.append("Plan:\n" + "\n".join(f"  [{'x' if p[1] == 'completed' else '>' if p[1] == 'in_progress' else ' '}] {p[0]}" for p in pl))
    for k, tit, n in (("pidio", "Lo último que Edson le pidió", 1500), ("dijo", "Lo último que dijo la sesión", 2500),
                      ("penso", "Lo último que pensó", 700)):
        if c.get(k):
            partes.append(f"{tit} ({time.strftime('%d-%b %H:%M', time.localtime(c[k][1]))}):\n{c[k][0][:n]}")
    rc = c.get("recap")
    if rc:
        partes.append(f"Cierre de su último turno: {rc[0]}" + (f"\nLe preguntó a Edson: {rc[1]}" if rc[1] else ""))
    act = list(c.get("act") or ())[-8:]
    if act:
        partes.append("Lo último que hizo: " + "; ".join(a[1] or a[0] for a in act))
    return _tapar("\n\n".join(partes))


def _vis_uno(sid, s, c):
    import shutil
    os.makedirs(VIS_TRABAJO, exist_ok=True)
    mcp = os.path.join(VIS_TRABAJO, "mcp_vacio.json")
    if not os.path.exists(mcp):
        with open(mcp, "w") as f:
            f.write('{"mcpServers":{}}')
    exe = shutil.which("claude") or shutil.which("claude.cmd") or "claude"
    env = {k: v for k, v in os.environ.items() if not (k.startswith("CLAUDE_CODE_") or k in ("CLAUDECODE", "ANTHROPIC_BASE_URL"))}
    env.update(MAX_THINKING_TOKENS="0", PYTHONIOENCODING="utf-8")
    cmd = [exe, "-p", "--model", "haiku", "--strict-mcp-config", "--mcp-config", mcp, "--setting-sources", "",
           "--tools", "", "--output-format", "json"]
    r = subprocess.run(cmd, input=VIS_PROMPT.replace("{datos}", _vis_datos(s, c)), capture_output=True, text=True,
                       encoding="utf-8", errors="replace", cwd=VIS_TRABAJO, env=env, timeout=120,
                       creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    d = json.loads(r.stdout)
    if d.get("is_error"):
        raise RuntimeError(str(d.get("result"))[:160])
    m = re.search(r"\{.*\}", d.get("result") or "", re.S)
    res = json.loads(m.group(0))
    out = dict(emoji=str(res.get("emoji") or "🤖")[:4], titulo=str(res.get("titulo") or "")[:60],
               estado=str(res.get("estado") or "")[:20], resumen=str(res.get("resumen") or "")[:400],
               siguiente=str(res.get("siguiente") or "")[:120], te_necesita=str(res.get("te_necesita") or "")[:160],
               logros=[str(x)[:60] for x in (res.get("logros") or [])][:3])
    try:
        out["avance"] = max(0, min(100, int(res.get("avance") or 0)))
    except (TypeError, ValueError):
        out["avance"] = 0
    col = str(res.get("color") or "")
    out["color"] = col if re.fullmatch(r"#[0-9a-fA-F]{6}", col) else "#d97757"
    u = d.get("usage") or {}
    out["_gasto"] = dict(ent=int(u.get("input_tokens") or 0), cache_l=int(u.get("cache_read_input_tokens") or 0),
                         cache_e=int(u.get("cache_creation_input_tokens") or 0), sal=int(u.get("output_tokens") or 0),
                         usd=round(float(d.get("total_cost_usd") or 0), 6))
    return out


VIS_USO = os.path.join(DATOS, "visual_uso.jsonl")       # lo que gasta cada resumen (para medir cuánto de la semana se va)


def _vis_hilo(lote, auto=False):
    st = _st()
    v = st["vis"]
    from concurrent.futures import ThreadPoolExecutor

    def uno(x):
        sid, s, c, firma = x
        try:
            res = _vis_uno(sid, s, c)
            g = res.pop("_gasto", {})
            res.update(t=time.time(), firma=firma, nombre=s.get("nombre"))
            try:
                with open(VIS_USO, "a", encoding="utf-8") as f:
                    f.write(json.dumps(dict(t=round(res["t"]), id=sid[:8], auto=auto, **g)) + "\n")
            except OSError:
                pass
            with v["candado"]:
                v["datos"][sid] = res
                v["hechos"].append(sid)
                _vis_guardar(v["datos"])
        except Exception as e:                           # noqa: BLE001  (una sesión que falla no para a las demás)
            with v["candado"]:
                v["errores"][sid] = f"{type(e).__name__}: {e}"[:200]
                v["hechos"].append(sid)
    try:
        with ThreadPoolExecutor(VIS_PARALELO) as ex:
            list(ex.map(uno, lote))
    finally:
        v["gen"] = False
        v["fin"] = time.time()


def visual_generar(todas=False, auto=False):
    """Arranca la generación en segundo plano: solo las sesiones con novedades (o todas)."""
    st = _st()
    v = st.setdefault("vis", {})
    if v.get("gen"):
        return dict(ok=False, msg="Ya está generando")
    v.setdefault("candado", threading.Lock())
    v["datos"] = _vis_leer()
    tx = st.get("cl_tx") or {}
    ocultas = set(_ocultas(st))
    lote = []
    for s in (st.get("ultimo") or {}).get("sesiones") or []:
        if s["id"] in ocultas and not todas:             # las ocultas no gastan
            continue
        c = tx.get(s["id"])
        if not c or not (c.get("dijo") or c.get("pidio")):
            continue
        firma = _vis_firma(s, c)
        if not todas and (v["datos"].get(s["id"]) or {}).get("firma") == firma:
            continue
        lote.append((s["id"], dict(nombre=s.get("nombre"), estado=s.get("estado")), c, firma))
    if not lote:
        return dict(ok=True, n=0, msg="Nada nuevo que resumir: todas siguen igual")
    v.update(gen=True, ini=time.time(), fin=None, cola=[x[0] for x in lote], hechos=[], errores={})
    threading.Thread(target=_vis_hilo, args=(lote, auto), daemon=True, name="maquina-visual").start()
    return dict(ok=True, n=len(lote), msg=f"Claude resume {len(lote)} sesiones")


def visual_estado():
    st = _st()
    v = st.get("vis") or {}
    datos = v.get("datos") if v.get("datos") is not None else _vis_leer()
    tx = st.get("cl_tx") or {}
    out = {}
    for s in (st.get("ultimo") or {}).get("sesiones") or []:
        r = datos.get(s["id"])
        if not r:
            continue
        c = tx.get(s["id"])
        out[s["id"]] = dict(r, novedades=bool(c and r.get("firma") != _vis_firma(s, c)))
    return dict(gen=bool(v.get("gen")), ini=v.get("ini"), fin=v.get("fin"), cola=v.get("cola") or [], hechos=v.get("hechos") or [],
                errores=v.get("errores") or {}, datos=out)


# ======================================================================== sesiones ocultas en el panel (4-dic-2026)
# Pedido del usuario: ocultar (NO cerrar) las sesiones sin nada pendiente suyo, a mano o con «🧹 Limpiar». Se guarda
# {id: hora de su última actividad al ocultarla}; si la sesión trabaja otra vez o escribe algo nuevo, vuelve a salir sola.
OCULTAS = os.path.join(DATOS, "maquina_ocultas.json")
TRAB_OCULTOS = os.path.join(DATOS, "maquina_trab_ocultos.json")   # 18-dic (Edson): trabajos que no quiere ver (guardian_gpu…)


def _trab_ocultos():
    try:
        return json.load(open(TRAB_OCULTOS, encoding="utf-8")) or {}
    except (OSError, ValueError):
        return {}


def _ocultas(st):
    try:
        mt = os.path.getmtime(OCULTAS)
    except OSError:
        return {}
    c = st.get("oc")
    if not c or c[0] != mt:
        try:
            with open(OCULTAS, encoding="utf-8") as f:
                c = st["oc"] = (mt, {str(k): float(v) for k, v in json.load(f).items()})
        except (OSError, ValueError, TypeError):
            return {}
    return c[1]


def _ocultas_guardar(st, d):
    tmp = OCULTAS + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(d, f)
    os.replace(tmp, OCULTAS)
    st.pop("oc", None)
    st["resp"] = (None, None, None)                      # la siguiente lectura ya sale con el cambio


def _ocultas_aplicar(st, ss):
    """{id} de las que siguen ocultas; las que se movieron desde que se ocultaron salen de la lista (y se ven)."""
    oc = _ocultas(st)
    if not oc:
        return set()
    quedan, volvieron = set(), []
    for x in ss:
        t = oc.get(x["id"])
        if t is None:
            continue
        if x.get("estado") == "busy" or (x.get("ult") or 0) > t + 5:
            volvieron.append(x["id"])
        else:
            quedan.add(x["id"])
    if volvieron:
        _ocultas_guardar(st, {k: v for k, v in oc.items() if k not in volvieron})
    return quedan


def ocultar(accion, ids):
    """accion: «ocultar» (ids = las que se ven en el panel) o «mostrar»."""
    st = _st()
    vivas = {x["id"]: x for x in (st.get("ultimo") or {}).get("sesiones") or []}
    oc = {k: v for k, v in _ocultas(st).items() if k in vivas}          # las ya cerradas se olvidan
    n = 0
    for i in ids:
        if accion == "ocultar" and i in vivas and vivas[i].get("estado") != "busy":
            oc[i] = float(vivas[i].get("ult") or time.time())
            n += 1
        elif accion == "mostrar" and oc.pop(i, None) is not None:
            n += 1
    _ocultas_guardar(st, oc)
    if accion == "ocultar":
        return dict(ok=True, n=n, msg=f"Oculté {n} sesión{'es' if n != 1 else ''} (siguen abiertas; vuelven solas si se mueven)" if n else "No había nada que ocultar")
    return dict(ok=True, n=n, msg="Visible otra vez" if n == 1 else f"{n} visibles otra vez")


def _sesiones(st, snap, base, hijos, padre, cpu_de, son_raiz, cubiertos, listas):
    """Una entrada por sesión de Claude viva: su árbol de procesos (sin los trabajos de la fábrica, que van aparte y se
    enlazan con `_ses`), lo que hace ahora y lo que lanzó."""
    fichas = _fichas_claude(st)
    ses = {}
    for pid, f in fichas.items():
        s = snap.get(pid)
        if not s or base.get(pid) != "claude":
            continue
        try:
            if abs(int(f.get("procStart") or 0) - s[4]) > 3e7:     # pid reutilizado: la ficha es de otro proceso
                continue
        except (TypeError, ValueError):
            continue
        if os.path.basename(str(f.get("cwd") or "").rstrip("\\/")) == "_visual_claude":   # los resúmenes de la vista Visual
            continue
        ses[pid] = f

    def de_quien(r):
        x, n = padre(r), 0
        while x is not None and n < 14:
            if x in ses:
                return x
            x, n = padre(x), n + 1
        return None

    lanzo = collections.defaultdict(list)
    for nombre, lista in listas:
        for j in lista:
            j["_ses"] = de_quien(j["pid"])
            if j["_ses"]:
                lanzo[j["_ses"]].append((nombre, j))
    out = []
    for pid, f in ses.items():
        arbol, pila = [], [pid]
        while pila:
            x = pila.pop()
            arbol.append(x)
            pila.extend(h for h in hijos.get(x, ()) if h not in son_raiz)
        cubiertos.update(arbol)
        sid = f.get("sessionId") or str(pid)
        try:
            tx = _transcripto(st, sid)
        except Exception:                                # noqa: BLE001  (un historial raro no tumba la vista)
            tx = dict(turno_ini=None, ult=None, salida=0, tok=0, herr=0, ctx=0, modelo=None, ahora_h=None, turnos=(),
                      dijo=None, penso=None, pidio=None, plan=[], recap=None, act=())
        try:
            _cm_registrar(st, sid, tx, f.get("name"))
        except Exception:                                # noqa: BLE001  (el registro del tiempo de Claude no tumba la vista)
            pass
        hijos_fab = []
        for nombre, j in lanzo.get(pid, ()):
            if nombre == "trabajo":
                hijos_fab.append(dict(k="t", id=j["id"], icono=ICONO.get(j.get("tipo"), "⚙️"), etiqueta=j.get("etiqueta"),
                                      video=j.get("video"), cpu=j.get("cpu", 0), gpu=j.get("gpu", 0)))
            elif nombre == "turno":
                hijos_fab.append(dict(k="c", id=j["id"], icono="⏳", etiqueta="turno de GPU", video=j.get("yo") or j.get("video"),
                                      cpu=j.get("cpu", 0), gpu=j.get("gpu", 0)))
            elif j.get("cpu", 0) >= 1:                   # ayudantes y servidores: solo si trabajan
                hijos_fab.append(dict(k="s", id=j["id"], icono="🛠️", etiqueta=j.get("nombre"), video=j.get("video"),
                                      cpu=j.get("cpu", 0), gpu=j.get("gpu", 0)))
        out.append(dict(id=sid, pid=pid, nombre=f.get("name") or "Sesión sin título",
                        carpeta=os.path.basename(str(f.get("cwd") or "").rstrip("\\/")), estado=f.get("status") or "",
                        desde_estado=(f.get("statusUpdatedAt") or 0) / 1000, inicio=(f.get("startedAt") or 0) / 1000,
                        cpu=round(sum(cpu_de(x) for x in arbol), 1), ram=round(sum(snap[x][2] for x in arbol) / 1048576),
                        n_proc=len(arbol), turno_ini=tx["turno_ini"], ult=tx["ult"], salida=tx["salida"], tok=tx["tok"], herr=tx["herr"], tok_h=_tk_ses(st, sid),
                        ctx=tx["ctx"], modelo=tx["modelo"], ahora_h=tx["ahora_h"], turnos=list(tx["turnos"])[-8:], lanzo=hijos_fab,
                        pensando=(round(tx["cm"]["ini"], 1), round(tx["cm"]["fin"], 1), round(tx["cm"]["pensar"]), tx["cm"]["n"])
                        if tx.get("cm") else None,
                        **_resumen_cl(tx)))
    vivos = {s["id"] for s in out}
    for k in [k for k in st.get("cl_tx", {}) if k not in vivos]:
        st["cl_tx"].pop(k, None)
    return out


# ======================================================================== tokens de Claude (todas las sesiones de esta PC)
# Del historial de cada sesión, ESTE contador solo lee el `usage` de cada respuesta, el modelo, su id y la hora (el texto lo lee _linea_cl, para las tarjetas).
TK_ESTADO = os.path.join(DATOS, "tokens_estado.json")
LIMITES = os.path.join(DATOS, "limites.json")           # lecturas reales del % de 5 h y semanal (nucleo/limites_claude.py)
TK_DIAS = 8                                              # por minuto, la semana del límite y un día más
TK_TROZO = 32 * 2 ** 20
TK_PASO = 96 * 2 ** 20                                   # lo más que se lee en una vuelta (la primera vez hay ~4 GB)
_TK_U = re.compile(rb'"usage":\{"input_tokens":(\d+),"cache_creation_input_tokens":(\d+),"cache_read_input_tokens":(\d+),"output_tokens":(\d+)')
_TK_ID = re.compile(rb'"message":\{"model":"([^"]+)","id":"([^"]+)"')
_TK_TS = re.compile(rb'"timestamp":"([^"]+)"')


def _tk_peso(modelo, i, cw, cr, o):
    """Escala para estimar el % del límite entre lecturas reales: ≈ lo que cuesta cada token (la caché leída casi no
    pesa; la salida, 5 veces). Solo es proporción: cada lectura real la calibra."""
    m = 0.2 if "haiku" in modelo else 0.6 if "sonnet" in modelo else 1.0
    return m * (i + 1.25 * cw + 0.1 * cr + 5 * o)


def _tk():
    st = _st()
    tk = st.get("tk")
    if tk is None:
        tk = dict(lock=threading.Lock(), arch={}, min={}, ses={}, guardado=time.time(), listo=False, lim=(0.0, None),
                  k5=None, ksem=None, err=None, lista=(0.0, []))
        try:
            with open(TK_ESTADO, encoding="utf-8") as f:
                d = json.load(f)
            tk["arch"] = {k: dict(off=v, ult=collections.deque(maxlen=64)) for k, v in d.get("arch", {}).items()}
            tk["min"] = {int(k): v for k, v in d.get("min", {}).items()}
            tk["ses"] = {s: {int(k): v for k, v in m.items()} for s, m in d.get("ses", {}).items()}
            tk["k5"], tk["ksem"] = d.get("k5"), d.get("ksem")
        except (OSError, ValueError, AttributeError, TypeError):
            pass
        st["tk"] = tk
    return tk


def _tk_archivos(tk, desde):
    """Historiales (y los de sus subagentes) tocados desde `desde`. La lista de carpetas se rehace cada 30 s."""
    t, lista = tk["lista"]
    if time.time() - t > 30:
        lista = []
        try:
            proys = os.listdir(CL_PROYECTOS)
        except OSError:
            proys = []
        for pr in proys:
            try:
                ents = list(os.scandir(os.path.join(CL_PROYECTOS, pr)))
            except OSError:
                continue
            for e in ents:
                try:
                    if e.name.endswith(".jsonl") and e.is_file():
                        lista.append((e.path, e.name[:-6]))
                    elif e.is_dir():
                        sub = os.path.join(e.path, "subagents")
                        if os.path.isdir(sub):
                            lista.extend((os.path.join(r, f), e.name) for r, _, fs in os.walk(sub) for f in fs if f.endswith(".jsonl"))
                except OSError:
                    continue
        tk["lista"] = (time.time(), lista)
    out = []
    for ruta, sid in lista:
        try:
            s = os.stat(ruta)
        except OSError:
            continue
        if s.st_mtime >= desde:
            out.append((ruta, sid, s.st_size))
    return out


def _tk_trozo(tk, data, sid, ult, desde):
    mins, ses = tk["min"], tk["ses"].setdefault(sid, {})
    s0 = time.time() - 26 * 3600
    for m in _TK_U.finditer(data):
        a = data.rfind(b"\n", 0, m.start()) + 1
        b = data.find(b"\n", m.end())
        linea = data[a:b if b >= 0 else len(data)]
        i = _TK_ID.search(linea)
        if not i or i.group(2) in ult:                   # la misma respuesta se guarda en un renglón por bloque
            continue
        ult.append(i.group(2))
        ts = _TK_TS.findall(linea)
        t = _ts(ts[-1].decode()) if ts else None
        if t is None or t < desde:
            continue
        e, cw, cr, o = (int(x) for x in m.groups())
        k = int(t // 60)
        v = mins.get(k)
        if v is None:
            v = mins[k] = [0, 0, 0, 0, 0, 0.0]           # total, entrada, caché escrita, caché leída, salida, peso
        tot = e + cw + cr + o
        v[0] += tot; v[1] += e; v[2] += cw; v[3] += cr; v[4] += o                       # noqa: E702
        v[5] += _tk_peso(i.group(1).decode(errors="replace"), e, cw, cr, o)
        if t >= s0:
            ses[k] = ses.get(k, 0) + tot


def _tk_paso():
    """Una vuelta del lector: lo nuevo de cada historial. Devuelve True si quedó algo pendiente (la primera lectura)."""
    tk = _tk()
    ahora = time.time()
    desde = ahora - TK_DIAS * 86400
    pend, leidos, vistos = False, 0, set()
    for ruta, sid, tam in _tk_archivos(tk, desde):
        vistos.add(ruta)
        if leidos >= TK_PASO:
            pend = True
            continue
        a = tk["arch"].get(ruta)
        if a is None:
            a = tk["arch"][ruta] = dict(off=0, ult=collections.deque(maxlen=64))
        if tam < a["off"]:
            a["off"] = 0
        if tam == a["off"]:
            continue
        try:
            with open(ruta, "rb") as f:
                f.seek(a["off"])
                data = f.read(min(tam - a["off"], TK_TROZO))
        except OSError:
            continue
        fin = data.rfind(b"\n")
        if fin < 0:
            if len(data) >= TK_TROZO:                    # un renglón gigante: se salta
                a["off"] += len(data)
            continue
        with tk["lock"]:
            _tk_trozo(tk, data[:fin + 1], sid, a["ult"], desde)
        a["off"] += fin + 1
        leidos += fin + 1
        pend = pend or tam > a["off"]
    with tk["lock"]:
        for r in [r for r in tk["arch"] if r not in vistos]:
            tk["arch"].pop(r, None)
        m0, s0 = int(desde // 60), int((ahora - 26 * 3600) // 60)
        if tk["min"] and min(tk["min"]) < m0:
            tk["min"] = {k: v for k, v in tk["min"].items() if k >= m0}
        for sid in list(tk["ses"]):
            m = {k: v for k, v in tk["ses"][sid].items() if k >= s0}
            if m:
                tk["ses"][sid] = m
            else:
                tk["ses"].pop(sid)
    if not pend:
        tk["listo"] = True
        if ahora - tk["guardado"] > 120:
            _tk_guardar(tk)
    tk["err"] = None
    return pend


def _tk_guardar(tk):
    tk["guardado"] = time.time()
    with tk["lock"]:
        d = dict(arch={k: v["off"] for k, v in tk["arch"].items()},
                 min={str(k): v[:5] + [round(v[5])] for k, v in tk["min"].items()},
                 ses={s: {str(k): v for k, v in m.items()} for s, m in tk["ses"].items()}, k5=tk["k5"], ksem=tk["ksem"])
    try:
        os.makedirs(DATOS, exist_ok=True)
        with open(TK_ESTADO + ".tmp", "w", encoding="utf-8") as f:
            json.dump(d, f, separators=(",", ":"))
        os.replace(TK_ESTADO + ".tmp", TK_ESTADO)
    except OSError:
        pass


def _hilo_tk():
    while True:
        pend = False
        try:
            pend = P._v2()._maquina()._tk_paso()
        except Exception as e:                           # noqa: BLE001
            ((P.__dict__.get("_MAQ") or {}).get("tk") or {})["err"] = f"{type(e).__name__}: {e}"
        time.sleep(0.05 if pend else 10)


def _tk_ses(st, sid):
    """Tokens de una sesión (con sus subagentes) en la última hora."""
    tk = st.get("tk")
    if not tk:
        return None
    m0 = int(time.time() // 60) - 59
    with tk["lock"]:
        return sum(v for k, v in (tk["ses"].get(sid) or {}).items() if k >= m0)


def _tk_W(mins, a, b):
    ma, mb = int(a // 60), int(b // 60)
    return sum(v[5] for k, v in mins.items() if ma <= k < mb)


def _limites(tk):
    try:
        mt = os.path.getmtime(LIMITES)
    except OSError:
        return None
    if tk["lim"][0] != mt:
        try:
            with open(LIMITES, encoding="utf-8") as f:
                d = json.load(f)
        except (OSError, ValueError):
            d = None
        tk["lim"] = (mt, d)
    return tk["lim"][1]


def _tk_ventana(tk, mins, r, t_lect, dur, kk, ahora, ritmo_s=1800):
    """% de una ventana del límite: la última lectura real + lo gastado desde entonces (calibrado con esa lectura)."""
    if not r or r.get("pct") is None or not r.get("reinicio") or not t_lect:
        return None
    pct, rein = float(r["pct"]), float(r["reinicio"])
    if tk["listo"] and pct >= 2:                         # calibrar: % por unidad de peso en lo que va de la ventana
        w = _tk_W(mins, rein - dur, t_lect)
        if w > 0:
            tk[kk] = pct / w
    k = tk.get(kk)
    out = dict(real=pct, lectura=t_lect, cal=bool(k))
    if ahora < rein:
        est = pct + (k * _tk_W(mins, t_lect, ahora) if k else 0.0)
    else:                                                # ya se reinició: la ventana nueva empieza con el primer token
        ini = rein
        while True:
            ks = [x for x in mins if x * 60 >= ini]
            if not ks:
                ini = None
                break
            ini = min(ks) * 60
            if ini + dur > ahora:
                break
            ini += dur
        if ini is None:
            out.update(pct=0.0, reinicio=None, nueva=True)
            return out
        rein, est = ini + dur, (k * _tk_W(mins, ini, ahora) if k else None)
        out["nueva"] = True
    out.update(pct=round(min(100.0, est), 1) if est is not None else None, reinicio=rein)
    if k and est is not None:
        ritmo = k * _tk_W(mins, ahora - ritmo_s, ahora) * 3600 / ritmo_s     # % por hora al ritmo reciente
        out["ritmo_h"] = round(ritmo, 2)
        if ritmo > 0:
            lleno = ahora + max(0.0, 100 - est) / ritmo * 3600
            if lleno < rein:
                out["agota"] = round(lleno)
    return out


def _tk_resumen(ahora):
    tk = _tk()
    with tk["lock"]:
        mins = tk["min"]
        m = int(ahora // 60)
        ult = [mins.get(k) for k in range(m - 59, m + 1)]
        serie = [v[0] if v else 0 for v in ult]
        hoy0 = time.mktime(time.localtime(ahora)[:3] + (0, 0, 0, 0, 0, -1))
        lim = _limites(tk) or {}
        d = dict(listo=tk["listo"], por_min=round(sum(serie[-6:-1]) / 5), hora=sum(serie), serie=serie,
                 salida_h=sum(v[4] for v in ult if v), cache_h=sum(v[3] for v in ult if v),
                 hoy=sum(v[0] for k, v in mins.items() if k * 60 >= hoy0), fuente=lim.get("fuente"), err=tk.get("err"),
                 h5=_tk_ventana(tk, mins, lim.get("h5"), lim.get("t"), 5 * 3600, "k5", ahora),
                 sem=_tk_ventana(tk, mins, lim.get("sem"), lim.get("t"), 7 * 86400, "ksem", ahora, 86400))      # la semana, al ritmo de las últimas 24 h
    return d


# ======================================================================== procesos (clic en CPU/GPU) y control de trabajos
# 4-dic-2026, pedido del usuario: «al dar clic a CPU ver los procesos activos… por qué Windows y lo demás tiene 35 %» y
# «un botón para destinar todo el CPU o GPU a una tarea».
WIN_PROC = {"system", "memory compression", "memcompression", "registry", "secure system", "svchost", "dwm", "csrss", "lsass",
            "services", "wininit", "winlogon", "smss", "explorer", "searchindexer", "searchhost", "searchprotocolhost",
            "searchfilterhost", "msmpeng", "nissrv", "mpdefendercoreservice", "compattelrunner", "wmiprvse", "audiodg",
            "taskmgr", "runtimebroker", "sihost", "ctfmon", "spoolsv", "fontdrvhost", "textinputhost", "startmenuexperiencehost",
            "shellexperiencehost", "securityhealthservice", "smartscreen", "tiworker", "trustedinstaller", "conhost", "dllhost",
            "taskhostw", "wudfhost", "lsaiso", "dashost", "usocoreworker", "musnotification", "mousocoreworker", "sgrmbroker",
            "phoneexperiencehost", "crossdeviceservice", "widgets", "widgetservice", "backgroundtaskhost", "systemsettings",
            "applicationframehost", "searchapp", "msedgewebview2", "onedrive", "onedrive.sync.service", "wlanext", "unsecapp"}
DESC_PROC = {
    "system": ("Sistema (núcleo de Windows)", "Discos, red y controladores; sube cuando se escriben muchos archivos"),
    "memory compression": ("Compresión de memoria", "Windows comprime la RAM porque está casi llena; baja si se libera RAM"),
    "memcompression": ("Compresión de memoria", "Windows comprime la RAM porque está casi llena; baja si se libera RAM"),
    "registry": ("Registro de Windows", ""),
    "compattelrunner": ("Telemetría de Windows", "«Compatibility Appraiser»: revisa programas para Microsoft; se puede cerrar"),
    "msmpeng": ("Windows Defender", "Revisa cada archivo nuevo (los renders escriben muchos)"),
    "mpdefendercoreservice": ("Windows Defender", ""),
    "anti_ransomware_service": ("Acronis (protección)", "Vigila los archivos que cambian"),
    "svchost": ("Servicios de Windows", "Actualizaciones, red, audio… varios en uno"),
    "dwm": ("Pantalla de Windows", "Dibuja las ventanas"),
    "taskmgr": ("Administrador de tareas", "Abierto también gasta CPU"),
    "searchindexer": ("Indexador de búsqueda", "Windows cataloga archivos nuevos"),
    "tiworker": ("Windows Update", "Instalando actualizaciones"),
    "trustedinstaller": ("Windows Update", "Instalando actualizaciones"),
    "wmiprvse": ("WMI de Windows", "Responde consultas del sistema (los monitores lo usan)"),
    "audiodg": ("Audio de Windows", ""),
    "explorer": ("Explorador de Windows", ""),
    "chrome": ("Chrome", "Pestañas y extensiones abiertas"),
    "msedge": ("Edge", ""),
    "msedgewebview2": ("WebView de Edge", "Ventanas web de otras apps"),
    "claude": ("Claude (la app)", "Ventanas de la app de escritorio"),
    "nvidia overlay": ("NVIDIA Overlay", "Se puede apagar en GeForce Experience"),
    "onedrive": ("OneDrive", "Sincronizando archivos"),
    "truimagemonitor": ("Acronis True Image", ""),
    "trueimagemonitor": ("Acronis True Image", ""),
}
PRIO_ALTA, PRIO_BAJA, PRIO_NORMAL = 0x8000, 0x4000, 0x20     # ABOVE_NORMAL, BELOW_NORMAL, NORMAL (clases de Windows)
PAUSADOS = os.path.join(DATOS, "pausados.json")


def _procesos(st, snap, base, cpu_de, pmon, fab_set, cl_set, listas, sesiones, cpu_tot):
    """Todas las filas que suman la CPU: trabajos, sesiones de Claude, programas, Windows, interrupciones y lo que no se
    alcanza a atribuir (procesos que nacen y mueren entre dos lecturas)."""
    filas = []
    que = dict(trabajo="Trabajo de la fábrica", turno="Turno de GPU: espera o lanza el siguiente paso",
               servicio="Servicio o ayudante de la fábrica", espera="Espera el candado de la voz")
    for nombre, lista in listas:
        for j in lista:
            et = j.get("etiqueta") or j.get("nombre") or ("Turno de GPU" if nombre == "turno" else "Espera")
            filas.append(dict(k=j["id"], cat="fab", nombre=_tapar(et), video=j.get("video"), icono=j.get("icono") or
                              {"turno": "⏳", "servicio": "🛠️", "espera": "⏸️"}.get(nombre, "⚙️"), n=j["n_proc"], cpu=j["cpu"],
                              gpu=j["gpu"], ram=j["ram"], desc=que[nombre], job=nombre == "trabajo"))
    for s in sesiones:
        filas.append(dict(k="s" + s["id"], cat="claude", nombre=_tapar(s["nombre"]), icono="🤖", n=s["n_proc"], cpu=s["cpu"], gpu=0,
                          ram=s["ram"], desc="Sesión de Claude Code (lo que lanzó va en su trabajo)"))
    grupos = {}
    for pid, sp in snap.items():
        if pid == 0 or pid in fab_set or pid in cl_set:
            continue
        b = base[pid] or ("system" if pid == 4 else "")
        if not b:
            continue
        g = grupos.setdefault(b, dict(k="p" + b, n=0, cpu=0.0, ram=0.0, gpu=0.0))
        g["n"] += 1
        g["cpu"] += cpu_de(pid)
        g["ram"] += sp[2] / 1048576
        g["gpu"] += pmon.get(pid, 0.0)
    for b, g in grupos.items():
        nom, desc = DESC_PROC.get(b, (b, ""))
        win = b in WIN_PROC
        g.update(cat="win" if win else "otro", icono="🪟" if win else "📦", nombre=nom, exe=b, desc=desc,
                 cpu=round(g["cpu"], 1), ram=round(g["ram"]), gpu=round(g["gpu"], 1))
        filas.append(g)
    modo = st.get("cpu_modo") or {}
    if (modo.get("irq") or 0) >= 0.1:
        filas.append(dict(k="irq", cat="win", nombre="Interrupciones y DPC", icono="⚡", n=0, cpu=modo["irq"], gpu=0, ram=0,
                          desc="Controladores de hardware (tarjeta de video, red, USB, discos)"))
    resto = round((cpu_tot or 0) - sum(f["cpu"] for f in filas), 1)
    if resto >= 0.5:
        filas.append(dict(k="resto", cat="win", nombre="Procesos cortos y sin atribuir", icono="·", n=0, cpu=resto, gpu=0, ram=0,
                          desc="Los que nacen y terminan entre dos lecturas (ffprobe, comandos de las sesiones de Claude…)"))
    filas = [f for f in filas if f["cpu"] >= 0.1 or f["gpu"] >= 0.5 or f["ram"] >= 200]
    filas.sort(key=lambda f: -(f["cpu"] * 3 + f["gpu"]))
    return filas[:90]


def _pausados():
    try:
        with open(PAUSADOS, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def _guardar_pausados(pz):
    try:
        os.makedirs(DATOS, exist_ok=True)
        with open(PAUSADOS, "w", encoding="utf-8") as f:
            json.dump(pz, f)
    except OSError:
        pass


def _control(st, snap):
    """Aplica la prioridad pedida: el trabajo elegido sube a «arriba de lo normal» y los demás trabajos de la fábrica bajan
    a «abajo de lo normal» (el panel, los servicios y las sesiones no se tocan). Se quita sola cuando el elegido termina.
    Limpia las pausas de trabajos que ya no existen."""
    if not psutil:
        return
    miem = st.get("miembros") or {}
    prio = {j for j in (st.get("prio") or ()) if j in miem}
    if st.get("prio") and not prio:
        st["prio"] = None                                # el elegido terminó: todos vuelven a normal
    hecho = st.setdefault("prio_hecho", {})              # pid → (creado, clase que puso el panel, clase que tenía)
    quiero = {}
    if prio:
        for jid, ms in miem.items():
            for pid in ms:
                quiero[pid] = PRIO_ALTA if jid in prio else PRIO_BAJA
    for pid, clase in quiero.items():
        crea = snap[pid][4] if pid in snap else None
        h = hecho.get(pid)
        if crea is None or (h and h[0] == crea and h[1] == clase):
            continue
        try:
            pr = psutil.Process(pid)
            orig = h[2] if h and h[0] == crea else int(pr.nice())    # la de antes (cache_escenas ya corre abajo de lo normal)
            pr.nice(clase)
            hecho[pid] = (crea, clase, orig)
        except Exception:                                # noqa: BLE001  (protegido o ya terminó)
            hecho[pid] = (crea, clase, PRIO_NORMAL)
    for pid in [p for p in hecho if p not in quiero]:
        h = hecho.pop(pid)
        if pid in snap and snap[pid][4] == h[0]:
            try:
                psutil.Process(pid).nice(h[2] if len(h) > 2 else PRIO_NORMAL)
            except Exception:                            # noqa: BLE001
                pass
    pz = st.get("pausados")
    if pz is None:
        pz = st["pausados"] = _pausados()
    vivos = [j for j, ps in pz.items() if any(p in snap and snap[p][4] == c for p, c in ps)]
    if len(vivos) != len(pz):
        st["pausados"] = {j: pz[j] for j in vivos}
        _guardar_pausados(st["pausados"])


def accion(acc, ids):
    """Botones de la vista: prioridad / normal / pausar / seguir sobre trabajos de la fábrica (nunca otros procesos)."""
    st = _st()
    if acc in ("sonidos", "probar_sonidos"):
        import maquina_sonidos as MS
        if acc == "sonidos":
            on = bool(ids) and ids[0] == "on"
            MS.guardar_ajustes(on=on)
            if on:
                _sonar("fin_cpu")
            return dict(ok=True, on=on, msg="Sonidos prendidos: suenan en las bocinas de la PC" if on else "Sonidos apagados")
        for nm, nv in (("inicio_cpu", 0), ("inicio_gpu", 0), ("fin_cpu", 0), ("fin_gpu", 0), ("todo_listo", 0)):
            _sonar(nm, nv)
        return dict(ok=True, msg="Inicio CPU · inicio GPU · fin CPU · fin GPU · todo listo")
    if acc in ("ocultar_trab", "mostrar_trab"):          # 18-dic: solo esconde la tarjeta; el proceso sigue igual
        oc = _trab_ocultos()
        if acc == "mostrar_trab" and ids == ["todos"]:
            oc = {}
        for i in ids:
            if acc == "ocultar_trab":
                ult = (st.get("resp") or (None, None, None))[2]
                oc[i] = next((t["etiqueta"] for t in (ult or {}).get("trabajos", []) if t.get("id") == i), i)
            else:
                oc.pop(i, None)
        os.makedirs(DATOS, exist_ok=True)
        json.dump(oc, open(TRAB_OCULTOS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        st["resp"] = (None, None, None)
        return dict(ok=True, msg="Oculto: no se ve en «Trabajando ahora» (sigue corriendo)" if acc == "ocultar_trab" else "Se ve otra vez")
    miem = st.get("miembros") or {}
    ids = [i for i in ids if i in miem] if acc != "normal" else ids
    if acc == "normal":
        st["prio"] = None
        return dict(ok=True, msg="Todos los trabajos vuelven a compartir la máquina por igual")
    if not ids:
        return dict(ok=False, msg="Ese trabajo ya terminó")
    if acc == "prioridad":
        st["prio"] = set(ids)
        snap = (st.get("prev") or (0, {}))[1]
        try:
            _control(st, snap)
        except Exception:                                # noqa: BLE001
            pass
        return dict(ok=True, msg="Prioridad puesta: ese trabajo va primero y los demás de la fábrica esperan detrás")
    if acc in ("pausar", "seguir") and psutil:
        snap = (st.get("prev") or (0, {}))[1]
        pz = st.get("pausados")
        if pz is None:
            pz = st["pausados"] = _pausados()
        n = 0
        for jid in ids:
            ps = pz.get(jid) if acc == "seguir" else [[p, snap[p][4]] for p in miem[jid] if p in snap]
            for pid, crea in ps or ():
                if pid not in snap or snap[pid][4] != crea:
                    continue
                try:
                    pr = psutil.Process(pid)
                    pr.suspend() if acc == "pausar" else pr.resume()
                    n += 1
                except Exception:                        # noqa: BLE001
                    pass
            if acc == "pausar":
                pz[jid] = ps
            else:
                pz.pop(jid, None)
        _guardar_pausados(pz)
        return dict(ok=n > 0, msg=(f"En pausa ({n} procesos): no gasta CPU ni GPU, pero sigue ocupando RAM y VRAM" if acc == "pausar"
                                   else f"Sigue trabajando ({n} procesos)") if n else "No se pudo (¿ya terminó?)")
    return dict(ok=False, msg="Acción desconocida")


def post(h, ruta, d):
    if ruta == "/api/v2/maquina/ocultar":                # ocultar / mostrar sesiones en el panel (4-dic-2026)
        ids = d.get("ids") or []
        r = ocultar(str(d.get("accion", "")), [str(x) for x in (ids if isinstance(ids, list) else [ids])][:200])
        return h._enviar(200, json.dumps(r, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")
    if ruta == "/api/v2/maquina/visual":                 # «✨ Visual»: generar con Claude (4-dic-2026)
        r = visual_generar(bool(d.get("todas")), bool(d.get("auto")))
        return h._enviar(200, json.dumps(r, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")
    if ruta == "/api/v2/maquina/accion":
        ids = d.get("ids") or []
        r = accion(str(d.get("accion", "")), [str(x) for x in (ids if isinstance(ids, list) else [ids])][:30])
        return h._enviar(200, json.dumps(r, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")
    return h._enviar(404, b"", "text/plain")


def _estado_turnos():
    """{pid: estado} de los turnos que anotan su estado (turno.py desde el 3-dic-2026)."""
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
            pass
    return out


# ======================================================================== una lectura (la hace el hilo de fondo)
def _paso():
    st = _st()
    if not st["cerrojo"].acquire(blocking=False):
        return
    try:
        _paso_dentro(st)
    finally:
        st["cerrojo"].release()


def _paso_dentro(st):
    ahora = time.time()
    v2 = P._v2()
    snap = v2._instantanea()                             # {pid: (ppid, nombre, memoria, cpu_100ns, creado_100ns)}
    prev, st["prev"] = st["prev"], (ahora, snap)
    dt = ahora - prev[0] if prev else 0.0
    ncpu = os.cpu_count() or 1
    nombres = _videos(st)

    def cpu_de(pid):
        q = prev[1].get(pid) if prev and dt > 0.3 else None
        s = snap[pid]
        return max(0.0, (s[3] - q[3]) / 1e7 / dt / ncpu * 100) if q and q[4] == s[4] else 0.0

    base = {pid: (s[1].lower()[:-4] if s[1].lower().endswith(".exe") else s[1].lower()) for pid, s in snap.items()}

    def padre(pid):
        pp = snap[pid][0]
        q = snap.get(pp)
        return pp if q is not None and pp != pid and q[4] <= snap[pid][4] else None   # pid reutilizado: no es su padre

    hijos = collections.defaultdict(list)
    for pid in snap:
        pp = padre(pid)
        if pp is not None:
            hijos[pp].append(pid)
    es_fab = {pid for pid in snap if base[pid] in FABRICA and pid > 4}
    raices = [pid for pid in es_fab if padre(pid) not in es_fab]
    son_raiz = set(raices)
    gpu, pmon = _nvidia(st, ahora)
    cpu_tot, nucleos = _cpu_maquina(st)

    def miembros(r):
        out, pila = [], [r]
        while pila:
            x = pila.pop()
            out.append(x)
            pila.extend(h for h in hijos.get(x, ()) if h not in son_raiz)
        return out

    def abuelo_fab(r):                                   # el proceso de la fábrica más cercano por encima (turno.py → cmd → fab.py)
        x, n = padre(r), 0
        while x is not None and n < 8:
            if x in es_fab:
                return x
            x, n = padre(x), n + 1
        return None

    lock_txt = _leer(LOCK_VOZ, 200)
    tturnos = _estado_turnos()
    crea_s = lambda pid: (snap[pid][4] - EPOCA_NT) / 1e7    # noqa: E731
    cubiertos = set()
    trabajos, servicios, turnos, esperas = [], [], [], []
    miem = {}
    for r in raices:
        ms = miembros(r)
        cubiertos.update(ms)
        cmd_r = " ".join(_cmd(st, r, snap[r][4]))
        hf = [m for m in ms if m != r and m in es_fab]
        textos_h = [(m, " ".join(_cmd(st, m, snap[m][4]))) for m in hf]
        texto_h = " ".join(t for _, t in textos_h)
        cpu = sum(cpu_de(m) for m in ms)
        ram = sum(snap[m][2] for m in ms) / 1048576
        g = sum(pmon.get(m, 0.0) for m in ms)
        jid = f"{r}-{snap[r][4]}"
        texto = cmd_r + " " + texto_h
        video = _video_de(texto, nombres) or _video_de(_cwd(st, r, snap[r][4]), nombres)
        base_j = dict(id=jid, pid=r, desde=crea_s(r), cpu=round(cpu, 1), ram=round(ram), gpu=round(min(100.0, g), 1),
                      video=video, abuelo=abuelo_fab(r), _texto=texto, _cmd=cmd_r, n_proc=len(ms))
        if re.search(r"turno\.py", cmd_r):
            cmdl = _cmd(st, r, snap[r][4])
            i = next((k for k, x in enumerate(cmdl) if x.lower().endswith("turno.py")), None)
            args = cmdl[i + 1:] if i is not None else []
            yo = ""
            if args[:1] == ["--yo"] and len(args) > 1:
                yo, args = args[1], args[2:]
            turnos.append(dict(base_j, yo=yo, comandos=args, archivo=tturnos.get(r)))
            continue
        serv = _servicio(cmd_r) if base[r] != "blender" else None
        # 12-dic-2026: la grabadora del curso cuelga de un receptor.py del scratchpad (raíz = «Ayudante») y su ffmpeg pesado la
        # volvía «Codificación +27 h»: si un hijo es un servicio conocido más concreto, manda ese.
        if serv in (None, "Ayudante de una sesión de Claude") and base[r] != "blender":
            s_h = _servicio(texto_h)
            if s_h in ("Grabadora del curso (pantalla)", "Vigía del celular", "Envío por lotes (CNB)"):
                serv = s_h
        tipo = _clasificar(texto_h, cmd_r)
        # Un ayudante de una sesión de Claude (script del scratchpad) que de verdad trabaja ES un trabajo (4-dic-2026: el OCR
        # del MASTER de otra sesión, con 4 hijos de multiprocessing, se comía la CPU y la vista decía «nada trabajando»).
        # Una vez pesado se queda como trabajo hasta que acabe, sin parpadear.
        if serv == "Ayudante de una sesión de Claude" and (cpu >= 10 or g >= 10 or jid in st["otros_fijos"]):
            st["otros_fijos"].add(jid)
            serv = None
        if serv and not (tipo and video):
            servicios.append(dict(base_j, nombre=serv))
            continue
        m = re.search(r"fab\.py\s+([\w\-]+)\s+(voz|seleccionar)\b", cmd_r)
        if m and m.group(1) in nombres and not re.search(r"-m\s+tts_", texto_h) and lock_txt and \
                lock_txt != f"{m.group(1)} {m.group(2)}" and ahora - crea_s(r) > 3 and cpu < 5:
            esperas.append(dict(base_j, tipo="seleccion" if m.group(2) == "seleccionar" else "voz", quien=lock_txt))
            continue
        if not tipo:
            if jid not in st["otros_fijos"] and cpu < 3 and g < 3:       # vigila o espera: no es un trabajo
                servicios.append(dict(base_j, nombre=_script(cmd_r) or base[r]))
                continue
            st["otros_fijos"].add(jid)                   # trabajó alguna vez: se queda como trabajo (sin parpadeo)
            tipo = "otro"
        ini = crea_s(r)
        rx = next((x for k, _, _, x in _TIPOS_RX if k == tipo), None)
        if rx is not None:                               # la etapa la da un hijo (`-m tts_select`…): su arranque es el de esta
            ts = [crea_s(mm) for mm, t in textos_h if rx.search(t)]    # etapa; lo de antes fue espera (candado, carga)
            if ts:
                ini = min(ts)
        etiqueta = ETIQUETA.get(tipo, "Proceso")
        if tipo == "otro":
            etiqueta = _script(cmd_r) or base[r]
        sub = _sub(texto, tipo)
        if re.search(r"fab\.py\s+\S+\s+todo\b", cmd_r):
            sub = ("dentro de «todo»" + (" · " + sub if sub else ""))
        trabajos.append(dict(base_j, tipo=tipo, etiqueta=etiqueta, icono=ICONO.get(tipo, "⚙️"), sub=sub, ini=ini,
                             parcial=bool(_PARCIAL.search(texto))))
        miem[jid] = ms
    st["miembros"] = miem
    fab_set = set(cubiertos)
    try:                                                 # sesiones de Claude: sus procesos salen de «Otros programas»
        sesiones = _sesiones(st, snap, base, hijos, padre, cpu_de, son_raiz, cubiertos,
                             (("trabajo", trabajos), ("turno", turnos), ("servicio", servicios), ("espera", esperas)))
    except Exception as e:                               # noqa: BLE001
        sesiones, st["error_cl"] = [], f"{type(e).__name__}: {e}"
    # el resto del equipo, agrupado por programa
    otros = {}
    for pid, s in snap.items():
        if pid in cubiertos or pid <= 4 or base[pid] in NO_OTROS:
            continue
        o = otros.setdefault(base[pid], dict(nombre=base[pid], n=0, cpu=0.0, ram=0.0, gpu=0.0))
        o["n"] += 1
        o["cpu"] += cpu_de(pid)
        o["ram"] += s[2] / 1048576
        o["gpu"] += pmon.get(pid, 0.0)
    otros = sorted(otros.values(), key=lambda o: -(o["cpu"] * 40 + o["ram"] / 50 + o["gpu"] * 40))[:14]
    try:
        procesos = _procesos(st, snap, base, cpu_de, pmon, fab_set, cubiertos - fab_set,
                             (("trabajo", trabajos), ("turno", turnos), ("servicio", servicios), ("espera", esperas)), sesiones, cpu_tot)
    except Exception as e:                               # noqa: BLE001
        procesos, st["error_proc"] = [], f"{type(e).__name__}: {e}"
    try:
        _control(st, snap)
    except Exception as e:                               # noqa: BLE001
        st["error_ctl"] = f"{type(e).__name__}: {e}"
    for o in otros:
        o.update(cpu=round(o["cpu"], 1), ram=round(o["ram"]), gpu=round(o["gpu"], 1))
    vivos_ids = {(pid, snap[pid][4]) for pid in snap}
    st["cmd"] = {k: v for k, v in st["cmd"].items() if k in vivos_ids}
    st["cwd"] = {k: v for k, v in st.get("cwd", {}).items() if k in vivos_ids}
    st["otros_fijos"] = {j for j in st["otros_fijos"] if any(j == t["id"] for t in trabajos)}
    _limpiar_cola(tturnos, snap)
    # máquina
    if ahora - st["discos"][0] > 30:
        try:
            st["discos"] = (ahora, v2._discos())
        except Exception:                                # noqa: BLE001
            pass
    try:
        act = v2._vivo().tasas_discos(st)
    except Exception:                                    # noqa: BLE001
        act = {}
    discos = [dict(d, **(act.get(d["unidad"]) or {})) for d in st["discos"][1]]
    ram = None
    if psutil:
        vm = psutil.virtual_memory()
        ram = dict(usado_gb=round((vm.total - vm.available) / 1e9, 1), total_gb=round(vm.total / 1e9, 1), pct=vm.percent)
    red = _red(st, ahora)
    vram = round(100 * gpu["mem"] / gpu["mem_total"], 1) if gpu and gpu.get("mem") and gpu.get("mem_total") else None
    st["serie"].append([round(ahora, 1), cpu_tot, gpu.get("uso") if gpu else None, ram["pct"] if ram else None, vram])
    _minuto(st, ahora, cpu_tot, gpu, ram, vram, red)
    _registrar(st, trabajos, esperas, turnos, ahora)
    st["ultimo"] = dict(t=ahora, ncpu=ncpu, cpu=dict(uso=cpu_tot, nucleos=nucleos), ram=ram, gpu=gpu, vram_pct=vram, discos=discos,
                        red=red, trabajos=trabajos, servicios=servicios, otros=otros, turnos=turnos, esperas=esperas, lock=lock_txt,
                        sesiones=sesiones, procesos=procesos, cpu_modo=st.get("cpu_modo"))
    st["error"] = None


def _limpiar_cola(tturnos, snap):
    """Borra el estado de turnos que ya no corren (cerrados a la fuerza)."""
    for pid in tturnos:
        if pid not in snap:
            try:
                ruta = os.path.join(COLA, f"turno_{pid}.json")
                if time.time() - os.path.getmtime(ruta) > 60:
                    os.remove(ruta)
            except OSError:
                pass


# ======================================================================== historial
def _hist(st):
    if st["hist"] is None:
        h = []
        try:
            with open(HISTORIAL, encoding="utf-8") as f:
                for linea in f:
                    try:
                        h.append(json.loads(linea))
                    except ValueError:
                        pass
        except OSError:
            pass
        st["hist"] = h[-6000:]
    return st["hist"]


def _proyectos_ultimos():
    try:
        v = (P._est or {}).get("v") or {}
        return {p["nombre"]: p for p in v.get("proyectos") or []}
    except Exception:                                    # noqa: BLE001
        return {}


def _proyectos_sin_esperar(st):
    """El último estado de los proyectos que ya tenga el panel, SIN esperarlo: con la CPU al 100 % el escaneo completo
    (`P.estado()`) tarda ~45 s y la Máquina debe contestar al instante. Si está viejo (> 20 s), pide otro en segundo
    plano (uno a la vez); la pestaña Proyectos, si está abierta, ya lo refresca sola."""
    try:
        viejo = time.time() - float((P._est or {}).get("t") or 0) > 20
    except Exception:                                    # noqa: BLE001
        viejo = True
    h = st.get("hilo_est")
    if viejo and not (h and h.is_alive()):
        def _pedir():
            try:
                P.estado_cache(20.0)
            except Exception:                            # noqa: BLE001
                pass
        st["hilo_est"] = threading.Thread(target=_pedir, daemon=True, name="maquina-estado")
        st["hilo_est"].start()
    return _proyectos_ultimos()


def _escala(video, proyectos):
    p = proyectos.get(video) if video else None
    try:
        d = float((p or {}).get("duracion") or 0)
    except (TypeError, ValueError):
        d = 0.0
    return d if d > 5 else None


def _registrar(st, trabajos, esperas, turnos, ahora):
    """Sigue cada trabajo vivo; cuando termina (o cambia de etapa) deja un renglón en el historial."""
    vivos = st["vivos"]
    proys = None
    vistos = set()
    t_turno = {t["pid"]: t for t in turnos}
    for j in trabajos:
        k = j["id"]
        vistos.add(k)
        rec = vivos.get(k)
        if rec and rec["tipo"] != j["tipo"]:
            _cerrar(st, rec, ahora)
            rec = None
        if not rec:
            if proys is None:
                proys = _proyectos_ultimos()
            espera = None
            tt = t_turno.get(j.get("abuelo"))
            if tt and isinstance(tt.get("archivo"), dict) and tt["archivo"].get("estado") == "corriendo":
                espera = tt["archivo"].get("espero_s")
            if espera is None and j["ini"] - j["desde"] > 5:
                espera = round(j["ini"] - j["desde"], 1)
            rec = vivos[k] = dict(id=k, tipo=j["tipo"], etiqueta=j["etiqueta"], icono=j["icono"], video=j["video"], sub=j["sub"],
                                  parcial=j["parcial"], ini=j["ini"] if j["ini"] >= j["desde"] else j["desde"], n=0, cpu=0.0,
                                  gpu=0.0, ram=0, escala=_escala(j["video"], proys), espera=espera,
                                  son=ahora - (j["ini"] if j["ini"] >= j["desde"] else j["desde"]) > 30)   # ya corría (panel recién abierto): sin sonido
        rec.update(n=rec["n"] + 1, cpu=rec["cpu"] + j["cpu"], gpu=rec["gpu"] + j["gpu"], ram=max(rec["ram"], j["ram"]), visto=ahora,
                   etiqueta=j["etiqueta"], sub=j["sub"])
        if not rec.get("son") and ahora - rec["ini"] >= 4:              # suena al cumplir 4 s (los de un instante, no)
            rec["son"] = True
            ya = sum(1 for x in vivos.values() if x.get("son") and x is not rec)
            _sonar("inicio_gpu" if j["tipo"] in GPU_TIPOS or j["gpu"] >= 12 else "inicio_cpu", ya)
    for k in [k for k in vivos if k not in vistos]:
        rec = vivos.pop(k)
        fin = ahora if ahora - rec.get("visto", ahora) < 7 else rec["visto"]
        _cerrar(st, rec, fin)
        if rec.get("son") and fin - rec["ini"] >= MIN_REGISTRO:
            quedan = sum(1 for x in vivos.values() if x.get("son"))
            if not quedan and not turnos and not esperas:
                _sonar("todo_listo")
            else:
                _sonar("fin_gpu" if rec["tipo"] in GPU_TIPOS or rec["gpu"] / max(1, rec["n"]) >= 12 else "fin_cpu", quedan)


def _sonar(nombre, nivel=0):
    """Sonido por las bocinas de la PC (nucleo/maquina_sonidos.py), si están prendidos en la vista."""
    try:
        import importlib
        import maquina_sonidos as MS
        mt = os.path.getmtime(MS.__file__)
        if P.__dict__.get("_MAQ_SON_MT") != mt:          # nuevo o editado: la versión vigente y un reproductor nuevo
            MS = importlib.reload(MS)
            P.__dict__.pop("_MAQ_SON", None)
        P.__dict__["_MAQ_SON_MT"] = mt
        if not MS.ajustes().get("on", True):
            return
        rp = P.__dict__.get("_MAQ_SON")
        if rp is None or not rp.hilo.is_alive():
            rp = P.__dict__["_MAQ_SON"] = MS.Reproductor()
        rp.tocar(nombre, nivel)
    except Exception:                                    # noqa: BLE001  (sin numpy/bocinas: en silencio)
        pass


def _sonidos_on():
    try:
        import maquina_sonidos as MS
        return bool(MS.ajustes().get("on", True))
    except Exception:                                    # noqa: BLE001
        return False


def _cerrar(st, rec, fin):
    dur = fin - rec["ini"]
    if dur < MIN_REGISTRO:
        return
    r = dict(tipo=rec["tipo"], etiqueta=rec["etiqueta"], icono=rec["icono"], video=rec["video"], sub=rec.get("sub") or "",
             parcial=rec["parcial"], ini=round(rec["ini"], 1), fin=round(fin, 1), dur=round(dur, 1),
             cpu=round(rec["cpu"] / max(1, rec["n"]), 1), gpu=round(rec["gpu"] / max(1, rec["n"]), 1), ram=rec["ram"],
             escala=rec.get("escala"), espera=rec.get("espera"))
    _hist(st).append(r)
    st["recientes"].append(r)
    try:
        os.makedirs(DATOS, exist_ok=True)
        with open(HISTORIAL, "a", encoding="utf-8") as f:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    except OSError:
        pass


def _minuto(st, ahora, cpu, gpu, ram, vram, red):
    """Promedio por minuto a uso_AAAA-MM-DD.jsonl (para la curva de la línea de tiempo)."""
    m = int(ahora // 60)
    acc = st["minuto"]
    if acc and acc["m"] != m and acc["n"]:
        n = acc["n"]
        linea = dict(t=acc["m"] * 60, cpu=round(acc["cpu"] / n, 1), gpu=round(acc["gpu"] / n, 1), ram=round(acc["ram"] / n, 1),
                     vram=round(acc["vram"] / n, 1), red=round(acc["red"] / n, 2), temp=acc["temp"])
        try:
            os.makedirs(DATOS, exist_ok=True)
            with open(os.path.join(DATOS, time.strftime("uso_%Y-%m-%d.jsonl", time.localtime(acc["m"] * 60))), "a", encoding="utf-8") as f:
                f.write(json.dumps(linea) + "\n")
        except OSError:
            pass
        acc = None
    if not acc or acc["m"] != m:
        acc = st["minuto"] = dict(m=m, n=0, cpu=0.0, gpu=0.0, ram=0.0, vram=0.0, red=0.0, temp=None)
    acc["n"] += 1
    acc["cpu"] += cpu or 0
    acc["gpu"] += (gpu or {}).get("uso") or 0
    acc["ram"] += (ram or {}).get("pct") or 0
    acc["vram"] += vram or 0
    acc["red"] += ((red or {}).get("baja") or 0) + ((red or {}).get("sube") or 0)
    acc["temp"] = max(acc["temp"] or 0, (gpu or {}).get("temp") or 0) or None


def _uso_reciente(desde):
    out = []
    for d in sorted({time.strftime("%Y-%m-%d", time.localtime(desde)), time.strftime("%Y-%m-%d")}):
        try:
            with open(os.path.join(DATOS, f"uso_{d}.jsonl"), encoding="utf-8") as f:
                for linea in f:
                    try:
                        x = json.loads(linea)
                    except ValueError:
                        continue
                    if x.get("t", 0) >= desde:
                        out.append([x["t"], x.get("cpu"), x.get("gpu"), x.get("ram"), x.get("red")])
        except OSError:
            pass
    return out


# ======================================================================== estimaciones
def _clave(tipo, parcial):
    return tipo + ("·parcial" if parcial else "")


def estimar(st, tipo, parcial, escala):
    """(segundos, fuente, n): mediana de lo medido (por segundo de video si se puede) o «a ojo»."""
    recs = [r for r in _hist(st)[-3000:] if _clave(r["tipo"], r.get("parcial")) == _clave(tipo, parcial) and r["dur"] >= MIN_REGISTRO][-20:]
    if not recs and parcial:
        recs = [r for r in _hist(st)[-3000:] if r["tipo"] == tipo and r["dur"] >= MIN_REGISTRO][-20:]
    if recs:
        con = [r for r in recs if r.get("escala")]
        if escala and tipo in POR_DURACION and not parcial and len(con) >= 2:
            return statistics.median(r["dur"] / r["escala"] for r in con) * escala, "historial", len(con)
        return statistics.median(r["dur"] for r in recs), "historial", len(recs)
    return float(DEFECTO.get(tipo, 300)), "a_ojo", 0


def _avance(st, j, p, ahora):
    """Avance y hora de término de un trabajo vivo: medido por el panel si lo hay, si no por el historial."""
    out = dict(progreso=None, eta_fin=None, fuente=None, n=0, detalle="", excedido=None, tipico=None)
    if p:
        r, vv = p.get("render"), p.get("voz_vivo")
        if j["tipo"] in ("render", "montaje", "final") and isinstance(r, dict) and r.get("total"):
            fin = (r.get("vivo") or {}).get("eta_fin")
            out.update(progreso=min(1.0, r["hechos"] / r["total"]), eta_fin=fin, fuente="medido",
                       detalle=f"{r['hechos']}/{r['total']} segmentos" + (f" · {len(r.get('vuelo') or [])} dibujándose" if r.get("vuelo") else ""))
        elif j["tipo"] in ("voz", "seleccion") and isinstance(vv, dict) and vv.get("total"):
            out.update(progreso=min(1.0, vv["hechos"] / vv["total"]), eta_fin=vv.get("eta_fin"), fuente="medido",
                       detalle=_tapar(f"{vv['hechos']}/{vv['total']} {vv.get('unidad') or ''} · {vv.get('ahora') or ''}").strip(" ·"))
        else:
            et = (p.get("etapas") or {}).get(p.get("etapa_actual") or "")
            if et and et.get("estado") == "en_curso" and et.get("detalle"):
                out["detalle"] = _tapar(et["detalle"])[:120]
    est, fuente, n = estimar(st, j["tipo"], j.get("parcial"), _escala(j.get("video"), {j.get("video"): p} if p else {}))
    out["tipico"] = round(est)
    lleva = ahora - j["ini"]
    if out["eta_fin"] is None:
        out.update(fuente=out["fuente"] or fuente, n=n)
        if out["progreso"] is None:
            out["progreso"] = min(0.97, lleva / est) if est > 0 else None
            out["estimado"] = True
        if lleva < est:
            out["eta_fin"] = j["ini"] + est
        else:
            out["excedido"] = round(lleva - est)
    return out


def _fin_probable(j, ahora):
    """Para la cola: cuándo se libera lo que ocupa este trabajo (si ya pasó de lo normal, un poco más)."""
    if j.get("eta_fin"):
        return max(ahora, j["eta_fin"])
    return ahora + max(60.0, 0.15 * (j.get("tipico") or 300))


def _norm(s):
    toks = [t for t in re.split(r"[\s\"']+", s or "") if t]
    toks = [t.replace("\\", "/").lower() for t in toks if not re.search(r"(^|[\\/])pythonw?(\.exe)?$", t, re.I)]
    return " ".join(toks)


def _patron_turno():
    try:
        with open(TURNO_PY, encoding="utf-8") as f:
            m = re.search(r'PATRON = re\.compile\((r".*?")\s*\n\s*(r".*?"), re\.I\)', f.read(), re.S)
        if m:
            return re.compile(eval(m.group(1)) + eval(m.group(2)), re.I)    # noqa: S307  (dos literales r"" de nuestro archivo)
    except Exception:                                    # noqa: BLE001
        pass
    return re.compile(r"atlas3d[\\/]render\.py|fab\.py\s+\S+\s+(video|final|voz|todo|seleccionar)\b|tts_select|whisper", re.I)


def _cola(st, u, vivos_pub, proyectos, ahora):
    """Simula la cola: qué espera, a quién, cuándo empieza y termina cada cosa."""
    patron = _patron_turno()
    nombres = _videos(st)
    jpid = {}
    for j in u["trabajos"]:
        jpid.setdefault(j.get("abuelo"), []).append(j)
    pub = {j["id"]: j for j in vivos_pub}
    # lo que ocupa la GPU ahora (regla de turno.py) y hasta cuándo
    ocupan = [(j, _fin_probable(pub[j["id"]], ahora)) for j in u["trabajos"] if patron.search(j["_texto"]) and j["id"] in pub]
    pendientes = []                                      # (listo_desde, orden de llegada, espera desde, turno, índice)
    vista = st["cola_vista"]
    pids_turno = {t["pid"] for t in u["turnos"]}
    voz_en_turno = {e["abuelo"] for e in u["esperas"] if e.get("abuelo") in pids_turno}
    for t in u["turnos"]:
        cmds = t["comandos"]
        if not cmds:
            continue
        a = t.get("archivo") if isinstance(t.get("archivo"), dict) else None
        corriendo = None                                 # (índice, trabajo) del comando que ya corre
        for j in jpid.get(t["pid"], []):
            nj = _norm(j["_cmd"])
            for i, c in enumerate(cmds):
                if _norm(c) and (_norm(c) in nj or nj.endswith(_norm(c))):
                    corriendo = (i, j)
        ref = st["turnos"].setdefault(t["id"], dict(i=-1))
        if corriendo:
            idx, estado = corriendo[0], "corriendo"
            ref["i"] = idx
        elif a and isinstance(a.get("actual"), int):     # lo anotó turno.py; si lo lanzó y no se ve, espera (candado, arranque)
            idx, estado = a["actual"], "esperando"
        else:                                            # turno sin estado (anterior al 3-dic): el siguiente al último visto
            idx, estado = ref["i"] + 1, "esperando"
        if idx >= len(cmds):
            continue
        t["_corre"] = corriendo[1]["id"] if corriendo else None
        t["_voz"] = t["pid"] in voz_en_turno
        llegada = (a or {}).get("inicio") or t["desde"]  # orden de llegada del turno (turno.py, 3-dic-2026)
        if estado == "corriendo":
            if idx + 1 < len(cmds):                      # sus siguientes conservan el lugar del turno en la fila
                pendientes.append((_fin_probable(pub.get(corriendo[1]["id"], {}), ahora), llegada, None, t, idx + 1))
        else:
            desde_esp = (a or {}).get("desde_espera") or vista.setdefault(f"{t['id']}:{idx}", ahora)
            pendientes.append((ahora, llegada, desde_esp, t, idx))
    for e in u["esperas"]:                               # `fab.py <v> voz|seleccionar` esperando el candado de voz
        if e.get("abuelo") in pids_turno:                # ya lo cuenta su turno
            continue
        pendientes.append((ahora, e["desde"], e["desde"], dict(id=e["id"], pid=e["pid"], yo=e["video"] or "", desde=e["desde"],
                                                              comandos=[e["_cmd"]], _voz=True), 0))

    def bloqueo(t, listo):
        """Lo que ocupa la GPU (corriendo o ya puesto antes en la simulación) sin ser «lo suyo» (--yo): (hasta, quién)."""
        yo = t.get("yo") or ""
        bloq_fin, bloq = listo, None
        for j, fin in ocupan:
            if yo and yo in j["_texto"]:
                continue
            if fin > bloq_fin:
                bloq_fin, bloq = fin, j
        return bloq_fin, bloq

    items = []
    while pendientes:
        # regla de turno.py: arranca el que llegó primero entre los que ya esperan cuando la GPU se libera para alguien
        pronto = min(bloqueo(x[3], x[0])[0] for x in pendientes)
        k = min((n for n, x in enumerate(pendientes) if x[0] <= pronto), key=lambda n: (pendientes[n][1], pendientes[n][2] or 0))
        listo, _llegada, ordt, t, i = pendientes.pop(k)
        cmd = t["comandos"][i]
        texto = cmd
        tipo = _clasificar("", texto) or "otro"
        video = _video_de(texto, nombres) or (t.get("yo") or None)
        p = proyectos.get(video)
        parcial = bool(_PARCIAL.search(texto))
        dur, fuente, n = estimar(st, tipo, parcial, _escala(video, proyectos))
        usa_gpu = bool(patron.search(texto))
        bloq_fin, bloq = bloqueo(t, listo)
        ini = max(listo, bloq_fin)
        fin = ini + dur
        etiqueta = ETIQUETA.get(tipo, _script(texto) or "Comando")
        if tipo == "otro":
            etiqueta = _script(texto) or "Comando"
        motivo = "candado de voz" if (t.get("_voz") and listo <= ahora) else ("turno de GPU" if listo <= ahora else "después del anterior")
        it = dict(id=f"{t['id']}:{i}", tipo=tipo, etiqueta=etiqueta, icono=ICONO.get(tipo, "⚙️"), video=video,
                  titulo_video=(p or {}).get("titulo"), canal=(p or {}).get("canal"), canal_nombre=(p or {}).get("canal_nombre"),
                  sub=_tapar(_sub(texto, tipo)), gpu=usa_gpu, ini=round(ini), fin=round(fin), dur=round(dur), fuente=fuente, n=n,
                  espera_desde=round(ordt) if ordt else None, motivo=motivo,
                  espera_a=(_pub_bloq(bloq) if bloq else None), paso=f"{i + 1} de {len(t['comandos'])}" if len(t["comandos"]) > 1 else "")
        items.append(it)
        if usa_gpu:
            ocupan.append((dict(_texto=texto, etiqueta=etiqueta, video=video, icono=it["icono"], tipo=tipo, id=it["id"]), fin))
        if i + 1 < len(t["comandos"]):
            pendientes.append((fin, _llegada, None, t, i + 1))
    viejos = [k for k in vista if ahora - vista[k] > 86400]
    for k in viejos:
        vista.pop(k, None)
    return items


def _pub_bloq(j):
    return dict(etiqueta=j.get("etiqueta"), video=j.get("video"), icono=j.get("icono"), tipo=j.get("tipo"), id=j.get("id"))


# ======================================================================== la respuesta
def _publico(j, p, av):
    return dict(id=j["id"], tipo=j["tipo"], etiqueta=_tapar(j["etiqueta"]), icono=j["icono"], sub=_tapar(j.get("sub") or ""),
                video=j["video"], titulo_video=(p or {}).get("titulo"), canal=(p or {}).get("canal"),
                canal_nombre=(p or {}).get("canal_nombre"), cpu=j["cpu"], gpu=j["gpu"], ram=j["ram"], n_proc=j["n_proc"],
                desde=round(j["desde"]), ini=round(j["ini"]), recurso="gpu" if (j["gpu"] >= 12 or j["tipo"] in GPU_TIPOS) else
                ("red" if j["tipo"] in RED_TIPOS else "cpu"), ids=[j["id"]], prio=j["id"] in (_st().get("prio") or ()),
                pausado=j["id"] in (_st().get("pausados") or {}), **av)


def _agrupar(trabajos):
    """Los trabajos menudos del mismo tipo y video (10 yt-dlp de una sesión) van en una tarjeta con su suma."""
    grupos, out = {}, []
    for t in trabajos:
        if t["tipo"] not in AGRUPAR or t.get("en_turno"):
            out.append(dict(t, miembros=1))
            continue
        k = (t["tipo"], t["video"], t["etiqueta"])
        g = grupos.get(k)
        if not g:
            g = grupos[k] = dict(t, id="g-" + re.sub(r"[^\w-]", "", f"{t['tipo']}-{t['video'] or 'x'}-{t['etiqueta']}")[:60], miembros=1,
                                 _prog=[t["progreso"] or 0])
            out.append(g)
            continue
        g["miembros"] += 1
        g["ids"] = g["ids"] + t["ids"]
        g["prio"], g["pausado"] = g["prio"] or t["prio"], g["pausado"] or t["pausado"]
        g["_prog"].append(t["progreso"] or 0)
        for c in ("cpu", "gpu"):
            g[c] = round(g[c] + t[c], 1)
        g["ram"] += t["ram"]
        g["n_proc"] += t["n_proc"]
        g["ini"], g["desde"] = min(g["ini"], t["ini"]), min(g["desde"], t["desde"])
        if (t.get("eta_fin") or 0) > (g.get("eta_fin") or 0):
            g["eta_fin"] = t["eta_fin"]
        g["excedido"] = max(g.get("excedido") or 0, t.get("excedido") or 0) or None
    for g in grupos.values():
        pr = g.pop("_prog")
        g["progreso"] = sum(pr) / len(pr)
        if g["miembros"] > 1:
            g["sub"] = (f"{g['miembros']} a la vez" + (" · " + g["sub"] if g.get("sub") else ""))
    return out


def _resumen_hist(st, ahora):
    h = _hist(st)
    hoy0 = time.mktime(time.localtime(ahora)[:3] + (0, 0, 0, 0, 0, -1))
    sem = ahora - 7 * 86400
    por = {}
    for r in h:
        if r["fin"] < ahora - 30 * 86400:
            continue
        d = por.setdefault(r["tipo"], dict(tipo=r["tipo"], etiqueta=ETIQUETA.get(r["tipo"], r.get("etiqueta") or r["tipo"]),
                                           icono=ICONO.get(r["tipo"], r.get("icono") or "⚙️"), durs=[], total_7d=0.0, total_hoy=0.0,
                                           n_hoy=0, esperas=[], ultimo=0))
        d["durs"].append(r["dur"])
        if r["fin"] >= sem:
            d["total_7d"] += r["dur"]
        if r["fin"] >= hoy0:
            d["total_hoy"] += r["dur"]
            d["n_hoy"] += 1
        if r.get("espera"):
            d["esperas"].append(r["espera"])
        d["ultimo"] = max(d["ultimo"], r["fin"])
    tipos = []
    for d in por.values():
        durs = d.pop("durs")
        esp = d.pop("esperas")
        d.update(n=len(durs), mediana=round(statistics.median(durs)), media=round(sum(durs) / len(durs)), maximo=round(max(durs)),
                 espera_media=round(sum(esp) / len(esp)) if esp else None, total_7d=round(d["total_7d"]), total_hoy=round(d["total_hoy"]))
        tipos.append(d)
    tipos.sort(key=lambda d: -d["total_7d"])
    lista = [dict(r, etiqueta=_tapar(r.get("etiqueta") or ""), sub=_tapar(r.get("sub") or "")) for r in h if r["fin"] >= ahora - 26 * 3600]
    lista.sort(key=lambda r: r["fin"])
    return dict(tipos=tipos, lista=lista[-400:], n_total=len(h))


def datos(desde=0.0, hist=False, mini=False):
    st = _st()
    st["pedido"] = time.time()
    asegurar_hilo()
    u = st.get("ultimo")
    if not u:
        return dict(cargando=True, error=st.get("error"))
    ahora = time.time()
    clave = (round(u["t"], 1), round(desde), hist, mini)
    if st["resp"][1] is not None and st["resp"][0] == clave:
        return st["resp"][2]
    proyectos = _proyectos_sin_esperar(st)
    trabajos = []
    for j in u["trabajos"]:
        p = proyectos.get(j["video"])
        trabajos.append(_publico(j, p, _avance(st, j, p, ahora)))
    try:
        cola = _cola(st, u, trabajos, proyectos, ahora)
    except Exception as e:                               # noqa: BLE001  (una cola mal leída no tumba la vista)
        cola, st["error"] = [], f"cola: {type(e).__name__}: {e}"
    for t in trabajos:                                   # el turno al que pertenece (para dibujar la fila)
        t["en_turno"] = any(tt.get("_corre") == t["id"] for tt in u["turnos"])
    trabajos = _agrupar(trabajos)
    trabajos.sort(key=lambda t: (-(t["gpu"] + t["cpu"]), t["ini"]))
    _oc = _trab_ocultos()
    trab_ocultos = [dict(id=t["id"], etiqueta=t["etiqueta"], video=t.get("video")) for t in trabajos if t["id"] in _oc]
    trabajos = [t for t in trabajos if t["id"] not in _oc]
    fin_todo = max([c["fin"] for c in cola] + [t["eta_fin"] or 0 for t in trabajos] + [0]) or None
    serie = [x for x in st["serie"] if x[0] > desde][-900:]
    d = dict(t=u["t"], ahora=ahora, ncpu=u["ncpu"], cpu=u["cpu"], ram=u["ram"], gpu=u["gpu"], vram_pct=u["vram_pct"],
             trabajos=trabajos, trab_ocultos=trab_ocultos, cola=cola, fin_todo=fin_todo, serie=serie, error=st.get("error"),
             recientes=[dict(fin=r["fin"], tipo=r["tipo"]) for r in st["recientes"] if ahora - r["fin"] < 900])
    ss_todas = u.get("sesiones") or []
    ocultas = _ocultas_aplicar(st, ss_todas)
    ss = [x for x in ss_todas if x["id"] not in ocultas]  # la franja de arriba (todas las pestañas) cuenta las que se ven
    d["cl_res"] = dict(n=len(ss), ocultas=len(ocultas), busy=sum(x["estado"] == "busy" for x in ss),
                       preg=sum(1 for x in ss if x["estado"] != "busy" and x.get("recap") and x["recap"][1]
                                and x["recap"][2] >= (x["turno_ini"] or 0) - 5))
    try:
        d["tokens"] = _tk_resumen(ahora)
    except Exception as e:                               # noqa: BLE001
        d["tokens"] = dict(listo=False, err=f"{type(e).__name__}: {e}")   # la vista solo mira «fin» (por el túnel pesa: 3-dic)
    if not mini:
        d.update(discos=u["discos"], red=u["red"],
                 servicios=[dict(nombre=_tapar(s["nombre"]), cpu=s["cpu"], ram=s["ram"], gpu=s["gpu"], desde=round(s["desde"]),
                                 video=s["video"]) for s in sorted(u["servicios"], key=lambda s: -(s["cpu"] * 50 + s["ram"] / 40))],
                 otros=[dict(o, nombre="Claude (la app)" if o["nombre"] == "claude" else _tapar(o["nombre"])) for o in u["otros"]],
                 claude=[dict(s, nombre=_tapar(s["nombre"]), ahora_h=(s["ahora_h"][0], _tapar(s["ahora_h"][1]), s["ahora_h"][2]) if s["ahora_h"] else None,
                              **{k: (_tapar(s[k][0]),) + tuple(s[k][1:]) for k in ("dijo", "penso", "pidio", "recap") if s.get(k)},
                              act=[(a[0], _tapar(a[1]), a[2]) for a in s.get("act") or ()], plan=[[_tapar(p[0]), p[1]] for p in s.get("plan") or []],
                              lanzo=[dict(x, etiqueta=_tapar(x["etiqueta"] or "")) for x in s["lanzo"]], oculta=s["id"] in ocultas)
                         for s in u.get("sesiones") or []],
                 procesos=u.get("procesos") or [], cpu_modo=u.get("cpu_modo"), prio=bool(st.get("prio")), sonidos=_sonidos_on())
    if hist:
        d["historial"] = _resumen_hist(st, ahora)
        d["uso"] = _uso_reciente(ahora - 26 * 3600)
    st["resp"] = (clave, True, d)
    return d


# ======================================================================== hilo de fondo
def _hilo():
    """Mide siempre (2 s si alguien mira, 5 s si no). Siempre corre la versión vigente del módulo."""
    while True:
        st = P.__dict__.get("_MAQ") or {}
        mirando = time.time() - st.get("pedido", 0) < 45
        try:
            P._v2()._maquina()._paso()
        except Exception as e:                           # noqa: BLE001
            st["error"] = f"{type(e).__name__}: {e}"
        time.sleep(2 if mirando else 5)


def asegurar_hilo():
    st = _st()
    if not (st["hilo"] and st["hilo"].is_alive()):
        st["hilo"] = threading.Thread(target=_hilo, daemon=True, name="maquina-monitor")
        st["hilo"].start()
    h = st.get("hilo_tk")
    if not (h and h.is_alive()):
        st["hilo_tk"] = threading.Thread(target=_hilo_tk, daemon=True, name="maquina-tokens")
        st["hilo_tk"].start()


def get(h, ruta, arg):
    if ruta in ("/v2/maquina", "/v2/maquina/"):
        return h._enviar(200, open(HTML, "rb").read(), "text/html; charset=utf-8", cache="no-cache")
    if ruta == "/v2/maquina.js":
        return h._enviar(200, open(JS, "rb").read(), "text/javascript; charset=utf-8", cache="no-cache")
    if ruta == "/api/v2/maquina/visual":
        return h._enviar(200, json.dumps(visual_estado(), ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")
    if ruta == "/api/v2/maquina/sesion":                 # el cajón de una sesión de Claude (4-dic-2026)
        r = sesion_detalle(str(arg("id", "") or ""))
        return h._enviar(200, json.dumps(r, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")
    if ruta == "/api/v2/maquina":
        try:
            desde = float(arg("desde", "0") or 0)
        except ValueError:
            desde = 0.0
        d = datos(desde, arg("hist") == "1", arg("mini") == "1")
        return h._enviar(200, json.dumps(d, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")
    return h._enviar(404, b"", "text/plain")


if __name__ == "__main__":                               # prueba sin panel: dos lecturas y el resumen
    import sys
    sys.path.insert(0, AQUI)
    import panel as _panel
    import panel_v2 as _v2m
    _v2m.P = _panel
    _panel._V2.update(mod=_v2m, t=os.path.getmtime(os.path.join(AQUI, "panel_v2.py")))
    P = _panel
    _v2m._maquina = lambda: sys.modules[__name__]
    _paso()
    time.sleep(2)
    _paso()
    d = datos(hist=True)
    print("CPU", d["cpu"]["uso"], "GPU", (d["gpu"] or {}).get("uso"), "RAM", (d["ram"] or {}).get("pct"))
    for t in d["trabajos"]:
        print("TRABAJA", t["icono"], t["etiqueta"], t["video"], t["cpu"], t["gpu"], t["fuente"], t["progreso"], t["eta_fin"])
    for c in d["cola"]:
        print("COLA", c["icono"], c["etiqueta"], c["video"], time.strftime("%H:%M", time.localtime(c["ini"])),
              time.strftime("%H:%M", time.localtime(c["fin"])), (c["espera_a"] or {}).get("etiqueta"))
    print("SERVICIOS", [s["nombre"] for s in d["servicios"]])
    print("OTROS", [(o["nombre"], o["cpu"], o["ram"]) for o in d["otros"][:6]])
    print("ERROR", d.get("error"))
