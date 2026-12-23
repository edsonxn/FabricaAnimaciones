"""TARJETAS[clave] = (lo que dice la voz, id, clave, escena, frase, palabra), leído de la tabla COMENTARIOS del efectos.py de ESTE video
(sin importarlo: `efectos` también se llama el del núcleo y gana el que esté primero en sys.path)."""
import ast
import os

_f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "efectos.py")
_n = next(n for n in ast.parse(open(_f, encoding="utf-8").read()).body if isinstance(n, ast.Assign) and n.targets[0].id == "COMENTARIOS")
TARJETAS = {c[2]: c for c in ast.literal_eval(_n.value)}
