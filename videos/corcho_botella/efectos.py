# -*- coding: utf-8 -*-
"""Video en ACUARELA por código: todo lo dibujan los plano_*.py (no hay capa de efectos de secuencia).
Aquí solo vive la tabla de TARJETAS DE COMENTARIOS (§R74): cada línea = lo que dice la voz (con el NOMBRE del autor) + el id
del comentario + dónde se ancla (escena, frase, palabra). Los planos leen de aquí: `TARJETAS[<clave>]`; el candado
`candados_entrega.comentarios` coteja el nombre del ancla con el autor del id.
"""

COMENTARIOS = [
    # (lo que dice la voz,                                    id del comentario,             clave,       escena,   frase, palabra)
    ("Koki nos escribió que la goma azul solo le servía como munición", "UgwaTFxWRPGQFQ2VdTt4AaABAg", "koki", "pop", 2, "koki"),
    ("Fate nos escribió que no ha visto una butaca roja",     "Ugzo5RVHmTmFTB_cDxN4AaABAg", "fate",      "pop",     6, "fate"),
    ("Braulio nos reclamó que lo de la goma",                 "UgyUuQPJ5lt2R2lcqB14AaABAg", "braulio",   "ojo",     3, "braulio"),
    ("Miguel Ángel nos contó que para él la goma azul",       "UgwExSMI6p5ZUhlsQBB4AaABAg", "miguel",    "ojo",     5, "miguel"),
    ("Raúl nos escribió que la goma, mojada",                 "UgzLJmlThNi9FN5H_lB4AaABAg", "raul",      "copa",    2, "raul"),
    ("Rhinox nos contó que, si quiere conquistar Francia",    "UgzmHmQfTn_zyUxO2LJ4AaABAg", "rhinox",    "cuchara", 4, "rhinox"),
    ("Charlie nos preguntó si la goma azul servirá",          "UgyoK-rSyj_1fvBZY6x4AaABAg", "charlie",   "cierre",  1, "charlie"),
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
