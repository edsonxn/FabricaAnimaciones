import gzip,struct,zipfile,os,json,collections
J=os.path.expandvars(r'%APPDATA%/.minecraft/versions/OptiFine 1.21.10/OptiFine 1.21.10.jar')
class R:
    def __init__(s,b): s.b=b; s.i=0
    def u(s,f):
        n=struct.calcsize(f); v=struct.unpack_from(f,s.b,s.i); s.i+=n; return v[0]
    def st(s): n=s.u('>H'); v=s.b[s.i:s.i+n].decode('utf8','replace'); s.i+=n; return v
    def p(s,t):
        if t==1: return s.u('>b')
        if t==2: return s.u('>h')
        if t==3: return s.u('>i')
        if t==4: return s.u('>q')
        if t==5: return s.u('>f')
        if t==6: return s.u('>d')
        if t==7: n=s.u('>i'); v=s.b[s.i:s.i+n]; s.i+=n; return list(v)
        if t==8: return s.st()
        if t==9: k=s.u('>b'); n=s.u('>i'); return [s.p(k) for _ in range(n)]
        if t==10:
            d={}
            while 1:
                k=s.u('>b')
                if k==0: return d
                n=s.st(); d[n]=s.p(k)
        if t==11: return [s.u('>i') for _ in range(s.u('>i'))]
        if t==12: return [s.u('>q') for _ in range(s.u('>i'))]
def lee(b):
    b=gzip.decompress(b) if b[:2]==b'\x1f\x8b' else b
    r=R(b); r.u('>b'); r.st(); return r.p(10)
Z=zipfile.ZipFile(J)
def pieza(n):
    d=lee(Z.read('data/minecraft/structure/ancient_city/'+n+'.nbt'))
    P=[(x['Name'].replace('minecraft:',''),x.get('Properties',{})) for x in d['palette']]
    return d['size'],[(tuple(b['pos']),*P[b['state']],b.get('nbt')) for b in d['blocks']]
