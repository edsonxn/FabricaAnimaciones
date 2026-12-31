import sys,json,time,os
R="C:/FabricaAnimaciones"; sys.path.insert(0,R+"/nucleo/atlas3d"); import servidor as S
from playwright.sync_api import sync_playwright
e=json.load(open(R+"/videos/novela_vancleef/toma/sopa.json",encoding="utf8")); e["modulos"]+=["/nucleo/atlas3d/mide_cuerpo.js"]; e["ancho"],e["alto"],e["calidad"]=160,90,"baja"; e["capas"]=[c for c in e["capas"] if c["tipo"] in("mundo","planos") or c.get("id") in("ga","gb","hope","marda")]
json.dump(e,open(R+"/videos/novela_vancleef/toma/_dep.json","w",encoding="utf8")); s=S.servidor(); pu=s.server_address[1]
with sync_playwright() as p:
    b=p.chromium.launch(channel="msedge",args=["--disable-gpu","--use-angle=swiftshader","--enable-unsafe-swiftshader","--explicitly-allowed-ports=1-65535"]); pg=b.new_page(viewport=dict(width=160,height=90)); pg.on("console",lambda m: ("ga" in m.text or m.type in("warning","error")) and print(m.type,m.text[:300])); pg.on("pageerror",lambda x:print("ERR",str(x)[:300]))
    pg.goto(f"http://127.0.0.1:{pu}/nucleo/atlas3d/atlas.html?escena=/videos/novela_vancleef/toma/_dep.json"); t0=time.time()
    while time.time()-t0<200 and not pg.evaluate("window.LISTO===true||!!window.ERROR"): pg.wait_for_timeout(500)
    print(pg.evaluate("window.ERROR||null")); print(json.dumps(pg.evaluate("""()=>{soloAnclas(1);let o=[];ESCENA3D.traverse(q=>{if(q.name==='actor_ga')q.traverse(b=>{if(/bone_(16|24|33|3|Pelvis|EXP_C1_Pelvis1|SpineLow|Root)(_p|$)/.test(b.name))o.push([b.name,b.type,b.quaternion.toArray().map(x=>+x.toFixed(2)),b.parent.name])})});return o}"""),indent=None)); b.close()
os.remove(R+"/videos/novela_vancleef/toma/_dep.json")
