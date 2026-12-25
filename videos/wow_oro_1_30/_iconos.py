# -*- coding: utf-8 -*-
"""_iconos.json: ícono oficial de cada objeto (ficha del tooltip de Forever/Classic por id). Desde la raíz."""
import json, sys, time, urllib.request
sys.path.insert(0, "nucleo")
import mg_wow as M
IDS = dict(liquen=249399, hojaplata=765, tinte=249409, barra_cobre=2840, mena_cobre=2770, jabali=769, cardopresto=2452, coyote=2673,
           conejo=8497, perrito=10394, cucaracha=10393, gato=8486, pez=6522, receta_pez=6661, delicia=6657, polvo=2091, aire=7069,
           glandula=4402, cria=8499, plano_hoguera=273087, plano_curtido=273096, plano_pesca=273141, hoguera=279961, cuero=2319, mena_estano=2771,
           mena_plata=2775, lana=2592, seda=4306, condor=1080, pluma=17056, bronce=2841, barra_plata=2842, llave=15869, chili=12217, escama=7287,
           cuero_ligero=2318, costillas=2889, estofado=733, pico=2901, cana=6256, libranza=262888, libranza_exp=262889)

out = {}
for k, i in IDS.items():
    if not i:
        continue
    for rama in ("forever", "classic"):
        try:
            r = urllib.request.Request(f"https://nether.wowhead.com/{rama}/mx/tooltip/item/{i}", headers={"User-Agent": "Mozilla/5.0"})
            j = json.loads(urllib.request.urlopen(r, timeout=20).read())
            if j.get("icon"):
                break
        except Exception as e:
            j = {"name": str(e)[:50]}
    print(k, i, rama, j.get("name"), j.get("icon"))
    if j.get("icon"):
        out[k] = j["icon"].lower()
        try: M.icono(out[k], 64)
        except BaseException as e: print("   sin archivo local:", str(e)[:80])
    time.sleep(.25)
json.dump(out, open("videos/wow_oro_1_30/_iconos.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
