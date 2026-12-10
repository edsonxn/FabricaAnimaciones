# -*- coding: utf-8 -*-
"""EL CELULAR DESDE LA PC por depuración inalámbrica (adb por wifi). Pedido del usuario, 10-dic-2026: su POCO X7 Pro
(HyperOS) siempre conectado a la PC para manejarlo desde aquí: espacio, apps grandes, desinstalar, instalar, captura.

UNA SOLA VEZ (en el cel, lo hace el usuario):
  1. Ajustes → Sobre el teléfono → tocar 7 veces «Versión del SO» (HyperOS) → «Eres desarrollador».
  2. Ajustes → Ajustes adicionales → Opciones de desarrollador: encender «Depuración USB», «Depuración inalámbrica» y,
     para que la PC pueda instalar y tocar, «Instalar vía USB» y «Depuración USB (ajustes de seguridad)» (Xiaomi las pide
     con la cuenta Mi y SIM puesta).
  3. «Depuración inalámbrica» → «Vincular dispositivo con código»: el cel enseña IP:puerto y un código de 6 cifras. El
     USUARIO corre en la PC:  python fab.py cel vincular <IP:puerto> <código>   (el código es suyo: Claude no lo teclea).
Desde ahí la PC es de confianza. El puerto de conexión cambia cada vez que se reactiva la depuración inalámbrica, así que
`conectar` lo busca solo por mDNS (anuncio _adb-tls-connect) y, de respaldo, en la IP que Rayo vio la última vez.

  python fab.py cel                     estado: conectado o no, modelo, batería y espacio
  python fab.py cel conectar            lo busca y se conecta (mDNS → última IP conocida → IP de Rayo)
  python fab.py cel vigilar             se queda reconectando cada 60 s (para arrancar con Windows; sin ventana: pythonw)
  python fab.py cel vincular IP:PUERTO CODIGO     el emparejamiento (una vez; lo corre el usuario)
  python fab.py cel espacio             almacenamiento: total/libre, por tipo y las carpetas más pesadas de /sdcard
  python fab.py cel apps [N]            las N apps que más ocupan (app + datos + caché), de terceros y del sistema
  python fab.py cel desinstalar <paquete> --si          quita una app (las del sistema solo para este usuario: reversible)
  python fab.py cel restaurar <paquete>                 devuelve una app del sistema quitada con desinstalar
  python fab.py cel cache --si          borra la caché de TODAS las apps (pm trim-caches; no toca datos ni fotos)
  python fab.py cel instalar <apk>      instala o actualiza una APK
  python fab.py cel captura [archivo]   captura de pantalla del cel (por defecto en nucleo/datos/cel/)
  python fab.py cel adb <args…>         cualquier comando de adb contra el cel

Nada destructivo corre sin --si. Lo que se conecta queda en nucleo/datos/cel/estado.json.
"""
import json
import os
import re
import subprocess
import sys
import time

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATOS = os.path.join(RAIZ, "nucleo", "datos", "cel")
ESTADO = os.path.join(DATOS, "estado.json")
ADB = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Android", "Sdk", "platform-tools", "adb.exe")
if not os.path.exists(ADB):
    ADB = "adb"
RAYO_LOG = os.path.join(os.environ.get("APPDATA", ""), "Rayo", "log.txt")


def adb(*args, serial=None, tiempo=60):
    cmd = [ADB] + (["-s", serial] if serial else []) + list(args)
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=tiempo)
        return r.returncode, (r.stdout or "") + (r.stderr or "")
    except subprocess.TimeoutExpired:
        return 1, "tardó demasiado"


