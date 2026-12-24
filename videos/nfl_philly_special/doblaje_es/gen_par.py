# -*- coding: utf-8 -*-
"""gen de doblar.py con 3 peticiones a la vez."""
import os
from concurrent.futures import ThreadPoolExecutor
import doblar as D, tts_eleven as T
def una(a):
    i,(k,t)=a; f=f"voz/crudo/{k}.mp3"
    if os.path.exists(f): return 0
    au,c=T.tts(T.sin_etiquetas(t),seed=1000+i); open(f,"wb").write(au); return c
T.saldo()
with ThreadPoolExecutor(3) as ex: print("créditos",sum(ex.map(una,enumerate(D.TEXTOS.items()))))
