# -*- coding: utf-8 -*-
"""Clips fijados a mano (video@segundo) para los beats que se ven. Escribe busquedas.json y borra solo los clips míos que cambian."""
import json, os, shutil, time, sys
F = {4:("Yvit-y3XB-w",140),6:("3Y53rHTahck",58.5),7:("3Y53rHTahck",92.3),11:("3Y53rHTahck",166),12:("jqR5wMvt-Ms",869.5),
15:("jqR5wMvt-Ms",860),16:("sX8Po3c918A",312),17:("WDNTk3vRC18",24),18:("WDNTk3vRC18",210),19:("WDNTk3vRC18",108),21:("95pVVMAfoPQ",6),
22:("I35bNsuAf7I",20),23:("I35bNsuAf7I",52),25:("x804YF6jMJ8",199.2),26:("I35bNsuAf7I",74.5),27:("z-nCEiVx0m8",114),28:("UCRLmfLOYTM",40.5),
31:("z-nCEiVx0m8",80),33:("kQpL1Gslk70",82),34:("kQpL1Gslk70",204.6),35:("kQpL1Gslk70",22.8),36:("I2IM2zlzzX0",3),39:("y_ZLjbwth1U",134),
52:("Wqw6yQPDqKI",421.5),62:("tjqtSptZ0q8",364),63:("VS-YWlcCO_Y",64),64:("Dcjt4SuYrPg",160),65:("2b7LRNfRL2k",157),66:("MP_PAg78eTc",28.5),
67:("LLss-7SPQ-o",586),72:("x804YF6jMJ8",217),73:("8XwCKviX1ME",86),74:("LLss-7SPQ-o",664)}
if __name__ == "__main__":
    q=json.load(open("busquedas.json",encoding="utf8")); fu=json.load(open("fuentes.json",encoding="utf8")); os.makedirs("medios/_respaldo",exist_ok=True); n=0
    for k,(v,d) in F.items():
        i=f"scene-{k:03d}"; q[i]=dict(url=f"https://youtu.be/{v}",desde=d); r=fu.get(i) or {}
        if r.get("video")==v and abs(r.get("desde",-9)-d)<.05 and os.path.exists(f"medios/{i}.mp4"): continue
        fu.pop(i,None); n+=1
        if os.path.exists(f"medios/{i}.mp4"): shutil.move(f"medios/{i}.mp4",f"medios/_respaldo/{i}_{int(time.time())}.mp4")
    json.dump(q,open("busquedas.json","w",encoding="utf8"),ensure_ascii=False,indent=1); json.dump(fu,open("fuentes.json","w",encoding="utf8"),ensure_ascii=False,indent=1); print(n,"por bajar")
