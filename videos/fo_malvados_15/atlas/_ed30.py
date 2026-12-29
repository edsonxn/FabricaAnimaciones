import re
def ed(f,P):
    s=open(f,encoding='utf-8').read()
    for a,b in P:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(f,'w',encoding='utf-8',newline='').write(s)
ed('_t3.txt',[
 ('EN_MAPA(MB, *A, n="mccarran_base",','EN_MAPA(MB, *A, n="mccarran_base", oculta=r"walllong\\.?00[12](?!\\d)",'),      # dos tramos de barda fuera de la tierra
 ('    PE = pt(MB, -12496, 66000)\n','    PE, PE0 = pt(MB, -12467, 69500), pt(MB, -12496, 66000)                 # 28-dic: el aviso rojo sale del TECHO de la terminal, el mismo edificio que señala el rótulo\n'),
 ('radio=2.2, color=ROJO, cada=.9, intensidad=16, dy=1.0))','radio=2.0, color=ROJO, cada=.9, intensidad=16, dy=1.1))'),
 ('    for i in range(3):\n        c.append(flecha(PE, mas(FO_, -1.75 + .3 * i, -.35 + .75 * i), tEsp + .35 + .42 * i, ROJO, dur=1.1, ancho=.55, arco=5.5 + 1.6 * i, curva=.06 + .07 * i, op=[[tEsp + .3, 1], [tTod + .5, 1], [tTod + 1.1, 0]], vuelve="otro secreto que se fuga", **({"decorado": True} if i else {})))\n',
  '    c.append(flecha(PE, mas(FO_, -1.15, .25), tEsp + .35, ROJO, dur=1.3, ancho=.6, arco=6.2, curva=.08, op=[[tEsp + .3, 1], [tTod + .5, 1], [tTod + 1.1, 0]], vuelve="el secreto que se fuga"))      # 28-dic: UNA punta (tres se encimaban en 11.38)\n'),
 ('mas(PE, .3, .1), 12.5','mas(PE0, .2, -1.0), 13.0'),
 # tren
 ('[tMon - .1, 1], [tMon + .15, .5], [KT[1][0] - .05, .5]','[tBom - .3, 1], [tBom - .02, .36], [KT[1][0] - .05, .36]'),
 ('ad = 260 + 230 * i\n        c.append(actor("rnc_marcha", tr(KT[0][0], ad), tMon - .2, KT[1][0], [[tMon - .2, "quieto"]], esc=et * .55, camina=[[tMon - .2, *tr(tMon - .2, ad, 34 - 68 * (i % 2))], [KT[1][0], *tr(KT[1][0], ad, 34 - 68 * (i % 2))]], dy=round(yt + 36 * et, 3)',
  'ad = (330, 520, 800, 980)[i]; ts = tBom - .4; y_ = 45 - 50 * (i % 2)\n        c.append(actor("rnc_marcha", tr(KT[0][0], ad), ts, KT[1][0], [[ts, "quieto"]], esc=et * .7, camina=[[ts, *tr(ts, ad, y_)], [KT[1][0], *tr(KT[1][0], ad, y_)]], brillo=.35, dy=round(yt + 30 * et, 3)'),
 ('c.append(cosa("bomba_ducto", tr(KT[0][0], 60), tBom - .1, KT[1][0], escala=VM["escala"] * 5.2, giro=0, frente=0, camina=[[tBom - .1, *tr(tBom - .1, 60, -170)], [KT[1][0], *tr(KT[1][0], 60, -170)]], dy=round(yt + 60 * et, 3)',
  'c.append(cosa("bomba_ducto", tr(KT[0][0], 660), tBom - .1, KT[1][0], escala=VM["escala"] * 3.4, giro=0, frente=90, camina=[[tBom - .1, *tr(tBom - .1, 660, -110)], [KT[1][0], *tr(KT[1][0], 660, -110)]], dy=round(yt + 34 * et, 3)'),      # 28-dic: DENTRO del vagón, a media nave
 ('luzp(tr(tb + .1, 60, -330), round(yt + 170 * et, 3), [[tb, 0], [tb + .06, 5], [tb + .3, 0]], color="#ff2a1a", dist=2.2)','luzp(tr(tb + .1, 660, -230), round(yt + 120 * et, 3), [[tb, 0], [tb + .06, 2.4], [tb + .3, 0]], color="#ff2a1a", dist=1.1)'),
 ('R1 = lambda t: tr(t, 480)','R1 = lambda t: tr(t, 600)'),
 ('cy(tBom + .1, R1(tBom + .1), yt + .15, 5.6, 26, -26, 34), cy(min(tMon + .5, V3[0] - .6), R1(min(tMon + .5, V3[0] - .6)), yt + .12, 4.0, 26, -20, 34), cy(V3[0] - .1, R1(V3[0] - .1), yt + .12, 3.7, 26, -12, 34), cs(V3[0] + .9, vm(-11500), 9, 40, -6, 1.5)',
  'cy(tBom - .2, R1(tBom - .2), yt + .13, 4.6, 24, -24, 34), cy(tMon - .1, R1(tMon - .1), yt + .12, 3.5, 22, -18, 34), cy(V3[0] - .1, R1(V3[0] - .1), yt + .12, 3.2, 21, -13, 34), cy(V3[0] + .35, R1(V3[0] + .35), yt + .12, 3.2, 22, -10, 34), cs(V3[0] + 1.5, vm(-11500), 9, 40, -6, 1.5)'),
 # baúl que se abre
 ('    c.append(cosa("baul", mas(XB, 1.1, .5), TB[0] + .1, TB[1], escala=PL * 2.0, giro=[[TB[0], 100], [tBau, 118]], entra="cae", dy=.35, sombraSuelo=.35, mancha=1.9, realceTex=.3, ancla="baul"))\n',
  '    tAb = tPie - .1                                                       # 28-dic: la tapa se abre y de ahí salen las piezas\n    c.append(cosa("baul", mas(XB, 1.1, .5), TB[0] + .1, tAb, escala=PL * 2.0, giro=108, entra="cae", dy=.35, sombraSuelo=.35, mancha=1.9, realceTex=.3, op=[[TB[0] + .1, 0], [TB[0] + .3, 1], [tAb, 1]]))\n    c.append(cosa("baul_abierto", mas(XB, 1.1, .5), tAb, TB[1], escala=PL * 2.0, giro=108, dy=.35, sombraSuelo=.35, mancha=1.9, realceTex=.3, op=[[tAb, 1], [TB[1] - .3, 1], [TB[1], 0]], ancla="baul", vuelve="el MISMO baúl, ya abierto"))\n'),
 ('dy=[[t0, .8], [t0 + .25, 2.9], [t0 + .5, .35]]','dy=[[t0, .5], [t0 + .25, 2.9], [t0 + .5, .35]]'),
 ('titulo="Su baúl", sub="Piezas plantadas", largo=50, lado="abajo"','titulo="Su baúl", sub="Piezas plantadas", largo=60'),
 # las pistas señalan a Curtis
 ('an = 2.2 + 1.35 * i; Q_','an = (2.72, 3.95, 5.47, .42)[i]; Q_'),
 ('mas(ZF, 1.35 * math.cos(an), 1.15 * math.sin(an) + .3)','mas(ZF, .8 * math.cos(an), .62 * math.sin(an) + .33)'),
])
ed('_t4.txt',[
 ('GOM, TOP, ULT, L38 = s_(-1900, 7000), s_(-1439, 4300), s_(2900, -2300), s_(2300, 5600)','GOM, TOP, ULT, L38 = s_(-1900, 7000), s_(-1439, 4300), s_(2900, -2300), s_(2300, 5600)\n    ATO, AUL, A38 = s_(-3820, 1500), s_(2450, -1750), s_(3000, 5900)      # 28-dic: los RÓTULOS van sobre el edificio (TOP es solo el letrero luminoso, que está junto a Gomorra)'),
 ('oculta="gomorr','oculta="gomorr') if False else ('EN_MAPA(GO, *G1, n="gomorra_puerta_abierto",','EN_MAPA(GO, *G1, n="gomorra_puerta_abierto", oculta="gomorrahlights",'),
 ('EN_MAPA(GO, *G2, n="gomorra_puerta_abierto",','EN_MAPA(GO, *G2, n="gomorra_puerta_abierto", oculta="gomorrahlights",'),
 ('oculta="awning|securitycheckpoint", tierra=(mas(PQ["uv"], 0, .2), 3.9, 2.8), tex="scrubwastes01", tam=1.4, semilla=6)',
  'oculta="awning|securitycheckpoint|lowermachine|lowerpipes|lowertruss|electricity|lownowires|towerbroken02", nivel=-2343, tierra=(mas(PQ["uv"], 0, .2), 3.9, 2.8), tex="scrubwastes01", tam=1.4, semilla=6)\n'
  '    pq = lambda x, z: mas(PQ["uv"], x * PQ["escala"], z * PQ["escala"]); hq = lambda y: round((y + 2343) * PQ["escala"], 3)\n'
  '    c.append(dict(tipo="tierra_s15", u=pq(0, 2300)[0], v=pq(0, 2300)[1], rx=3.0, ry=.75, tex=f"{R}/atlas/texturas/scrubwastes01.png", tam=1.4, tono="#0c0a08", brillo=.4, semilla=9, t0=round(tTra, 3), op=[[tTra, 0], [tTra + .4, .85], [tGen, .85], [tGen + .3, 0]], decorado=True, vuelve="la sombra de la casa de máquinas"))\n'
  '    for k, (x, y, z, al) in enumerate(((2700, 4350, -2950, 1.25), (-2900, 4350, -2950, .95), (900, -150, 1900, .85))):      # 28-dic: el estallido se VE: fuego, humo y chispas sobre la corona y la casa de máquinas\n'
  '        tf = tBat - .05 + .28 * k; Q_ = pq(x, z)\n'
  '        c.append(dict(tipo="hoguera_s15", puntos=[[*Q_, hq(y), al, al * .8], [*mas(Q_, .22, .05), hq(y), al * .7, al * .55]], humo=7, chispas=14, semilla=61 + k, op=[[tf - .02, 0], [tf + .06, 1], [tGen + .2, .8], [tGen + .5, 0]], decorado=k > 0, vuelve="otro impacto en la presa"))\n'
  '        c.append(luzp(mas(Q_, 0, .3), hq(y) + .5, [[tf - .02, 0], [tf + .05, 30], [tf + .3, 6], [tGen + .2, 5], [tGen + .5, 0]], color="#ff8a3a", dist=3.2))'),
 # clientes: todos en la plaza de este lado del portón
 ('HU = [(-900, 3700, 35), (-300, 4700, 120), (-1250, 4750, 200), (100, 3200, 300), (-500, 2500, 80), (700, 4900, 10)]','HU = [(-900, 3500, 0), (250, 3700, 1.6), (-700, 2700, 3.3), (150, 3000, .2), (-350, 2300, 2.9), (650, 2500, 1.2)]'),
 ('    c.append(ruta(RU, tSal_, 1.3, color="#e6ee5a", ancho=.12, op=[[tSal_, .8], [tSal_ + 1.35, .8], [tSal_ + 1.8, 0]]))\n',''),      # los trazos parecían tablones: se queda la nube
 ('    RU = [s_(1300, -700), s_(400, 900), s_(-650, 2600), s_(-900, 4300), s_(-1700, 6300)]\n',''),
 ('[tDic - .1, 200], [tEra - .6, 200], [tEra - .2, tiro("sal", QS, QN, 1)[0]]]','[tDic - .1, 200], [tEra - 1.15, 200], [tEra - .15, tiro("sal", QS, QN, 1)[0]]]'),
 ('QS, QN, QC = o(-1745, 6630), o(-1925, 6470), o(-1590, 6780)','QS, QN, QC = o(-1745, 6630), o(-1915, 6488), o(-1590, 6780)'),
 ('cs(tGen + .8, s_(700, 1900), 12.5, 36, 2, .8), cs(E(b) + .1, s_(500, 2600), 12.5, 36, 6, .7)','cs(tGen + .8, s_(300, 1500), 15.5, 38, 0, .8), cs(E(b) + .1, s_(300, 1500), 15.2, 38, 3, .7)'),
 ('ancla="tops", t0=tGen, t1=V2[0] + .1, titulo="The Tops", largo=60','ancla="tops", t0=tGen, t1=V2[0] + .1, titulo="The Tops", largo=45'),
 ('titulo="Ultra-Luxe", largo=60','titulo="Ultra-Luxe", largo=45'),
 ('tops=[*TOP, 1.9], ultra=[*ULT, 2.6], l38=[*L38, 1.7]','tops=[*ATO, .55], ultra=[*AUL, 1.1], l38=[*A38, 1.9]'),
])
