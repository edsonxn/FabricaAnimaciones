"""Memoria del Profeta: lo que se habló en las sesiones de Claude Code de la Fábrica (4-dic-2026).

Los historiales (~/.claude/projects/C--FabricaAnimaciones/*.jsonl) pesan ~15 GB: casi todo es copia de peticiones y
salidas de herramientas. Aquí se saca solo lo que se dijo (mensajes de Edson + texto de Claude, sin herramientas ni
subagentes) a un índice chico en nucleo/datos/asistente/sesiones_idx/, que se actualiza por partes (solo los historiales
que cambiaron). El investigador del Profeta lo consulta con:

    python nucleo/asistente/memoria.py sesiones [n] [--desde AAAA-MM-DD]   las sesiones más recientes (fecha, id, título)
    python nucleo/asistente/memoria.py buscar <palabras> [--n 15]          fragmentos donde salen TODAS las palabras
    python nucleo/asistente/memoria.py ver <id> [--ultimos 12]             la plática de una sesión (id = 8 letras basta)
    python nucleo/asistente/memoria.py profeta [días]                      lo que Edson habló con el Profeta
    python nucleo/asistente/memoria.py actualizar                          rehace el índice de lo que cambió

Solo lectura sobre los historiales. No guarda salidas de herramientas (ahí podrían salir claves).
"""
import datetime as dt
import glob
import json
import os
import re
import sys
import unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
NUCLEO = os.path.dirname(AQUI)
HIST = os.path.join(os.path.expanduser("~"), ".claude", "projects", "C--FabricaAnimaciones")
MEMORIA = os.path.join(HIST, "memory")
IDX = os.path.join(NUCLEO, "datos", "asistente", "sesiones_idx")
CONVERS = os.path.join(NUCLEO, "datos", "asistente", "conversaciones")
ESTADO = os.path.join(IDX, "_estado.json")
MAX_USUARIO = 700
MAX_CLAUDE = 900
RUIDO = ("<system-reminder>", "<command-", "<local-command", "<task-notification", "<side-sessions-event",
         "<ci-monitor-event", "[Request interrupted", "Caveat:", "<user-prompt-submit-hook")


