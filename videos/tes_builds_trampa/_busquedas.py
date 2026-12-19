# -*- coding: utf-8 -*-
"""Escribe busquedas.json de «10 BUILDS de Skyrim tan rotas que parecen TRAMPA» (18-dic-2026): una búsqueda por FRASE
(en inglés; §R69: mientras se habla de una build, el clip es ESE poder/objeto/lugar). Nombres EN de investigacion.md (UESP). Solo Skyrim salvo la promo
final (Runa Caída = Elden Ring). Copia de tes_parejas_nunca/_busquedas.py. Correr tras `tiempo` (necesita beats.json)."""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import guion  # noqa: E402

G = "Skyrim gameplay no commentary"


def q(*s):
    return list(s) + [G]


L = [
 # intro
 q('Skyrim dual wield Elemental Fury fast attack speed', 'Skyrim Elemental Fury dual wield'),
 q('Skyrim Spellbreaker block dragon fire breath', 'Skyrim werewolf transformation'),
 q('Skyrim overpowered build', 'Skyrim best build combat'),
 q('Skyrim landscape exploration', 'Skyrim map travel'),
 q('Skyrim werewolf transformation', 'Skyrim werewolf combat'),
 # p10 gato boxeador
 q('Skyrim khajiit unarmed build', 'Skyrim unarmed combat'),
 q('Skyrim khajiit claws unarmed fist fight', 'Skyrim khajiit unarmed'),
 q('Skyrim Ratway Riften', 'Skyrim Ratway Gian the Fist Gloves of the Pugilist'),
 q('Skyrim Fists of Steel unarmed daedric gauntlets', 'Skyrim unarmed sneak attack'),
 q('Skyrim dagger left hand unarmed punch speed', 'Skyrim unarmed combat'),
 q('Skyrim one handed perk tree', 'Skyrim unarmed brawl'),
 # p9 berserker
 q('Skyrim orc berserker rage two handed', 'Skyrim orc two handed battleaxe'),
 q('Skyrim Berserker Rage orc power', 'Skyrim orc two handed combat'),
 q('Skyrim Kolbjorn Barrow', 'Skyrim Black Book Untold Legends'),
 q('Skyrim Sweep two handed power attack', 'Skyrim two handed sideways power attack'),
 q('Skyrim orcish battleaxe Limbsplitter bleed', 'Skyrim orcish battleaxe'),
 q('Skyrim marriage Lover\'s Comfort', 'Skyrim spouse home'),
 # p8 arsenal
 q('Skyrim Bound Bow conjuration', 'Skyrim bound weapons build'),
 q('Skyrim Bound Bow spell', 'Skyrim bound bow archery'),
 q('Skyrim Fort Amol prison', 'Skyrim Fort Amol Eastmarch'),
 q('Skyrim Mystic Binding bound bow damage', 'Skyrim bound bow'),
 q('Skyrim dragonbone arrows bound bow', 'Skyrim dragonbone arrows'),
 q('Skyrim bound bow undead turn', 'Skyrim draugr fleeing'),
 q('Skyrim Cidhna Mine prison escape', 'Skyrim jail'),
 # p7 cazador del alba
 q('Skyrim Dawnguard crossbow', 'Skyrim crossbow combat'),
 q('Skyrim crossbow', 'Skyrim Dawnguard crossbow damage'),
 q('Skyrim Fort Dawnguard Sorine Jurard', 'Skyrim Fort Dawnguard'),
 q('Skyrim crossbow Power Shot stagger', 'Skyrim enhanced crossbow'),
 q('Skyrim heavy armor tank', 'Skyrim crossbow vampire'),
 q('Skyrim Pinewatch', 'Skyrim Crown of Barenziah stones'),
 # p6 petrificador
 q('Skyrim Mass Paralysis spell', 'Skyrim paralysis'),
 q('Skyrim Mass Paralysis', 'Skyrim paralysis spell'),
 q('Skyrim Serpent Stone', 'Skyrim Serpent Stone paralysis'),
 q('Skyrim Ahzidal armor', 'Skyrim Ahzidal\'s Genius'),
 q('Skyrim pickpocket paralyzed', 'Skyrim paralysis pickpocket'),
 q('Skyrim dwarven centurion', 'Skyrim dragon fight'),
 q('Skyrim survival mode', 'Skyrim jarl Whiterun'),
 # p5 ejercito
 q('Skyrim Saering\'s Watch Bend Will', 'Skyrim Dragonborn riding dragon'),
 q('Skyrim dragon riding', 'Skyrim Bend Will dragon'),
 q('Skyrim summon Durnehviir', 'Skyrim Durnehviir'),
 q('Skyrim Dragon Aspect ancient Dragonborn', 'Skyrim Dragon Aspect shout'),
 q('Skyrim Ritual Stone', 'Skyrim Ritual Stone raise dead'),
 q('Skyrim draugr shout', 'Skyrim dragon riding'),
 q('Skyrim soul gem', 'Skyrim Fortify Enchanting potion'),
 q('Skyrim enchanting', 'Skyrim restoration loop'),
 # p4 la voz
 q('Skyrim shout build', 'Skyrim Thu\'um shout'),
 q('Skyrim Greybeards High Hrothgar', 'Skyrim Greybeards'),
 q('Skyrim Amulet of Talos', 'Skyrim Blessing of Talos shrine'),
 q('Skyrim shrine of Talos blessing', 'Skyrim Talos shrine'),
 q('Skyrim Morokei mask', 'Skyrim Morokei Labyrinthian'),
 q('Skyrim Konahrik mask Labyrinthian', 'Skyrim Konahrik'),
 q('Skyrim Unrelenting Force disintegrate', 'Skyrim Fus Ro Dah'),
 # campana
 q('Skyrim landscape cinematic', 'Skyrim exploration'),
 q('Skyrim gameplay', 'Skyrim landscape'),
 # p3 el muro
 q('Skyrim Spellbreaker shield', 'Skyrim shield block build'),
 q('Skyrim Bthardamz Orchendor', 'Skyrim Bthardamz'),
 q('Skyrim Spellbreaker block dragon fire breath', 'Skyrim Spellbreaker ward'),
 q('Skyrim Dragonhide shout', 'Skyrim heavy armor block'),
 q('Skyrim draugr Unrelenting Force shout block', 'Skyrim Spellbreaker'),
 q('Skyrim shield bash', 'Skyrim sword and shield combat'),
 q('Skyrim Aetherial Crown', 'Skyrim Steed Stone'),
 # p2 torbellino
 q('Skyrim dual wield Elemental Fury fast attack speed', 'Skyrim dual wield'),
 q('Skyrim dual wield Dual Flurry', 'Skyrim dual wield combat'),
 q('Skyrim Dragontooth Crater', 'Skyrim Elemental Fury word wall'),
 q('Skyrim Elemental Fury dual wield', 'Skyrim Elemental Fury shout'),
 q('Skyrim Elemental Fury', 'Skyrim dual wield fast'),
 q('Skyrim fire enchanted sword', 'Skyrim dual wield'),
 q('Skyrim Elemental Fury dual wield', 'Skyrim dual wield combat'),
 # p1 lobo de Hircine
 q('Skyrim werewolf transformation', 'Skyrim Ill Met by Moonlight'),
 q('Skyrim Bloated Man\'s Grotto', 'Skyrim Ring of Hircine Sinding'),
 q('Skyrim Savior\'s Hide', 'Skyrim Sinding'),
 q('Skyrim werewolf combat', 'Skyrim Ring of Bloodlust'),
 q('Skyrim werewolf feeding', 'Skyrim werewolf'),
 q('Skyrim werewolf Flame Cloak', 'Skyrim werewolf Dragon Aspect'),
 q('Skyrim werewolf combat', 'Skyrim werewolf killing'),
 q('Skyrim werewolf', 'Skyrim khajiit unarmed'),
 # cierre
 q('Skyrim overpowered build', 'Skyrim combat'),
 q('Skyrim landscape', 'Skyrim exploration'),
 q('Skyrim landscape sunset', 'Skyrim Throat of the World'),
 ['Elden Ring gameplay no commentary', 'Elden Ring boss fight no commentary'],
]

