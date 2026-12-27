"""Espera (máx. 40 min) a que haya >= 14 GB de memoria comprometida libre y a que _arregla1.sh haya terminado."""
import ctypes, os, time
class M(ctypes.Structure):
    _fields_ = [("n", ctypes.c_ulong), ("l", ctypes.c_ulong)] + [(x, ctypes.c_ulonglong) for x in ("tp", "ap", "tc", "ac", "tv", "av", "e")]
def libre():
    m = M(); m.n = ctypes.sizeof(M); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)); return m.ac / 2**30
fin = time.time() + 2400
log = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_arregla1.log")
def listo():
    t = open(log, encoding="utf-8", errors="replace").read()
    return "LISTO_ARREGLO" in t or "FALL" in t
while time.time() < fin and not (listo() and libre() >= 14):
    time.sleep(10)
print(f"memoria libre {libre():.1f} GB, arreglo cerrado: {listo()}")