def _plano(t):
    t = unicodedata.normalize("NFD", t.lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn")


def _texto_usuario(msg):
    c = msg.get("content")
    if isinstance(c, str):
        partes = [c]
    elif isinstance(c, list):
        if any(isinstance(b, dict) and b.get("type") == "tool_result" for b in c):
            return ""
        partes = [b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text"]
    else:
        return ""
    limpio = []
    for p in partes:
        p = re.sub(r"<system-reminder>.*?</system-reminder>", "", p, flags=re.S).strip()
        if p and not p.startswith(RUIDO):
            limpio.append(p)
    return "\n".join(limpio).strip()


def _texto_claude(msg):
    c = msg.get("content")
    if not isinstance(c, list):
        return ""
    return "\n".join(b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") == "text").strip()


def _local(ts):
    """'2026-12-05T04:27:00.000Z' (UTC) → '2026-12-04 22:27' (hora de la PC)."""
    try:
        return dt.datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone().strftime("%Y-%m-%d %H:%M")
    except ValueError:
        return ts[:16].replace("T", " ")


def _indexar(ruta):
    """Un historial → dict(id, titulo, inicio, fin, msgs=[[hora, quien, texto]])."""
    sid = os.path.basename(ruta)[:-6]
    titulo, inicio, fin, msgs = "", None, None, []
    with open(ruta, encoding="utf-8", errors="replace") as f:
        for ln in f:
            if ln.startswith('{"type":"custom-title"'):
                try:
                    titulo = json.loads(ln).get("customTitle") or titulo
                except ValueError:
                    pass
                continue
            if not ln.startswith('{"parentUuid"') or '"isSidechain":false' not in ln[:120]:
                continue
            try:
                e = json.loads(ln)
            except ValueError:
                continue
            tipo = e.get("type")
            if tipo not in ("user", "assistant"):
                continue
            hora = _local(e.get("timestamp") or "")
            if tipo == "user":
                if e.get("turnOrigin") == "host_synthetic" or e.get("isMeta"):
                    continue
                txt = _texto_usuario(e.get("message") or {})
                if not txt:
                    continue
                msgs.append([hora, "edson", txt[:MAX_USUARIO]])
            else:
                txt = _texto_claude(e.get("message") or {})
                if not txt:
                    continue
                msgs.append([hora, "claude", txt[:MAX_CLAUDE]])
            inicio = inicio or hora
            fin = hora
    return dict(id=sid, titulo=titulo, inicio=inicio, fin=fin, msgs=msgs)


def actualizar(avisar=False):
    os.makedirs(IDX, exist_ok=True)
    try:
        estado = json.load(open(ESTADO, encoding="utf-8"))
    except (OSError, ValueError):
        estado = {}
    cambiados = 0
    for ruta in glob.glob(os.path.join(HIST, "*.jsonl")):
        st = os.stat(ruta)
        firma = f"{st.st_size}:{int(st.st_mtime)}"
        sid = os.path.basename(ruta)[:-6]
        if estado.get(sid) == firma:
            continue
        try:
            d = _indexar(ruta)
        except OSError:
            continue
        if d["msgs"]:
            with open(os.path.join(IDX, sid + ".json"), "w", encoding="utf-8") as f:
                json.dump(d, f, ensure_ascii=False)
        estado[sid] = firma
        cambiados += 1
        if avisar and cambiados % 25 == 0:
            print(f"… {cambiados} historiales indexados", flush=True)
            json.dump(estado, open(ESTADO, "w", encoding="utf-8"))
    json.dump(estado, open(ESTADO, "w", encoding="utf-8"))
    return cambiados


def _todas():
    out = []
    for r in glob.glob(os.path.join(IDX, "*.json")):
        if os.path.basename(r).startswith("_"):
            continue
        try:
            out.append(json.load(open(r, encoding="utf-8")))
        except (OSError, ValueError):
            pass
    out.sort(key=lambda d: d.get("fin") or "", reverse=True)
    return out


def _primero(d):
    for _, q, t in d["msgs"]:
        if q == "edson":
            return t.replace("\n", " ")[:140]
    return ""


def sesiones(n=20, desde=None):
    for d in _todas():
        if desde and (d.get("fin") or "") < desde:
            continue
        print(f"{d['fin']} · {d['id'][:8]} · {d['titulo'] or '(sin título)'} · {len(d['msgs'])} mensajes\n"
              f"    empezó: {_primero(d)}")
        n -= 1
        if n <= 0:
            break


def buscar(palabras, n=15):
    claves = [_plano(p) for p in palabras if p.strip()]
    hallados = 0
    for d in _todas():
        enc = 0
        for hora, quien, txt in d["msgs"]:
            pl = _plano(txt)
            if all(k in pl for k in claves):
                i = pl.find(claves[0])
                frag = txt[max(0, i - 220):i + 380].replace("\n", " ")
                if enc == 0:
                    print(f"\n## {d['fin'][:10]} · {d['id'][:8]} · {d['titulo'] or '(sin título)'}")
                print(f"  [{hora[5:]} {quien}] …{frag}…")
                enc += 1
                hallados += 1
                if enc >= 3 or hallados >= n:
                    break
        if hallados >= n:
            break
    if not hallados:
        print("Sin resultados. Prueba con menos palabras o sinónimos.")


def ver(sid, ultimos=12):
    for d in _todas():
        if d["id"].startswith(sid):
            print(f"# {d['titulo'] or '(sin título)'} · {d['id']} · {d['inicio']} → {d['fin']}")
            for hora, quien, txt in d["msgs"][-ultimos * 2:]:
                print(f"\n[{hora} {quien}]\n{txt}")
            return
    print("No encontré esa sesión (usa `sesiones` para ver los id).")


def profeta(dias=3):
    hoy = dt.date.today()
    for k in range(dias - 1, -1, -1):
        r = os.path.join(CONVERS, (hoy - dt.timedelta(days=k)).isoformat() + ".jsonl")
        if not os.path.exists(r):
            continue
        print(f"\n## {os.path.basename(r)[:10]}")
        for ln in open(r, encoding="utf-8", errors="replace"):
            try:
                e = json.loads(ln)
            except ValueError:
                continue
            if e.get("texto") and e.get("quien") in ("edson", "profeta"):
                print(f"  [{e['t'][11:16]} {e['quien']}] {e['texto'][:300]}")


def _opcion(args, nombre, defecto):
    if nombre in args:
        i = args.index(nombre)
        v = args[i + 1] if i + 1 < len(args) else defecto
        del args[i:i + 2]
        return v
    return defecto


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    a = sys.argv[1:]
    cmd = a.pop(0) if a else "sesiones"
    if cmd == "actualizar":
        print(f"{actualizar(avisar=True)} historiales indexados")
        sys.exit()
    if cmd in ("sesiones", "buscar", "ver"):
        actualizar()              # solo lo que cambió desde la última vez (segundos)
    if cmd == "sesiones":
        desde = _opcion(a, "--desde", None)
        sesiones(int(a[0]) if a else 20, desde)
    elif cmd == "buscar":
        n = int(_opcion(a, "--n", 15))
        buscar(a, n)
    elif cmd == "ver":
        u = int(_opcion(a, "--ultimos", 12))
        ver(a[0] if a else "", u)
    elif cmd == "profeta":
        profeta(int(a[0]) if a else 3)
    else:
        print(__doc__)
