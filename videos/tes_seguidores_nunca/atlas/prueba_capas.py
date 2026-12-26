"""prueba técnica de las capas nuevas (no es una toma): todas en una rejilla del mapa → pruebas/capas.json"""
import json, sys
sys.argv = ["x"]
import tomas as T
Q = T.Q; g = lambda i, j: [.17 + .165 * i, .25 + .30 * j]
C = [T.PAPEL(gris=.2)]
p = g(0, 0); C += [dict(tipo="huella_ficha", gltf=T.MT + "heroe.glb", color="oro", A=3, altoG=1.32, frente=180, camina=[[0, *Q(p, -6, 0)], [3, *Q(p, 4, 1)]], t0=0, t1=9, nombre="TÚ", clip=[[0, "tajo", 0]]),
  dict(tipo="huella_ficha", imagen=T.CARA("golldir"), color="hueso", A=3, camina=[[0, *Q(p, -8, 3)], [3, *Q(p, 0, 5)]], t0=0, t1=9, nombre="GOLLDIR", sub="TOPE 30", dorso=30, agacha=[[1, 0], [1.4, 1]], rojo=[[2, 0], [2.3, 1]]),
  dict(tipo="ojo_sigilo", camina=[[0, *Q(p, 0, 5)], [3, *Q(p, 0, 5)]], dy=3.4, A=3, abre=[[1, 1], [2, .12]], t0=.5, t1=9, rojo=[[2, 0], [2.2, 1]])]
p = g(1, 0); C += [dict(tipo="cartel_2x1", u=p[0], v=p[1], dy=5, A=7, arriba="2 × 1", izq="ESPADA", der="HECHIZO", t0=0, t1=9, rompe=2.6, giro=0),
  dict(tipo="hechizos_cero", A=2.2, t1=9, items=[dict(u=Q(p, x, 6)[0], v=Q(p, x, 6)[1], dy=2.5, tipo=t, t=.3 + i * .2, apaga=2.3 if i else 9) for i, (x, t) in enumerate(((-4, "fuego"), (0, "hielo"), (4, "rayo")))])]
p = g(2, 0); C += [dict(tipo="notas_flauta", u=p[0], v=p[1], dy=1.5, t0=0, t1=9, r=4, alto=4.5, vueltas=1.5, crece=1), dict(tipo="contador", u=p[0], v=Q(p, 0, 7)[1], dy=1.5, A=2.6, valor=[[0, 500], [2, 2500]], sub="MONEDAS", t0=0, t1=9)]
p = g(3, 0); C += [dict(tipo="camino_vivo", pts=[Q(p, x, z) for x, z in ((-7, 4), (-2, 0), (3, 3), (8, -2))], ancho=2.4, color="#f3dfae", fondo="#5d3a1f", t0=0, crece=.8, t1=9, corre=[[0, 0], [3, .4]]),
  dict(tipo="peajes", A=4, giro=90, t1=9, precio="500", items=[dict(u=Q(p, x, 1.2)[0], v=Q(p, x, 1.2)[1], t0=0, t=t) for x, t in ((-3, 2.0), (3, 5))])]
p = g(4, 0); C += [dict(tipo="lazo", a=[*Q(p, -6, 4), 1], b=[*Q(p, 6, -2), 1], arco=2, t0=0, dur=.6, t1=9, texto="SU HIJA", px=2.2, grosor=.14, color="#f4ecd6"), dict(tipo="hitos", A=3.2, t1=9, items=[dict(u=Q(p, -5 + 5 * i, 9)[0], v=Q(p, 0, 9)[1], n=n, t=.2 * i, **(dict(rojo=1.5) if n == 20 else {})) for i, n in enumerate((10, 20, 30))])]
p = g(0, 1); C += [dict(tipo="marea", u=p[0], v=p[1], r=6.5, k=.105, base=.3, nivel=[[0, 0], [2, 42], [5, 60]], marcas=[10, 20, 30, 40, 50, 60], fija=25, t0=0, t1=9, ru=Q(p, 0, 0)[0], rv=Q(p, 0, -3)[1], A=1.8)]
p = g(2, 1); C += [dict(tipo="tormenta_hielo", camina=[[.3, *Q(p, -10, -2)], [4, *Q(p, 10, 3)]], r=3, dy=2, t0=.3, t1=4.5), dict(tipo="huella_ficha", color="rojo", gltf=T.MT + "craneo.glb", altoG=.72, A=3, camina=[[0, *Q(p, -3, 0)], [3, *Q(p, -3, 0)]], t0=0, t1=9, huellas=False, hielo=[[1.4, 0], [1.7, 1]], tumba=[[1.5, 0], [1.9, 70]])]
p = g(4, 1); C += [dict(tipo="correa", poste=[*Q(p, -7, -4), 2.3], camina=[[0, *Q(p, -4, -2)], [2, *Q(p, 6, -2)]], dy2=1.5, largo=11, t0=0, t1=9, grosor=.12), dict(tipo="huella_ficha", gltf=T.MT + "perro.glb", color="hueso", altoG=.95, frente=180, A=3, nombre="VIGILANCIA", sub="TOPE 50", camina=[[0, *Q(p, -4, -2)], [2, *Q(p, 6, -2)]], t0=0, t1=9, pisada="pata", rojo=[[2, 0], [2.3, 1]]),
  dict(tipo="onda_voz", a=[*Q(p, -8, 6), 2.4], b=[*Q(p, 8, 6), 2.4], fuerza=1, avance=[[0, 0], [1.5, 1.15]], color="#ffc64a", n=40, alto=2.2, t0=0, t1=9, ancho=.16), dict(tipo="onda_voz", a=[*Q(p, 8, 9), 2.0], b=[*Q(p, -8, 9), 2.0], fuerza=0, avance=[[0, 0], [1.5, 1.15]], color="#ff4a32", n=40, alto=1, t0=0, t1=9, ancho=.16)]
d = dict(ancho=1920, alto=1080, de=0, a=9, capas=C, camara=[dict(t=0, u=.5, v=.46, dist=70, incl=44, giro=0), dict(t=9, u=.5, v=.46, dist=70, incl=44, giro=0)], modulos=["/videos/tes_seguidores_nunca/atlas/capas_seguidor.js"], sol=[-40, 40, 30], fondo="#222")
json.dump(d, open("pruebas/capas.json", "w", encoding="utf-8"), ensure_ascii=False)
