# -*- coding: utf-8 -*-
"""Escribe busquedas.json de «15 recompensas de Skyrim que NUNCA debes tomar pronto» (16-dic-2026): una búsqueda por FRASE
(en inglés; §R69: mientras se habla de un objeto, el clip es ESE objeto o su lugar). Nombres EN de investigacion.md (UESP). Solo Skyrim salvo la promo
final (Runa Caída = Elden Ring). Copia de tes_dialogos_cambian/_busquedas.py. Correr tras `tiempo` (necesita beats.json)."""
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
 q('Skyrim Chillrend Riftweald Manor display case', 'Skyrim Chillrend'),
 q('Skyrim level up skill perk menu', 'Skyrim inventory unique weapon'),
 q('Skyrim Nightingale armor Chillrend gameplay', 'Skyrim unique weapons'),
 q('Skyrim College of Winterhold arrival', 'Skyrim Saarthal'),
 # p15 Amuleto de la articulación
 q('Skyrim Amulet of Articulation', 'Skyrim Under New Management Brynjolf'),
 q('Skyrim Under New Management guild master Brynjolf', 'Skyrim Thieves Guild Ragged Flagon Cistern'),
 q('Skyrim Brynjolf Ragged Flagon', 'Skyrim Thieves Guild Cistern'),
 q('Skyrim speech persuade dialogue', 'Skyrim Brynjolf dialogue'),
 q('Skyrim Amulet of Articulation persuade', 'Skyrim speech check persuade'),
 # p14 armas de thane
 q('Skyrim become thane all holds', 'Skyrim thane ceremony jarl'),
 q('Skyrim Blade of Falkreath', 'Skyrim Blade of Haafingar thane'),
 q('Skyrim thane weapon reward', 'Skyrim Blade of Winterhold'),
 q('Skyrim Riften Jarl Laila thane', 'Skyrim Riften Mistveil Keep'),
 q('Skyrim world map all holds', 'Skyrim map flying over'),
 # p13 Hacha de Carrera Blanca
 q('Skyrim Axe of Whiterun', 'Skyrim Balgruuf thane of Whiterun'),
 q('Skyrim Dragon Rising Western Watchtower dragon', 'Skyrim first dragon Mirmulnir'),
 q('Skyrim Balgruuf Axe of Whiterun reward', 'Skyrim Dragonsreach Balgruuf'),
 q('Skyrim pickpocket Balgruuf', 'Skyrim Dragonsreach throne'),
 q('Skyrim Dragonsreach Balgruuf', 'Skyrim Whiterun Dragonsreach interior'),
 q('Skyrim Whiterun Helgen first hours', 'Skyrim Riverwood beginning'),
 # p12 Escudo de Soledad
 q('Skyrim Shield of Solitude', 'Skyrim Wolf Queen Awakened'),
 q('Skyrim Wolf Queen Awakened Potema', 'Skyrim Blue Palace Falk Firebeard'),
 q('Skyrim Shield of Solitude block', 'Skyrim heavy shield block magic'),
 q('Skyrim Wolf Queen Potema fight', 'Skyrim Potema'),
 q('Skyrim The Man Who Cried Wolf Pelagius Wing', 'Skyrim Solitude courier letter'),
 q('Skyrim Solitude Blue Palace', 'Skyrim Solitude'),
 # p11 Azote de dragones
 q('Skyrim Dragonbane', 'Skyrim Sky Haven Temple armory'),
 q('Skyrim Sky Haven Temple Alduin\'s Wall', 'Skyrim Sky Haven Temple Karthspire'),
 q('Skyrim Dragonbane vs dragon', 'Skyrim Akaviri katana dragon fight'),
 q('Skyrim Alduin\'s Wall Esbern', 'Skyrim Esbern Delphine Sky Haven'),
 q('Skyrim dragon fight katana', 'Skyrim dragon fight'),
 # cr1 Sara
 q('Skyrim Riften Riftweald Manor', 'Skyrim Riften'),
 q('Skyrim Riftweald Manor interior', 'Skyrim Chillrend display case'),
 # p10 Miraak
 q('Skyrim Miraak final battle Summit of Apocrypha', 'Skyrim Dragonborn Miraak'),
 q('Skyrim Miraak sword', 'Skyrim Apocrypha Miraak boss'),
 q('Skyrim Miraak mask', 'Skyrim dragon priest mask Miraak'),
 q('Skyrim Miraak death', 'Skyrim Miraak defeated'),
 q('Skyrim Apocrypha', 'Skyrim Hermaeus Mora Apocrypha'),
 # p9 Filo Lívido
 q('Skyrim Pale Blade', 'Skyrim Frostmere Crypt'),
 q('Skyrim Frostmere Crypt Pale Lady', 'Skyrim Frostmere Crypt'),
 q('Skyrim Pale Blade frost fear', 'Skyrim Pale Lady fight'),
 q('Skyrim Pale Blade pedestal', 'Skyrim Frostmere Crypt pedestal'),
 q('Skyrim Frostmere Crypt', 'Skyrim Pale Lady'),
 # p8 Hoja de Ruiseñor
 q('Skyrim Nightingale Blade', 'Skyrim Hard Answers Karliah'),
 q('Skyrim Hard Answers Frozen Hearth Winterhold', 'Skyrim Karliah Enthir'),
 q('Skyrim Nightingale Blade absorb', 'Skyrim Nightingale Blade combat'),
 q('Skyrim Nightingale Blade smithing', 'Skyrim Nightingale Blade'),
 q('Skyrim Ebony Warrior fight', 'Skyrim Ebony Warrior'),
 # p7 armadura de Ruiseñor
 q('Skyrim Nightingale armor', 'Skyrim Trinity Restored Nightingale Hall'),
 q('Skyrim Nightingale armor showcase', 'Skyrim Nightingale gloves hood boots'),
 q('Skyrim Trinity Restored Nightingale Hall', 'Skyrim Nightingale Hall'),
 q('Skyrim Nightingale boots', 'Skyrim Nightingale armor set'),
 q('Skyrim survival mode cold', 'Skyrim survival mode'),
 # cr2 Fernando
 q('Skyrim Riften canals', 'Skyrim Riften night'),
 q('Skyrim Bards College Solitude', 'Skyrim Riften'),
 # campaña
 q('Skyrim level up', 'Skyrim Whiterun sunset'),
 q('Skyrim landscape', 'Skyrim Throat of the World view'),
 # p6 Arco de Ruiseñor
 q('Skyrim Nightingale Bow', 'Skyrim Blindsighted Irkngthand'),
 q('Skyrim Blindsighted Irkngthand Karliah', 'Skyrim Irkngthand'),
 q('Skyrim Nightingale Bow', 'Skyrim Nightingale Bow combat'),
 q('Skyrim Nightingale Bow sneak archery', 'Skyrim sneak archery'),
 q('Skyrim sneak archery stealth', 'Skyrim Nightingale Bow'),
 q('Skyrim Nightingale', 'Skyrim Nightingale Hall'),
 # p5 Arco negro de Gauldur
 q('Skyrim Gauldur Blackbow', 'Skyrim Sigdis Gauldurson'),
 q('Skyrim Sigdis Gauldurson Geirmund\'s Hall', 'Skyrim Geirmund\'s Hall'),
 q('Skyrim Gauldur Blackbow', 'Skyrim Sigdis Gauldurson fight'),
 q('Skyrim Geirmund\'s Hall', 'Skyrim Lake Geir'),
 q('Skyrim Sigdis Gauldurson clones', 'Skyrim Sigdis'),
 # p4 Aro de mago
 q('Skyrim Mage\'s Circlet', 'Skyrim Good Intentions Savos Aren'),
 q('Skyrim Good Intentions Savos Aren', 'Skyrim College of Winterhold Hall of the Elements'),
 q('Skyrim Mage\'s Circlet', 'Skyrim College of Winterhold'),
 q('Skyrim College of Winterhold First Lessons', 'Skyrim College of Winterhold arrival'),
 q('Skyrim College of Winterhold Savos Aren', 'Skyrim Arch-Mage quarters'),
 # p3 Desgarradora gélida
 q('Skyrim Chillrend', 'Skyrim Chillrend location'),
 q('Skyrim The Pursuit Riftweald Manor Chillrend', 'Skyrim Riftweald Manor'),
 q('Skyrim Chillrend frost paralyze', 'Skyrim Chillrend combat'),
 q('Skyrim Riftweald Manor rooftop jump', 'Skyrim Riftweald Manor without quest'),
 q('Skyrim Mercer Frey', 'Skyrim Mercer Frey fight'),
 q('Skyrim Helgen cave escape', 'Skyrim Breton character'),
 # p2 Espada negra de Gauldur
 q('Skyrim Gauldur Blackblade', 'Skyrim Mikrul Gauldurson'),
 q('Skyrim Mikrul Gauldurson Folgunthur', 'Skyrim Folgunthur'),
 q('Skyrim Gauldur Blackblade absorb', 'Skyrim Gauldur Blackblade'),
 q('Skyrim Reachwater Rock Gauldur brothers', 'Skyrim Reachwater Rock'),
 q('Skyrim Forbidden Legend Gauldur', 'Skyrim Gauldur Blackblade'),
 # p1 Saarthal
 q('Skyrim Under Saarthal', 'Skyrim Saarthal'),
 q('Skyrim Folgunthur', 'Skyrim Reachwater Rock'),
 q('Skyrim Lost Legends book Forbidden Legend', 'Skyrim Forbidden Legend'),
 q('Skyrim Under Saarthal Tolfdir', 'Skyrim Saarthal excavation'),
 q('Skyrim Saarthal Jyrik Gauldurson', 'Skyrim Saarthal'),
 q('Skyrim Savos Aren', 'Skyrim College of Winterhold'),
 # cierre
 q('Skyrim unique weapons showcase', 'Skyrim Nightingale armor Chillrend'),
 q('Skyrim Thieves Guild questline', 'Skyrim Saarthal'),
 q('Skyrim Ebony Blade', 'Skyrim Bolar\'s Oathblade'),
 q('Skyrim Whiterun', 'Skyrim landscape'),
 q('Skyrim wedding Temple of Mara', 'Skyrim marriage'),
 q('Skyrim Throat of the World', 'Skyrim landscape sunset'),
 ['Elden Ring gameplay no commentary', 'Elden Ring Limgrave'],
]

FR = [re.sub(r"\[[^\]]*\]\s*", "", f) for e in guion.ESCENAS for f in e["frases"]]
N = len(FR)
assert len(L) == N, (len(L), N)
B = {i + 1: v for i, v in enumerate(L)}
S = {i + 1: " ".join(f.split()[:5]) for i, f in enumerate(FR)}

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
