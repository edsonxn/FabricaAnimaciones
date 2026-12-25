# -*- coding: utf-8 -*-
"""Reintenta las criaturas que no salieron; de respaldo, otro NPC del mismo tipo. python reintento.py"""
import os, re, time, urllib.request
import saca
from saca import js, una, C, WX
def disp(n):
    h = urllib.request.urlopen(urllib.request.Request("https://classicdb.ch/?npc=%d" % n, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode("utf-8", "ignore")
    return re.search(r"<title>(.*?) - ", h, re.S)[1], int(re.search(r"display(?:id|ID|Id)\D{0,6}(\d+)", h)[1])
js("require_modules().tab_creatures.setActive();await new Promise(r=>setTimeout(r,6000));return 1", 200)
n = 901400
for k, otros in dict(o1_escarlata=[1537, 1536], o1_cangrejo=[3107, 831], o1_arana_bosque=[1986, 1184]).items():
    for d in [("el de la lista", C[k][1])] + [disp(o) for o in otros]:
        n += 1
        try: r = una(k, n, d[1])
        except Exception as e: r = repr(e)[:150]
        print(k, d, r, js("const v=require_core().view;return v.toast&&v.toast.message", 60), flush=True)
        if r.startswith(("ok", "ya")): break
