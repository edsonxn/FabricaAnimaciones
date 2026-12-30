"comprueba contra el catálogo del juego (sin máquina) que existan los modelos, pieles y sonidos de la escena 3"
import re, os
L = "C:/Users/jaire/AppData/Local/wow.export/User Data/Default/casc/listfile/"; B = b"".join(open(L + f, "rb").read().lower() for f in ("listfile-pf-models.dat", "listfile-pf-textures.dat", "listfile-pf-sounds.dat"))
s = open("exp/exporta.py", encoding="utf-8").read(); q = lambda n: s[s.index("\n" + n + " = "):].split("\n", 1)[1]
D = {}; ns = {}; [exec(re.search(rf"^{n} = dict\([\s\S]*?\)$", s, re.M).group(0), ns) for n in ("SON", "MUS")]
for n, e in (("SON", "ogg"), ("MUS", "mp3")): D.update({k: f"sound/{v}.{e}" for k, v in ns[n].items()})
D.update(jabali="creature/boar/boar.m2", **{f"piel_{k}": f"creature/boar/{k}.blp" for k in ("boarskin", "boarskinbrown", "boarskinblack", "boarskinyellow", "boarskinivory")}, trol="character/troll/male/trollmale.m2", trola="character/troll/female/trollfemale.m2", orca="character/orc/female/orcfemale.m2")
F = {k: v for k, v in D.items() if v.lower().encode() + b"\0" not in B}; print(len(D), "revisados · faltan:", F)
for k, v in F.items(): r = v.split("/")[-1].split(".")[0].rstrip("0123456789"); print(k, sorted({m.decode() for m in re.findall(rb"[ -~]*" + r[:-1].encode() + rb"[ -~]*", B)})[:6])
