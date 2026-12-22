"""Anclas que por prefijo se enganchan en otra palabra («uno» en «unos»)."""
import re,sys,json
sys.path.insert(0,'.'); sys.path.insert(0,'../../nucleo')
import comun
n=comun._norm
T={f['key']:f for e in json.load(open('timeline.json',encoding='utf8'))['escenas'] for f in e['frases']}
def rev(d,l,e,i,p,k):
    try: t=comun.ww(e,int(i),p,k)
    except Exception as x: print('ERROR',d,l,x); return
    ws=T[f'{e}_{i}']['words']; j=min(range(len(ws)),key=lambda q:abs(ws[q]['s']-t))
    ob=[n(x) for x in p.split()]; got=[n(w['w']) for w in ws[j:j+len(ob)]]
    if got!=ob: print(d,l,e,i,repr(p),'->',' '.join(got),round(t,2))
for a in ('planos_post.py','planos_fijos.py','escenas.py'):
    for l,x in enumerate(open(a,encoding='utf8'),1):
        for m in re.finditer(r'ww\("(\w+)", (\d+), "([^"]+)"(?:, (?:n=)?(\d+))?',x): rev(a,l,m[1],m[2],m[3],int(m[4] or 0))
        for m in re.finditer(r'\("(\w+)", (\d+), "([^"]+)", (\d+), "\w+"',x): rev(a+' sfx',l,m[1],m[2],m[3],int(m[4]))
