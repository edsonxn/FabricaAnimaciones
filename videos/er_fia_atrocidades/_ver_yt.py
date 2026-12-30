# -*- coding: utf-8 -*-
"""Compara en YouTube (solo lectura) dos videos de Runa: python _ver_yt.py <id> <id>"""
import os, sys, json
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); sys.path.insert(0, "nucleo")
import youtube as y
c = y.resolver_canal("runa_caida")
for v in y.api(c, "GET", "/videos", params=dict(part="snippet,status,contentDetails,processingDetails,localizations", id=",".join(sys.argv[1:])))["items"]:
    s, p = v["snippet"], v["status"]
    print(v["id"], p["privacyStatus"], "| sale", p.get("publishAt"), "|", p["uploadStatus"], v.get("processingDetails", {}).get("processingStatus"), v["contentDetails"]["duration"], v["contentDetails"]["definition"], "|", s["title"], "| desc", len(s["description"]), "| etiquetas", len(s.get("tags", [])), "| idiomas", sorted(v.get("localizations", {})), "| sintetico", p.get("containsSyntheticMedia"), "| niños", p.get("madeForKids"), "| mini", "maxres" in s["thumbnails"])
    print("   srt:", [(x["snippet"]["language"], x["snippet"]["status"]) for x in y.api(c, "GET", "/captions", params=dict(part="snippet", videoId=v["id"]))["items"]])
