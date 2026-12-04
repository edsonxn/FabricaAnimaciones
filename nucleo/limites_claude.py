"""Límites del plan de Claude (ventana de 5 h y semanal) para el panel «⚡ Máquina».

Dos maneras de anotar una lectura REAL (nunca se leen credenciales ni se llama a la API de uso):
  1) Status line de Claude Code: Claude Code le pasa por stdin un JSON con `rate_limits`
     (five_hour / seven_day: used_percentage y resets_at). Este script lo guarda y
     devuelve una línea corta. Configurado en ~/.claude/settings.json → statusLine.
  2) A mano, desde una sesión que llamó a get_usage:
       python nucleo/limites_claude.py --anotar <5h%> <semanal%> [<reinicio 5h ISO> <reinicio semanal ISO>]

Guarda la última lectura en nucleo/datos/maquina/limites.json y un histórico (solo cuando
cambia) en limites.jsonl. maquina.py estima entre lecturas con los tokens de las transcripciones.
"""
import datetime
import json
import os
import sys
import time

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "datos", "maquina")
ULT = os.path.join(DIR, "limites.json")
HIST = os.path.join(DIR, "limites.jsonl")


def _iso(v):
    """resets_at puede venir como época (s o ms) o como ISO; devuelve época en segundos."""
    if v in (None, ""):
        return None
    if isinstance(v, (int, float)):
        return float(v) / (1000 if v > 1e12 else 1)
    try:
        return datetime.datetime.fromisoformat(str(v).replace("Z", "+00:00")).timestamp()
    except ValueError:
        try:
            return float(v)
        except ValueError:
            return None


def _ventana(d):
    if not isinstance(d, dict):
        return None
    p = d.get("used_percentage", d.get("utilization", d.get("percent")))
    if p is None:
        return None
    return {"pct": round(float(p), 1), "reinicio": _iso(d.get("resets_at") or d.get("resetsAt"))}


def guardar(h5, sem, fuente, sesion=None):
    if not h5 and not sem:
        return
    os.makedirs(DIR, exist_ok=True)
    reg = {"t": time.time(), "fuente": fuente, "h5": h5, "sem": sem}
    if sesion:
        reg["sesion"] = sesion[:8]
    prev = None
    try:
        with open(ULT, encoding="utf-8") as f:
            prev = json.load(f)
    except (OSError, ValueError):
        pass
    for k in ("h5", "sem"):                              # sin hora de reinicio: la de la lectura anterior si aún no pasa
        if reg[k] and not reg[k].get("reinicio") and prev and ((prev.get(k) or {}).get("reinicio") or 0) > reg["t"]:
            reg[k]["reinicio"] = prev[k]["reinicio"]
    igual = prev and prev.get("h5") == h5 and prev.get("sem") == sem
    tmp = ULT + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(reg, f)
    os.replace(tmp, ULT)
    if not igual or reg["t"] - prev.get("t", 0) > 900:
        with open(HIST, "a", encoding="utf-8") as f:
            f.write(json.dumps(reg) + "\n")


def _linea_status(d):
    rl = d.get("rate_limits") or {}
    h5, sem = _ventana(rl.get("five_hour")), _ventana(rl.get("seven_day"))
    try:
        guardar(h5, sem, "statusline", d.get("session_id"))
    except OSError:
        pass
    partes = []
    if h5:
        partes.append(f"5 h {h5['pct']:.0f} %")
    if sem:
        partes.append(f"semana {sem['pct']:.0f} %")
    ctx = (d.get("context_window") or {})
    if ctx.get("used_percentage") is not None:
        partes.append(f"contexto {ctx['used_percentage']:.0f} %")
    return " · ".join(partes)


def main():
    if len(sys.argv) >= 4 and sys.argv[1] == "--anotar":
        r5 = _iso(sys.argv[4]) if len(sys.argv) > 4 else None
        rs = _iso(sys.argv[5]) if len(sys.argv) > 5 else None
        guardar({"pct": float(sys.argv[2]), "reinicio": r5}, {"pct": float(sys.argv[3]), "reinicio": rs}, "get_usage")
        print("anotado")
        return
    try:
        d = json.load(sys.stdin)
    except ValueError:
        return
    sys.stdout.buffer.write(_linea_status(d).encode("utf-8"))


if __name__ == "__main__":
    main()
