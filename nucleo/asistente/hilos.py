"""Hilos del Profeta (2-dic-2026): sesiones de Claude Code EN SEGUNDO PLANO (`claude --bg`) que Edson abre por voz.

Cada hilo es una sesión real de Claude Code en C:\\FabricaAnimaciones (lee CLAUDE.md y la memoria como cualquier otra),
en modo automático (el clasificador aprueba lo seguro y frena lo peligroso). Edson la puede abrir y dirigir cuando quiera:

    claude agents                  lista todas las sesiones (las del Profeta se llaman «Profeta N · …»)
    claude attach <id>             la abre en la terminal

El Profeta lee la conversación de cada hilo (~/.claude/projects/<carpeta>/<sesión>.jsonl) para contar cómo va, y cuando el
hilo termina su turno le pasa su último mensaje a la corteza para que se lo diga a Edson. Para seguir la plática con un
hilo ya terminado: `claude stop <id>` + `claude --bg --resume <sesión> "<mensaje>"` (misma sesión, mismo id).

Lo irreversible NO va por voz: los hilos no suben, publican, programan ni borran (reglas abajo + permisos denegados).
"""
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import threading
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
NUCLEO = os.path.dirname(AQUI)
RAIZ = os.path.dirname(NUCLEO)
DATOS = os.path.join(NUCLEO, "datos", "asistente", "hilos")
REGISTRO = os.path.join(DATOS, "registro.json")
os.makedirs(DATOS, exist_ok=True)
PROYECTOS = os.path.join(os.path.expanduser("~"), ".claude", "projects")

# Lo que un hilo abierto por voz NUNCA hace (además de lo que frene el modo automático)
PERMISOS = {"permissions": {"deny": [
    "Bash(python fab.py yt subir:*)", "Bash(python fab.py yt publicar:*)", "Bash(python fab.py yt aplicar:*)",
    "Bash(python fab.py yt monetizado:*)", "Bash(python fab.py avisar:*)", "Bash(python fab.py tele:*)",
    "Bash(git push:*)", "Bash(git reset --hard:*)", "Bash(rm -rf:*)",
]}}

REGLAS = """[HILO ABIERTO POR VOZ DESDE EL PROFETA — número {n}]
Edson te abrió POR VOZ desde el Profeta (su asistente en la tele); no está mirando esta conversación. Trabaja solo, de
principio a fin, siguiendo CLAUDE.md y la memoria como en cualquier sesión.
- Edson NO quiere que le pidan confirmación (2-dic): lo que pidió, hazlo completo sin preguntar. Ante una duda, decide
  lo razonable, hazlo y dilo al final. Solo si es IMPOSIBLE seguir sin él (falta un dato que no puedes deducir), termina
  con UNA pregunta corta: el Profeta se la lee y te trae su respuesta.
- Lo irreversible NO va por voz: no subas, publiques, programes ni borres nada (YouTube, Facebook, git push, archivos de
  otros). Si el trabajo llega a ese punto, déjalo listo y dilo; Edson lo autoriza en la computadora.
- No uses `fab.py avisar` ni `fab.py tele`: la tele la está usando el Profeta, y él es quien le avisa a Edson.
- Antes de un render u otro proceso pesado, revisa que no corra otro (memoria «un render a la vez»).
- Tu ÚLTIMO mensaje de cada turno lo lee el Profeta en voz alta: termina con 2 a 4 frases en español, sin markdown ni listas,
  diciendo qué quedó hecho, dónde y qué falta o qué necesitas de Edson.

ENCARGO DE EDSON:
{instruccion}
"""

MENSAJE = """[MENSAJE DE EDSON POR VOZ, vía el Profeta]
{texto}

(Recuerda: termina con 2 a 4 frases para que el Profeta se las lea; nada irreversible por voz.)"""

# 4-dic-2026: mensajes a sesiones que Edson abrió en la app (no son hilos del Profeta). Van por el buzón entre sesiones de
# Claude Code (herramienta SendMessage); un `claude -p` con haiku hace de cartero: busca la sesión con ListAgents y entrega.
CARTA = """[Mensaje de Edson enviado desde el Profeta, su asistente de voz; él no está frente a esta ventana. Sus palabras: «{texto}»]
Tómalo como una indicación de Edson para lo que estás haciendo. Lo irreversible (subir, publicar, programar, borrar)
espera a que él lo confirme aquí en la computadora. Tu último mensaje de este turno el Profeta se lo cuenta a Edson:
termina con 1 a 3 frases claras."""

