# -*- coding: utf-8 -*-
"""Imágenes de UESP que Fandom no tiene (el servidor va a ~3 KB/s: curl paciente, se reanuda) → pegatinas/_orig/ o pantallas/"""
import json, os, subprocess, sys, urllib.request, urllib.parse
sys.stdout.reconfigure(encoding="utf-8")
L = [("pegatinas/_orig/sibbi.jpg", "SR-npc-Sibbi Black-Briar.jpg"), ("pegatinas/_orig/varona.jpg", "SR-npc-Varona Nelas.jpg"), ("pegatinas/_orig/graciano_bloodmoon.jpg", "BM-npc-Gratian Caerellius.jpg"),
     ("pegatinas/_orig/graciano_esqueleto.jpg", "SR-creature-Gratian Caerellius.jpg"), ("pegatinas/_orig/varona2.jpg", "SR-npc-Varona Nelas 02.jpg"), ("pegatinas/_orig/graciano_bloodmoon2.jpg", "BM-npc-Gratian Caerellius 02.jpg"),
     ("pegatinas/_orig/valdr.jpg", "SR-npc-Valdr.jpg"), ("pegatinas/_orig/wyndelius.jpg", "SR-npc-Wyndelius Gatharian.jpg"), ("pantallas/timon_roto.jpg", "SR-place-Broken Helm Hollow.jpg"),
     ("pantallas/bloodmoon_mina.jpg", "BM-interior-Raven Rock Mine Entrance.jpg"), ("pantallas/chillwind.jpg", "SR-place-Chillwind Depths.jpg"), ("pegatinas/_orig/nota_rota.png", "SR-icon-book-TornNote.png")]
for dst, n in L:
    if os.path.exists(dst): continue
    q = urllib.parse.urlencode(dict(action="query", prop="imageinfo", iiprop="url|size", titles="File:" + n, format="json"))
    i = next(iter(json.load(urllib.request.urlopen(urllib.request.Request("https://en.uesp.net/w/api.php?" + q, headers={"User-Agent": "Mozilla/5.0"}), timeout=60))["query"]["pages"].values())).get("imageinfo")
    if not i: print("✗ no existe", n, flush=True); continue
    i = i[0]; tmp = dst + ".part"
    for _ in range(6):
        subprocess.run(["curl", "-s", "-C", "-", "-m", "240", "-A", "Mozilla/5.0", "-o", tmp, i["url"]])
        if os.path.exists(tmp) and os.path.getsize(tmp) >= i["size"]: break
    if os.path.getsize(tmp) >= i["size"]:
        os.rename(tmp, dst); print("✓", dst, i["width"], i["height"], flush=True); open("pegatinas/_fuentes_uesp.txt", "a", encoding="utf-8").write(f"{dst}: File:{n} — {i['url']}\n")
    else: print("✗ a medias", dst, flush=True)
