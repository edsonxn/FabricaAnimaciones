"""Hook PreToolUse de Bash/PowerShell (9-dic-2026): DOS VIDEOS A LA VEZ SIN TROPEZARSE.

El usuario (9-dic): «abriré una sesión nueva para el video del Yermo; ¿cómo hacemos para que el de Tamriel también corra
y no se estén tropezando ni usando la CPU o la GPU los 2 al mismo tiempo?». La fila `nucleo/atlas3d/turno.py` ya ordena
los trabajos pesados entre sesiones (orden de llegada, panel «⚡ Máquina»), pero era VOLUNTARIA: un `render.py` o un
`video_paralelo.py` lanzado directo se la saltaba. Este candado bloquea (exit 2) cualquier comando pesado que no vaya
dentro de turno.py y le dice a Claude cómo lanzarlo.

Pesado = GPU (render Atlas, Whisper, reescalar) o CPU a tope (render del video, OCR de clips, montaje):
  atlas3d/render.py · video_paralelo.py · rehacer_tramos.py · pinta_paralelo · videos/<v>/montaje.py · texto_clips.py ·
  idioma_voz.py · reescalar.py · whisper · ost_canto.py/demucs · fab.py <v> video|final|verificar|seleccionar|chequeo|todo|fx (fx --seco no)
Pasa: lo que ya lleva `turno.py`, lo que solo LEE el archivo (grep/cat/sed/head…), y `FAB_SIN_TURNO=1` en el comando
(solo si el usuario lo pidió para ESE comando).
"""
import json
import re
import sys

PESADO = re.compile(
    r"python[^\n|;&]*?("
    r"atlas3d[\\/]render\.py|video_paralelo\.py|rehacer_tramos\.py|pinta_paralelo|videos[\\/][^\\/\s\"']+[\\/]montaje\.py"
    r"|texto_clips\.py|idioma_voz\.py|reescalar\.py|whisper|ost_canto\.py|demucs"
    r"|fab\.py\s+\S+\s+(video|final|verificar|seleccionar|chequeo|todo|fx)\b(?![^\n|;&]*--seco)"
    r")", re.I)


def main():
    try:
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
        sys.stdin.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    try:
        d = json.load(sys.stdin)
    except ValueError:
        return 0
    cmd = (d.get("tool_input") or {}).get("command") or ""
    if not cmd or "turno.py" in cmd or "FAB_SIN_TURNO" in cmd:
        return 0
    m = PESADO.search(cmd)
    if not m:
        return 0
    sys.stderr.write(
        f"Candado de la fila (9-dic-2026): «{m.group(1)}» es pesado (GPU o CPU a tope) y hay más de un video en producción. "
        "Lánzalo DENTRO de la fila y en segundo plano, sin vigilar:\n"
        "  python nucleo/atlas3d/turno.py --yo <video> \"<el mismo comando>\" [\"<siguiente>\" ...]\n"
        "Una cadena (video_paralelo → final → verificar) va en UN solo turno.py con varios comandos, así no pierde su lugar. "
        "La fila espera por orden de llegada y se ve en el panel «⚡ Máquina». Mientras esperas, avanza lo que no gasta máquina "
        "(guion, efectos.py, promesas.md, revisar hojas). Saltarla solo si el usuario lo pide: FAB_SIN_TURNO=1.\n")
    return 2


if __name__ == "__main__":
    sys.exit(main())
