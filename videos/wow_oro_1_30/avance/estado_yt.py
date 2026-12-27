"""Estado por API de los videos dados: python avance/estado_yt.py ID…"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "nucleo")); sys.stdout.reconfigure(encoding="utf-8")
import youtube as Y
cid = Y.resolver_canal("cronicas_warcraft")
for v in Y.api(cid, "GET", "/videos", params=dict(part="snippet,status,contentDetails,processingDetails,localizations", id=",".join(sys.argv[1:])))["items"]:
    s, c = v["status"], v["contentDetails"]
    print(v["id"], "|", v["snippet"]["title"], "|", c["duration"], "|", s["privacyStatus"], s.get("publishAt"), "|", s["uploadStatus"], s.get("rejectionReason"), "|", v.get("processingDetails", {}).get("processingStatus"), "| bloqueo:", c.get("regionRestriction"), "| idiomas:", sorted(v.get("localizations", {})), "| enlace:", "qV8GXUm60ac" in v["snippet"]["description"], "| sintético:", s.get("containsSyntheticMedia"))
