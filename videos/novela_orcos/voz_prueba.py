# -*- coding: utf-8 -*-
"""Prueba de voces cómicas de orco (Edson, 29-dic). ElevenLabs Voice Design, cuenta 4, con el diálogo dentro de la muestra (la cuenta tiene llenos sus 30 lugares: no se guarda nada).
python voz_prueba.py <rol…> → audio/diseno/<rol>_<1-3>.mp3 e ids.json"""
import base64, json, os, sys, requests
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "C:/FabricaAnimaciones/nucleo"); os.chdir("C:/FabricaAnimaciones"); import tts_eleven
KEY = dict(tts_eleven.cuentas())[4]; D = A + "/audio/diseno/"
FIN = " Fantasy orc from an animated comedy, expressive cartoon acting with real comic timing. Native Latin American Spanish, neutral accent, clear diction, every word understandable. Clean close studio recording, no reverb, no music."
P = " [long pause] "
V = {"roko": ("A huge heroic orc warrior, 35. Very deep, thick, growling chest voice with tusks in his mouth. Pompous and epic like a war hero, but slow-witted; his confidence deflates into embarrassed little answers.",
      ["[heroic] ¡Despierta, peón!", "[proud] Es la misión.", "[embarrassed, small] No.", "[proud] Para que cortes leña.", "[puzzled] ¿Y para qué es tanta leña?", "[very puzzled] ¿Y para qué tantos garrotes?"]),
     "zog": ("A lazy orc laborer, 40. Goofy, nasal, hoarse and squeaky voice with a sleepy drawl and a lisp around his tusks. Whiny, sincere, half asleep, yelps when hit, then answers with innocent patience.",
      ["[yelps] ¡Ay! [whiny] ¿Por qué me pegas?", "[suspicious] ¿La leíste?", "[sleepy] Para hacer garrotes.", "[innocent, matter-of-fact] Para despertarme.", "[yelps] ¡Ay!"]),
     "viejo": ("A very old orc veteran, 80. Cracked, wheezy, gravelly voice, toothless, cranky know-it-all grandpa who drags his words, grumbles and clears his throat, absurdly solemn.",
      ["[grumbling] En mis tiempos, los peones se despertaban solos.", "[solemn] Nadie la lee.", "[long hum, solemn] Hmm. Tiene sentido."])}
for k in sys.argv[1:]:
    r = requests.post(f"{tts_eleven.URL}/text-to-voice/design", headers={"xi-api-key": KEY}, params={"output_format": "mp3_44100_192"}, timeout=110, json=dict(voice_description=(V[k][0] + FIN)[:1000], text=P.join(V[k][1]), model_id="eleven_ttv_v3", guidance_scale=5, loudness=.5))
    if r.status_code != 200: print(k, r.status_code, r.text[:300]); continue
    I = json.load(open(D + "ids.json")) if os.path.exists(D + "ids.json") else {}
    for i, p in enumerate(r.json()["previews"], 1): open(f"{D}{k}_{i}.mp3", "wb").write(base64.b64decode(p["audio_base_64"]))
    I[k] = [p["generated_voice_id"] for p in r.json()["previews"]]; json.dump(I, open(D + "ids.json", "w"), indent=1)
    print(k, "ok", len(P.join(V[k][1])), "letras · costo", r.headers.get("character-cost"))
