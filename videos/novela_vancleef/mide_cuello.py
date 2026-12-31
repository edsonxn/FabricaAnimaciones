# -*- coding: utf-8 -*-
"""Cabeza contra torso (30-dic): python mide_cuello.py <salida.json> <personaje> <toma.json[:t0-t1[:paso]]> …  (dentro de turno.py; posa sin dibujar)
Por instante relativo: giro de la cabeza respecto a los hombros (°), inclinación de la cabeza y si la cabeza cae en cuadro. Los hombros se miden con la línea ArmL-ArmR (incluye el giro de la animación, no solo el del cuerpo)."""
import json, math, os, sys, time, tope
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(A)); N = os.path.join(R, "nucleo", "atlas3d"); sys.path.insert(0, N)
JS = """([q,T])=>{const G=180/Math.PI,z=window.soloAnclas;return T.map(t=>{const m=window.medirCuerpos(t).o[q];let c=null;window.soloAnclas=()=>{};try{c=window.medirCabezas(t).o[q]}finally{window.soloAnclas=z}if(!m||!c)return null;
const r=c.r/G,a=m.p.hL,b=m.p.hR;let wx=-(a[2]-b[2]),wz=a[0]-b[0];const f=(x,y)=>Math.atan2(x*Math.sin(r)+y*Math.cos(r),x*Math.cos(r)-y*Math.sin(r))*G;let h=f(wx,wz);if(Math.abs(h)>90)h=f(-wx,-wz);const s=m.s.cab;
return [c.y,h,c.p,s[2]&&Math.abs(s[0])<1.05&&Math.abs(s[1])<1.1?1:0].map(x=>Math.round(x*10)/10)})}"""
def main(sal, q, L):
    import servidor as SV; from playwright.sync_api import sync_playwright
    pu = SV.servidor().server_address[1]; O = {}
    with sync_playwright() as p:
        for a in L:
            f, *x = a.split("|"); e = json.load(open(f, encoding="utf8")); d0 = e["de"]; t0, t1 = map(float, x[0].split("-")) if x else (0, e["a"] - d0); paso = float(x[1]) if len(x) > 1 else .1; T = [round(t0 + i * paso, 4) for i in range(int((t1 - t0) / paso + 1e-6) + 1)]; z = time.time()
            e["modulos"] = [*(e.get("modulos") or []), "/nucleo/atlas3d/mide_cuerpo.js"]; e["ancho"], e["alto"], e["calidad"] = 160, 90, "baja"; e["capas"] = [c for c in e["capas"] if c["tipo"] not in ("pro", "luces_mundo", "fogata", "motas", "vapor", "lampara")]
            tmp = os.path.join(A, "toma", f"_mc_{os.getpid()}_" + os.path.basename(f)); json.dump(e, open(tmp, "w", encoding="utf8"))
            n = None
            try:
                n, pg = tope.abre(p, f"http://127.0.0.1:{pu}/nucleo/atlas3d/atlas.html?escena=/{os.path.relpath(tmp, R).replace(os.sep, '/')}")
                er = pg.evaluate("window.ERROR||null"); r = pg.evaluate(JS, [q, [round(d0 + t, 4) for t in T]]) if not er else []; O[os.path.basename(f)] = [[t, *v] for t, v in zip(T, r) if v]; print(os.path.basename(f), len(r), "instantes", round(time.time() - z), "s", er or "", flush=True)
            except Exception as x: print(os.path.basename(f), "ERROR", str(x)[:300], flush=True)
            finally: n and n.close(); os.remove(tmp); json.dump(O, open(sal, "w"))
main(sys.argv[1], sys.argv[2], sys.argv[3:])
