"""Baja imágenes del juego de UESP por nombre de archivo.  python uesp.py <salida.ext> <File name>  |  python uesp.py --lista <Página>"""
import json,sys,urllib.parse,urllib.request
UA={"User-Agent":"Mozilla/5.0"}
def api(**q):
    q.update(format="json"); return json.load(urllib.request.urlopen(urllib.request.Request("https://en.uesp.net/w/api.php?"+urllib.parse.urlencode(q),headers=UA),timeout=25))
if sys.argv[1]=="--lista":
    for p in sys.argv[2:]:
        d=api(action="query",titles="Skyrim:"+p,prop="images",imlimit=200)
        print(p,[i["title"][5:] for v in d["query"]["pages"].values() for i in v.get("images",[]) if "icon" not in i["title"].lower()][:40])
else:
    d=api(action="query",titles="File:"+sys.argv[2],prop="imageinfo",iiprop="url|size")
    i=list(d["query"]["pages"].values())[0]["imageinfo"][0]
    open(sys.argv[1],"wb").write(urllib.request.urlopen(urllib.request.Request(i["url"],headers=UA),timeout=40).read()); print(sys.argv[1],i["width"],i["height"])
