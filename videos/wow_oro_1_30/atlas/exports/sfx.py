# -*- coding: utf-8 -*-
"""Sonidos ORIGINALES 1-30 (§R16) por el puente: atlas/sfx/<criatura>_<que>.ogg y oficios; FileDataID en sfx/_fuente.txt.  python sfx.py"""
import collections, json, os, re, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(A, "../../../../nucleo/atlas3d/wowexport"))
from puente import js
S = os.path.normpath(os.path.join(A, "../sfx")).replace("\\", "/"); LF = os.path.expandvars(r"%LOCALAPPDATA%\wow.export\User Data\Default\casc\listfile\listfile.txt")
N = dict(murloc="murloc", kobold="kobold", boar="jabali", quillboar="jabaespin", gnoll="gnoll", harpy="arpia", centaur="centauro", tallstrider="zancudo", bear="oso", wolf="lobo", raptor="raptor", harvestgolem="vigia", dragonwhelp="cria", crab="cangrejo")
Q = dict(aggro="aggro", attack="ataque", death="muere", wound="herido"); c = collections.Counter(); L = []
for l in open(LF, encoding="utf-8", errors="ignore"):
    i, _, r = l.strip().lower().partition(";")
    m = re.match(r"sound/creature/(%s)/[^/]*?(aggro|attack|death|wound)(?!.*crit)[^/]*\.ogg$" % "|".join(N), r)
    if m:
        k = N[m[1]] + "_" + Q[m[2]]; c[k] += 1
        if c[k] <= 2: L.append((k + "_" + "ab"[c[k] - 1], i, r))
    elif re.match(r"sound/(spells/(tradeskills/(mininghit[a-e]|herbalismsearch[a-d]|fish(cast|reelin|bite)|blacksmithcrafting[ab]|cookingpreparea|tailoring|leatherworking)|fishingbobber_ver2_1|levelup)|interface/auctionwindow(open|close))\.ogg$", r):
        L.append((os.path.basename(r)[:-4], i, r))
with open(S + "/_fuente.txt", "a", encoding="utf-8") as f:
    n = 0
    for k, i, r in L:
        o = "%s/%s.ogg" % (S, k)
        if os.path.exists(o): continue
        try: js("const d=await require_core().view.casc.getFile(%s);await d.writeToFile(%s);return 1" % (i, json.dumps(o)), 60); f.write("%s;%s;%s\n" % (k, i, r)); n += 1
        except Exception as e: print(k, repr(e)[:140])
print(n, "sonidos de", len(L))
