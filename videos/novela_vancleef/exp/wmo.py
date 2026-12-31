# -*- coding: utf-8 -*-
"""Saca WMO y M2 por el puente propio: python wmo.py wmo <id>… | m2 <id>…  → exp/crudo/<nombre>.glb (+ .dood.json con los objetos colocados)"""
import json, os, sys, time
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A + "/../../../nucleo/atlas3d/wowexport"); from puente import js
OUT = A.replace("\\", "/") + "/crudo"; os.makedirs(OUT, exist_ok=True)
H = "const h=new Proxy({},{get:(t,k)=>k==='isCancelled'?()=>false:k==='then'?undefined:()=>{}});"
for i in sys.argv[2:]:
    t = time.time()
    try:
        if sys.argv[1] == "wmo":
            r = js(H + """const c=require_core(),v=c.view; Object.assign(v.config,{enableSharedTextures:false,overwriteFiles:true,modelsExportTextures:true}); const id=%s,LF=require_listfile(),W=require_WMOExporter();
const nom=LF.getByID(id).split('/').pop().replace('.wmo',''); const e=new W(await v.casc.getFile(id),id); await e.exportAsGLTF('%s/'+nom+'.glb',h,'glb'); const w=e.wmo;
const D=(w.doodads||[]).map(d=>({f:LF.getByID(w.fileDataIDs?w.fileDataIDs[d.offset]:0)||(w.doodadNames&&w.doodadNames[d.offset])||String(d.offset),id:w.fileDataIDs?w.fileDataIDs[d.offset]:0,p:d.position,q:d.rotation,s:d.scale}));
require('fs').writeFileSync('%s/'+nom+'.dood.json',JSON.stringify({sets:w.doodadSets,D})); return [nom,w.groupCount,D.length]""" % (i, OUT, OUT), 280)
        else:
            r = js(H + """const v=require_core().view; Object.assign(v.config,{enableSharedTextures:false,overwriteFiles:true,modelsExportTextures:true,modelsExportAnimations:true}); const id=%s,LF=require_listfile(),M=require_M2Exporter(); const p=LF.getByID(id)||('f'+id); const nom=p.split('/').pop().replace('.m2','');
const e=new M(await v.casc.getFile(id),[],id); await e.exportAsGLTF('%s/'+nom+'.glb',h,'glb'); return [p]""" % (i, OUT), 280)
        print(i, r, "%.0f s" % (time.time() - t), flush=True)
    except Exception as x: print(i, "ERROR", str(x)[:300], flush=True)
