import cv2, numpy as np, planos_post as Q
from comun import a_img
P=[("deorbita",lambda t:Q.p_deorbita(t,0,7,3),(1.5,2.6,5)),("mexico",lambda t:Q.p_mexico(t,0,7,2,4),(1,4,6.5)),("plasma",lambda t:Q.p_plasma(t,0,7,2),(1,3.5,6)),
 ("voltea",lambda t:Q.p_voltea(t,0,8,3,5,7),(1.2,3.4,4.6,5.6,6.5,7.6)),("completo",lambda t:Q.p_completo(t,0,8,1,3,5),(2,4,7)),("marcador",lambda t:Q.p_marcador(t,0,7,1.5,4),(1,3,6)),("dos",lambda t:Q.p_dos(t,0,2),(0.3,1.5,4)),("giro",Q.v_giro(0,0),(1,7,11.5)),("plasma2",lambda t:Q.p_plasma(t,0,7,1,3),(1,4)),("pregunta",lambda t:Q.p_pregunta(t,0,8,1,3,5),(1,4,7))]
c=[]
for n,f,ts in P:
    for t in ts:
        im=(np.clip(a_img(f(t),t),0,1)*255).astype(np.uint8)[...,::-1]; im=cv2.resize(im,(640,360),interpolation=cv2.INTER_AREA)
        cv2.putText(im,f"{n} {t}",(8,350),0,.5,(0,200,255),1); c.append(im)
while len(c)%5: c.append(np.zeros_like(c[0]))
cv2.imwrite("previews/h_post.jpg",np.vstack([np.hstack(c[i:i+5]) for i in range(0,len(c),5)]))
