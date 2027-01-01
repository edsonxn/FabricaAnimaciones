# -*- coding: utf-8 -*-
"""Voces de Tomasgarcia, Curita, Miomio, Sinsueño y la fila: cada papel ENTERO dentro de la muestra de Voice Design (cuenta 4), así no ocupa lugar (30 de 30).
python voz_resto.py <rol…> → audio/diseno/<rol>_<1-3>.mp3, ids.json y gasto en audio/eleven/gasto_resto.json"""
import sys, concurrent.futures as cf; ROL = sys.argv[1:]; sys.argv = sys.argv[:1]
import base64, json, os, requests; import voz_prueba as B; from voz_prueba import D, KEY, P, tts_eleven
FIN = " Animated fantasy comedy, expressive acting with dry comic timing. Native Latin American Spanish, neutral accent, no regional slang, clear diction, every word understandable. Clean close studio recording, no reverb, no music."
V = {
 "tomas": ("A young lanky troll newbie, 19. Light, slightly nasal, soft-spoken boyish voice; polite, curious and patient, the only sensible one in the group, never raises his voice.",
   ["[reading aloud, careful] Aquí dice que la cueva está…", "[friendly, offering food] ¿Quieren jabalí?", "[timid] Tengo una duda.", "[running, out of breath] ¿A dónde vamos?", "[reading, pleased] Aquí dice que hay otra."]),
 "curita": ("A female troll priestess, 30. Low, husky, dry deadpan female voice; tired, unimpressed and sarcastic healer who is always resting, rarely moved by anything.",
   ["[deadpan] Sí. Va después del trol.", "[thrilled] ¡Es para mí!", "[flat] Es una toga.", "[suspicious] ¿Cuál otro personaje?", "[concerned] ¿Te lo vas a dejar?", "[calm] Me falta agua.", "[very calm] Ya casi.", "[annoyed] ¿Y la protección?", "[fed up] Ya cállate.", "[tired] Yo en una.", "[tired] La última.", "[firm] No.", "[intrigued] ¿Tú cuándo duermes?", "[disappointed] Rotos.", "[yawning] Yo también."]),
 "mio": ("A greedy stocky orc warrior, 40. Raspy, tight, fast mid-low voice with a shameless salesman confidence; never doubts he deserves everything, answers instantly.",
   ["[eager] ¿Ya le pegaste? A mí también me lo piden.", "[shameless] Es para mi otro personaje.", "[matter-of-fact] El que voy a hacer.", "[fast] Necesidad.", "[faster] Necesidad.", "[smug] Necesidad.", "[bored] Listo.", "[accusing] Fue el sanador.", "[tired] La última.", "[tired] Yo entro a trabajar en dos horas.", "[firm] No.", "[confident whisper] Creo que es la estrategia.", "[slow, solemn] Necesidad."]),
 "sinsu": ("A hyper-skilled young male troll who has not slept in days. Smooth, quick, airy tenor voice, relaxed and flat, cheerful in an unsettling way, talks as if everything were trivial.",
   ["[casual] Ah. ¿Necesitan ayuda?", "[relaxed] Tranquilos. Tengo tiempo.", "[polite] De nada.", "[cheerful] De nada.", "[sing-song] De nada.", "[long pause, genuinely confused] ¿Cuándo qué?", "[flat, passing by] Permiso."]),
 "fila": ("A bored burly orc bank clerk, 50. Big, gruff, booming flat voice, bureaucratic and impatient, like someone calling numbers at a counter all day.",
   ["[booming, bored] ¡Siguiente!", "[louder, bored] ¡Siguiente!", "[annoyed, to a friend] Te dije que en el orco.", "[flat] La fila empieza atrás, amigo. Atrás. Más atrás."])}
def haz(k):
    t = P.join(V[k][1]); r = requests.post(f"{tts_eleven.URL}/text-to-voice/design", headers={"xi-api-key": KEY}, params={"output_format": "mp3_44100_192"}, timeout=110, json=dict(voice_description=(V[k][0] + FIN)[:1000], text=t[:1000], model_id="eleven_ttv_v3"))
    return k, len(t), r
if __name__ == "__main__": os.makedirs(D, exist_ok=True)
G = D + "../eleven/gasto_resto.json"
if __name__ == "__main__" and ROL:
  with cf.ThreadPoolExecutor(3) as ex:
      for k, n, r in ex.map(haz, ROL):
          if r.status_code != 200: print(k, n, r.status_code, r.text[:300]); continue
          I = json.load(open(D + "ids.json")); L = r.json()["previews"]
          for i, p in enumerate(L, 1): open(f"{D}{k}_{i}.mp3", "wb").write(base64.b64decode(p["audio_base_64"]))
          I[k] = [p["generated_voice_id"] for p in L]; json.dump(I, open(D + "ids.json", "w"), indent=1)
          g = json.load(open(G)) if os.path.exists(G) else []; g.append([k, n, r.headers.get("character-cost")]); json.dump(g, open(G, "w")); print(k, "ok", n, "letras · costo", r.headers.get("character-cost"), [round(p.get("duration_secs") or 0, 1) for p in L])
