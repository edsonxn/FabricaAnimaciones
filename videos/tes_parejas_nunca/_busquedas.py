# -*- coding: utf-8 -*-
"""Escribe busquedas.json de «15 PAREJAS de Skyrim con las que NUNCA debes casarte» (17-dic-2026): una búsqueda por FRASE
(en inglés; §R69: mientras se habla de una pareja, el clip es ESA persona o su lugar). Nombres EN de investigacion.md (UESP). Solo Skyrim salvo la promo
final (Radio Yermo = Fallout). Copia de tes_dialogos_cambian/_busquedas.py. Correr tras `tiempo` (necesita beats.json)."""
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
 q('Skyrim marriage Temple of Mara wedding ceremony', 'Skyrim wedding'),
 q('Skyrim spouse died cannot remarry', 'Skyrim spouse home'),
 q('Skyrim Amulet of Mara wearing dialogue', 'Skyrim marriage proposal'),
 q('Skyrim all marriage candidates', 'Skyrim spouse'),
 q('Skyrim Markarth Muiri', 'Skyrim Bothela Hag\'s Cure'),
 # reglas
 q('Skyrim Riften Temple of Mara Maramal', 'Skyrim Maramal Amulet of Mara'),
 q('Skyrim spouse store money 100 gold', 'Skyrim spouse cooking home cooked meal'),
 q('Skyrim spouse died inheritance letter courier', 'Skyrim courier letter'),
 q('Skyrim Lover\'s Comfort bed sleep spouse', 'Skyrim spouse home cooked meal'),
 # p15 Onmund
 q('Skyrim Onmund', 'Skyrim College of Winterhold Onmund'),
 q('Skyrim Onmund\'s Request amulet Enthir', 'Skyrim College of Winterhold'),
 q('Skyrim Saarthal', 'Skyrim Under Saarthal'),
 q('Skyrim Saarthal excavation', 'Skyrim Onmund follower'),
 # p14 Brelyna
 q('Skyrim Brelyna Maryon', 'Skyrim College of Winterhold Brelyna'),
 q('Skyrim Brelyna\'s Practice cow spell', 'Skyrim Brelyna practice spell'),
 q('Skyrim Brelyna follower', 'Skyrim College of Winterhold Hall of Attainment'),
 q('Skyrim The Eye of Magnus', 'Skyrim College of Winterhold Eye of Magnus'),
 q('Skyrim Brelyna\'s Practice transformed', 'Skyrim Brelyna Maryon'),
 q('Skyrim College of Winterhold staff', 'Skyrim College of Winterhold'),
 # p13 Sondas
 q('Skyrim Sondas Drenim', 'Skyrim Darkwater Crossing'),
 q('Skyrim Darkwater Crossing Sondas letter Quintus', 'Skyrim Windhelm Quintus Navale'),
 q('Skyrim Hrefna Darkwater Crossing', 'Skyrim Darkwater Crossing mine'),
 q('Skyrim Sondas Drenim dialogue', 'Skyrim Darkwater Crossing'),
 q('Skyrim Darkwater Crossing', 'Skyrim Eastmarch'),
 # p12 Angrenor
 q('Skyrim Angrenor Once-Honored', 'Skyrim Windhelm beggar'),
 q('Skyrim Angrenor marriage', 'Skyrim Windhelm Candlehearth Hall'),
 q('Skyrim Angrenor beggar', 'Skyrim Windhelm'),
 q('Skyrim Aretino Residence', 'Skyrim Innocence Lost Aventus Aretino'),
 q('Skyrim Angrenor Once-Honored dialogue', 'Skyrim Windhelm'),
 # cr1
 q('Skyrim Windhelm beggar', 'Skyrim Windhelm streets'),
 q('Skyrim Angrenor Once-Honored', 'Skyrim Windhelm'),
 # p11 Ysolda
 q('Skyrim Ysolda', 'Skyrim Whiterun market Ysolda'),
 q('Skyrim Ysolda mammoth tusk', 'Skyrim mammoth tusk'),
 q('Skyrim Sleeping Tree Sap', 'Skyrim Sleeping Tree Camp'),
 q('Skyrim Battle for Whiterun', 'Skyrim Whiterun'),
 q('Skyrim A Night to Remember', 'Skyrim A Night to Remember Ysolda ring'),
 q('Skyrim Whiterun market', 'Skyrim Ysolda'),
 # p10 Mjoll
 q('Skyrim Mjoll the Lioness', 'Skyrim Riften Mjoll'),
 q('Skyrim Grimsever Mzinchaleft', 'Skyrim Mjoll Grimsever'),
 q('Skyrim Aerin Mjoll', 'Skyrim Mjoll follower'),
 q('Skyrim Aerin\'s House Riften', 'Skyrim Riften'),
 q('Skyrim Mjoll follower', 'Skyrim Mjoll the Lioness'),
 # p9 Camilla
 q('Skyrim Camilla Valerius', 'Skyrim Riverwood Trader'),
 q('Skyrim Golden Claw Lucan', 'Skyrim Riverwood Trader Lucan'),
 q('Skyrim Faendal Sven Camilla', 'Skyrim Faendal'),
 q('Skyrim Riverwood', 'Skyrim Camilla Valerius'),
 q('Skyrim Hearthfire house Lakeview Manor', 'Skyrim Hearthfire'),
 q('Skyrim Riverwood beginning', 'Skyrim Riverwood'),
 # p8 Anwen
 q('Skyrim Anwen', 'Skyrim Temple of Dibella Markarth'),
 q('Skyrim The Heart of Dibella', 'Skyrim Temple of Dibella'),
 q('Skyrim Temple of Dibella inside', 'Skyrim Anwen'),
 q('Skyrim Temple of Dibella Markarth', 'Skyrim Markarth'),
 q('Skyrim Senna A Night to Remember', 'Skyrim A Night to Remember Markarth'),
 # p7 Benor
 q('Skyrim Benor', 'Skyrim Morthal Benor'),
 q('Skyrim brawl Benor', 'Skyrim brawl'),
 q('Skyrim Morthal Guardhouse', 'Skyrim Morthal'),
 q('Skyrim Morthal', 'Skyrim Hjaalmarch'),
 # cr2
 q('Skyrim Morthal guard', 'Skyrim Morthal'),
 q('Skyrim Benor', 'Skyrim Morthal'),
 # p6 Jordis
 q('Skyrim Jordis the Sword-Maiden', 'Skyrim Jordis'),
 q('Skyrim Proudspire Manor', 'Skyrim Solitude Proudspire Manor'),
 q('Skyrim housecarl marriage', 'Skyrim Jordis follower'),
 q('Skyrim Hearthfire adoption children', 'Skyrim adopt child'),
 q('Skyrim Solitude', 'Skyrim Proudspire Manor'),
 # p5 Uthgerd
 q('Skyrim Uthgerd the Unbroken', 'Skyrim Bannered Mare Uthgerd'),
 q('Skyrim Uthgerd brawl', 'Skyrim Bannered Mare'),
 q('Skyrim Uthgerd\'s House Whiterun', 'Skyrim Whiterun'),
 q('Skyrim Uthgerd follower', 'Skyrim follower'),
 q('Skyrim Uthgerd\'s House', 'Skyrim Whiterun house'),
 q('Skyrim Uthgerd brawl', 'Skyrim brawl'),
 # campaña
 q('Skyrim Throat of the World view', 'Skyrim landscape'),
 q('Skyrim Temple of Mara wedding', 'Skyrim landscape sunset'),
 # p4 Revyn
 q('Skyrim Revyn Sadri', 'Skyrim Sadri\'s Used Wares'),
 q('Skyrim Sadri\'s Used Wares', 'Skyrim Viola\'s Gold Ring Revyn'),
 q('Skyrim Viola\'s Gold Ring', 'Skyrim Viola Giordano'),
 q('Skyrim Revyn Sadri trader', 'Skyrim Windhelm Gray Quarter'),
 q('Skyrim Sadri\'s Used Wares', 'Skyrim Windhelm'),
 q('Skyrim Revyn Sadri', 'Skyrim Windhelm'),
 # p3 Vilkas
 q('Skyrim Vilkas', 'Skyrim Jorrvaskr Vilkas'),
 q('Skyrim Jorrvaskr Companions', 'Skyrim Vilkas training'),
 q('Skyrim werewolf transformation', 'Skyrim werewolf'),
 q('Skyrim Vilkas follower', 'Skyrim Jorrvaskr'),
 q('Skyrim werewolf', 'Skyrim Companions werewolf'),
 # p2 Taarie
 q('Skyrim Taarie', 'Skyrim Radiant Raiment'),
 q('Skyrim Radiant Raiment Elisif party', 'Skyrim Taarie'),
 q('Skyrim Investor perk', 'Skyrim speech perk'),
 q('Skyrim Endarie', 'Skyrim Radiant Raiment'),
 q('Skyrim Taarie Endarie', 'Skyrim Radiant Raiment'),
 q('Skyrim Radiant Raiment', 'Skyrim Solitude'),
 # p1 Muiri
 q('Skyrim Muiri', 'Skyrim Muiri Markarth'),
 q('Skyrim The Hag\'s Cure', 'Skyrim Hag\'s Cure Markarth'),
 q('Skyrim The Hag\'s Cure Alain Dufont', 'Skyrim Alain Dufont'),
 q('Skyrim Nilsine Shatter-Shield', 'Skyrim Tova Shatter-Shield'),
 q('Skyrim Blood on the Ice', 'Skyrim Butcher of Windhelm'),
 q('Skyrim Bothela', 'Skyrim Hag\'s Cure'),
 q('Skyrim Muiri follower', 'Skyrim Muiri'),
 # cierre
 q('Skyrim Hearthfire house bandit attack', 'Skyrim Hearthfire'),
 q('Skyrim Farkas', 'Skyrim Jorrvaskr Farkas'),
 q('Skyrim Farkas follower', 'Skyrim Companions Farkas'),
 q('Skyrim Farkas heavy armor', 'Skyrim Farkas follower'),
 q('Skyrim Farkas spiders', 'Skyrim Farkas'),
 q('Skyrim wedding Temple of Mara', 'Skyrim marriage'),
 q('Skyrim Throat of the World', 'Skyrim landscape sunset'),
 ['Fallout 4 gameplay no commentary', 'Fallout 3 gameplay no commentary'],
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
