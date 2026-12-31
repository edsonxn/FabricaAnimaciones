"""Voces PROPIAS de la serie (Edson, 26-dic: las de catálogo ya están muy oídas). ElevenLabs Voice Design, cuenta 3.
python disena.py [rol…] → 3 versiones por rol en audio/diseno/<rol>_<n>.mp3 e ids en audio/diseno/ids.json · python disena.py guardar <rol> <n> → voice_id en disenadas.json"""
import base64, json, os, sys
from concurrent.futures import ThreadPoolExecutor
import requests
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "C:/FabricaAnimaciones/nucleo"); import tts_eleven
KEY = dict(tts_eleven.cuentas())[3]; D = A + "/audio/diseno/"; IDS = D + "ids.json"; SAL = A + "/disenadas.json"
LIMPIO = " Character acting for an animated dark comedy, played straight. Native Latin American Spanish speaker, never Spain accent, never English accent. Dry close studio recording, no reverb, no background noise."
R = {
 "verde": ("A small greedy goblin sea captain, about 50. High-pitched, very nasal, scratchy and squeaky voice with a rusty rasp, pinched throat, big crooked teeth. Fast, sly, haggling swindler's delivery, snide little cackles, smug and quarrelsome.",
           "[deadpan] Los nobles también le decían «atraso». [cackles] Yo a mi tripulación le digo «ahorro». Mira qué barco, mira qué cañones. Todo fiado, compadre. ¡Todo fiado!"),
 "verde2": ("A cartoonish fantasy goblin creature: shrill, croaky, gremlin-like male voice, strongly nasal, gravelly at the edges, with wet hissing consonants. Crafty merchant pirate, impatient, sarcastic, talks quickly and spits his words.",
           "[deadpan] Los nobles también le decían «atraso». [cackles] Yo a mi tripulación le digo «ahorro». Mira qué barco, mira qué cañones. Todo fiado, compadre. ¡Todo fiado!"),
 "mam": ("An enormous bull-man, a minotaur first mate, about 45. Extremely deep, cavernous, chesty bass with a bovine rumble and heavy breath through the nose. Slow, solemn, pedantic delivery, like a giant reading office minutes with total seriousness.",
         "[formal] Punto uno. La paga. [deadpan] Ése es el punto. [formal] Punto dos. El guiso. Dice que la receta es secreta. Punto tres. La finca de los Cejade."),
 "edwin": ("A charismatic outlaw leader and former master stonemason, 42. Rough warm baritone roughened by stone dust, slightly hoarse. Speaks like a union leader who can win a crowd, proud and bitter, tender with his daughter, frighteningly calm when giving orders.",
           "[bitter] Esa ciudad nos la dieron quemada, hija. La subimos piedra por piedra. [firm] Se me murieron amigos en esos andamios. [calm] Mañana, la del molino. Se les dejó aviso."),
 "nuevo": ("A gaunt, guilt-ridden bandit, about 35. Thin, reedy, slightly cracked tenor with a dry throat and a nervous tremble. Humble working-class man who swallows his words, hesitates, apologizes for existing; gentle and exhausted.",
           "[nervous] Jefe, es que… en la de los Cejade había gente. Adentro, digo. No es que uno se fije, pero gritaban. [sad] Cuando me tiemblan, cuento. Despacito, hasta cien."),
 "marda": ("A veteran mercenary warrior woman, 38. Low, husky, raspy alto, worn by smoke and shouting. Blunt, cocky, tavern-hardened, dry humor, unbothered swagger, speaks with her mouth half full.",
           "[proud] ¿Éstas? Por VanCleef. Me dieron a escoger: calzas, jubón o un palo. [casually] Por la cabeza. El resto no lo pidieron. [serious] Aquí no dice quién más vive en ese barco."),
 "hope": ("A quiet farm girl, about 20. Soft, low, velvety and very still voice with a slight natural huskiness. Kind on the surface, unnervingly calm underneath, unhurried, precise, almost no emotion showing, a gentle smile that hides revenge.",
          "[warmly] Entonces hasta te va a gustar. [short pause] Bonitas calzas. [calm] ¿Todo eso por un hombre? ¿Y tenía familia? [warmly] Come. Que no se te enfríe."),
 "gryan": ("A weary old militia captain, 60. Gravelly, thick, tobacco-stained bass-baritone, heavy sighs, slow and flat. Underfunded, honest, resigned, has given this same speech a hundred times.",
           "[tired] ¿Conoces de otro? Once fincas me lleva quemadas. Y tráiganme la cabeza; sin cabeza no me lo firman. De Ventormenta no llega un cobre desde hace años. Son buenas calzas."),
 "sombra": ("A ridiculous wannabe-mysterious rogue, 30. Thin nasal tenor who forces his voice down to sound dangerous and suave, but it slips and turns whiny and offended. Pompous, vain, petty, comic timing.",
            "[casually] Propongo dados. De uno a cien. El que saque más, escoge. [annoyed] Sombra. Quedamos en que en el trabajo soy Sombra. ¿Y la paga? Somos cinco."),
 "olmo": ("A simple, good-natured backwoods hunter, 40. Broad, thick, drawling rural voice, slow-witted and sincere, round vowels, slightly stuffy nose, chews his words, always one step behind the conversation.",
          "[confused] ¿Asesinado… asesinado? [casually] Luego ponen «detenido» y a uno se le pasa la mano. ¿Todos? [sincere] Bueno. ¿Quién quiere las calzas? Sesenta."),
 "ines": ("A burnt-out battlefield priestess, 45. Clear, dry, mature mezzo with a sharp edge, like an overworked night nurse. Sarcastic, impatient, zero sweetness, clipped sentences, tired of healing idiots.",
          "[suspicious] ¿De quién eran? [annoyed] Primero hay que matarlo, Eustaquio. [tired] ¿Y el hambre? [casually] Una trampa. Que está cerrada. Siempre soy yo la que los cose."),
 "fen": ("A very old, scatterbrained wizard, 75. Quavering, airy, wheezy, high-pitched elderly male voice with a whistling breath. Cheerful, polite, delighted with his own useless magic, drifts off at the end of sentences.",
         "[cheerful] ¿Alguien quiere pan? Lo acabo de hacer. Es mágico; al rato desaparece. [deadpan] Ésa se queda. [hopeful] Una letrina. Ojalá. A mi edad uno ya no pide tesoros."),
 "tomas": ("A chubby, jolly ship's helper turned poor farmhand, 50. Bright, round, slightly wheezy voice, warm belly laugh, talkative and naive, a gossip with a big heart, sad under the cheer.",
           "[cheerful] ¡Acá estoy! [tired] Yo conocí un guiso mejor. Bueno, mejor no. Más misterioso. [sad] De los de antes, cuatro. Pero mira la fila. Cada año es más larga."),
}
R["salma"] = ("A sturdy farm wife, 50. Warm, full, earthy contralto with a smile in it, a little husky from the kitchen smoke. Bossy, tender and quick-witted; ends every argument, mothers everyone, zero sentimentality.",
           "[warmly] ¿Cómo te llamas, mi vida? ¿De dónde vienes así? [firm] Tiene hambre. Lo demás es chisme. [warmly] Hope. Esperanza. Así le decía mi abuela. A la vaca.")
