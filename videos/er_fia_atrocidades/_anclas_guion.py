# -*- coding: utf-8 -*-
"""Anclas de efectos.py y _promesas_lista.py contra el TEXTO del guion (sin timeline)."""
import re,unicodedata,guion as g
from _promesas_lista import PROMESAS
def n(s):
    s=re.sub(r"\[[^\]]*\]"," ",s); s="".join(c for c in unicodedata.normalize("NFD",s.lower()) if unicodedata.category(c)!="Mn")
    return " "+" ".join(re.findall(r"[a-z0-9]+",s))+" "
T=n(" ".join(f if isinstance(f,str) else f.get("texto","") for e in g.ESCENAS for f in e["frases"]))
src=open("efectos.py",encoding="utf-8").read(); src=src[src.index("PISTAS = []"):src.index("CORTES = []")]
A=set(re.findall(r'\("((?:[^"\\]|\\.)*?)", -?\.?\d[\d.]*\)',src)); 
for m in re.findall(r'\[((?:"[^"]*"|\("[^"]*", [\d.]+\)|, |,\s+)+)\]',src): A|=set(re.findall(r'"([^"]+)"',m))
A|={p[0] for p in PROMESAS}
for a in sorted(A):
    b,_,k=a.partition("#"); k=int(k or 1); c=len(re.findall("(?="+re.escape(n(b)[:-1])+")",T))
    if c<k or (c>1 and "#" not in a): print(c,"veces:",a)
print(len(A),"anclas")
