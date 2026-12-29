import re,sys
sys.stdout.reconfigure(encoding='utf8')
from _wiki import cl
n=int(sys.argv[1])
for f in sys.argv[2:]:
    s=cl(open(f'fuentes_wiki/{f}.txt',encoding='utf8').read())
    s=re.sub(r'\{\{(?:Infobox|Quotation|Games|Icon)[^{}]*(?:\{\{[^{}]*\}\}[^{}]*)*\}\}','',s,flags=re.S)
    s=re.sub(r'==\s*(Notes|Appearances|Gallery|References|Sounds|Inventory)\s*==.*?(?=\n==[^=]|\Z)','',s,flags=re.S)
    print('\n######',f,len(s)); print(s[:n])
