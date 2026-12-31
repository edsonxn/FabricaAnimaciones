import json,urllib.request
from concurrent.futures import ThreadPoolExecutor as T
I=[284666,282637,281059,285089,281598,286541,275729,219345,213105,274761,221315]
def g(a):
    l,i=a
    r=urllib.request.Request(f"https://nether.wowhead.com/forever/{l}tooltip/item/{i}",headers={"User-Agent":"Mozilla/5.0"})
    return l.strip('/') or 'en',i,json.load(urllib.request.urlopen(r,timeout=20))["name"]
D={}
for l,i,n in T(8).map(g,[(l,i) for l in ("","pt/","ru/") for i in I]): D.setdefault(l,{})[str(i)]=n
json.dump(D,open("_nombres.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
for i in I: print(i,[D[l][str(i)] for l in D])
