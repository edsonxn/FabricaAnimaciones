"""Hueco de la fila: desde que se desocupa la GPU hasta que arranca el siguiente que YA esperaba (espera > 60 s).
Unión de huecos (no suma dobles), descontando cualquier otro proceso de la fábrica que corriera ahí."""
import sys,time,statistics as S
import informe_historial as H
d=float(sys.argv[1]) if len(sys.argv)>1 else 10
H.desde=time.time()-d*86400
SERV=('guardian_gpu.py','sube_drive.py','enviar_lote.py','cel.py','proxy.py','rescate_e.py','recordar.py','borra_dobles.py')
R=[r for r in H.cargar() if r['tipo'] not in('claude','consulta','descarga','subida','voz') and r['etiqueta'] not in SERV]
FILA=('render3d','idioma','seleccion','verificar','render','montaje','final','reescalar')
G=[r for r in R if r['tipo'] in FILA]; U=H.union([(r['ini'],r['fin']) for r in G if r['dur']<14400])
W=H.despierta(); hue={}
for r in G:
    if isinstance(r['espera'],(int,float)) and r['espera']>60:
        ant=[b for a,b in U if b<=r['ini']-1 and r['ini']-b<180]
        if ant: hue[max(ant)]=max(hue.get(max(ant),0),0) or r['ini']
        if ant: hue[max(ant)]=min(hue[max(ant)],r['ini'])
iv=H.cruza(sorted([a,b] for a,b in hue.items()),W); T=H.largo(iv)
otros=H.cruza(iv,H.union([(r['ini'],r['fin']) for r in R if r['tipo'] not in FILA and r['dur']<14400]))
g=sorted(b-a for a,b in iv)
print('%d huecos con alguien formado: mediana %.0f s, media %.0f s, p90 %.0f s; total %.1f h en %.0f días (%.0f min/día)'%(len(g),S.median(g),S.mean(g),g[int(.9*len(g))],T/3600,d,T/60/d))
print('  de eso, con otro script corriendo (medición dentro de la fila o en paralelo): %.1f h; hueco limpio: %.1f h (%.0f min/día)'%(H.largo(otros)/3600,(T-H.largo(otros))/3600,(T-H.largo(otros))/60/d))
