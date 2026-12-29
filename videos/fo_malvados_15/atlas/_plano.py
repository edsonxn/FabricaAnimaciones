import tomas as K
from tomas import *
S={n:DIO(n) for n in ("hh_fabrica","drifter_camp","helios_uno","lone_wolf","wolfhorn_rancho","wolfhorn_casa","chance_tumba")}
def r(n,**pp):
    s=S[n]; c=suelo(s,s["uv"]); print(n,"centro",c,{k:round(suelo(s,p if abs(p[0])<2 else pt(s,*p))-c,3) for k,p in pp.items()})
r("hh_fabrica",PUE=(-19398,112560),LET2=(-19161,114334),LET3=(-18592,113792))
r("drifter_camp",DR=(40109,13986),FO=(40004,14107),AN=(40090,14329),men=mas(pt(S["drifter_camp"],40109,13986),-.74,-.28),MG=mas(S["drifter_camp"]["uv"],-.33,.62))
r("helios_uno",SR=(21080,-4700),H0=(21330,-4600),H2=(21450,-4330),TO=(21081,-1265))
r("lone_wolf",RC=(-70816,-30382),a1=(-71134,-30596),a3=(-71019,-30385),w=(-70816,-30000),e=(-70500,-30382))
r("wolfhorn_rancho",CH=(-7384,-86288),MO=(-9731,-85964),p0=(-8300,-86850),p1=(-9250,-86380))
r("wolfhorn_casa",P1=(-7850,-86830),P2=(-7560,-86625),P3=(-7395,-86650),PU=(-7690,-86590))
