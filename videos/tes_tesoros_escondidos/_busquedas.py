# -*- coding: utf-8 -*-
"""Escribe busquedas.json de «15 tesoros ESCONDIDOS de Skyrim que NUNCA encontraste» (8-dic-2026): una lista de búsquedas por FRASE
del guion (en inglés, 2-5 palabras, con lo que la voz describe en ese segundo: «lo que dice la voz SE VE») + respaldo genérico.
Nombres en inglés de investigacion.md (UESP). Solo Skyrim (ningún clip de Oblivion aunque se nombre su templo: va en tarjeta).
Los beats se casan por TEXTO con la frase original (copia de tes_haces_mal/_busquedas.py). Correr tras `tiempo` (necesita beats.json)."""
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
 q('Skyrim Pinewatch house exterior', 'Skyrim Pinewatch'),
 q('Skyrim Pinewatch secret button', 'Skyrim Pinewatch hidden passage'),
 q('Skyrim hidden treasure chest', 'Skyrim treasure room'),
 q('Skyrim Bolars Oathblade Talos statue', 'Skyrim Bloated Mans Grotto'),
 # p15 Guarda Pineda
 q('Skyrim Pinewatch', 'Skyrim Pinewatch location'),
 q('Skyrim Pinewatch adept lock', 'Skyrim lockpicking adept'),
 q('Skyrim Pinewatch secret button', 'Skyrim Pinewatch bookshelf'),
 q('Skyrim Pinewatch bandit sanctuary', 'Skyrim Rigel Strong-Arm'),
 q('Skyrim Pinewatch treasure room', 'Skyrim Pinewatch master lock'),
 q('Skyrim Pinewatch Rigel letter', 'Skyrim Rigel Strong-Arm'),
 q('Skyrim Rigel Strong-Arm fight', 'Skyrim Pinewatch bandits'),
 # p14 Azote de trols
 q('Skyrim Trollsbane'),
 q('Skyrim Cradle Stone Tower', 'Skyrim Reach trolls'),
 q('Skyrim Frofnir Trollsbane'),
 q('Skyrim Trollsbane warhammer', 'Skyrim Trollsbane location'),
 q('Skyrim troll fight', 'Skyrim two trolls'),
 q('Skyrim Riverwood chicken', 'Skyrim troll fire'),
 # cr1
 q('Skyrim landscape 4k no HUD'),
 q('Skyrim Bannered Mare bard', 'Skyrim tavern'),
 q('Skyrim gold pile', 'Skyrim treasure gold'),
 # p13 Martillo del Mar
 q('Skyrim Wreck of the Brinehammer'),
 q('Skyrim Brinehammer shipwreck', 'Skyrim Dawnstar coast'),
 q('Skyrim Brinehammer skeleton chest', 'Skyrim Brinehammer cabin'),
 q('Skyrim Brinehammer underwater chest', 'Skyrim swimming underwater'),
 q('Skyrim Sunken Treasures chest', 'Skyrim underwater chest'),
 q('Skyrim Brinehammer', 'Skyrim shipwreck'),
 # p12 El tesoro del muerto
 q('Skyrim Dead Mans Treasure'),
 q('Skyrim Winter War shipwreck', 'Skyrim Sea of Ghosts ice'),
 q('Skyrim swimming ice floes', 'Skyrim Winterhold coast'),
 q('Skyrim skeleton flag island', 'Skyrim gold ingots'),
 q('Skyrim skeleton treasure', 'Skyrim Dead Mans Treasure'),
 q('Skyrim Winterhold island', 'Skyrim Sea of Ghosts'),
 # p11 Lorenzo el afortunado
 q('Skyrim Lucky Lorenz'),
 q('Skyrim Lucky Lorenz shack', 'Skyrim White River'),
 q('Skyrim Lucky Lorenz tree', 'Skyrim Treasure Map IX'),
 q('Skyrim Broken Helm Hollow waterfall', 'Skyrim Treasure Map IX'),
 q('Skyrim Treasure Map 9 chest'),
 q('Skyrim Lusty Argonian Maid', 'Skyrim Lucky Lorenz'),
 # p10 Punta de la Arpía
 q('Skyrim Hags End'),
 q('Skyrim Hags End exterior', 'Skyrim Hagraven'),
 q('Skyrim Predators Grace', 'Skyrim Hags End waterfall'),
 q('Skyrim Hags End jump', 'Skyrim Bloodthorn location'),
 q('Skyrim Bloodthorn dagger', 'Skyrim Bloodthorn'),
 q('Skyrim Bloodthorn soul trap', 'Skyrim witch'),
 # p9 Laberinto de Shalidor
 q('Skyrim Shalidors Maze'),
 q('Skyrim Labyrinthian', 'Skyrim Shalidors Maze entrance'),
 q('Skyrim Shalidors Maze burnt corpse', 'Skyrim Tattered Note'),
 q('Skyrim Shalidors Maze note', 'Skyrim Shalidors Maze'),
 q('Skyrim Shalidors Maze sigil', 'Skyrim Shalidors Maze dremora'),
 q('Skyrim Diadem of the Savant'),
 q('Skyrim Shalidors Maze corpse', 'Skyrim Shalidors Maze'),
 q('Skyrim Shalidors Maze walkthrough', 'Skyrim Labyrinthian'),
 # cr2
 q('Skyrim enchanting table'),
 q('Skyrim enchanting skill', 'Skyrim disenchanting'),
 q('Skyrim grand soul gem', 'Skyrim soul gem'),
 # p8 Mina de la Posibilidad Fugaz
 q('Skyrim Lost Prospect Mine'),
 q('Skyrim Lost Prospect Mine entrance', 'Skyrim Riften'),
 q('Skyrim Lost Prospect journal', 'Skyrim Lost Prospect Mine'),
 q('Skyrim mining ore', 'Skyrim Lost Prospect Mine'),
 q('Skyrim Riften', 'Skyrim Lost Prospect Mine'),
 q('Skyrim Lost Prospect waterfall', 'Skyrim Lost Prospect secret'),
 q('Skyrim Lost Prospect gold', 'Skyrim Bern skeleton'),
 q('Skyrim gold ore vein', 'Skyrim mining gold'),
 # p7 El hacha detrás del trono
 q('Skyrim Ironbind Barrow'),
 q('Skyrim Warlord Gathrik', 'Skyrim Ironbind Barrow throne'),
 q('Skyrim Warlord Gathrik fight'),
 q('Skyrim Steel Battleaxe Fiery Souls'),
 q('Skyrim disenchanting', 'Skyrim Fiery Soul Trap'),
 q('Skyrim Ironbind Barrow throne', 'Skyrim draugr throne'),
 # p6 La granja borrada
 q('Skyrim Puzzling Pillar Ruins'),
 q('Skyrim Puzzling Pillars', 'Skyrim Sleeping Tree Camp'),
 q('Skyrim Barleydark Farm', 'Skyrim Puzzling Pillar Ruins'),
 q('Skyrim Puzzling Pillar solution', 'Skyrim rotating pillars'),
 q('Skyrim Puzzling Pillar chest', 'Skyrim spiral staircase'),
 q('Skyrim pillar puzzle lever', 'Skyrim Puzzling Pillars'),
 q('Skyrim Whiterun tundra', 'Skyrim Puzzling Pillar Ruins'),
 # cr3
 q('Skyrim Whiterun guards', 'Skyrim guard dialogue'),
 q('Skyrim NPC daily routine', 'Skyrim Radiant AI'),
 q('Skyrim guard arrest', 'Skyrim bounty arrest'),
 # p5 Kagrumez
 q('Skyrim Black Bow of Fate'),
 q('Skyrim Kagrumez', 'Skyrim Kagrumez gate'),
 q('Skyrim Kagrumez resonance gems', 'Skyrim Kagrumez gems'),
 q('Skyrim Kagrumez arena', 'Skyrim Kagrumez puzzle'),
 q('Skyrim Dwarven Black Bow', 'Skyrim Kagrumez reward'),
 q('Skyrim Raleth Eldri', 'Skyrim Kagrumez tent'),
 # p4 Mapa del tesoro VIII
 q('Skyrim Treasure Map VIII', 'Skyrim treasure map 8'),
 q('Skyrim horker hunters dead', 'Skyrim Bleakcoast Cave'),
 q('Skyrim treasure map 8', 'Skyrim horker'),
 q('Skyrim Dragon Bridge', 'Skyrim treasure map 8 chest'),
 q('Skyrim horker', 'Skyrim horker attack'),
 # campaña
 q('Skyrim landscape 4k no HUD'),
 q('Skyrim treasure chest open', 'Skyrim landscape 4k'),
 # p3 Arco del príncipe ciervo
 q('Skyrim Glass Bow Stag Prince'),
 q('Skyrim Ramshackle Trading Post', 'Skyrim Falas Selvayn'),
 q('Skyrim Glass Bow Stag Prince', 'Skyrim hunting animals bow'),
 q('Skyrim Falas Selvayn'),
 q('Skyrim pickpocket Misdirection', 'Skyrim reverse pickpocket'),
 q('Skyrim Ramshackle Trading Post night', 'Skyrim Falas Selvayn'),
 q('Skyrim Glass Bow Stag Prince', 'Skyrim glass bow'),
 # p2 Kjenstag
 q('Skyrim Kjenstag Ruins'),
 q('Skyrim Kjenstag ghost', 'Skyrim Kjenstag Ruins night'),
 q('Skyrim Ghost Barrow', 'Skyrim Kjenstag ghost follow'),
 q('Skyrim Ghost Barrow trapdoor', 'Skyrim Ghost Barrow'),
 q('Skyrim Ancient Nord Armor', 'Skyrim kill ghost'),
 q('Skyrim ghost', 'Skyrim Kjenstag'),
 q('Skyrim Kjenstag Ruins', 'Skyrim Ghost Barrow'),
 # p1 Hoja del juramento de Bolar
 q('Skyrim Bolars Oathblade'),
 q('Skyrim Bloated Mans Grotto', 'Skyrim Talos statue grotto'),
 q('Skyrim Bolars Writ', 'Skyrim Bolars Oathblade'),
 q('Skyrim Bolars Oathblade location', 'Skyrim Blades'),
 q('Skyrim Bolars Oathblade', 'Skyrim akaviri katana'),
 q('Skyrim Ill Met by Moonlight', 'Skyrim Sinding'),
 q('Skyrim Sinding werewolf', 'Skyrim Bloated Mans Grotto'),
 q('Skyrim Talos statue', 'Skyrim Bloated Mans Grotto'),
 # cierre
 q('Skyrim Pinewatch', 'Skyrim treasure'),
 q('Skyrim landscape 4k no HUD'),
 q('Skyrim skeleton', 'Skyrim skeleton treasure'),
 q('Skyrim sunset 4k', 'Skyrim landscape 4k'),
 q('Skyrim landscape 4k no HUD'),
]

FR = [re.sub(r"\[[^\]]*\]\s*", "", f) for e in guion.ESCENAS for f in e["frases"]]
N = len(FR)
assert len(L) == N, (len(L), N)
B = {i + 1: v for i, v in enumerate(L)}
S = {i + 1: " ".join(f.split()[:5]) for i, f in enumerate(FR)}

# frase que la voz dice DENTRO del beat → búsqueda (manda sobre la casada por inicio)
FORZAR = [
 ("Molde de plata curioso", q("Skyrim Pinewatch treasure room")),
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
