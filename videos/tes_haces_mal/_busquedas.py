# -*- coding: utf-8 -*-
"""Escribe busquedas.json de «20 cosas que llevas AÑOS haciendo MAL en Skyrim» (30-nov-2026): una lista de búsquedas por FRASE
del guion (en inglés, 2-5 palabras, con lo que la voz describe en ese segundo: regla «lo que dice la voz SE VE») + respaldo
genérico. Búsquedas de investigacion.md § «Búsquedas YouTube (vanilla)». Los beats se casan por TEXTO con la frase original."""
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
 q('Skyrim sleeping in bed well rested message', 'Skyrim sleep wait menu'),
 q('Skyrim dual casting fireball', 'Skyrim Lydia follower archery'),
 q('Skyrim landscape 4k no HUD'),
 q('Skyrim Lover Stone activate'),
 # p20
 q('Skyrim merchant out of gold barter menu', 'Skyrim Belethor barter'),
 q('Skyrim selling loot merchant no gold', 'Skyrim merchant gold reset'),
 q('Skyrim merchant gold reset 48 hours', 'Skyrim wait 48 hours'),
 q('Skyrim Investor perk invest in store', 'Skyrim Speech Investor perk'),
 q('Skyrim Master Trader perk', 'Skyrim speech tree 100'),
 q('Skyrim Riverwood Trader shop', 'Skyrim Whiterun market'),
 q('Skyrim Belethor general goods Whiterun'),
 # cr1
 q('Skyrim 100 percent completion map'),
 q('Skyrim landscape 4k no HUD'),
 # p19
 q('Skyrim walking backwards bear chase', 'Skyrim bear attack'),
 q('Skyrim backpedaling bow bear', 'Skyrim bear chasing player'),
 q('Skyrim walking backwards speed', 'Skyrim sprint'),
 q('Skyrim Ranger perk gameplay', 'Skyrim move while drawing bow'),
 q('Skyrim sprint away turn shoot arrow', 'Skyrim kiting bow'),
 q('Skyrim bear running'),
 # p18
 q('Skyrim difficulty settings menu'),
 q('Skyrim combat skill level up', 'Skyrim one handed skill increase'),
 q('Skyrim legendary difficulty gameplay', 'Skyrim legendary difficulty damage'),
 q('Skyrim destruction skill tree', 'Skyrim destruction leveling'),
 q('Skyrim mage dies legendary difficulty', 'Skyrim mage death'),
 q('Skyrim novice difficulty gameplay'),
 # p17
 q('Skyrim make skill legendary', 'Skyrim skill 100'),
 q('Skyrim make skill legendary prompt', 'Skyrim legendary skill reset'),
 q('Skyrim legendary skill perks refund', 'Skyrim skill tree perks'),
 q('Skyrim level 81 cap', 'Skyrim level 252'),
 q('Skyrim skill tree constellation menu'),
 q('Skyrim dragon armor smithing forge', 'Skyrim dragonplate armor'),
 # ag1
 q('Skyrim tavern bard no HUD'),
 q('Skyrim new player first steps Helgen'),
 q('Skyrim sleeping bed inn'),
 # p16
 q('Skyrim sleep bedroll Rested', 'Skyrim bedroll'),
 q('Skyrim Well Rested bonus message', 'Skyrim sleep wait menu'),
 q('Skyrim bedroll cave sleep Rested'),
 q('Skyrim rent room inn sleep Well Rested', 'Skyrim Breezehome bed'),
 q("Skyrim Lover's Comfort sleep spouse", 'Skyrim marriage spouse home'),
 q('Skyrim sit on chair wait', 'Skyrim wait menu'),
 q('Skyrim rent room innkeeper', 'Skyrim Bannered Mare'),
 q('Skyrim wedding Temple of Mara', "Skyrim Lover's Comfort"),
 # p15
 q('Skyrim enchanting leveling', 'Skyrim arcane enchanter'),
 q('Skyrim enchanting skill increase', 'Skyrim arcane enchanter'),
 q('Skyrim enchant iron dagger petty soul gem', 'Skyrim enchanting leveling petty soul gems'),
 q('Skyrim sell enchanted dagger merchant'),
 q('Skyrim enchanting leveling iron daggers'),
 q('Skyrim grand soul gem inventory'),
 # p14
 q('Skyrim archery tips no commentary', 'Skyrim bow draw'),
 q('Skyrim bow half drawn arrow damage', 'Skyrim archery gameplay'),
 q('Skyrim headshot arrow', 'Skyrim archery stealth headshot'),
 q('Skyrim arrow trajectory', 'Skyrim long range arrow shot'),
 q('Skyrim loot arrows from corpse', 'Skyrim archery gameplay'),
 q('Skyrim arrow to the chest'),
 # cr2
 q('Skyrim landscape 4k no HUD'),
 q('Skyrim bow full draw slow motion', 'Skyrim archery gameplay'),
 # p13
 q('Skyrim Experimenter perk', 'Skyrim alchemy perk tree'),
 q('Skyrim eat ingredient discover effect', 'Skyrim discover ingredient effects'),
 q('Skyrim alchemy perk tree', 'Skyrim Experimenter perk'),
 q('Skyrim alchemy lab gameplay', 'Skyrim discover ingredient effects'),
 q('Skyrim alchemy menu ingredients'),
 q('Skyrim alchemy lab gameplay'),
 # p12
 q('Skyrim potions stacking', 'Skyrim drink potion'),
 q('Skyrim drinking potions boss fight', 'Skyrim resist fire potion'),
 q('Skyrim active effects potions', 'Skyrim active effects menu'),
 q('Skyrim resist fire ring enchantment', 'Skyrim resist fire potion'),
 q('Skyrim fortify restoration potion', 'Skyrim healing spell'),
 q('Skyrim drink potion'),
 q('Skyrim resist fire potion'),
 # p11
 q('Skyrim smithing Legendary quality', 'Skyrim grindstone improve gameplay'),
 q('Skyrim grindstone improve gameplay', 'Skyrim grindstone flawless'),
 q('Skyrim smithing Legendary quality', 'Skyrim smithing perk tree'),
 q('Skyrim Arcane Blacksmith', 'Skyrim improve enchanted weapon'),
 q('Skyrim fortify smithing potion', 'Skyrim smithing tips'),
 q('Skyrim blacksmith forge'),
 # ag2
 q('Skyrim 2011 trailer', 'Skyrim original 2011 gameplay'),
 q('Skyrim landscape 4k no HUD'),
 q('Skyrim tavern bard no HUD'),
 # p10
 q('Skyrim magic resistance cap', 'Skyrim resist magic'),
 q('Skyrim resist magic ring shield', 'Skyrim resist magic 85'),
 q('Skyrim resist magic 85', 'Skyrim magic resistance cap'),
 q('Skyrim fireball dragon fire breath', 'Skyrim resist fire'),
 q('Skyrim dragon fire breath tank'),
 q('Skyrim magic resistance cap'),
 q('Skyrim dragon fire breath'),
 # p9
 q('Skyrim soul gems explained', 'Skyrim soul trap'),
 q('Skyrim soul trap rabbit grand soul gem', 'Skyrim soul trap rabbit'),
 q('Skyrim soul gems explained', 'Skyrim soul trap'),
 q('Skyrim petty soul gem'),
 q("Azura's Star gameplay", 'Skyrim Black Star'),
 q('Skyrim soul gems explained'),
 q('Skyrim rabbit'),
 # p8
 q('Skyrim dual casting', 'Skyrim dual cast fireball'),
 q('Skyrim dual cast fireball'),
 q('Skyrim dual casting perk', 'Skyrim destruction perk tree'),
 q('Skyrim dual cast fireball', 'Skyrim magicka bar'),
 q('Skyrim destruction leveling'),
 q('Skyrim Impact perk stagger'),
 q('Skyrim dual wield spells alternating'),
 # cr3
 q('Skyrim landscape 4k no HUD'),
 q('Skyrim dual casting magicka'),
 # p7
 q('Skyrim overencumbered', 'Skyrim carry weight tips'),
 q('Skyrim overencumbered fast travel', 'Skyrim overencumbered walking'),
 q('Skyrim overencumbered fast travel horse'),
 q('Skyrim Fortify Carry Weight potion', 'Skyrim carry weight tips'),
 q('Skyrim Steed Stone'),
 q('Skyrim carry weight tips'),
 q('Skyrim iron swords inventory sell'),
 # p6
 q('Skyrim two handed sneak attack', 'Skyrim sneak attack warhammer'),
 q('Skyrim sneak attack warhammer', 'Skyrim crouching bandit'),
 q('Skyrim sneak attack multiplier', 'Skyrim two handed sneak attack'),
 q('Skyrim sneak attack one handed backstab', 'Skyrim sneak attack bow'),
 q('Skyrim poisoned weapon sneak attack'),
 q('Skyrim sneak attack warhammer'),
 q('Skyrim sneak attack bow'),
 q('Skyrim warhammer combat'),
 # p5
 q('Skyrim skill book reading', 'Skyrim skill books'),
 q('Skyrim skill book reading skill increase'),
 q('Skyrim skill level up message'),
 q('Skyrim skill book reading'),
 q('Skyrim skill books follower', 'Skyrim follower carry items'),
 q('Skyrim skill books follower'),
 # p4
 q('Skyrim circlet vs helmet armor', 'Skyrim circlet'),
 q('Skyrim circlet vs helmet armor', 'Skyrim mixed armor'),
 q('Skyrim Well Fitted perk', 'Skyrim Matching Set perk'),
 q('Skyrim Matching Set perk'),
 q('Skyrim circlet vs helmet armor'),
 q('Skyrim heavy armor set'),
 q('Skyrim dragon attack'),
 # campana
 q('Skyrim landscape 4k no HUD'),
 q('Skyrim landscape 4k no HUD'),
 # p3
 q('Skyrim shield bash', 'Skyrim shield bash interrupt'),
 q('Skyrim draugr power attack', 'Skyrim draugr combat'),
 q('Skyrim shield bash interrupt'),
 q('Skyrim shield bash dragon shout'),
 q('Skyrim torch bash fire', 'Skyrim two handed bash'),
 q('Skyrim shield bash interrupt'),
 q('Skyrim shield bash dragon shout'),
 # p2
 q('Skyrim Lydia equipment', 'Skyrim follower inventory'),
 q('Skyrim Lydia equipment', 'Skyrim follower inventory'),
 q('Skyrim follower infinite arrows', 'Skyrim follower one arrow'),
 q('Skyrim follower equipment', 'Skyrim Lydia equipment'),
 q('Skyrim follower one arrow'),
 q('Skyrim Lydia follower archery'),
 # p1
 q('Skyrim Lover Stone'),
 q('Skyrim Lover Stone', 'Skyrim Guardian Stones'),
 q('Skyrim Lover Stone Well Rested'),
 q('Skyrim Guardian Stones', 'Skyrim Thief Stone'),
 q('Skyrim marriage spouse home', "Skyrim Lover's Comfort"),
 q('Skyrim werewolf transformation'),
 q('Skyrim Guardian Stones'),
 q('Skyrim Lover Stone'),
 # cierre
 q('Skyrim landscape 4k no HUD'),
 q('Skyrim landscape 4k no HUD'),
 q('Skyrim landscape 4k no HUD'),
 q('Skyrim landscape 4k no HUD'),
]

FR = [re.sub(r"\[[^\]]*\]\s*", "", f) for e in guion.ESCENAS for f in e["frases"]]
N = len(FR)
assert len(L) == N, (len(L), N)
B = {i + 1: v for i, v in enumerate(L)}
S = {i + 1: " ".join(f.split()[:5]) for i, f in enumerate(FR)}

# frase que la voz dice DENTRO del beat → búsqueda (manda sobre la casada por inicio)
FORZAR = [
 ("piedra del amante", q("Skyrim Lover Stone")),
]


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
