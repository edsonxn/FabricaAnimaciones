# -*- coding: utf-8 -*-
"""Video en ACUARELA por código: todo lo dibujan los plano_*.py (no hay capa de efectos de secuencia).
Aquí solo vive la tabla de TARJETAS DE COMENTARIOS (§R74): cada línea = lo que dice la voz (con el NOMBRE del autor) + el id
del comentario + dónde se ancla (escena, frase, palabra). Los planos leen de aquí: `TARJETAS[<clave>]`; el candado
`candados_entrega.comentarios` coteja el nombre del ancla con el autor del id.
"""

COMENTARIOS = [
    # (lo que dice la voz,                                    id del comentario,             clave,       escena,   frase, palabra)
    ("Amrit nos escribió que nunca mordió la goma azul",      "UgwBZ-czqPP6YQy5w0t4AaABAg", "amrit",     "lengua", 5, "amrit"),
    ("Lino nos escribió que aquí no explicamos con precisión", "UgytYfJP3-5H1jilslh4AaABAg", "lino",      "escala", 4, "lino"),
    ("Jorge Castillejo nos contó de la goma azul",            "Ugyb7EYe6v1rw8qzK-l4AaABAg", "jorge",     "alarma", 3, "jorge"),
    ("Don Fleco nos escribió que al final todo es por dinero", "UgyZwGSzftLENPGLKLh4AaABAg", "fleco",     "viaje",  3, "fleco"),
    ("Y Maverick nos contó que su esposa usa la goma azul",   "UgzqxpKbcfOn5cOmqFl4AaABAg", "maverick",  "gusto",  2, "maverick"),
    ("Santaclaus nos escribió que la goma azul es una vil porquería", "UgxVdf12mYhD7a0nWHt4AaABAg", "santa", "cierre", 0, "santaclaus"),
    ("Y a Héctor Ríos, que hasta ahora supo",                 "UgwoIfHwu1PDYCuza1d4AaABAg", "hector",    "cierre", 1, "hector"),
]
TARJETAS = {c[2]: c for c in COMENTARIOS}

# render.py / escena_base.py hacen `import efectos as E` y, con la carpeta del video primero en sys.path, llegan AQUÍ:
# se reexporta todo lo del núcleo (acabado, TRANSICIONES…) sin pisar la tabla de comentarios de este video.
import importlib.util as _ilu
import os as _os

_sp = _ilu.spec_from_file_location("efectos_nucleo", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..",
                                                                   "nucleo", "efectos.py"))
_nu = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(_nu)
for _k, _v in vars(_nu).items():
    if not _k.startswith("__") and _k not in globals():
        globals()[_k] = _v
