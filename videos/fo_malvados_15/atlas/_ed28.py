import re
def ed(f,prs):
    s=open(f,encoding='utf-8').read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(f,'w',encoding='utf-8',newline='').write(s)
ed('_ayuda.txt',[("def cielo(tramos,",'''def LLANO(S, tramos, tex, tono, r=75, brillo=1.2, semilla=33):
    """28-dic (§R87): el desierto sigue hasta el horizonte. Entre el relieve y la sierra se veía la mesa negra del mapa, una franja recta; solo mientras el relieve está arriba."""
    op = []
    for a, b in tramos: op += [[a + .7, 0], [a + 1.2, 1], [b - .15, 1], [b + .15, 0]]
    return dict(tipo="tierra_s15", u=S["uv"][0], v=S["uv"][1], rx=r, ry=r, tex=f"{R}/atlas/texturas/{tex}.png", tam=9, tono=tono, brillo=brillo, semilla=semilla, t0=round(tramos[0][0] + .7, 3), op=op, decorado=True, vuelve="el desierto de alrededor")


def cielo(tramos,''')])
ed('_t1.txt',[("max(E(e_) + .1, F(f_) - .02)); C","F(f_) + .42); C"),("D = (F(f_) + .1, g1 - .3)","D = (F(f_) + .45, g1 - .3)"),
  ("cs(F(f_) - .1, DI(1330, -80), 4.0, 16, 25, .85)","cs(F(f_) + .3, DI(1330, -80), 4.0, 16, 25, .85)"),
  ("    # la caja se cierra con el recibo dentro\n",'    c.append(LLANO(NO, [N1, N2], "dirtwastes01", "#e8dcc4"))\n    # la caja se cierra con el recibo dentro\n')])
ed('_t2.txt',[("O = (tCss - .6, E(e_) + .1)","O = (tCss - .6, F(f_) + .2)")])
ed('_t3.txt',[("dy=round(yz(12282) - suelo(TN, CU), 3)","dy=round(yz(12146) - suelo(TN, CU), 3)"),("yz(12390) - suelo(TN, t_(-2460, -28040))","yz(12262) - suelo(TN, t_(-2460, -28040))"),
  ("VT, yz(12340), 7.0","VT, yz(12290), 7.0"),("VT, yz(12390), 3.6, 6","VT, yz(12280), 3.6, 6"),("VT, yz(12372), 1.8, 3","VT, yz(12252), 1.8, 4"),("CU, yz(12374), .95, 1","CU, yz(12240), .95, 4"),("CU, yz(12384), .64, 1","CU, yz(12250), .64, 3"),("CU, yz(12386), .60, 1","CU, yz(12252), .60, 3"),("VT, yz(12380), 3.8, 24","VT, yz(12290), 3.8, 24"),
  ("    # la fuga: de la base",'    c.append(LLANO(TN, [N], "dirtwastes01", "#e4dac6"))\n    # la fuga: de la base')])
s=open('_t4.txt',encoding='utf-8').read()
s=s.replace('n="strip_noche", tierra=TS','n="strip_noche", oculta="gtstorecorner", tierra=TS')
open('_t4.txt','w',encoding='utf-8',newline='').write(s)
ed('_t4.txt',[('ESCENARIO(ST, [N], suave=True,','ESCENARIO(ST, [N], suave=True, oculta="gtstorecorner",'),
  ('tOme - .55 + .15 * i, G1[1], [[','tOme - .55 + .15 * i, G1[1] + .3, [['),
  ('[G2[0] + 1.0, 2.3], [g1, 2.3]], color="#ffb070"','[G2[0] + 1.0, 2.0], [g1, 2.0]], color="#ffe2c4"'),
  ('actor("nero", QN, tMan - .5, g1, [[tMan - .5, "camina"], [tMtl + .1, "quieto"], [tSab + .2, "niega"]','actor("nero", QN, tNE, g1, [[tNE, "camina"], [tNE + 1.3, "niega"]'),
  ('camina=[[tMan - .5, *mas(QN, .30, .72)], [tMtl + .1, *QN]','camina=[[tNE, *mas(QN, -.55, .62)], [tNE + 1.3, *QN]'),
  ('    # la mentira: Big Sal se entera','    tNE = tEra - 2.6                                                      # 28-dic: entra cuando la cámara ya lo va a ver entero, no cortado en la orilla\n    # la mentira: Big Sal se entera')])
s=open('_hojas_hud.py',encoding='utf-8').read().replace('(12, 1064)','(12, 70)'); open('_hojas_hud.py','w',encoding='utf-8',newline='').write(s)
