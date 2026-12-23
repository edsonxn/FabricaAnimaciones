"""Espera a que haya memoria comprometida libre (>= 13 GB, 1 min seguido; máx. 3 h) y lanza la selección de voz en su turno."""
import ctypes, subprocess, sys, time
class M(ctypes.Structure):
    _fields_=[("l",ctypes.c_ulong),("c",ctypes.c_ulong)]+[(n,ctypes.c_ulonglong) for n in "tp ap tpf apf tv av aev".split()]
def libre():
    m=M(); m.l=ctypes.sizeof(M); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)); return m.apf/2**30
t0=time.time(); ok=0
while ok<4:
    if time.time()-t0>10800: sys.exit("SIN MEMORIA en 3 h: %.1f GB libres"%libre())
    ok = ok+1 if libre()>=13 else 0
    time.sleep(15)
print(time.strftime("%H:%M"),"memoria libre %.1f GB, lanzo"%libre(),flush=True)
# una sola cadena: conserva su lugar en la fila entre los dos comandos
sys.exit(subprocess.call([sys.executable,"nucleo/atlas3d/turno.py","--yo","gaia_arenas_jugadas",
    "python fab.py gaia_arenas_jugadas seleccionar","python nucleo/idioma_voz.py gaia_arenas_jugadas"]))
