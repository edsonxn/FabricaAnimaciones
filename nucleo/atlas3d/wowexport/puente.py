# -*- coding: utf-8 -*-
"""Puente PROPIO a wow.export para exportar sin clics (22-dic-2026, Gavilán): copia aparte, puerto propio y CLAVE.

  python nucleo/atlas3d/wowexport/puente.py abrir      inyecta el servidor en la COPIA, la abre y carga Retail del CDN
  python nucleo/atlas3d/wowexport/puente.py cerrar     cierra SOLO esa copia (por su carpeta)
  from puente import js; js("return 1")                corre JavaScript dentro de wow.export y devuelve lo que regrese

Nunca se toca la instalación buena (E:/Herramientas/wow.export) ni el puente de otra sesión. La copia vive en BASE (carpeta temporal
de C:): `cp -r E:/Herramientas/wow.export C:/tmp_gavilan/wowexport` y se borra entera al terminar.
Seguridad: solo 127.0.0.1, cabecera X-Clave con una clave al azar por sesión, y se rechaza todo lo que traiga Origin (= una página web)
o un Host que no sea el propio (DNS rebinding). El puente de la otra sesión no pide clave: no copiarlo tal cual.
"""
import json, os, secrets, subprocess, sys, time, urllib.error, urllib.request
BASE = os.environ.get("PUENTE_BASE", "C:/tmp_gavilan")
APP, DATOS, SALIDA, CLAVE = BASE + "/wowexport", BASE + "/datos", BASE + "/export", BASE + "/clave.txt"
PUERTO, WOW = int(os.environ.get("PUENTE_PUERTO", 9561)), "E:/wow/World of Warcraft"
INY = """<script defer type="text/javascript">/*puente*/
window.addEventListener('load',()=>{ const fs=require('fs'),cr=require('crypto'); const K=Buffer.from(fs.readFileSync(%s,'utf8').trim());
 require('http').createServer((q,r)=>{ const c=Buffer.from(String(q.headers['x-clave']||'')); 
  if(q.method!=='POST'||q.headers.origin||q.headers.host!=='127.0.0.1:%d'||c.length!==K.length||!cr.timingSafeEqual(c,K)){ r.statusCode=403; r.end('no'); q.resume(); return; }
  let b='';q.on('data',d=>b+=d);q.on('end',async()=>{ try{ const f=new Function('return (async()=>{'+b+'})()'); const v=await f(); r.end(JSON.stringify(v===undefined?null:v)); }catch(e){ r.statusCode=500; r.end(String(e&&e.stack||e)); } }); }).listen(%d,'127.0.0.1'); });
</script>"""


def js(codigo, espera=300):
    p = urllib.request.Request("http://127.0.0.1:%d" % PUERTO, codigo.encode("utf-8"), {"X-Clave": open(CLAVE).read().strip()}, method="POST")
    try:
        with urllib.request.urlopen(p, timeout=espera) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise RuntimeError(e.read().decode("utf-8", "ignore")[:600]) from None


def abrir():
    assert os.path.normcase(os.path.abspath(APP)) != os.path.normcase(r"E:\Herramientas\wow.export"), "eso es la instalación buena"
    open(CLAVE, "w").write(secrets.token_hex(24))
    h = open(APP + "/src/index.html", encoding="utf-8").read()
    if "/*puente*/" not in h:
        open(APP + "/src/index.html", "w", encoding="utf-8").write(h.replace("</head>", INY % (json.dumps(CLAVE), PUERTO, PUERTO) + "</head>", 1))
    os.makedirs(DATOS + "/Default", exist_ok=True); os.makedirs(SALIDA, exist_ok=True)
    cfg = dict(recentLocal=[], recentLegacy=[], exportDirectory=SALIDA.replace("/", "\\"), exportModelFormat="GLB", exportCharacterFormat="GLB", exportCreatureFormat="GLB",
               modelsExportAnimations=True, modelsExportApplyPose=False, mapsIncludeLiquid=True, allowCacheCollection=False)   # la recolección de caché SUBE datos del juego a un tercero: apagada
    json.dump(cfg, open(DATOS + "/Default/config.json", "w"))
    subprocess.Popen([APP.replace("/", "\\") + "\\wow.export.exe", "--user-data-dir=" + DATOS.replace("/", "\\")], creationflags=0x8 | 0x200, close_fds=True)
    for _ in range(40):
        time.sleep(1)
        try: js("return 1", 5); break
        except Exception: pass
    print("puente vivo:", js("return [process.execPath, nw.App.dataPath, Object.keys(require_modules()).length]"), flush=True)


def cargar(origen="cdn", espera=420):
    """Carga Retail: «cdn» (la viva, ~1425 archivos de índice en caché) o «local» (WOW). 22-dic: la local 12.1.5 truena en Creatures porque
    Blizzard ya borró del CDN sus archivos sueltos (404); con «cdn» cargó la 12.1.7 completa."""
    n = js("const v=require_core().view; v.config.allowCacheCollection=false; return v.casc&&!v.isLoading?v.casc.getBuildName():null")
    if n:
        print("ya estaba cargado:", n, flush=True); return
    if origen == "local":
        js("""const v=require_core().view; v.config.recentLocal=[{path:%s,product:'wow'}]; await new Promise(r=>setTimeout(r,800));
const e=document.querySelector('.source-last-opened .link'); if(!e) throw new Error('sin enlace de instalación'); e.click(); return 1""" % json.dumps(WOW))
    else:
        print(js("""const v=require_core().view,w=ms=>new Promise(r=>setTimeout(r,ms)); for(let i=0;i<40&&!v.selectedCDNRegion;i++) await w(500);
for(let i=0;i<160&&!v.availableRemoteBuilds;i++){ const c=document.querySelector('#source-remote'); if(c&&!v.isBusy&&i%16===4) c.click(); await w(500); } if(!v.availableRemoteBuilds) throw new Error('sin versiones: '+(v.toast&&v.toast.message));
const b=v.availableRemoteBuilds.find(x=>/^World of Warcraft \\d/.test(x.label)); if(!b) throw new Error(v.availableRemoteBuilds.map(x=>x.label).join(' | '));
[...document.querySelectorAll('input[type=button]')].find(x=>x.value===b.label).click(); return b.label""", 90), flush=True)
    t0 = time.time()
    while time.time() - t0 < espera:
        time.sleep(3)
        e = js("const v=require_core().view; return [v.isLoading, v.loadingTitle, v.loadingProgress, v.casc?v.casc.getBuildName():null, v.toast&&v.toast.message, v.activeModule&&v.activeModule.__name]")
        if e[3] and not e[0] and e[5] == "tab_home": print("cargado:", e[3], "%.0f s" % (time.time() - t0), flush=True); return
        if e[4] and "Unable" in e[4]: raise RuntimeError(e[4])
    raise RuntimeError("no cargó: %s" % e)


def cerrar():
    ps = "Get-CimInstance Win32_Process -Filter \"Name='wow.export.exe'\" | Where-Object { $_.ExecutablePath -like '%s*' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -Confirm:$false }" % APP.replace("/", "\\")
    subprocess.run(["powershell", "-NoProfile", "-Command", ps]); print("cerrada la copia de", APP)


if __name__ == "__main__":
    dict(abrir=lambda: (abrir(), cargar()), cargar=cargar, cerrar=cerrar)[sys.argv[1]]()
