# Genera busquedas.json para fo_armas_nunca a partir de beats.json + timeline.json.
# ⚠ 20-dic: busquedas.json ya tiene la 2.ª vuelta a mano (47 beats tras la revisión de medios). NO volver a correr este script o se pierde.
# Cada beat toma las búsquedas de la FRASE que más lo cubre (§R69: el clip es ESA arma / ESE lugar).
# Gameplay puro (§R71): «no commentary» en la principal; se revisan 3 cuadros por clip antes de fx.
# P[frase] = lista de opciones; el k-ésimo beat de la frase usa la opción k % len (lista de búsquedas o {url, desde}).
import json, os
D = os.path.dirname(os.path.abspath(__file__))
NV, F3, F4 = "Fallout New Vegas", "Fallout 3", "Fallout 4"
nc = " no commentary"
CW = "8YZHXfjnsXU"      # Coyote Wild: MegaPistol 0:08-1:37 · Disintegrator 1:37-2:31 · Faderator 2:31-4:30


def q(*xs):
    return list(xs)


def fijo(vid, desde):
    return {"url": f"https://youtu.be/{vid}", "desde": desde}


P = {
    # gancho: la sala del programador y el rifle (lo mejor primero, §R61)
    "intro_0": [q(f"{NV} Mojave Wasteland walk{nc}", f"{NV} Mojave{nc}")],
    "intro_1": [fijo(CW, 160), q(f"Mentats Test Level {NV}", f"Faderator {NV}")],
    "intro_2": [fijo(CW, 200), q(f"Mentats Test Level {NV}", f"Faderator {NV}")],
    "intro_3": [q(f"{NV} weapons showcase{nc}", f"{F4} weapons showcase{nc}"), q(f"{F3} weapons showcase{nc}")],
    # 15 Holy Frag Grenade — Searchlight
    "p15_0": [q(f"Holy Frag Grenade {NV}", f"Holy Frag Grenade {NV}{nc}")],
    "p15_1": [q(f"Camp Searchlight church {NV}{nc}", f"Camp Searchlight {NV}"), q(f"Camp Searchlight church basement golden geckos {NV}")],
    "p15_2": [q(f"Camp Searchlight church basement {NV}", f"Holy Frag Grenade location {NV}")],
    "p15_3": [q(f"Holy Frag Grenade explosion {NV}", f"Holy Frag Grenade {NV}")],
    "p15_4": [q(f"Holy Frag Grenade {NV}", f"Holy Frag Grenade explosion {NV}")],
    "p15_5": [q(f"Holy Frag Grenade explosion {NV}", f"Holy Frag Grenade {NV}")],
    # 14 Firelance — UFO que cae
    "p14_0": [q(f"Firelance {F3}", f"Firelance {F3}{nc}")],
    "p14_1": [q(f"Firelance UFO crash {F3}", f"Firelance UFO {F3}"), q(f"{F3} Capital Wasteland walk{nc}")],
    "p14_2": [q(f"Firelance water tower {F3}", f"Firelance location {F3}")],
    "p14_3": [q(f"Firelance {F3} gameplay", f"Firelance {F3}")],
    "p14_4": [q(f"Firelance UFO crash {F3}", f"Firelance {F3}")],
    "p14_5": [q(f"Firelance {F3} gameplay", f"Firelance {F3}")],
    # 13 Lily — Jacobstown
    "p13_0": [q(f"Lily companion vertibird blade {NV}", f"Lily companion {NV}")],
    "p13_1": [q(f"Jacobstown {NV}{nc}", f"Jacobstown {NV}"), q(f"Lily companion {NV}")],
    "p13_2": [q(f"Lily vertibird blade {NV}", f"Lily companion dialogue {NV}")],
    "p13_3": [q(f"Lily companion combat {NV}", f"Lily companion {NV}")],
    "p13_4": [q(f"Lily companion {NV}", f"Jacobstown {NV}")],
    "p13_5": [q(f"Lily companion combat {NV}", f"Lily companion {NV}")],
    # 12 Mirelurk Bait — Anchorage Memorial
    "p12_0": [q(f"Mirelurk bait grenade {F3}", f"Mirelurk bait {F3}")],
    "p12_1": [q(f"Anchorage Memorial {F3}{nc}", f"Anchorage Memorial Moira {F3}"), q(f"Moira Brown Wasteland Survival Guide {F3}")],
    "p12_2": [q(f"Mirelurk bait grenade {F3}", f"Mirelurk {F3}{nc}")],
    "p12_3": [q(f"Mirelurk queen {F3}{nc}", f"Mirelurk {F3}")],
    "p12_4": [q(f"Mirelurk {F3}{nc}", f"Anchorage Memorial {F3}")],
    # 11 Nellis Artillery — Boomers
    "p11_0": [q(f"Nellis Air Force Base Boomers artillery {NV}", f"Nellis Air Force Base {NV}{nc}")],
    "p11_1": [q(f"Nellis Air Force Base artillery {NV}{nc}", f"Boomers artillery {NV}"), q(f"Nellis Air Force Base {NV}{nc}")],
    "p11_2": [q(f"Nellis artillery weapon {NV}", f"Fat Man {NV}{nc}")],
    "p11_3": [q(f"Nellis Air Force Base {NV}{nc}", f"Boomers {NV}")],
    "p11_4": [q(f"{NV} killing raiders{nc}", f"{NV} Powder Gangers fight{nc}")],
    "p11_5": [q(f"Boomers artillery {NV}", f"Nellis Air Force Base {NV}")],
    # 10 Sonora Cruz — Regulator HQ
    "p10_0": [q(f"Sonora Cruz {F3}", f"Regulator HQ {F3}")],
    "p10_1": [q(f"Regulator HQ Sonora Cruz {F3}", f"Regulator HQ {F3}{nc}")],
    "p10_2": [q(f"Sonora Cruz 10mm pistol {F3}", f"Sonora Cruz {F3}")],
    "p10_3": [fijo("HwSoFx2BHyM", 390), fijo("HwSoFx2BHyM", 470)],
    "p10_4": [fijo("HwSoFx2BHyM", 540), q(f"Dogmeat {F3}{nc}")],
    "p10_5": [q(f"Sonora Cruz {F3}", f"Regulator HQ {F3}")],
    # 9 Liberty Laser
    "p9_0": [q(f"Liberty Prime {F3}", f"Liberty Prime laser {F3}")],
    "p9_1": [q(f"Liberty Prime laser {F3}{nc}", f"Liberty Prime {F3}"), q(f"Liberty Prime Jefferson Memorial {F3}")],
    "p9_2": [q(f"Liberty Laser {F3}", f"Liberty Prime laser weapon console {F3}")],
    "p9_3": [q(f"Liberty Laser {F3}", f"Liberty Prime laser weapon {F3}")],
    "p9_4": [q(f"Liberty Prime {F3}", f"Liberty Prime laser {F3}")],
    # 8 Prototype Railway Rifle — Railroad HQ
    "p8_0": [q(f"Prototype railway rifle {F4}", f"Tinker Tom railway rifle test {F4}")],
    "p8_1": [q(f"Railroad HQ Tinker Tom {F4}", f"Railroad HQ {F4}{nc}")],
    "p8_2": [q(f"Prototype railway rifle {F4}", f"Tinker Tom Terry {F4}")],
    "p8_3": [q(f"Railway rifle {F4}{nc}", f"Railway rifle {F4}")],
    "p8_4": [q(f"Railroad HQ {F4}{nc}", f"Railroad {F4}")],
    # 7 Wazer Wifle — Shaun / Little Lamplight
    "p7_0": [q(f"Wazer Wifle {F4}", f"Wazer Wifle {F4}{nc}")],
    "p7_1": [q(f"Synth Shaun {F4}", f"Shaun synth child {F4}{nc}")],
    "p7_2": [q(f"Wazer Wifle {F4}", f"Wazer Wifle {F4} gameplay")],
    "p7_3": [q(f"Little Lamplight {F3}{nc}", f"Little Lamplight {F3}"), q(f"Wazer Wifle {F3}", f"Little Lamplight Biwwy {F3}")],
    "p7_4": [q(f"Wazer Wifle {F4}", f"Little Lamplight {F3}")],
    # 6 AX90 Fury
    "p6_0": [q(f"AX90 Fury {F4}", f"AX90 Fury plasma {F4}")],
    "p6_1": [q(f"AX90 Fury {F4}", f"Plasma rifle {F4}{nc}")],
    "p6_2": [q(f"AX90 Fury {F4}", f"{F4} Commonwealth walk{nc}")],
    "p6_3": [q(f"AX90 Fury {F4}", f"Plasma rifle {F4}")],
    # 5 Mysterious Stranger
    "p5_0": [q(f"Mysterious Stranger {F3}", f"Mysterious Stranger perk {NV}")],
    "p5_1": [q(f"Mysterious Stranger VATS {F3}", f"Mysterious Stranger {NV}"), q(f"Mysterious Stranger perk {NV}")],
    "p5_2": [q(f"Mysterious Stranger 44 magnum {F3}", f"Mysterious Stranger magnum {NV}")],
    "p5_3": [q(f"Mysterious Stranger 44 magnum {NV}", f"Mysterious Stranger {F3}")],
    "p5_4": [q(f"Mysterious Stranger {NV}", f"Mysterious Stranger {F3}")],
    # 4 armas de prueba (MegaPistol, Disintegrator)
    "p4_0": [fijo(CW, 12)],
    "p4_1": [fijo(CW, 40)],
    "p4_2": [fijo(CW, 60), fijo(CW, 80)],
    "p4_3": [fijo(CW, 105), fijo(CW, 125)],
    "p4_4": [fijo(CW, 140)],
    # suscripción: atmósfera de radio
    "subs_0": [q(f"{F4} Diamond City Radio{nc}", f"{F4} radio{nc}")],
    "subs_1": [q(f"{F4} Commonwealth walk{nc}", f"{F4} Boston{nc}")],
    # 3 Homing Beacon — Yangtze
    "p3_0": [q(f"Homing beacon {F4}", f"Captain Zao homing beacon {F4}")],
    "p3_1": [q(f"Shamrock Taphouse Donny Kowalski {F4}", f"Here There Be Monsters {F4}"), q(f"Boston harbor {F4}{nc}")],
    "p3_2": [q(f"Yangtze submarine Captain Zao {F4}", f"Here There Be Monsters {F4}")],
    "p3_3": [q(f"Homing beacon nuke {F4}", f"Homing beacon {F4}"), q(f"Homing beacon slow motion {F4}")],
    "p3_4": [q(f"Homing beacon {F4}", f"Yangtze submarine {F4}")],
    # 2 Nuke (Broadsider nuclear)
    "p2_0": [q(f"Nuke weapon {F4} broadsider", f"Broadsider {F4}")],
    "p2_1": [q(f"Broadsider {F4}", f"USS Constitution Ironsides {F4}")],
    "p2_2": [q(f"Nuke weapon {F4} broadsider", f"Fat Man nuke {F4}{nc}")],
    "p2_3": [q(f"{F4} test cell all weapons", f"Nuke weapon {F4}")],
    "p2_4": [q(f"Fat Man nuke explosion {F4}{nc}", f"Nuke weapon {F4}")],
    # 1 The Faderator
    "p1_0": [fijo(CW, 155)],
    "p1_1": [q(f"Mentats Test Level {NV}", f"Mentats Test Level"), fijo(CW, 175)],
    "p1_2": [q(f"Mentats Test Level {NV}", f"Mentats Test Level brahmin"), fijo(CW, 190)],
    "p1_3": [fijo(CW, 210), fijo(CW, 230)],
    "p1_4": [q(f"Faderator {NV}", f"Faderator {NV} gameplay"), fijo(CW, 250)],
    "p1_5": [fijo(CW, 262)],
    # cierre
    "cierre_0": [q(f"{NV} Mojave sunset{nc}", f"{NV} Mojave{nc}")],
    "cierre_1": [q(f"Skyrim walk{nc}", f"Skyrim{nc}")],
    "cierre_2": [q(f"{F4} Commonwealth sunset{nc}", f"{F3} Capital Wasteland{nc}")],
}

