# -*- coding: utf-8 -*-
"""Pista en inglés (§R90), cuenta 4. Thralldos, Viejosabio y Zog con sus voces guardadas (modo diálogo, por escena); los demás, el papel entero dentro de la muestra de Voice Design: no se guarda ni se borra ninguna voz.
python voz_en.py graba <semilla…> · python voz_en.py papel <rol…>  → audio/en/; gasto en audio/en/gasto.json (tope 3 000 créditos)"""
import base64, json, os, sys, requests, concurrent.futures as cf
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "C:/FabricaAnimaciones/nucleo"); os.chdir("C:/FabricaAnimaciones"); AV, sys.argv = sys.argv, sys.argv[:1]; import tts_eleven as E; os.chdir(A)
W = json.load(open("voces.json", encoding="utf-8")); VOZ = dict(R=W["roko"]["voice_id"], V=W["viejo"]["voice_id"], Z=W["zog"]["voice_id"]); OUT = "audio/en/"; os.makedirs(OUT + "lineas", exist_ok=True); os.makedirs(OUT + "guia", exist_ok=True); GA = OUT + "gasto.json"
D = {
 "1": [("g1", "R", "[proud, heroic] I am a warrior… of the Horde!"), ("g2", "R", "[epic, triumphant] And my name… will be legend!"), ("g3", "R", "[deadpan, defeated] Two."), ("g4", "R", "[deadpan, tired] Three.")],
 "3": [("t1", "R", "[out of breath, eager] Is this the boar line?"), ("v1", "V", "[nostalgic] We used to wait two whole days."), ("t2", "R", "[curious] Was it worth it?"), ("v2", "V", "[deadpan] No."), ("v3", "V", "[warm, nostalgic] Those were the days.")],
 "2": [("2_8", "R", "[determined, walking fast] Where are we going?"), ("2_9", "V", "[calm, unbothered] No idea. I'm following you."), ("2_13", "R", "[puzzled] What's he doing?"), ("2_14", "V", "[with pity] He's… reading.")],
 "4": [("4_5", "R", "[heroic, solemn] Today, together…"), ("4_6", "R", "[suddenly casual] Be right back. Two minutes."), ("4_19", "R", "[cheerful, clueless] Back. What did I miss?")],
 "5": [("5_2", "R", "[loud, commanding] Wake up, peon!"), ("5_4", "Z", "[in pain, offended] Ow! Why are you hitting me?"), ("5_5", "R", "[shrugging] It's the quest."), ("5_6", "Z", "[suspicious] Did you read it?"), ("5_7", "R", "[deadpan] Nobody reads it."), ("5_11", "R", "[curious] So what's all this wood for?"), ("5_12", "Z", "[flat, busy] To make clubs."), ("5_13", "R", "[confused] And what are all the clubs for?"), ("5_14", "Z", "[as if it were obvious] To wake me up.")],
 "7": [("7_2", "V", "[condescending, warm] Easy there, rookie."), ("7_3", "V", "[proud] I know this game by heart."), ("7_8", "V", "[deflated] They moved it."), ("7_9", "R", "[looking around] Where's the rookie?")],
 "8": [("8_1", "R", "[careful, low voice] Nice and easy. Just one."), ("8_2", "R", "[low voice] Everybody ready?"), ("8_6", "V", "[battle cry] Attack!"), ("8_17", "V", "[panicking] Don't run!"), ("8_24", "V", "[lying down, annoyed] Who pulled?"), ("8_27", "V", "[resigned] Right there."), ("8_30", "R", "[hopeful] Did we win?")],
 "8b": [("8_14", "R", "[battle cry, cut off] For the…!"), ("8_29", "R", "[battle cry, hoarse, finishing] …Horde!")],     # «For the Hor…» se oye como una grosería
 "9": [("9_1", "V", "[nostalgic] We used to run even farther."), ("9_4", "R", "[convinced] One more and I'm off."), ("9_5", "V", "[tired] One more."), ("9_10", "R", "[lying to himself] Okay, now the last one."), ("9_21", "R", "[tired, defensive] Don't look at me like that. You too.")],
 "x": [("x_620", "R", "[dignified] It has two more armor."), ("x_1012", "R", "[outraged] That one was ours!"), ("x_1014", "V", "[firm] No."), ("x_1103", "V", "[confused, low voice] What did he say?"), ("x_1118", "V", "[with total faith] He knows."), ("x_1014.5", "R", "[firm] No.")],
 "12": [("12_4", "R", "[disappointed] It's a pair of pants."), ("12_8", "R", "[yawning] Well. I'm going to bed."), ("12_10", "V", "[sleepy, warm] Good night."), ("12_18", "Z", "[loud, revenge] Wake up, peon!"), ("12_24", "R", "[out of breath, eager] Is this the boar line?")]}
