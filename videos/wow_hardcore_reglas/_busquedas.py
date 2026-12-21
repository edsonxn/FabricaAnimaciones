"""Arma busquedas.json desde _clips_por_escena.json (16-dic): cada beat toma un clip FIJO de su escena (§R69: el ítem que se
narra, aunque sea feo) y rota entre los fijos; si se repite un clip avanza 8 s dentro del mismo tramo. Sin búsquedas libres
(§R71: solo gameplay puro revisado)."""
import json
DUR = json.load(open("_dur_clips.json"))
tl = json.load(open("timeline.json", encoding="utf-8"))
beats = json.load(open("beats.json", encoding="utf-8"))
cl = json.load(open("_clips_por_escena.json", encoding="utf-8"))
def escena(t):
    for e in tl["escenas"]:
        if e["t0"] - 0.01 <= t < e["t1"]:
            return e["id"]
    return tl["escenas"][-1]["id"]
# §R69: si la frase del beat nombra un ítem, el clip es ESE ítem (no la rotación de la escena)
ITEM = [("Mak'gora", [("8CspHkyz1nw", 70), ("8CspHkyz1nw", 125)]), ("Hogger", [("du_PG6-df3o", 33), ("2XJxgGJKevk", 15)]),
        ("Arugal", [("GMIRiz7q4DU", 7), ("cL65DqKG1E4", 4), ("9QaW_I4DVDk", 12)]), ("Mor'Ladim", [("q0EHhgh05f8", 50)]),
        ("Tiritas", [("bjmkZWgeOUk", 8)]), ("Fingir muerte", [("fu8D0nCxYI4", 15)]), ("Esfumar", [("7nnE0NnWeNE", 20), ("Vs-Ngj5qNAU", 10)]),
        ("Nova de escarcha", [("0Yj18ufS-Pw", 14)]), ("Pisotón", [("kAe_OUrROXw", 8)]), ("Fusión de las sombras", [("Mug448-U5Lk", 40), ("0IygiWraU-U", 2)]),
        ("acción libre", [("XoZQPmiL4So", 30), ("-0Gn23x08bE", 20)]), ("Muñeco-diana", [("Msf96wWPOHM", 4), ("BE3zZobaNWk", 25)]),
        ("Escudo divino", [("KjMk-rk1qEk", 126)]), ("Piedra de hogar", [("KjMk-rk1qEk", 190)]),
        ("Aquelarre", [("8I0VuPNuTjU", 160), ("0bHzxhXOUZE", 90)]), ("Mina Abisal", [("MDIXc1TASgA", 45)]), ("Cantera", [("VXqASzASCC4", 43)]),
        ("minero kóbold", [("5Qd-qIkLnz4", 85)]), ("Minero kóbold", [("5Qd-qIkLnz4", 85)]), ("trampero", [("hazjl166lBA", 105)]),
        ("wendigo", [("rLgDTdjUPxM", 105), ("Pqy00b-AZOk", 41)]), ("Melenas", [("_E6FqYxWtx0", 38), ("lhE9ijyALSY", 96)]),
        ("Cima del Trueno", [("VkxOOkZtVeU", 1)]), ("Entrañas", [("gi_UTIH8lAU", 12), ("9T6TurpYxVY", 3)]),
        ("Mil Agujas", [("vC8riCXj14w", 75), ("5wwwKAA-75k", 6), ("6ORX_mHYvL8", 6)]), ("sanador espiritual", [("ZVB9o6rPLaw", 18)]),
        ("Reencarnación", [("bD89nH_puPc", 15)]), ("subasta", [("Ov4wnAh2vgc", 30)]), ("venda", [("gTf4bzV-M9M", 2), ("hMmT8L7XYI0", 57)]),
        ("Primeros auxilios", [("gTf4bzV-M9M", 2)]), ("guardia", [("Z4VuSv7_Hhs", 27)]), ("Minas de la Muerte", [("kQlAPtj8g1I", 960), ("ehJsw2qCNYU", 1256)]),
        ("Colmillo Oscuro", [("pw4UTXUZDAw", 1446)]), ("Monasterio", [("GMal7M01l84", 1200)])]
uso, n_esc, out = {}, {}, {}
for b in beats:
    eid = escena((b["t0"] + b["t1"]) / 2)
    c = cl.get(eid) or cl["cierre"]
    k = n_esc.get(eid, 0); n_esc[eid] = k + 1
    hit = [l for kw, l in ITEM if kw.lower() in b.get("texto", "").lower()]
    lista = hit[-1] if hit else c["fijos"]
    vid, desde = lista[(k if not hit else uso.get(("i", id(lista)), 0)) % len(lista)]
    if hit:
        uso[("i", id(lista))] = uso.get(("i", id(lista)), 0) + 1
    n = uso.get((vid, desde), 0); uso[(vid, desde)] = n + 1
    d = desde + n * 8
    if d > DUR[vid] - 10:
        d = max(0, DUR[vid] - 10 - (n * 5) % max(1, DUR[vid] - 10))
    out[b["id"]] = {"url": f"https://youtu.be/{vid}", "desde": int(d)}
json.dump(out, open("busquedas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "beats fijos")
