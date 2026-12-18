# -*- coding: utf-8 -*-
"""Video en ACUARELA por código: todo lo dibujan los plano_*.py (no hay capa de efectos de secuencia).
Aquí solo vive la tabla de TARJETAS DE COMENTARIOS (§R74): cada línea = lo que dice la voz (con el NOMBRE del autor) + el id
del comentario + dónde se ancla (escena, frase, palabra). Los planos leen de aquí: `TARJETAS[<clave>]`; el candado
`candados_entrega.comentarios` coteja el nombre del ancla con el autor del id.
"""

COMENTARIOS = [
    # (lo que dice la voz,                                 id del comentario,             clave,      escena,    frase, palabra)
    ("como a el vaiper no le gusta que le den vueltas",    "UgwcC4ukwwyu1wm2-lN4AaABAg", "vaiper",   "gancho",   3, "vaiper"),
    ("Fernando Valdivia lo resumió perfecto",              "UgxkqBkiNDhVgzzH9MZ4AaABAg", "fernando", "puntas",   3, "fernando"),
    ("Y jdas, que pidió este tema",                        "UgwXT-md8R-DCWrAhwN4AaABAg", "jdas",     "puntas",   4, "jdas"),
    ("Vicky Ticona probó otro método",                     "UgxPB6jDZd4Z2SRjfTh4AaABAg", "vicky",    "mitos",    2, "vicky"),
    ("Irene García dice que a ella le funcionaba",         "UgykNjGliijCN0WRKvl4AaABAg", "irene",    "mitos",    3, "irene"),
    ("Rollins, que fue delineante",                        "UgxlMJpcWRHd4UIVBZN4AaABAg", "rollins",  "mitos",    4, "rollins"),
    ("Jules Acoustics nos corrigió",                       "Ugwn2adctQ7suK0SXQx4AaABAg", "jules",    "cierre",   0, "jules"),
    ("José Luis Jorge dice que perdió cinco minutos",      "UgwwlhWmsNYTVdDgXGF4AaABAg", "joseluis", "cierre",   1, "jose"),
    ("Y a lisanarea, que todavía usaba la goma",           "Ugzl5bGo9E9yZyL73Et4AaABAg", "lisa",     "cierre",   2, "lisanarea"),
]
TARJETAS = {c[2]: c for c in COMENTARIOS}

FX = []
ROTULOS = []
SFX = {}
PISTAS = []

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
