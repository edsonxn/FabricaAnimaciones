import io, sys, contextlib, concurrent.futures as cf
sys.argv=["x"]; src=open("_tiras.py",encoding="utf-8").read(); exec(src.split('os.makedirs("previews/_sb"')[0])
qs=[q for t in ("esfera","sacerdote","centurion","trol","gargola","ebano","cuchilla","dragon","paisaje","fatua") for q in T[t]]
R=set()
with cf.ThreadPoolExecutor(4) as ex:
    for r in ex.map(busca,qs): R|={e["id"] for e in r}
n=lambda s:s.replace("I","l").replace("0","O").replace("1","l")
D={n(i):i for i in R}; o=[]
for l in open("_fijos2.txt"):
    b,v,s=l.split(); k=D.get(n(v)); o.append(f"{b} {k or v} {s}")
    if k!=v: print(b,v,"->",k)
open("_fijos2.txt","w",newline="\n").write("\n".join(o)+"\n")
