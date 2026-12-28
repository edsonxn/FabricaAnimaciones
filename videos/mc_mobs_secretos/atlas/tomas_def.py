# -*- coding: utf-8 -*-
"""mc_mobs_secretos · ventanas de las tomas (segundos del VIDEO): 1.ª palabra − 0,3 s → última + 0,3 s (+ su pausa). Gavilán, 27-dic-2026."""
import ast, os
from tiempos import w, f, FR, V, PROVISIONAL  # noqa: F401
_V = {"T1": ("p13_0", "p13_3"), "T2": ("p12_3", "p12_6"), "T3": ("p11_1", "p11_4"), "T4": ("p10_4", "p10_6"), "T5": ("p9_2", "p9_4"), "T6": ("p8_3", "p8_5"),
      "T7": ("p7_0", "p7_3"), "T8": ("p6_1", "p6_5"), "T9": ("p5_1", "p5_4"), "T10": ("p4_1", "p4_6"), "T11": ("p3_1", "p3_7"), "T12": ("p2_1", "p2_5"),
      "T13": ("p1_3", "p1_6"), "T14": ("p1_7", "cierre_0")}
_E = next(ast.literal_eval(n.value) for n in ast.parse(open(os.path.join(V, "guion.py"), encoding="utf-8").read()).body
          if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "ESCENAS")
PAUSA = {f"{e['id']}_{i}": s for e in _E for i, s in (e.get("pausas") or {}).items()}       # silencio TRAS esa frase


def _fin(k):
    """fin de la ventana: última palabra + 0,3 s, o el final de su pausa, sin pisar la frase siguiente."""
    orden = list(FR); i = orden.index(k); t = f(k)[1] + .3 + PAUSA.get(k, 0)
    return min(t, f(orden[i + 1])[0]) if i + 1 < len(orden) else t


TOMAS = {k: (0.0 if k == "T1" else round(f(a)[0] - .3, 2), round(_fin(b), 2)) for k, (a, b) in _V.items()}
TOMAS["T14"] = (TOMAS["T13"][1], TOMAS["T14"][1])                       # T14 empieza justo donde acaba T13


def L(n, t):
    return round(t - TOMAS[n][0], 3)


if __name__ == "__main__":
    print("PROVISIONAL" if PROVISIONAL else "timeline real", round(sum(b - a for a, b in TOMAS.values()), 1), "s de tomas")
    for k, v in TOMAS.items(): print(k, v, round(v[1] - v[0], 2))
