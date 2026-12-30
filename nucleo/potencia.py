# -*- coding: utf-8 -*-
"""Modo de máxima potencia = «🚀 Modo turbo», con interruptor en la ventana ⚡ Máquina (30-dic-2026, Edson: «un modo de alto rendimiento… y dedicar la potencia a la fábrica»).

  python fab.py potencia            cómo está: uso, quién gasta, si el modo está puesto
  python fab.py potencia on | off   ponerlo / quitarlo (todo se regresa)

on = plan de energía «Alto rendimiento» + los programas de acompañamiento (Rayo, Puente TV, Drive, Enlace Móvil, ventanas del
panel, monitores) pasan DETRÁS de la fábrica en el procesador: siguen abiertos y solo usan lo que la fábrica deja. No cierra
nada, no apaga servicios de Windows ni toca el antivirus. También suelta búsquedas de archivos olvidadas: huérfanas (quien las
lanzó ya no existe) y con más de 30 min de procesador gastado.
Lo que más rinde no es esto sino nucleo/atlas3d/carril_cpu.py: lo que no usa la GPU corre a la vez que la fila.
"""
import json
import os
import re
import subprocess
import sys
import time

import psutil

AQUI = os.path.dirname(os.path.abspath(__file__))
ESTADO = os.path.join(AQUI, "datos", "maquina", "potencia.json")
ALTO = "8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c"
APPS = re.compile(r"^(Rayo|PuenteTV|GoogleDriveFS|CrossDeviceService|PhoneExperienceHost|Widgets|WidgetService|SearchHost|"
                  r"OneDrive|Taskmgr|NVIDIA Overlay)\.exe$", re.I)
LINEAS = re.compile(r"cnb\.monitor_server|carrusel_pc|[\\/]Rayo[\\/]WebView2|PuenteTV[\\/]WebView2|DriveFS[\\/]webview2|"
                    r"Client\.CBS_\w+[\\/]LocalState[\\/]EBWebView", re.I)
BUSCA = re.compile(r"^(find|grep|rg|fd|where)\.exe$", re.I)
BAJA, NORMAL = psutil.BELOW_NORMAL_PRIORITY_CLASS, psutil.NORMAL_PRIORITY_CLASS


def leer():
    try:
        with open(ESTADO, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def guardar(d):
    os.makedirs(os.path.dirname(ESTADO), exist_ok=True)
    with open(ESTADO + ".tmp", "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    os.replace(ESTADO + ".tmp", ESTADO)


def plan(guid=None):
    r = subprocess.run(["powercfg", "/setactive", guid] if guid else ["powercfg", "/getactivescheme"], capture_output=True)
    m = re.search(rb"[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}", r.stdout)
    return m.group().decode() if m else ""


def acompanantes():
    for p in psutil.process_iter(["pid", "name"]):
        try:
            n = p.info["name"] or ""
            if APPS.match(n) or (n.lower() in ("msedgewebview2.exe", "chrome.exe", "python.exe", "pythonw.exe")
                                 and LINEAS.search(" ".join(p.cmdline()))):
                yield p
        except (psutil.Error, OSError):
            pass


def olvidadas():
    """Búsquedas huérfanas con > 30 min de CPU: nadie va a leer lo que encuentren."""
    for p in psutil.process_iter(["pid", "name", "ppid"]):
        try:
            c = p.cpu_times()
            if BUSCA.match(p.info["name"] or "") and c.user + c.system > 1800 and p.parent() is None:
                yield p
        except (psutil.Error, OSError):
            pass


def on():
    """Responde al instante; los programas de acompañamiento se acomodan en segundo plano (con el procesador lleno tarda ~30 s)."""
    d = leer()
    if not d.get("on"):
        d = dict(on=True, desde=time.time(), plan=plan(), procs={})
    d["turbo"] = True                                       # los renders del Atlas se reparten (nucleo/atlas3d/turbo.py)
    guardar(d)
    if plan() != ALTO:
        plan(ALTO)
    subprocess.Popen([sys.executable, os.path.abspath(__file__), "barrido"], creationflags=0x08000000, stdin=subprocess.DEVNULL,
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("MODO TURBO puesto: energía al máximo; los programas de acompañamiento pasan detrás de la fábrica en unos segundos.")


def barrido():
    for p in acompanantes():
        try:
            k, antes = f"{p.pid}:{p.create_time():.0f}", int(p.nice())
            d = leer()
            if not d.get("on"):                            # lo apagaron a medio barrido
                return
            if antes in (NORMAL, BAJA) and k not in d["procs"]:
                d["procs"][k] = NORMAL                     # se anota ANTES de moverlo: así `off` siempre sabe regresarlo
                guardar(d)
                p.nice(BAJA)
        except (psutil.Error, OSError):
            pass
    for p in olvidadas():
        try:
            p.kill()
        except (psutil.Error, OSError):
            pass


def off():
    d = leer()
    n = 0
    for k, antes in (d.get("procs") or {}).items():
        pid, nac = k.split(":")
        try:
            p = psutil.Process(int(pid))
            if f"{p.create_time():.0f}" == nac:
                p.nice(antes)
                n += 1
        except (psutil.Error, OSError):
            pass
    if d.get("plan") and d["plan"] != plan():
        plan(d["plan"])
    guardar(dict(on=False))
    print(f"Modo normal: {n} procesos como estaban.")


def estado():
    d = leer()
    a = {}
    for p in psutil.process_iter(["pid", "name"]):
        try:
            c = p.cpu_times()
            a[p.pid] = (p, c.user + c.system)
        except psutil.Error:
            pass
    psutil.cpu_percent()
    t = time.time()
    time.sleep(8)
    uso, dt, g = psutil.cpu_percent(), time.time() - t, {}
    for p, c0 in a.values():
        try:
            c = p.cpu_times()
            if p.pid:
                g[p.info["name"]] = g.get(p.info["name"], 0) + (c.user + c.system - c0) / dt / psutil.cpu_count() * 100
        except psutil.Error:
            pass
    m = psutil.virtual_memory()
    print(f"Máxima potencia: {'SÍ' if d.get('on') else 'no'} · procesador {uso:.0f} % · RAM libre {m.available / 2**30:.1f} de {m.total / 2**30:.0f} GB")
    for n, v in sorted(g.items(), key=lambda x: -x[1])[:8]:
        print(f"  {v:5.1f} %  {n}")


if __name__ == "__main__":
    q = (sys.argv[1:] or ["estado"])[0].lower()
    if q not in ("on", "off", "estado", "barrido"):
        print(__doc__)
        sys.exit(2)
    {"on": on, "off": off, "estado": estado, "barrido": barrido}[q]()
