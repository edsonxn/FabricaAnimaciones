# compara lo que oyó Whisper con el guion en las frases que no pasaron
import json,sys,os,re,difflib,unicodedata
sys.path[:0]=[os.getcwd(),r'C:\FabricaAnimaciones\nucleo']
import guion
E=json.load(open('voz/eval.json',encoding='utf8')); F={}
for n,v in vars(guion).items():
    if isinstance(v,list):
        for d in v:
            if isinstance(d,dict):
                i=d.get('id') or d.get('key')
                for x in d.values():
                    if isinstance(x,list) and x and all(isinstance(t,str) for t in x):
                        for j,t in enumerate(x): F.setdefault(f'{i}_{j}',t)
N=lambda s:re.findall(r'[a-z0-9ñ]+',''.join(c for c in unicodedata.normalize('NFD',re.sub(r'\[.*?\]','',s).lower()) if unicodedata.category(c)!='Mn'))
print(len(F))
for k in sys.argv[1:]:
    e=next(v for q,v in E.items() if q.startswith(k+'_s'))
    if k not in F: print(k,'sin texto'); continue
    a,b=N(F[k]),N(e['hyp']); print(k,round(e['cer'],3),round(e['tail_ratio'],2),[(' '.join(a[i:j]),' '.join(b[m:n])) for t,i,j,m,n in difflib.SequenceMatcher(None,a,b).get_opcodes() if t!='equal'])