FR = [re.sub(r"\[[^\]]*\]\s*", "", f) for e in guion.ESCENAS for f in e["frases"]]
N = len(FR)
assert len(L) == N, (len(L), N)
B = {i + 1: v for i, v in enumerate(L)}
S = {i + 1: " ".join(f.split()[:6]) for i, f in enumerate(FR)}

# frase que la voz dice DENTRO del beat → búsqueda (manda sobre la casada por inicio)
FORZAR = []


def toks(t):
    return [w for w in (re.sub(r"[\W_]+", "", x.lower()) for x in t.split()) if w]


def busca(h, a):
    for i in range(len(h) - len(a) + 1):
        if h[i:i + len(a)] == a:
            return i
    return -1


AQUI = os.path.dirname(os.path.abspath(__file__))
beats = json.load(open(os.path.join(AQUI, "beats.json"), encoding="utf-8"))
beats = beats if isinstance(beats, list) else beats["beats"]
out, ultimo, usados = {}, 0, {}
for b in beats:
    h = toks(b["texto"])
    hall = sorted((p, k) for k in range(ultimo + 1, min(ultimo + 9, N + 1)) for p in [busca(h, toks(S[k]))] if p >= 0)
    # la cola del beat original anterior solo compite si ese beat aún no tiene clip (lo nuevo que dice la voz gana)
    trozos = ([(hall[0][0] if hall else len(h), ultimo)] if ultimo and (ultimo not in usados or not hall) else []) + \
             [((hall[j + 1][0] if j + 1 < len(hall) else len(h)) - p, k) for j, (p, k) in enumerate(hall)]
    orden = sorted(trozos, reverse=True)
    k = next((kk for _, kk in orden if kk not in usados), orden[0][1]) if orden else 1
    if hall:
        ultimo = hall[-1][1]
    qs = list(B[k])
    usados[k] = usados.get(k, 0) + 1
    forz = next((list(fq) for fs, fq in FORZAR if busca(h, toks(fs)) >= 0), None)
    if forz:
        qs = forz
        for kk, v in B.items():
            if v == forz:
                usados[kk] = usados.get(kk, 0)
    elif usados[k] > 1:                       # el mismo beat original en dos beats nuevos: otra búsqueda primero (otro clip)
        qs = (qs[1:-1] + [qs[0] + " 4k"] + qs[-1:]) if len(qs) > 2 else ([qs[0] + " 4k"] + qs[1:])
    out[b["id"]] = qs
    print(b["id"], "<-", k, "|", qs[0], "|", b["texto"][:50])
json.dump(out, open(os.path.join(AQUI, "busquedas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("busquedas.json:", len(out), "beats · búsquedas originales sin usar:", [k for k in B if k not in usados])
