"""Arma busquedas.json desde _clips_por_escena.json (12-dic): cada beat toma un clip FIJO de su escena (R69) y rota por
sus ids avanzando el tramo; cada 3.er beat usa la búsqueda de respaldo de la escena para variar. Duraciones = investigación §3."""
import json
DUR = {"GMal7M01l84": 4636, "HoazE-TvmsQ": 1327, "S3q9m_jz8WM": 569, "vEAP0vMeDGI": 1326, "2E25EUOtI6s": 639,
       "U6qeuvoursQ": 322, "Fa-m_rCbNyo": 732, "drGoKHQ7iGM": 649, "WN6yXXOm6bE": 791, "vningyPuHYk": 356,
       "hluNnUw8Ui4": 253, "gLKbHGs6mSw": 435, "ZquXUhh9cnQ": 778, "QFWSGilSdAs": 1104, "qSUlpPsKmpY": 535,
       "75S8_45CTpc": 290, "BSJEt1MlucY": 499, "iIgyiCA3vlU": 641, "Rw6HrO7bUR4": 2052, "ZmH7Mmm56b0": 1633,
       "dKQQABVhGXw": 812, "SX_jFHQGHMo": 184, "fu8c6C6bPkY": 630, "b-nbY7KpBmE": 526, "heJsemraX9Y": 450,
       "DgKyfm6hAG8": 143, "ptyhu1dDpRc": 383, "lKF7CpD8IPg": 83, "bS6XKVQeszY": 505, "pi7zzPHK55w": 228,
       "LYWqDuKxm9c": 528, "1DN_T3zL84U": 735, "EReyy7QCRPM": 96, "HmsBzSMGlKM": 99, "knrbouuAzJk": 512,
       "ACr-eMIB9V0": 77, "OfU2VxWCSo8": 4053, "TSBBPmBl4ac": 594, "fjX1zAheWNA": 2423, "QnfMyK5g6nE": 533}
tl = json.load(open("timeline.json", encoding="utf-8"))
beats = json.load(open("beats.json", encoding="utf-8"))
cl = json.load(open("_clips_por_escena.json", encoding="utf-8"))
def escena(t):
    for e in tl["escenas"]:
        if e["t0"] - 0.01 <= t < e["t1"]:
            return e["id"]
    return tl["escenas"][-1]["id"]
uso, n_esc, out = {}, {}, {}
for b in beats:
    eid = escena((b["t0"] + b["t1"]) / 2)
    c = cl.get(eid) or cl["cierre"]
    if eid == "overgear":
        c = cl["p13"] if b["t0"] < 300 else cl["p1"]        # gameplay de fondo bajo la marca (Overgear lo tapa)
    k = n_esc.get(eid, 0); n_esc[eid] = k + 1
    fijos = c["fijos"]
    if not fijos or (k % 3 == 2 and c["buscar"]):
        out[b["id"]] = c["buscar"][(k // 3) % len(c["buscar"])] if c["buscar"] else "wow forever leveling gameplay"
        continue
    vid, desde = fijos[(k - k // 3) % len(fijos)]
    n = uso.get((vid, desde), 0); uso[(vid, desde)] = n + 1
    d = desde + n * 23
    if vid in DUR and d > DUR[vid] - 12:
        d = max(0, desde - 30 * n) if desde - 30 * n > 0 else (n * 17) % max(1, DUR[vid] - 12)
    out[b["id"]] = {"url": f"https://youtu.be/{vid}", "desde": int(d)}
json.dump(out, open("busquedas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "beats;", sum(isinstance(v, dict) for v in out.values()), "fijos")
