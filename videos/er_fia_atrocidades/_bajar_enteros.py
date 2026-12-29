# -*- coding: utf-8 -*-
"""Pendientes de busquedas.json SIN una peticion por trozo: baja cada video entero una vez (cache fuera del repo) y corta en local.
   python _bajar_enteros.py [vueltas]   · muro «not a bot»: espera 5 min y sigue con lo que falte. Trozo = [desde, desde + dur beat + .3]."""
import json, os, re, subprocess, sys, time
AQ=os.path.dirname(os.path.abspath(__file__)); os.chdir(AQ)
C=os.environ.get("CACHE_YT") or r"X:\FabricaPesados\videos\er_fia_atrocidades\_cache"; os.makedirs(C,exist_ok=True)
env=dict(os.environ,PYTHONIOENCODING="utf-8",PYTHONUTF8="1")
bs={b["id"]:b for b in json.load(open("beats.json",encoding="utf-8"))}
def pend():
    bq=json.load(open("busquedas.json",encoding="utf-8")); g={}
    for i,b in bs.items():
        if not os.path.exists(f"medios/{i}.mp4"):
            v=re.search(r"(?:youtu\.be/|v=)([\w-]{11})",bq[i]["url"]).group(1); g.setdefault(v,[]).append((i,float(bq[i]["desde"])))
    return dict(sorted(g.items(),key=lambda x:-len(x[1])))
def entero(v):
    f=os.path.join(C,v+".mp4")
    if os.path.exists(f): return f,""
    r=subprocess.run(["yt-dlp","https://www.youtube.com/watch?v="+v,"-f","bv*[height<=1080][vcodec^=avc1]+ba[ext=m4a]/bv*[height<=1080]+ba/b","--merge-output-format","mp4","-o",f,"--no-warnings","--no-playlist","--quiet"],capture_output=True,text=True,encoding="utf-8",errors="replace",env=env)
    return (f if os.path.exists(f) else None),(r.stderr or "")[-160:].strip()
for vuelta in range(int(sys.argv[1]) if len(sys.argv)>1 else 12):
    g=pend()
    if not g: break
    print(f"== vuelta {vuelta+1}: faltan {sum(map(len,g.values()))} clips de {len(g)} videos",flush=True); muro=False
    for v,l in g.items():
        f,e=entero(v)
        if not f:
            print(" FALLO",v,[i for i,_ in l],e,flush=True)
            if "bot" in e or "429" in e: muro=True; break
            continue
        for i,d in l:
            n=round(bs[i]["t1"]-bs[i]["t0"]+.3,3); t=f"medios/_t_{i}.mp4"
            r=subprocess.run(["ffmpeg","-y","-v","error","-ss",f"{d:.2f}","-i",f,"-t",f"{n}","-map","0:v:0","-map","0:a:0?","-vf","scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-threads","4","-c:a","aac","-b:a","160k","-ar","48000","-ac","2",t],capture_output=True,text=True)
            dur=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",t],capture_output=True,text=True).stdout.strip() if os.path.exists(t) else "0"
            if r.returncode or (float(dur) if re.match(r"^[\d.]+$",dur) else 0)<n-.6: print(" CORTO",i,v,d,dur,"de",n,r.stderr[-120:],flush=True); os.path.exists(t) and os.remove(t); continue
            os.replace(t,f"medios/{i}.mp4")
            fu=json.load(open("fuentes.json",encoding="utf-8")); fu[i]={"video":v,"desde":d,"url":f"https://youtu.be/{v}?t={int(d)}","fijo":True}
            json.dump(fu,open("fuentes.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
        print(" ok",v,len(l),flush=True); time.sleep(4)
    if muro: time.sleep(300)
print("FIN: faltan",{v:[i for i,_ in l] for v,l in pend().items()})