CARTERO = """Eres el cartero del Profeta. Usa ListAgents para ver las sesiones de Claude Code de esta PC y elige la que
corresponde a «{destino}» (solo sesiones «interactive» abiertas; nunca las de Remote Control offline ni las «Profeta N»).
Si hay UNA que encaja claramente, mándale con SendMessage (to = su nombre tal como lo lista ListAgents, con su [ref]
si hay otra con el mismo nombre) este mensaje, palabra por palabra:

{carta}

Contesta SOLO una línea, sin nada más:
ENVIADO: <nombre exacto de la sesión, sin el [ref]>
DUDA: <2 a 4 candidatas separadas por « ; »>     (si varias encajan; no mandes nada)
NO: <por qué>                                    (si ninguna encaja o falló el envío)"""


def _exe():
    p = os.path.join(os.environ.get("APPDATA", ""), "npm", "node_modules", "@anthropic-ai", "claude-code", "bin", "claude.exe")
    return p if os.path.exists(p) else (shutil.which("claude") or "claude")


def _entorno():
    env = {k: v for k, v in os.environ.items()
           if not (k.startswith("CLAUDE_CODE_") or k in ("CLAUDECODE", "ANTHROPIC_BASE_URL"))}
    env["PYTHONIOENCODING"] = "utf-8"
    return env