def leer_estado():
    try:
        return json.load(open(ESTADO, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def guardar_estado(**kw):
    os.makedirs(DATOS, exist_ok=True)
    e = leer_estado(); e.update(kw)
    json.dump(e, open(ESTADO, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def conectados():
    """Seriales de dispositivos en «device» (no offline/unauthorized)."""
    _, s = adb("devices")
    return [ln.split()[0] for ln in s.splitlines()[1:] if ln.strip().endswith("device")]


def ip_rayo():
    try:
        with open(RAYO_LOG, encoding="utf-8", errors="replace") as f:
            ips = re.findall(r"Conectado: .*?\((\d+\.\d+\.\d+\.\d+)\)", f.read()[-200_000:])
        return ips[-1] if ips else None
    except OSError:
        return None


def mdns():
    """[(nombre, ip:puerto)] de los anuncios _adb-tls-connect (depuración inalámbrica encendida y ya vinculada)."""
    _, s = adb("mdns", "services", tiempo=15)
    out = []
    for ln in s.splitlines():
        m = re.search(r"^(\S+)\s+_adb-tls-connect\._tcp\.?\s+(\d+\.\d+\.\d+\.\d+:\d+)", ln.strip())
        if m:
            out.append((m.group(1), m.group(2)))
    return out


def puertos_abiertos(ip, desde=30000, hasta=50000):
    """Puertos TCP abiertos de la IP (la depuración inalámbrica escucha en uno al azar de ~30000-50000). ~10 s."""
    import concurrent.futures as cf
    import socket

    def prueba(p):
        c = socket.socket(); c.settimeout(0.4)
        try:
            c.connect((ip, p)); return p
        except OSError:
            return None
        finally:
            c.close()
    with cf.ThreadPoolExecutor(400) as ex:
        return [p for p in ex.map(prueba, range(desde, hasta)) if p]


def conectar(callado=False):
    """Serial del cel conectado, o None. Prueba: ya conectado → mDNS → última dirección → IP de Rayo con su último puerto."""
    ya = conectados()
    if ya:
        return ya[0]
    e = leer_estado()
    candidatos = [d for _, d in mdns()]
    if e.get("serial"):
        candidatos.append(e["serial"])
    ip = ip_rayo()
    if ip and e.get("puerto"):
        candidatos.append(f"{ip}:{e['puerto']}")
    for c in dict.fromkeys(candidatos):
        _, s = adb("connect", c, tiempo=12)
        if "connected" in s and "cannot" not in s and "failed" not in s.lower():
            time.sleep(1)
            if c in conectados() or conectados():
                serial = conectados()[0]
                guardar_estado(serial=serial, puerto=serial.split(":")[-1] if ":" in serial else e.get("puerto"),
                               conectado=time.strftime("%Y-%m-%d %H:%M:%S"))
                if not callado:
                    print(f"● conectado al cel: {serial}")
                return serial
    # 10-dic-2026: el POCO no siempre anuncia _adb-tls-connect por mDNS → se busca el puerto abierto en su IP
    for ip in dict.fromkeys(x for x in (e.get("serial", "").split(":")[0], ip_rayo()) if x):
        for puerto in puertos_abiertos(ip):
            _, s = adb("connect", f"{ip}:{puerto}", tiempo=12)
            if "connected" in s and "cannot" not in s:
                time.sleep(1)
                if conectados():
                    serial = conectados()[0]
                    guardar_estado(serial=serial, puerto=puerto, conectado=time.strftime("%Y-%m-%d %H:%M:%S"))
                    if not callado:
                        print(f"● conectado al cel: {serial} (puerto hallado buscando)")
                    return serial
    if not callado:
        print("○ no encontré el cel. ¿Está en el wifi de la casa con «Depuración inalámbrica» encendida? "
              "(si nunca se vinculó: python fab.py cel vincular IP:PUERTO CODIGO; ver `python fab.py cel ayuda`)")
    return None


def sh(serial, comando, tiempo=60):
    return adb("shell", comando, serial=serial, tiempo=tiempo)[1]


def gb(b):
    return f"{b / 1e9:.1f} GB" if b >= 1e9 else f"{b / 1e6:.0f} MB"


def estado(serial):
    p = lambda k: sh(serial, f"getprop {k}").strip()
    print(f"● {p('ro.product.marketname') or p('ro.product.model')} · Android {p('ro.build.version.release')} · {serial}")
    bat = sh(serial, "dumpsys battery")
    niv = re.search(r"level: (\d+)", bat); carga = re.search(r"AC powered: true|USB powered: true|Wireless powered: true", bat)
    if niv:
        print(f"  batería {niv.group(1)} %" + (" (cargando)" if carga else ""))
    df = sh(serial, "df -k /data").splitlines()
    if len(df) > 1:
        c = df[-1].split()
        tot, usado, libre = int(c[1]) * 1024, int(c[2]) * 1024, int(c[3]) * 1024
        print(f"  espacio: {gb(libre)} libres de {gb(tot)} ({usado * 100 // max(tot, 1)} % usado)")


def diskstats(serial):
    s = sh(serial, "dumpsys diskstats", tiempo=90)
    def lista(nombre):
        m = re.search(nombre + r": \[(.*?)\]", s)
        return [x.strip().strip('"') for x in m.group(1).split(",")] if m and m.group(1).strip() else []
    return s, lista


def espacio(serial):
    estado(serial)
    s, _ = diskstats(serial)
    tipos = [("Fotos", "Photos Size"), ("Videos", "Videos Size"), ("Audio", "Audio Size"), ("Descargas", "Downloads Size"),
             ("Apps (instaladas)", "App Size"), ("Datos de apps", "App Data Size"), ("Caché de apps", "App Cache Size"),
             ("Otros", "Other Size")]          # «System Size» de HyperOS sale mayor que el disco (528 GB en 512): no se enseña
    print("  por tipo:")
    for n, k in tipos:
        m = re.search(k + r": (\d+)", s)
        if m:
            print(f"    {n:<20} {gb(int(m.group(1))):>9}")
    print("  carpetas más pesadas de /sdcard:")
    du = sh(serial, "du -sk /sdcard/* /sdcard/Android/media/* 2>/dev/null", tiempo=180)
    filas = []
    for ln in du.splitlines():
        c = ln.split("\t", 1)
        if len(c) == 2 and c[0].isdigit():
            filas.append((int(c[0]) * 1024, c[1]))
    for b, ruta in sorted(filas, reverse=True)[:15]:
        print(f"    {gb(b):>9}  {ruta}")


def apps(serial, n=30):
    s, lista = diskstats(serial)
    nombres, tam, datos, cache = lista("Package Names"), lista("App Sizes"), lista("App Data Sizes"), lista("Cache Sizes")
    terceros = set(re.findall(r"package:(\S+)", sh(serial, "pm list packages -3")))
    filas = []
    for i, nom in enumerate(nombres):
        try:
            a, d, c = int(tam[i]), int(datos[i]), int(cache[i])
        except (IndexError, ValueError):
            continue
        filas.append((a + d + c, a, d, c, nom))
    if not filas:
        print("diskstats no dio tamaños por app (HyperOS a veces los calcula tarde): vuelve a intentar en unos minutos")
        return
    print(f"  {'total':>9} {'app':>9} {'datos':>9} {'caché':>9}  paquete")
    for t, a, d, c, nom in sorted(filas, reverse=True)[:n]:
        print(f"  {gb(t):>9} {gb(a):>9} {gb(d):>9} {gb(c):>9}  {nom}{'' if nom in terceros else '   (sistema)'}")


def main():
    a = sys.argv[1:]
    q = a[0] if a else "estado"
    if q in ("ayuda", "-h", "--help"):
        print(__doc__); return
    if q == "vincular":
        if len(a) < 3:
            sys.exit("Uso: python fab.py cel vincular IP:PUERTO CODIGO  (lo que enseña «Vincular dispositivo con código»)")
        rc, s = adb("pair", a[1], a[2], tiempo=30)
        print(s.strip())
        if "Successfully" in s:
            guardar_estado(vinculado=time.strftime("%Y-%m-%d %H:%M:%S"), ip=a[1].split(":")[0])
            print("Vinculado. Ahora: python fab.py cel conectar")
        return
    if q == "vigilar":
        print("vigilando el cel (reconecta cada 60 s; Ctrl+C para salir)")
        while True:
            try:
                conectar(callado=True)
            except Exception:  # noqa: BLE001 — el vigía no se cae
                pass
            time.sleep(60)
    serial = conectar(callado=(q != "conectar"))
    if not serial:
        if q != "conectar":
            conectar()
        sys.exit(1)
    if q in ("estado", "conectar"):
        estado(serial)
    elif q == "espacio":
        espacio(serial)
    elif q == "apps":
        apps(serial, int(a[1]) if len(a) > 1 and a[1].isdigit() else 30)
    elif q == "desinstalar":
        if len(a) < 2:
            sys.exit("Uso: python fab.py cel desinstalar <paquete> --si")
        pkg = a[1]
        terceros = set(re.findall(r"package:(\S+)", sh(serial, "pm list packages -3")))
        if "--si" not in a:
            sys.exit(f"Esto quitaría {pkg} {'(app instalada: se borran sus datos)' if pkg in terceros else '(del sistema: solo para este usuario, se devuelve con restaurar)'}. Repite con --si.")
        cmd = ("uninstall", pkg) if pkg in terceros else ("shell", "pm", "uninstall", "-k", "--user", "0", pkg)
        print(adb(*cmd, serial=serial, tiempo=120)[1].strip())
    elif q == "restaurar":
        print(sh(serial, f"cmd package install-existing {a[1]}").strip())
    elif q == "cache":
        if "--si" not in a:
            sys.exit("Borra la caché de TODAS las apps (no toca datos, fotos ni sesiones). Repite con --si.")
        antes = re.search(r"App Cache Size: (\d+)", diskstats(serial)[0])
        print(sh(serial, "pm trim-caches 999G", tiempo=300).strip() or "caché borrada")
        if antes:
            print(f"(antes había {gb(int(antes.group(1)))} de caché; el número nuevo lo da `cel espacio` en unos minutos)")
    elif q == "instalar":
        print(adb("install", "-r", a[1], serial=serial, tiempo=300)[1].strip())
    elif q == "captura":
        destino = a[1] if len(a) > 1 else os.path.join(DATOS, "captura_" + time.strftime("%Y%m%d_%H%M%S") + ".png")
        os.makedirs(os.path.dirname(os.path.abspath(destino)), exist_ok=True)
        with open(destino, "wb") as f:
            subprocess.run([ADB, "-s", serial, "exec-out", "screencap", "-p"], stdout=f, timeout=60)
        print(destino)
    elif q == "adb":
        rc, s = adb(*a[1:], serial=serial, tiempo=600)
        print(s.rstrip()); sys.exit(rc)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
