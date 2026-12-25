import io,contextlib,sys
_b=io.StringIO()
import tomas as t, reparto
V={"P13A":{"vuelta":1.79,"jerod":6.81,"vuelves":10.35},"P13B":{"los lobos":.68,"este":1.48,"la carne":3.08,"hora":5.0,"mitad":6.1,"muerden":8.02,"piedras":9.38},
"P14C":{"mientras":.7,"subes":1.38,"mago":4.42,"nivel":5.66},"P15C":{"alrededor":1.44,"creado":5.08,"barras":9.36,"fundir":15.1,"oficio":17.18},"P11A":{"entrar":2.98,"los mata":5.48,"casi nadie":8.0},
"P11B":{"coyotes":2.36,"dejan":5.12,"matalos":6.92,"desuello":9.32,"es de los":11.87},"P11D":{"subir":1.16,"cualquier":3.5,"montones":6.5,"veinte":7.28},
"P8A":{"campos":2.4,"visto":4.11,"encima":10.07,"sueltan":13.15,"jura":17.41},"P8B":{"grupo":.1,"centinela":3.02,"basta":7.4,"muy raro":11.15,"montura":14.59,"remolinos":16.61,"dieciocho":17.84}}
fr={x[0]:(x[1],x[3]) for x in reparto.TOMAS}; ks=list(t.FR)
for T,d in V.items():
    a,b=fr[T]; F=ks[ks.index(a):ks.index(b)+1]; o=[]
    for w,x in d.items():
        c=[]
        for f in F:
            for n in (1,2,3):
                try: c.append(t.pal(T,f,w,n))
                except Exception: break
        o.append(f"{w} {x}→{min(c,key=lambda y:abs(y-x)) if c else '?'}")
    print(T,t.dura(T),F,"; ".join(o))