beats = json.load(open(os.path.join(D, "beats.json"), encoding="utf-8"))
tl = json.load(open(os.path.join(D, "timeline.json"), encoding="utf-8"))
frases = [(f["key"], f["t0"], f["t1"]) for e in tl["escenas"] for f in e["frases"]]
faltan = [k for k, _, _ in frases if k not in P]
assert not faltan, f"frases sin búsqueda: {faltan}"
cuenta, out, mapa = {}, {}, {}
for b in beats:
    def solape(fr):
        return min(b["t1"], fr[2]) - max(b["t0"], fr[1])
    k = max(frases, key=solape)[0]
    if solape(next(f for f in frases if f[0] == k)) <= 0:      # beat en silencio: la frase más cercana
        k = min(frases, key=lambda fr: min(abs(b["t0"] - fr[2]), abs(b["t1"] - fr[1])))[0]
    n = cuenta.get(k, 0)
    cuenta[k] = n + 1
    op = P[k][n % len(P[k])]
    if isinstance(op, dict):
        op = dict(op, desde=op["desde"] + 9 * (n // len(P[k])))   # mismo video fijo otra vez: tramo distinto
        out[b["id"]] = op
    else:
        out[b["id"]] = [op[0] if op[0].endswith(nc) else op[0] + nc] + op[1:] + [op[0]]
    mapa[b["id"]] = k
json.dump(out, open(os.path.join(D, "busquedas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(mapa, open(os.path.join(D, "_beat_frase.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "beats ·", sum(isinstance(v, dict) for v in out.values()), "fijos")
