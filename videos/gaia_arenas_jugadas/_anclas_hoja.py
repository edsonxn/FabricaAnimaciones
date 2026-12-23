import sys; sys.argv=['x','--tiempos']
import montar_v2 as m
Q={q.id:q for q in m.TL}; T=[2.0,round(Q['v2_gancho'].vu[1]+3,2)]
def t(i,a): T.append(round(Q[i].t0+Q[i].ua(a),2))
t('v2_reglas',('V',0,3.5)); t('v2_reglas',('V',1,3)); t('v2_j5',('P',0,1.2)); t('v2_j5',('W',1,'trinket',1)); t('v2_j5',9.3); t('v2_j3',('P',1,1.2)); t('v2_error',('P',0,2)); t('v2_error',11.8); t('v2_j2',('W',0,'metralleta',0)); t('v2_j2',8.6); t('v2_j2',12.2); t('v2_j1',('P',0,1)); t('v2_j1',11.3); t('v2_j1',('P',1,5)); t('v2_cierre',('V',1,6)); t('v2_j3',18.7); t('v2_error',('P',1,3)); t('v2_error',10.7)
if __name__=='__main__': m.hoja(T)
