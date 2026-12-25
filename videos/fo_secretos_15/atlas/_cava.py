# -*- coding: utf-8 -*-
"""25-dic: clip «hoyo» del Mensajero (una palada de dlcpittshoveling01: clava a 1.53 s, levanta la tierra y la aguanta) y tierra en la pala SOLO después de clavarla. CPU."""
import numpy as np
from _agarra import C
P = "modelos/vivo_mensajero_cava_s15.glb"; c = C(P); s = c
tn = np.arange(0, 6.61, .05); ts = np.interp(tn, [0, 1.53, 2.35], [.9, 2.8, 3.75]) + np.where(tn > 2.35, .07 * np.sin((tn - 2.35) * 1.5), 0)
c.recorta("cava", "hoyo", ts, tn); n = c.nodo("Dummy01_Scrap"); a = c.anim("hoyo"); a["channels"] = [x for x in a["channels"] if not (x["target"]["node"] == n and x["target"]["path"] == "scale")]
k = np.array([0, 1.5, 1.72, 6.6]); e = np.array([.01, .01, 1, 1]); a["samplers"].append(dict(input=c.mete(k), output=c.mete(np.stack([e] * 3, 1)), interpolation="LINEAR")); a["channels"].append(dict(sampler=len(a["samplers"]) - 1, target=dict(node=n, path="scale")))
for m in c.J["materials"]:
    if "Scra" in m.get("name", ""): m["pbrMetallicRoughness"]["baseColorFactor"] = [.62, .43, .27, 1]; print("tierra", m["name"])
c.guarda(P)