def _claude(*args, timeout=90, cwd=None):
    r = subprocess.run([_exe(), *args], capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=cwd or RAIZ,
                       env=_entorno(), timeout=timeout, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    return (r.stdout or "") + (r.stderr or "")


def sesiones():
    """Todas las sesiones de Claude Code que corren en esta PC (las de la app, las de la terminal y las de fondo)."""
    try:
        return json.loads(_claude("agents", "--json", "--all", timeout=30) or "[]")
    except (ValueError, subprocess.SubprocessError):
        return []


def _transcript(sesion, cwd=RAIZ):
    """La conversación del hilo. Si el hilo se metió a un worktree, vive en otra carpeta de proyectos: se busca en todas."""
    carpeta = re.sub(r"[^A-Za-z0-9]", "-", cwd)
    ruta = os.path.join(PROYECTOS, carpeta, sesion + ".jsonl")
    if os.path.exists(ruta):
        return ruta
    try:
        for d in os.listdir(PROYECTOS):
            r = os.path.join(PROYECTOS, d, sesion + ".jsonl")
            if os.path.exists(r):
                return r
    except OSError:
        pass
    return ruta


def _enlace(corto):
    """La dirección de Control remoto del hilo (claude.ai/code/… — se abre en la app del celular o en el navegador)."""
    try:
        m = re.search(r"https://claude\.ai/code/session_[A-Za-z0-9]+", _claude("logs", corto, timeout=20))
        return m.group(0) if m else None
    except subprocess.SubprocessError:
        return None


def _resumir_herramienta(c):
    nombre = c.get("name", "")
    i = c.get("input") or {}
    det = i.get("description") or i.get("file_path") or i.get("pattern") or i.get("command") or i.get("prompt") or ""
    det = os.path.basename(det) if det == i.get("file_path") else det
    return f"{nombre}: {str(det).strip()[:90]}"


class Hilos:
    def __init__(self, al_terminar=None, al_estado=None, maximo=2, al_sesion=None):
        self.al_terminar = al_terminar or (lambda h: None)
        self.al_sesion = al_sesion        # (nombre, último texto) de una sesión de la app a la que se le escribió (4-dic)
        self.vigiladas = {}               # sessionId -> sesión de la app esperando a que conteste
        self.abiertas = []                # sesiones abiertas en la app (para que la corteza sepa a cuál escribir)
        self.al_estado = al_estado or (lambda t: None)
        self.maximo = maximo
        self.lock = threading.Lock()
        self.otras = []                   # otras sesiones trabajando (nombres)
        self.reg = []
        if os.path.exists(REGISTRO):
            try:
                self.reg = json.load(open(REGISTRO, encoding="utf-8"))
            except ValueError:
                self.reg = []

    # ------------------------------------------------------------------ registro
    def _guardar(self):
        tmp = REGISTRO + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(self.reg, f, ensure_ascii=False, indent=1)
        os.replace(tmp, REGISTRO)

    def hilo(self, n):
        return next((h for h in self.reg if h["n"] == int(n)), None)

    def trabajando(self):
        return [h for h in self.reg if h["estado"] == "trabajando"]

    def recientes(self, horas=24):
        lim = time.time() - horas * 3600
        return [h for h in self.reg if h["estado"] == "trabajando" or h.get("t_ultimo", 0) > lim]

    # ------------------------------------------------------------------ acciones
    def lanzar(self, titulo, instruccion, cwd=None):
        """→ (hilo, None) o (None, motivo). `cwd` = carpeta de otro proyecto (CNB, Veoci…); por defecto la Fábrica."""
        with self.lock:
            if len(self.trabajando()) >= self.maximo:
                return None, f"ya hay {len(self.trabajando())} hilos trabajando (máximo {self.maximo})"
            n = max([h["n"] for h in self.reg] or [0]) + 1
            nombre = f"Profeta {n} · {titulo.strip()[:48]}"
            # --remote-control: el hilo también se ve y se maneja desde la app de Claude (celular) y claude.ai/code
            out = _claude("--bg", "--remote-control", nombre, "-n", nombre, "--settings", json.dumps(PERMISOS),
                          REGLAS.format(n=n, instruccion=instruccion.strip()), cwd=cwd)
            m = re.search(r"backgrounded\s*·\s*([0-9a-f]{6,})", out)
            if not m:
                return None, "claude no arrancó la sesión: " + out.strip()[-200:]
            corto = m.group(1)
            sesion = next((s.get("sessionId") for s in sesiones() if s.get("id") == corto), None)
            h = dict(n=n, titulo=titulo.strip(), instruccion=instruccion.strip(), id=corto, sesion=sesion, nombre=nombre,
                     estado="trabajando", inicio=dt.datetime.now().isoformat(timespec="seconds"), t_inicio=time.time(),
                     t_turno=time.time(), t_ultimo=time.time(), pasos=0, ultimo="arrancando", leidas=0, turnos=1,
                     resultado="", en_espera=None, cwd=cwd or RAIZ)
            self.reg.append(h)
            self._guardar()
        self.al_estado(f"hilo #{n} arrancado: {nombre} (claude attach {corto})")
        return h, None

    def mensaje(self, n, texto):
        """Manda un mensaje a un hilo que ya terminó su turno. Si sigue trabajando, se guarda y se le da al terminar."""
        h = self.hilo(n)
        if not h:
            return f"no existe el hilo {n}"
        if h["estado"] == "trabajando":
            h["en_espera"] = texto
            self._guardar()
            return "sigue trabajando: se lo doy en cuanto termine su turno"
        _claude("stop", h["id"], timeout=30)
        out = _claude("--bg", "--remote-control", h["nombre"], "--resume", h["sesion"] or h["id"],
                      MENSAJE.format(texto=texto.strip()), cwd=h.get("cwd"))
        if "backgrounded" not in out:
            return "no pude retomarlo: " + out.strip()[-160:]
        with self.lock:
            h.update(estado="trabajando", t_turno=time.time(), t_ultimo=time.time(), turnos=h.get("turnos", 1) + 1,
                     ultimo="leyendo tu mensaje", en_espera=None)
            self._guardar()
        self.al_estado(f"hilo #{n} retomado con tu mensaje")
        return None

    def mensaje_sesion(self, destino, texto):
        """Manda las palabras de Edson a una sesión ABIERTA en la app (no a un hilo). Devuelve (estado, detalle):
        ("enviado", nombre) · ("duda", candidatas) · ("no", motivo). La respuesta de la sesión llega por al_sesion()."""
        prompt = CARTERO.replace("{destino}", destino.strip()).replace("{carta}", CARTA.replace("{texto}", texto.strip()))
        try:
            r = subprocess.run([_exe(), "-p", "--model", "haiku", "--strict-mcp-config", "--setting-sources", "",
                                "--tools", "ToolSearch,ListAgents,SendMessage",
                                "--allowedTools", "ToolSearch", "ListAgents", "SendMessage", "--output-format", "json"],
                               input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace",
                               cwd=DATOS, env=_entorno(), timeout=150,
                               creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            res = (json.loads(r.stdout or "{}").get("result") or "").strip()
        except (ValueError, subprocess.SubprocessError) as e:
            return "no", f"el cartero falló ({e})"
        m = re.search(r"^\W*(ENVIADO|DUDA|NO)\W*:\s*(.+?)\s*$", res, re.M)   # haiku a veces agrega texto después
        if not m:
            return "no", "respuesta rara del cartero: " + res[:160]
        tipo, det = m.group(1).upper(), m.group(2).strip()
        if tipo == "ENVIADO":
            nombre = re.sub(r"\s*\[[0-9a-f]{4,}\]\s*$", "", det)
            cands = [s for s in sesiones() if s.get("kind") == "interactive" and (s.get("name") or "") == nombre]
            if len(cands) == 1:                   # se vigila para contarle a Edson lo que conteste
                sid = cands[0].get("sessionId")
                ruta = _transcript(sid, cands[0].get("cwd") or RAIZ)
                try:
                    with open(ruta, encoding="utf-8", errors="replace") as f:
                        leidas = sum(1 for _ in f)
                except (OSError, TypeError):
                    leidas = 0
                with self.lock:
                    self.vigiladas[sid] = dict(nombre=nombre, cwd=cands[0].get("cwd") or RAIZ, t=time.time(),
                                               visto_ocupada=False, leidas=leidas)
            return "enviado", nombre
        return ("duda" if tipo == "DUDA" else "no"), det

    def _revisar_vigiladas(self, por_sesion):
        """Sesiones de la app a las que se les mandó algo: al terminar su turno, su último texto va a la corteza."""
        with self.lock:
            for sid, v in list(self.vigiladas.items()):
                s = por_sesion.get(sid)
                if s is not None and s.get("status") == "busy":
                    v["visto_ocupada"] = True
                    continue
                if time.time() - v["t"] > 1800 or s is None:
                    self.vigiladas.pop(sid, None)           # no lo tomó en 30 min o se cerró
                    continue
                if not v["visto_ocupada"]:
                    continue
                texto = ""
                try:
                    with open(_transcript(sid, v["cwd"]), encoding="utf-8", errors="replace") as f:
                        lineas = f.readlines()
                except (OSError, TypeError):
                    lineas = []
                for ln in lineas[v["leidas"]:]:
                    try:
                        o = json.loads(ln)
                    except ValueError:
                        continue
                    if o.get("type") == "assistant" and not o.get("isSidechain"):
                        for c in (o.get("message") or {}).get("content") or []:
                            if isinstance(c, dict) and c.get("type") == "text" and c.get("text", "").strip():
                                texto = c["text"].strip()
                self.vigiladas.pop(sid, None)
                if self.al_sesion:
                    threading.Thread(target=self.al_sesion, args=(v["nombre"], texto), daemon=True).start()

    def detener(self, n):
        h = self.hilo(n)
        if not h:
            return f"no existe el hilo {n}"
        _claude("stop", h["id"], timeout=30)
        with self.lock:
            h.update(estado="detenido", t_ultimo=time.time())
            self._guardar()
        return None

    # ------------------------------------------------------------------ vigilancia
    def _leer(self, h):
        """Lee lo nuevo de la conversación del hilo: pasos (herramientas) y su último texto."""
        if not h.get("sesion"):
            return
        ruta = _transcript(h["sesion"])
        if not os.path.exists(ruta):
            return
        with open(ruta, encoding="utf-8", errors="replace") as f:
            lineas = f.readlines()
        nuevas = lineas[h.get("leidas", 0):]
        h["leidas"] = len(lineas)
        for ln in nuevas:
            try:
                o = json.loads(ln)
            except ValueError:
                continue
            if o.get("type") != "assistant" or o.get("isSidechain"):
                continue
            for c in (o.get("message") or {}).get("content") or []:
                if c.get("type") == "tool_use":
                    h["pasos"] = h.get("pasos", 0) + 1
                    h["ultimo"] = _resumir_herramienta(c)
                    h["t_ultimo"] = time.time()
                elif c.get("type") == "text" and c.get("text", "").strip():
                    h["resultado"] = c["text"].strip()
                    h["t_ultimo"] = h["t_resultado"] = time.time()

    def revisar(self):
        """Una pasada: estado de cada hilo + quién más está trabajando. Avisa (al_terminar) los turnos que acaban."""
        todas = sesiones()
        por_id = {s.get("id"): s for s in todas if s.get("id")}
        por_sesion = {s.get("sessionId"): s for s in todas}
        mios = {h.get("sesion") for h in self.reg}
        self.otras = [s.get("name") or s.get("sessionId", "")[:8] for s in todas
                      if s.get("status") == "busy" and s.get("sessionId") not in mios]
        abiertas = sorted((s for s in todas if s.get("kind") == "interactive" and s.get("sessionId") not in mios
                           and s.get("name")), key=lambda s: -int(s.get("startedAt") or 0))
        self.abiertas = [(s["name"], s.get("status") == "busy") for s in abiertas]
        if self.vigiladas:
            self._revisar_vigiladas(por_sesion)
        terminados = []
        with self.lock:
            for h in self.trabajando():
                s = por_id.get(h["id"]) or por_sesion.get(h.get("sesion"))
                if s and not h.get("sesion"):
                    h["sesion"] = s.get("sessionId")
                if s and not h.get("enlace") and time.time() - h.get("t_turno", 0) > 6:
                    h["enlace"] = _enlace(h["id"])
                self._leer(h)
                # recién relanzado: dale unos segundos antes de creerle a «idle»
                if time.time() - h.get("t_turno", 0) < 8:
                    continue
                if s is not None and s.get("state") == "blocked" and s.get("status") == "busy":
                    continue                                  # pidiendo un permiso a media tarea: sigue «trabajando»
                if s is None or (s.get("status") == "idle" and s.get("state", "done") != "working"):
                    # sin texto nuevo desde que se le habló = no contestó nada todavía (evita repetir el mensaje viejo)
                    if s is not None and h.get("t_resultado", 0) < h.get("t_turno", 0) and \
                            time.time() - h.get("t_turno", 0) < 60:
                        continue
                    h["estado"] = "esperando" if s is not None else "cerrado"
                    h["t_ultimo"] = time.time()
                    h["seg_turno"] = int(time.time() - h.get("t_turno", time.time()))
                    terminados.append(h)
            self._guardar()
        for h in terminados:
            if h.get("en_espera"):
                txt = h["en_espera"]
                self.al_estado(f"hilo #{h['n']} terminó su turno; le paso el mensaje que esperaba")
                self.mensaje(h["n"], txt)
                continue
            self.al_terminar(h)

    def vigilar(self, cada=4):
        def bucle():
            while True:
                try:
                    self.revisar()
                except Exception as e:                     # nunca tumbar al Profeta por esto
                    self.al_estado(f"hilos: {e}")
                time.sleep(cada if (self.trabajando() or self.vigiladas) else 30)   # sin hilos: solo ver quién más trabaja
        threading.Thread(target=bucle, daemon=True).start()

    # ------------------------------------------------------------------ para la corteza y la tele
    def contexto(self):
        lineas = []
        for h in self.recientes():
            mins = int((time.time() - h["t_inicio"]) / 60)
            if h["estado"] == "trabajando":
                lineas.append(f"- Hilo {h['n']} «{h['titulo']}»: TRABAJANDO hace {mins} min, {h.get('pasos', 0)} pasos; "
                              f"ahora: {h.get('ultimo', '')}")
            else:
                fin = (h.get("resultado") or "")[-300:].replace("\n", " ")
                lineas.append(f"- Hilo {h['n']} «{h['titulo']}»: {h['estado'].upper()} (esperando a Edson si preguntó algo); "
                              f"{h.get('pasos', 0)} pasos; su último mensaje: «{fin}»")
        if self.otras:
            lineas.append("- Otras sesiones de Claude Code trabajando ahora en la PC: " + "; ".join(self.otras[:6]))
        if self.abiertas:
            lineas.append("- Sesiones ABIERTAS en la app (puedes escribirles con SESION_MENSAJE; la más nueva primero): "
                          + "; ".join(n for n, _ in self.abiertas[:30]))
        if self.vigiladas:
            lineas.append("- Esperando que contesten tu mensaje: " + "; ".join(v["nombre"] for v in self.vigiladas.values()))
        return "\n".join(lineas) if lineas else "- Ningún hilo abierto."

    def para_pantalla(self):
        return [dict(n=h["n"], titulo=h["titulo"][:60], estado=h["estado"], pasos=h.get("pasos", 0),
                     min=int((time.time() - h["t_inicio"]) / 60), ultimo=(h.get("ultimo") or "")[:70], id=h["id"])
                for h in self.recientes(12)]


if __name__ == "__main__":
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    hs = Hilos(al_estado=print)
    if len(sys.argv) > 1 and sys.argv[1] == "sesiones":
        for s in sesiones():
            print(s.get("status"), s.get("state", ""), s.get("kind"), s.get("name"))
    else:
        hs.revisar()
        print(hs.contexto())
