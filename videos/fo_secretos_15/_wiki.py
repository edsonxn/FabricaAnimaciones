import urllib.request,urllib.parse,json,re,sys
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf8')
def api(**k):
    k["format"]="json"
    return json.load(urllib.request.urlopen(urllib.request.Request("https://fallout.wiki/api.php?"+urllib.parse.urlencode(k),headers={"User-Agent":"Mozilla/5.0"}),timeout=25))
def cl(s):
    s=re.sub(r"<ref[^>]*/>","",s); s=re.sub(r"<ref.*?</ref>","",s,flags=re.S)
    s=re.sub(r"\[\[(?:File|Image):[^\]]*\]\]","",s); s=re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]",r"\1",s)
    s=re.sub(r"<gallery.*?</gallery>","",s,flags=re.S); return re.sub(r"\n{2,}","\n",s)
def g(t):
    try:
        p=list(api(action="query",prop="revisions",rvprop="content",rvslots="main",redirects=1,titles=t)["query"]["pages"].values())[0]
        if "revisions" not in p: return t,None,""
        s=p["revisions"][0]["slots"]["main"]["*"]; f="fuentes_wiki/"+re.sub(r"[^A-Za-z0-9]+","_",p["title"])+".txt"
        open(f,"w",encoding="utf8").write(s); return t,p["title"],cl(s)
    except Exception as e: return t,None,str(e)
def b(q): 
    try: return q,[x["title"] for x in api(action="query",list="search",srsearch=q,srlimit=8)["query"]["search"]]
    except Exception as e: return q,str(e)
if __name__=="__main__":
    n=int(sys.argv[1]); T=[a for a in sys.argv[2:] if not a.startswith("?")]; Q=[a[1:] for a in sys.argv[2:] if a.startswith("?")]
    with ThreadPoolExecutor(4) as x:
        for r in x.map(b,Q): print("BUSCA",r)
        for t,r,s in x.map(g,T): print("\n######",t,"->",r,"\n"+s[:n])