R["saldean"] = ("A lanky old farmer, 58. Dry, creaky, wind-worn baritone, slow country cadence, few words, always puzzled and half a step behind his wife, deadpan without knowing it, gentle.",
           "[calm] ¿No sabe o no quiere? [confused] Es que entró, me vio… y se cayó. [calm] De algún modo hay que decirle. [confused] ¿Y eso qué es? ¿A la esperanza?")
def disena(rol):
    d, t = R[rol]
    r = requests.post(f"{tts_eleven.URL}/text-to-voice/design", headers={"xi-api-key": KEY}, params={"output_format": "mp3_44100_192"}, timeout=180,
                      json=dict(voice_description=(d + LIMPIO)[:1000], text=t, model_id="eleven_ttv_v3", guidance_scale=5, loudness=.5))
    if r.status_code != 200: return rol, None, f"ERROR {rol} {r.status_code} {r.text[:250]}"
    P = r.json()["previews"]
    for i, p in enumerate(P, 1): open(f"{D}{rol}_{i}.mp3", "wb").write(base64.b64decode(p["audio_base_64"]))
    return rol, [p["generated_voice_id"] for p in P], f"{rol} {len(P)} versiones · costo {r.headers.get('character-cost')}"
def lee(p): return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
def pon(p, d): json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if __name__ == "__main__":
    a = sys.argv[1:]; I = lee(IDS)
    if a[:1] == ["guardar"]:
        rol, n = a[1], int(a[2]); r = requests.post(f"{tts_eleven.URL}/text-to-voice", headers={"xi-api-key": KEY}, timeout=120, json=dict(voice_name=f"NLM {rol} {n}", voice_description=(R[rol][0] + LIMPIO)[:1000], generated_voice_id=I[rol][n - 1]))
        if r.status_code != 200: raise SystemExit(f"{r.status_code} {r.text[:300]}")
        S = lee(SAL); S[rol] = dict(voice_id=r.json()["voice_id"], version=n, cuenta=3); pon(SAL, S); print(rol, S[rol]); sys.exit()
    with ThreadPoolExecutor(3) as ex:
        for rol, ids, m in ex.map(disena, a or [x for x in R if x not in I]):
            print(m, flush=True)
            if ids: I[rol] = ids; pon(IDS, I)
