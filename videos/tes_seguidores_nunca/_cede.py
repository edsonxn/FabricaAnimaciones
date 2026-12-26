"""Espera hasta que cod_perturbadores no tenga ningún turno en la fila (reparto del 25-dic, sesión «Buenos días»). --ver: solo lista."""
import glob, json, os, sys, time, ctypes
COLA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "nucleo", "datos", "maquina", "cola", "turno_*.json")
def vivo(pid):
    h = ctypes.windll.kernel32.OpenProcess(0x1000, False, int(pid))
    if not h: return False
    c = ctypes.c_ulong(); ctypes.windll.kernel32.GetExitCodeProcess(h, ctypes.byref(c)); ctypes.windll.kernel32.CloseHandle(h)
    return c.value == 259
def fila():
    o = []
    for f in glob.glob(COLA):
        try: d = json.load(open(f, encoding="utf-8"))
        except Exception: continue
        if vivo(d["pid"]): o.append((d["yo"], d.get("estado"), str(d["comandos"][0])[:90]))
    return o
if "--ver" in sys.argv:
    for x in fila(): print(*x, sep=" | ")
else:
    libre = 0
    while libre < 2:                       # dos lecturas seguidas sin CoD
        libre = 0 if any(x[0] == "cod_perturbadores" and x[1] != "corriendo" for x in fila()) else libre + 1
        if libre < 2: time.sleep(20)
