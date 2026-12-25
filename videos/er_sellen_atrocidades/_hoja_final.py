"""fx hoja con cada animación en su cuadro FINAL (FAB_FX_FINAL=1); para turno.py en Windows."""
import os, subprocess, sys
os.environ["FAB_FX_FINAL"] = "1"
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.exit(subprocess.call([sys.executable, "fab.py", "er_sellen_atrocidades", "fx", "hoja"], cwd=R))
