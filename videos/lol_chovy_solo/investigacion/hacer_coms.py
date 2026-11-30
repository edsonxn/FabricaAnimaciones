import json, glob, os, sys, datetime as dt
sys.stdout.reconfigure(encoding="utf-8")
RAIZ = r"C:\FabricaAnimaciones"
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
import comentarios as C
SC = r"C:\Users\jaire\AppData\Local\Temp\claude\d7b53eec3b662899\50ac278a-fdba-4e86-af75-5e91547cccb3\scratchpad\coms"
todos = {}
for f in glob.glob(os.path.join(SC, "*.info.json")):
    v = os.path.basename(f)[:-10]
    for c in (json.load(open(f, encoding="utf-8")).get("comments") or []):
        todos[c["id"]] = (v, c)
ELEGIDOS = [
    ("UgychphDbslxFnP_L7V4AaABAg", "gracias"),                                   # @Whholf «Friovy» (gancho del tema)
    ("Ugy7xJwM6CLuTPsLLid4AaABAg", "gracias"),                                   # @pacomorenogzz (18 likes)
    ("Ugyb1O7bslh_04efIcx4AaABAg", "gracias"),                                   # @MarcheToys
    ("UgwxjbSBA9EWgHzuCs54AaABAg.AdQcWItnjkBAdRvxqO6dB8", "gracias"),            # @Noizylol
    ("Ugy9606X8BR9bQyc3tB4AaABAg.AdPgknb0_iMAdQCuVqFC6Y", "gracias"),            # @MarmoLimitSky
    ("UgwY-Rxdq_nOz2eaHGx4AaABAg.AdPWQdprT-JAdS5ZNOeph5", "gracias"),            # @trevolchang4721 (Knight y Chovy)
    ("UgyHfLz0bufLsqSPYbd4AaABAg", "critica"),                                   # @techno_r3c
    ("UgwxjbSBA9EWgHzuCs54AaABAg", "critica"),                                   # @xxluffykunxx (30-nov: sustituye a @Aguirre_29, R46)
    ("UgxMvhg8912LENxGqch4AaABAg", "critica"),                                   # @shaksword7214
]
usados = set()
for f in glob.glob(os.path.join(RAIZ, "videos", "*", "investigacion", "comentarios.json")):
    if "lol_chovy_solo" not in f:
        usados |= {x["id"] for x in json.load(open(f, encoding="utf-8"))}
for p in glob.glob(os.path.join(RAIZ, "videos", "*", "pegatinas", "com_*.png")):
    if "lol_chovy_solo" not in p:
        usados.add(os.path.basename(p)[4:-4])
out = []
for i, tipo in ELEGIDOS:
    assert i not in usados, i
    v, c = todos[i]
    fecha = str(dt.datetime.utcfromtimestamp(c["timestamp"]).date())
    assert fecha >= "2026-11-15", (i, fecha)
    out.append(dict(id=i, autor=c["author"], avatar=c.get("author_thumbnail"), fecha=fecha,
                    likes=c.get("like_count") or 0, texto=c["text"], tipo=tipo, video=v))
dst = os.path.join(RAIZ, "videos", "lol_chovy_solo")
os.makedirs(os.path.join(dst, "investigacion"), exist_ok=True)
json.dump(out, open(os.path.join(dst, "investigacion", "comentarios.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for c in out:
    if c["tipo"] == "sugerencia":
        continue
    s = C.tarjeta(c, os.path.join(dst, "pegatinas", f"com_{c['id']}.png"))
    print(c["tipo"], c["autor"], c["fecha"], c["likes"], s, "|", c["texto"].replace(chr(10), " "))
