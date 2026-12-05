"""Hook PreToolUse del tool Workflow (5-dic-2026, RGC §R52 enmienda 5-dic).

Los flujos multiagente están APAGADOS salvo `investigar-video`: el 4-dic por la noche
`disenar-tomas-3d` + `animaciones-nuevas` + `investigar-video` corrieron en Opus
(132M de peso, ~13 puntos de la cuota semanal) a pesar de la regla escrita.
Este candado deja pasar un flujo solo si:
  - es `investigar-video`, o
  - el último mensaje del usuario nombra ese flujo (p. ej. «corre disenar-tomas-3d»).
Si no, lo bloquea (exit 2) y Claude hace el trabajo en el hilo.
"""
import json
import re
import sys

PERMITIDOS = {"investigar-video"}


def nombre_flujo(ti: dict) -> str:
    if ti.get("name"):
        return str(ti["name"])
    script = ti.get("script") or ""
    if not script and ti.get("scriptPath"):
        try:
            script = open(ti["scriptPath"], encoding="utf-8").read()
        except OSError:
            script = ""
    m = re.search(r"name\s*:\s*['\"]([^'\"]+)['\"]", script)
    return m.group(1) if m else ""


def ultimo_mensaje_usuario(ruta: str) -> str:
    texto = ""
    try:
        with open(ruta, encoding="utf-8", errors="ignore") as f:
            for ln in f:
                if '"type":"user"' not in ln.replace(" ", ""):
                    continue
                try:
                    d = json.loads(ln)
                except ValueError:
                    continue
                c = d.get("message", {}).get("content")
                if isinstance(c, list):
                    if any(isinstance(x, dict) and x.get("type") == "tool_result" for x in c):
                        continue
                    c = " ".join(x.get("text", "") for x in c if isinstance(x, dict))
                if isinstance(c, str) and c.strip():
                    texto = c
    except OSError:
        pass
    return texto


def main() -> None:
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        datos = json.load(sys.stdin)
    except ValueError:
        sys.exit(0)
    nombre = nombre_flujo(datos.get("tool_input") or {})
    if nombre in PERMITIDOS:
        sys.exit(0)
    pedido = ultimo_mensaje_usuario(datos.get("transcript_path") or "").lower()
    if nombre and nombre.lower() in pedido:
        sys.exit(0)
    print(f"CANDADO (RGC §R52, 5-dic): el flujo «{nombre or 'sin nombre'}» está apagado; "
          "solo corre investigar-video o un flujo que el usuario nombre en su mensaje. "
          "Haz el trabajo en el hilo principal (subagentes en Sonnet salvo guion/3D/código).",
          file=sys.stderr)
    sys.exit(2)


if __name__ == "__main__":
    main()
