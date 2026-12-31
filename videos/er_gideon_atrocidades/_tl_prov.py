# -*- coding: utf-8 -*-
"""Tiempos PROVISIONALES (31-dic-2026), sin Whisper ni GPU: largo real de cada toma _s1 + 0,77 s de hueco (la media medida en er_fia) + pre/post
de cada escena → _tl_prov.json {clave: [t0, t1]}. NO es timeline.json: `seleccionar` + `tiempo` lo reemplazan."""
import json, wave, guion
t, out = 0.0, {}
for e in guion.ESCENAS:
    t += e.get("pre", 0)
    for i, _ in enumerate(e["frases"]):
        k = f"{e['id']}_{i}"; w = wave.open(f"voz/cands/{k}_s1.wav"); d = w.getnframes() / w.getframerate()
        out[k] = [round(t, 2), round(t + d, 2)]; t += d + .77 - .13
    t += e.get("post", 0)
json.dump(out, open("_tl_prov.json", "w", encoding="utf-8"), indent=1)
if __name__ == "__main__":
    print("total ≈", round(t), "s =", f"{int(t//60)}:{int(t%60):02d}")
