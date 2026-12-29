import re,sys
def limpia(f):
    t=open(f+'.txt',encoding='utf8').read()
    t=re.sub(r'<!--.*?-->','',t,flags=re.S); t=re.sub(r'\[\[(File|Image):[^\]]*\]\]','',t)
    t=re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]',r'\1',t); t=re.sub(r'\[\[(?:Skyrim:)?([^\]]*)\]\]',r'\1',t)
    return t
if __name__=='__main__':
    pats=re.compile(sys.argv[2],re.I)
    for f in sys.argv[1].split(','):
        print('=====',f)
        for l in limpia(f).split('\n'):
            if pats.search(l) and len(l)>40: print('-',l[:int(sys.argv[3]) if len(sys.argv)>3 else 700])
