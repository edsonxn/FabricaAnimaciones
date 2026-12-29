import itertools, urllib.request, json, sys
from concurrent.futures import ThreadPoolExecutor
L=[l.split() for l in open("_fijos2.txt") if l.strip()]
def ok(i):
    try:
        r=urllib.request.urlopen(f"https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={i}",timeout=15)
        d=json.load(r); return i,d["author_name"]+" · "+d["title"]
    except Exception as e: return i,None
M={}
for v in dict.fromkeys(x[1] for x in L):
    op=[{"I":"Il","l":"lI","O":"O0","0":"0O"}.get(c,c) for c in v]
    base=ok(v)
    if base[1]: M[v]=base; continue
    with ThreadPoolExecutor(6) as ex:
        h=[r for r in ex.map(ok,["".join(p) for p in itertools.product(*op)]) if r[1]]
    M[v]=h[0] if h else (None,None)
for v,(i,t) in M.items(): print(v,"->",i,t)
open("_fijos2.txt","w",newline="\n").write("".join(f"{b} {M[v][0] or v} {s}\n" for b,v,s in L))
