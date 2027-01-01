# -*- coding: utf-8 -*-
"""De quién es un diálogo de Skyrim: lee el juego instalado (solo lectura, ~40 s) y da la misión con TODAS sus líneas en español.
   python nucleo/atlas3d/bethesda/dialogos_mision.py "Soy Fjola"      → misión que contiene esa frase, completa
   python nucleo/atlas3d/bethesda/dialogos_mision.py --solo "trofeo"  → solo el nombre de la misión y la frase"""
import struct,zlib,mmap,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf8')
import nombres_es as N; from bsa import BSA
b=BSA(N.RUTA); d=b.lee("strings/skyrim_spanish.ilstrings"); n=struct.unpack_from("<I",d)[0]; B=8+8*n; S={}
for j in range(n):
    k,o=struct.unpack_from("<II",d,8+8*j); L=struct.unpack_from("<I",d,B+o)[0]; S[k]=d[B+o+4:B+o+4+L].rstrip(b"\0").decode('utf8','replace')
f=open(r"D:\SteamLibrary\steamapps\common\Skyrim Special Edition\Data\Skyrim.esm","rb"); m=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)
def subs(t):
    p=0;big=0
    while p+6<=len(t):
        s=t[p:p+4]; z=struct.unpack_from('<H',t,p+4)[0]; p+=6
        if s==b'XXXX': big=struct.unpack_from('<I',t,p)[0]; p+=z; continue
        if big: z=big;big=0
        yield s,t[p:p+z]; p+=z
Q={};D={};I=[]
def rec(p):
    t,z,fl,fid=struct.unpack_from('<4sIII',m,p); x=m[p+24:p+24+z]
    if fl&0x40000: x=zlib.decompress(x[4:])
    return fid,x
p=0; E=len(m); cur=None
p=24+struct.unpack_from('<I',m,4)[0]
while p<E:
    t,z=struct.unpack_from('<4sI',m,p)
    if t==b'GRUP':
        gt=struct.unpack_from('<I',m,p+12)[0]
        if gt==0 and m[p+8:p+12] not in (b'QUST',b'DIAL'): p+=z
        else: p+=24
        continue
    if t in(b'QUST',b'DIAL',b'INFO'):
        fid,x=rec(p)
        if t==b'QUST': Q[fid]=next((v.rstrip(b'\0').decode('latin1') for s,v in subs(x) if s==b'EDID'),'?')
        elif t==b'DIAL': cur=next((struct.unpack('<I',v)[0] for s,v in subs(x) if s==b'QNAM'),0)
        else: I.append((cur,fid,[struct.unpack('<I',v)[0] for s,v in subs(x) if s==b'NAM1' and len(v)==4]))
    p+=24+z
a=sys.argv[1:]; solo="--solo" in a; busca=[x.lower() for x in a if x!="--solo"]
H={}
for q,_,L in I:
    for k in L:
        if any(b in S.get(k,"").lower() for b in busca): H.setdefault(q,set()).add(k)
for q,ks in H.items():
    print("#### MISIÓN",Q.get(q),hex(q or 0))
    for c,_,L in I:
        if c==q:
            for k in L:
                if k in ks or not solo: print("  ","***" if k in ks else "",S.get(k))
