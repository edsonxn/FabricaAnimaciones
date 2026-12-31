# Yermo CEDE EL PASO (Edson, 29-dic: Runa → novela → Yermo): espera a que Runa y la novela no tengan nada formado ni corriendo y a que
# haya RAM libre (29-dic: el vigilante mató `seleccionar` con 5,6 GB libres).   python _espera_ram.py <GB libres> [minutos máx.; 0 = sin tope]
import sys, time, json, urllib.request, psutil
VAN_ANTES = ()                       # 31-dic, Edson: «Termina yermo primero»; antes esperaba a Runa y a la novela. La fila de turno.py manda.
gb = float(sys.argv[1]); mins = float(sys.argv[2]) if len(sys.argv) > 2 else 0; t0 = time.time(); ok = 0


def ocupada():
    try:
        d = json.load(urllib.request.urlopen("http://127.0.0.1:8765/api/v2/maquina?mini=1", timeout=20))
    except Exception:
        return True                                         # sin panel no se sabe: esperar
    return any((x or {}).get("video") in VAN_ANTES for k in ("cola", "trabajos") for x in d.get(k) or [])


while not mins or time.time() - t0 < mins * 60:
    ok = ok + 1 if psutil.virtual_memory().available / 2**30 >= gb and not ocupada() else 0
    if ok >= 3:
        print("paso libre", time.strftime("%H:%M"), flush=True); sys.exit(0)
    time.sleep(20)
print("se acabó la espera sin paso libre", flush=True); sys.exit(1)
