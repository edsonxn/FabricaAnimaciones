import re
def ed(f,prs):
    s=open(f,encoding='utf-8').read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(f,'w',encoding='utf-8',newline='').write(s)
ed('_ayuda.txt',[
("        c[\"frente\"] = 180\n","        c[\"frente\"] = 180; c[\"rumboSuave\"] = .45      # 28-dic (revisor): nadie se voltea en un cuadro\n"),
("def cosa(gltf, uv, t0, t1, **kw):",'''BOCA_ARMA = dict(vangraff_l=(-17, 88, -45, 39), vangraff_p=(-26, 83, -52, 40), boone=(-34, 84, -62, 40), sal=(4, 84, -37, 9), nero=(4, 84, -37, 9))      # medido en la pose «dispara»/«apunta»: punta del arma y grados que el arma se abre del cuerpo


def tiro(n, a, b, esc):
    """28-dic (revisor): (giro del cuerpo para que el ARMA apunte a `b`, uv de la punta del arma, su altura)."""
    x, y, z, ab = BOCA_ARMA[n]; g = mira(a, b) - ab; r = math.radians(g)
    return round(g, 1), mas(a, (x * math.cos(r) + z * math.sin(r)) * esc, (-x * math.sin(r) + z * math.cos(r)) * esc), round(y * esc, 3)


def cosa(gltf, uv, t0, t1, **kw):''')])
ed('_t1.txt',[
("ESCENARIO(NO, [N1], suave=True, cruce=True, oculta","ESCENARIO(NO, [N1], suave=True, cruce=True, pintado=True, oculta"),
("[tMan, *PJ], [tAce, *mas(PJ, .02, .01)]]","[tMan, *PJ], [tAce, *mas(PJ, -.008, -.0035)]]"),
("[tLle, *FN(s1 + 3, l1)]","[tLle, *FN(s1 - 3, l1)]"),
("actor(\"carla\", FN(20), tEnt + .1, L_[1], [[tEnt + .1, \"teme\"], [tLle, \"camina\"]], S=NO, camina=[[tEnt + .1, *FN(112)], [tLle, *FN(118)]","actor(\"carla\", FN(20), tEnt + .1, L_[1], [[tEnt + .1, \"camina\"], [tEnt + .65, \"teme\"], [tLle, \"camina\"]], S=NO, op=[[tEnt + .1, 0], [tEnt + .22, 1], [L_[1] - .35, 1], [L_[1], 0]], camina=[[tEnt + .1, *FN(48)], [tEnt + .65, *FN(112)], [tLle, *FN(118)]"),
("[tEcl - .1, 1.5], [tCa2 + .3, 1.5]","[tEcl - .1, 1.5], [tEnt, 1.5], [tEnt + .1, 3.4], [tEnt + .7, 1.7], [tCa2 + .3, 1.5]"),
("realceTex=.4, ancla=\"caja\"))","realceTex=.4, oculta=MARCO, ancla=\"caja\"))"),
("realceTex=.4, ancla=\"caja_f\"","realceTex=.4, oculta=MARCO, ancla=\"caja_f\""),
("    X = mas(U, -.6, 1.2); H = 1.15","    X = mas(U, -.6, 1.2); H = 1.15; MARCO = \"SafeFloor01:?1$\"           # la losa lisa sin textura que la rodea: parecía sin terminar"),
("(tCla + .1, 4, 2.2), (tOtr - .1, 4, 3.6)","(tCla + .1, 4, 1.7), (tOtr - .1, 4, 2.9)"),
("           dict(tipo=\"marcador\", ancla=\"caja\", t0=C[0] + .5, t1=tRec + .25, titulo=\"La caja fuerte\", sub=\"Recepción del motel\", largo=60),\n",""),
("cs(tSab + .5, mas(X, .2, .4), 7.4, 34, 3, 1.1), cs(tCla + .2, mas(X, 1.0, .5), 8.0, 36, 9, 1.0), cs(tOtr + .5, mas(X, 1.7, .6), 7.0, 33, 14, .8)","cs(tSab + .5, mas(X, .3, .2), 8.2, 34, 0, 1.1), cs(tCla + .2, mas(X, .9, .2), 9.6, 36, 3, 1.0), cs(tOtr + .5, mas(X, 1.2, .3), 9.8, 34, 6, .8)"),
("giro=132 + 90, yAbs","giro=GB, yAbs"),
("    c.append(actor(\"boone\", BO, T0, N2[1]","    GB, BB, yb = tiro(\"boone\", BO, J1, NO[\"escala\"])\n    c.append(actor(\"boone\", BO, T0, N2[1]"),
("dict(de=DI(BOCA[\"d\"] + 45, BOCA[\"l\"]), a=","dict(de=BB, a="),
("dyDe=round((BOCA[\"z\"] + 105 - 6960) * NO[\"escala\"], 3)","dyDe=round(yB + yb - suelo(NO, BB), 3)"),
])
ed('_t2.txt',[
("gi = (-20, 24, -12)[k]","gi = (-20, -32, -12)[k]; ra = math.radians(gi)"),
("mas(P_, -2.0, .15), t0 + .05, tf + .9, [[t0, \"quieto\"], [tf - .1, \"golpe\"]], esc=PL * .85, giro=90 + gi,","mas(P_, 2.6 * math.cos(ra), -.25 - 2.6 * math.sin(ra)), t0 + .05, tf + .9, [[t0, \"quieto\"], [tf - .1, \"golpe\"]], esc=PL * .85, giro=270 + gi,"),
("((\"vangraff_l\", \"#ff4a34\", 3.9), (\"vangraff_p\", \"#6dff7a\", 4.6))","((\"vangraff_l\", \"#ff4a34\", -3.7), (\"vangraff_p\", \"#6dff7a\", -4.1))"),
("PV = mas(P_, du, 1.5 - 2.4 * j)","PV = mas(P_, du, 1.5 - 2.3 * j); gT, BA, yA = tiro(n2, PV, mas(P_, 0, -.25), PL * .9)"),
("giro=270 + (16 if j else -22), entra","giro=gT, entra"),
("de=mas(PV, -1.0, .1), a=","de=BA, a="),("arco=0, dyDe=1.05, dyA=.7,","arco=0, dyDe=yA, dyA=.8,"),
("""dict(tipo="llama_s15", puntos=[[*mas(P_, -.45, -.25), .7, 1.7], [*mas(P_, .4, -.25), .7, 1.4], [*mas(P_, .0, .75), .02, .8]], n=9, ancho=.8, junta=.4, halo=.9, op=""","""dict(tipo="fuego", puntos=[[*mas(P_, -.55, -.32), 1.15, .5], [*mas(P_, .05, -.18), 1.5, .38], [*mas(P_, .6, -.3), 1.0, .55]], llamas=7, chispas=22, humo=5, luz=0, chispaTam=.09, viento=[.25, -.1], semilla=41 + k, op="""),
("n=9, ancho=.5, junta=.22, halo=.5","n=7, ancho=.34, junta=.2, halo=.25"),
("[mas(UG, .28, .86), mas(UG, 2.78, .92)]","[mas(UG, .28, .86), mas(UG, .42, -.30)]"),
("cs(tCas - .5, mas(KA, .9, .2), 12.5, 42, -8, .5), cs(tCas + .35, mas(KA, .9, .2), 9.4, 36, -3, .6), cs(tGri - .15, mas(GF, .9, .2), 9.6, 38, 8, .6), cs(tGri + .4, mas(GF, .9, .2), 8.4, 34, 12, .6), cs(tDun - .1, mas(DU, .9, .2), 9.4, 37, -9, .6), cs(tDun + .75, mas(DU, .9, .2), 8.6, 33, -12, .6)",
 "cs(tCas - .5, mas(KA, .2, .1), 13, 42, -8, .5), cs(tCas + .35, mas(KA, .2, .1), 10.6, 36, -3, .6), cs(tGri - .15, mas(GF, .2, .1), 10.8, 38, 8, .6), cs(tGri + .4, mas(GF, .2, .1), 10.0, 34, 11, .6), cs(tDun - .1, mas(DU, .1, .0), 11, 37, -9, .6), cs(tDun + .75, mas(DU, .1, .0), 10.2, 33, -12, .6)"),
("+ EN_MAPA(OP, *O, n=\"outpost_sitio_llano\", tierra=(o(-80700, -100950), 8.8, 7.6), tex=\"scrubwastes01\", tam=2.2, semilla=11)",""),
("ESCENARIO(GR, [N], suave=True)","ESCENARIO(GR, [N], suave=True) + ESCENARIO(OP, [O], suave=True, semilla=11)"),
("PH = mas(PK, -.29, .24)","PH = mas(PK, -.30, .04)"),
("tHec - .15, O[1], escala=OP","tHec - .5, O[1], escala=OP"),("polvo(tHec - .1, 2.2","polvo(tHec - .45, 2.4"),
("t0, tHec + .1, ancho=.13","t0, tHec - .3, ancho=.13"),("(tHec, \"ESTADO\"","(tHec - .45, \"ESTADO\""),
("niebla=\"#a89468\", dens=.012))","niebla=\"#b8a478\", dens=.02, nube=(\"#dfe6e4\", 0.5), sierra=(\"#8a7a62\", \"#a89a80\"))); c.append(LLANO(OP, [O], \"scrubwastes01\", \"#d8c8a0\"))"),
("cs(tCss + .5, PK, 4.6, 30, -14, .5), cs(tNom + .3, mas(PK, .12, 0), 2.2, 27, -5, .37), cs(tMan + .4, mas(PK, .16, 0), 1.85, 26, 4, .38), cs(tPre + .1, mas(PK, .15, .05), 1.6, 26, 9, .38), cs(tNoS + .2, mas(PK, .14, .06), 1.6, 26, 5, .34), cs(E(e_) - .1, mas(PK, .15, .05), 1.8, 27, -4, .38)",
 "cs(tCss + .5, PK, 3.2, 16, -14, .42), cs(tNom + .3, mas(PK, .12, 0), 1.75, 8, -5, .37), cs(tMan + .4, mas(PK, .14, 0), 1.5, 6, 6, .38), cs(tPre + .1, mas(PK, .13, .05), 1.45, 7, 12, .36), cs(tNoS + .2, mas(PK, .12, .06), 1.5, 9, 7, .31), cs(E(e_) - .1, mas(PK, .13, .05), 1.65, 12, -2, .33)"),
("xy=(960, 925), tam=74","xy=(470, 330), tam=74"),
])
s=open('_t2.txt',encoding='utf-8').read()
i=s.index('    c.append(dict(tipo="rayos", estilo="proyectil", color="#ff6040"'); j=s.index('    # el trato: humo')
s=s[:i]+'''    TG = [tiro("vangraff_l", VG[0], GP[0], GR["escala"]), tiro("vangraff_p", VG[1], GP[1], GR["escala"]), tiro("vangraff_l", VG[0], GP[2], GR["escala"])]      # los rayos salen de la punta del arma
    c.append(dict(tipo="rayos", estilo="proyectil", color="#ff6040", colorCola="#ff2a10", tam=.03, chispaTam=.03, luzInt=1, luzDist=1.2, disparos=[dict(de=TG[i][1], a=GP[i], t0=TX[i] - .02, t1=TX[i] + .6, dur=.09, arco=0, dyDe=TG[i][2], dyA=.33, cola=.8, impTam=.05) for i in (0, 2)]))
    c.append(dict(tipo="rayos", estilo="proyectil", color="#7dff86", colorCola="#1fae3a", tam=.045, chispaTam=.03, luzInt=1, luzDist=1.2, disparos=[dict(de=TG[1][1], a=GP[1], t0=TX[1] - .02, t1=TX[1] + .6, dur=.12, arco=0, dyDe=TG[1][2], dyA=.33, cola=.5, impTam=.05)]))
'''+s[j:]
a='giro=[[N[0], mira(VG[j], GP[j])], [TX[j] + .35, mira(VG[j], GP[j])], [TX[2] - .15, mira(VG[j], GP[2 - j])]]'
assert s.count(a)==1
s=s.replace(a,'giro=(lambda T_: [[N[0], T_(j)], [TX[j] + .35, T_(j)], [TX[2] - .15, T_(2 - j)]])(lambda i: tiro(n, VG[j], GP[i], GR["escala"])[0])')
open('_t2.txt','w',encoding='utf-8',newline='').write(s)
ed('_t4.txt',[("[tEra - .2, mira(QS, QN)]]","[tEra - .2, tiro(\"sal\", QS, QN, 1)[0]]]")])
ed('_t5.txt',[("    TQ = [round(tMto - .3 +","    c.append(dict(tipo=\"fuego\", puntos=[[*mas(AZ, 0, -.2), .8, 1.0], [*mas(AZ, .12, -.12), .55, 1.3]], llamas=6, chispas=16, humo=3, luz=0, chispaTam=.06, semilla=43, op=[[AT[0] + .4, 0], [AT[0] + .8, 1], [AT[1] - .3, 1], [AT[1], 0]], decorado=True))      # la fogata, con lumbre\n    TQ = [round(tMto - .3 +"),
 ("[tMat + .2 , 0]","") ] if 0 else [("    TQ = [round(tMto - .3 +","    c.append(dict(tipo=\"fuego\", puntos=[[*mas(AZ, 0, -.2), .8, 1.0], [*mas(AZ, .12, -.12), .55, 1.3]], llamas=6, chispas=16, humo=3, luz=0, chispaTam=.06, semilla=43, op=[[AT[0] + .4, 0], [AT[0] + .8, 1], [AT[1] - .3, 1], [AT[1], 0]], decorado=True))      # la fogata, con lumbre\n    TQ = [round(tMto - .3 +"),
 ("camina=KH, mancha=.55","camina=KH, rumboSuave=.12, mancha=.55")])