FIN = " Animated fantasy comedy, expressive acting with dry comic timing. Neutral American English, clear diction, every word understandable. Clean close studio recording, no reverb, no music."; P = " [long pause] "
V = {
 "tomas": ("A young lanky troll newbie, 19. Light, slightly nasal, soft-spoken boyish voice; polite, curious and patient, the only sensible one in the group, never raises his voice.",
   ["[reading aloud, careful] It says here the cave is…", "[friendly, offering food] Want some boar?", "[timid] I have a question.", "[running, out of breath] Where are we going?", "[reading, pleased] It says there's another one."]),
 "curita": ("A female troll priestess, 30. Low, husky, dry deadpan female voice; tired, unimpressed and sarcastic healer who is always resting, rarely moved by anything.",
   ["[deadpan] Yeah. You're after the troll.", "[thrilled] That's for me!", "[flat] It's a robe.", "[suspicious] What other character?", "[concerned] You're keeping that on?", "[calm] I need water.", "[very calm] Almost.", "[annoyed] Where's the tank?", "[fed up] Shut up already.", "[tired] Me in one.", "[tired] One more.", "[firm] No.", "[intrigued] When do you sleep?", "[disappointed] Ripped.", "[yawning] Me too."]),
 "mio": ("A greedy stocky orc warrior, 40. Raspy, tight, fast mid-low voice with a shameless salesman confidence; never doubts he deserves everything, answers instantly.",
   ["[eager] You hit him already? I've got that quest too.", "[shameless] It's for my other character.", "[matter-of-fact] The one I'm gonna make.", "[fast] Need.", "[faster] Need.", "[smug] Need.", "[bored] Ready.", "[accusing] It was the healer.", "[tired] One more.", "[tired] I start work in two hours.", "[firm] No.", "[confident] I think it's the strategy.", "[slow, solemn] Need."]),
 "sinsu": ("A hyper-skilled young male troll who has not slept in days. Smooth, quick, airy tenor voice, relaxed and flat, cheerful in an unsettling way, talks as if everything were trivial.",
   ["[casual] Oh. You need help?", "[relaxed] Relax. I've got time.", "[polite] You're welcome.", "[cheerful] You're welcome.", "[sing-song] You're welcome.", "[long pause, genuinely confused] When do I what?", "[flat, passing by] Excuse me."]),
 "fila": ("A bored burly orc bank clerk, 50. Big, gruff, booming flat voice, bureaucratic and impatient, like someone calling numbers at a counter all day.",
   ["[booming, bored] Next!", "[louder, bored] Next!", "[annoyed, to a friend] I told you, at the orc.", "[flat] The line starts in the back, pal. Back. Further back."])}
def gasto(k, c):
    g = json.load(open(GA)) if os.path.exists(GA) else []; g.append([k, float(c or 0)]); json.dump(g, open(GA, "w")); return sum(x[1] for x in g)
def graba(q):
    e, s = q; r = requests.post(f"{E.URL}/text-to-dialogue/with-timestamps?output_format=mp3_44100_128", headers={"xi-api-key": dict(E.cuentas())[4]}, timeout=170, json=dict(model_id="eleven_v4", language_code="en", seed=s, inputs=[dict(text=t, voice_id=VOZ[v]) for _, v, t in D[e]]))
    if r.status_code != 200: return f"{e}_{s}", 0, r.status_code, r.text[:300]
    j = r.json(); open(f"{OUT}e{e}_{s}.mp3", "wb").write(base64.b64decode(j.pop("audio_base64"))); json.dump(j, open(f"{OUT}e{e}_{s}.json", "w")); return f"{e}_{s}", r.headers.get("character-cost"), "ok"
def papel(k):
    t = P.join(V[k][1]); r = requests.post(f"{E.URL}/text-to-voice/design", headers={"xi-api-key": dict(E.cuentas())[4]}, params={"output_format": "mp3_44100_192"}, timeout=170, json=dict(voice_description=(V[k][0] + FIN)[:1000], text=t[:1000], model_id="eleven_ttv_v3"))
    if r.status_code != 200: return k, 0, r.status_code, r.text[:300]
    for i, p in enumerate(r.json()["previews"], 1): open(f"{OUT}{k}_{i}.mp3", "wb").write(base64.b64decode(p["audio_base_64"]))
    return k, r.headers.get("character-cost") or len(t), "ok", len(t)
if __name__ == "__main__":
    m, *L = AV[1:]; Q = [(e, int(s)) for e in D for s in L if not os.path.exists(f"{OUT}e{e}_{s}.mp3")] if m == "graba" else [k for k in (L or V) if not os.path.exists(f"{OUT}{k}_1.mp3")]
    with cf.ThreadPoolExecutor(3) as ex:
        for x in ex.map(graba if m == "graba" else papel, Q): print(*x, "· van", gasto(x[0], x[1]), flush=True)
