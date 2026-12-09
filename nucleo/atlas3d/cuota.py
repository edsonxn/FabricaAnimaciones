"""Cuota y reparto del Kit Atlas en el video (el usuario, 9-dic-2026; RGC §R64).

Regla: el Atlas es como MÁXIMO el 30 % del video y va CARGADO AL INICIO, como gancho; en el último 30 % ya no hay
Atlas (la mayoría del público ya se fue: se gasta donde todavía hay gente). Expediente 141 (cronicas_cod): ≤ 10 % y
solo al inicio. Lee las tomas de `atlas/tomas/_lista.json` ({toma: [inicio, fin]} en segundos del video), la duración
de `timeline.json` y el canal de la línea `- canal:` del ESTADO.md.

    python nucleo/atlas3d/cuota.py videos/<v>        # informe suelto
También lo corren `fab.py <v> chequeo`, `fab.py <v> mapa` y `nucleo/atlas3d/chequeo.py`.
"""
import json
import os
import re
import sys

# alias: (máx. % del video con Atlas, el Atlas termina antes de este % de la duración)
LIMITES = {
    "cronicas_cod": (10, 30),   # Expediente 141: el Atlas casi no encaja con el canal → 10 % y solo al inicio
}
DEFECTO = (30, 70)              # Warcraft, Tamriel, Radio Yermo, Runa Caída y cualquier canal con el kit
GANCHO_S = 60                   # al menos una toma Atlas dentro del primer minuto: es el gancho
FRENTE = (35, 60)               # ≥ 60 % de los segundos de Atlas dentro del primer 35 % del video


def canal(carpeta):
    est = os.path.join(carpeta, "ESTADO.md")
    if not os.path.exists(est):
        return None
    m = re.search(r"^- canal:\s*(\w+)", open(est, encoding="utf-8").read(), re.M)
    return m.group(1) if m else None


def tomas(carpeta):
    ruta = os.path.join(carpeta, "atlas", "tomas", "_lista.json")
    try:
        lista = json.load(open(ruta, encoding="utf-8"))
    except Exception:
        return []
    out = []
    for n, r in lista.items():
        if isinstance(r, (list, tuple)) and len(r) >= 2 and r[0] is not None and r[1] is not None:
            out.append((n, float(r[0]), float(r[1])))
    return sorted(out, key=lambda x: x[1])


def revisar(carpeta):
    """[(nivel, texto)] con nivel ERROR / AVISO / OK. Lista vacía si el video no usa el kit."""
    ts = tomas(carpeta)
    if not ts:
        return []
    tl = None
    try:
        tl = json.load(open(os.path.join(carpeta, "timeline.json"), encoding="utf-8"))
    except Exception:
        pass
    total = float((tl or {}).get("total") or 0)
    if total <= 0:
        return [("AVISO", "sin timeline.json: no puedo medir la cuota del Atlas (corre `tiempo`)")]
    al = canal(carpeta)
    tope, corte = LIMITES.get(al, DEFECTO)
    seg = sum(b - a for _, a, b in ts)
    pct = 100 * seg / total
    lim = corte / 100 * total
    out = []
    nota = f"canal {al or '?'}: máx. {tope} % y nada después del {corte} % ({lim // 60:.0f}:{lim % 60:04.1f})"
    if pct > tope + 0.5:
        out.append(("ERROR", f"Atlas = {seg:.0f} s = {pct:.0f} % del video (> {tope} %); {nota}"))
    else:
        out.append(("OK", f"Atlas = {seg:.0f} s = {pct:.0f} % del video; {nota}"))
    tarde = [(n, a, b) for n, a, b in ts if b > lim + 0.5]
    for n, a, b in tarde:
        out.append(("ERROR", f"{n} ({a:.0f}-{b:.0f} s) cae en el último {100 - corte} % del video: ahí ya no va Atlas, "
                             f"cámbiala por clips reales + MG o súbela al principio"))
    # 9-dic-2026 (tes_tesoros_escondidos): la cuota salía OK leyendo _lista.json, pero efectos.py no declaraba las tomas como
    # FX `video` y el MASTER salió SIN Atlas. Si efectos.py no las nombra (ni lee una _lista.json), el render no las dibuja.
    efx = os.path.join(carpeta, "efectos.py")
    if os.path.exists(efx):
        txt = open(efx, encoding="utf-8").read()
        if "_lista.json" not in txt and not any(n in txt for n, _, _ in ts):
            out.append(("ERROR", "efectos.py no mete las tomas Atlas como FX tipo «video» (ni lee atlas/_lista.json): "
                                 "el render saldría SIN Atlas. Ejemplo: bloque TOMAS de videos/tes_tesoros_escondidos/efectos.py"))
    if not any(a < GANCHO_S for _, a, _ in ts):
        out.append(("AVISO", f"ninguna toma Atlas en el primer minuto: el Atlas es el gancho (RGC §R64)"))
    frente = sum(max(0.0, min(b, FRENTE[0] / 100 * total) - a) for _, a, b in ts)
    if seg and 100 * frente / seg < FRENTE[1]:
        out.append(("AVISO", f"solo {100 * frente / seg:.0f} % del Atlas cae en el primer {FRENTE[0]} % del video "
                             f"(meta ≥ {FRENTE[1]} %): cárgalo más al inicio"))
    return out


def informe(carpeta):
    filas = revisar(carpeta)
    if not filas:
        return 0
    print("\n== Kit Atlas: cuota y reparto (RGC §R64) ==")
    for nivel, txt in filas:
        print(f"  {nivel:5s} {txt}")
    return sum(1 for n, _ in filas if n == "ERROR")


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    sys.exit(1 if informe(sys.argv[1] if len(sys.argv) > 1 else os.getcwd()) else 0)
