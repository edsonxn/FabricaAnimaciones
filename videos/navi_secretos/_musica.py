"""Corre armar_musica_ost.py desde la carpeta del video (turno.py lanza desde la raíz)."""
import os, runpy, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.argv = ["armar_musica_ost.py"]
runpy.run_path("armar_musica_ost.py", run_name="__main__")
