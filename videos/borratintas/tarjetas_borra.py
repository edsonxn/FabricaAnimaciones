# -*- coding: utf-8 -*-
"""Carga la tabla de comentarios de ESTE video (efectos.py de la carpeta; `import efectos` traería el de nucleo/)."""
import importlib.util
import os

_spec = importlib.util.spec_from_file_location("efectos_borra", os.path.join(os.path.dirname(os.path.abspath(__file__)), "efectos.py"))
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)
TARJETAS = _m.TARJETAS
COMENTARIOS = _m.COMENTARIOS
