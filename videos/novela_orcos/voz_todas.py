# -*- coding: utf-8 -*-
"""Thralldos, Viejosabio y Zog platicando, una petición por escena (modo diálogo, cuenta 4). python voz_todas.py graba <semilla…> [escenas] → audio/eleven/e<esc>_<semilla>.mp3/.json y gasto_todas.json"""
import base64, json, os, sys, requests, concurrent.futures as cf
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "C:/FabricaAnimaciones/nucleo"); os.chdir("C:/FabricaAnimaciones"); import tts_eleven as E; os.chdir(A)
W = json.load(open("voces.json", encoding="utf-8")); VOZ = dict(R=W["roko"]["voice_id"], V=W["viejo"]["voice_id"], Z=W["zog"]["voice_id"])
# escena: [(plano, voz, texto)] ; el plano es el número de planos.py
D = {
 "2": [(8, "R", "[determined, walking fast] ¿A dónde vamos?"), (9, "V", "[calm, unbothered] No sé. Yo te sigo a ti."), (13, "R", "[puzzled] ¿Qué hace?"), (14, "V", "[with pity] Está leyendo.")],
 "4": [(5, "R", "[heroic, solemn] Hoy, juntos…"), (6, "R", "[suddenly casual] Ya vengo. Dos minutos."), (19, "R", "[cheerful, clueless] Ya. ¿De qué me perdí?")],
 "5": [(2, "R", "[loud, commanding] ¡Despierta, peón!"), (4, "Z", "[in pain, offended] ¡Ay! ¿Por qué me pegas?"), (5, "R", "[shrugging] Es la misión."), (6, "Z", "[suspicious] ¿La leíste?"), (7, "R", "[deadpan] Nadie la lee."), (11, "R", "[curious] ¿Y para qué es tanta madera?"), (12, "Z", "[flat, busy] Para hacer garrotes."), (13, "R", "[confused] ¿Y para qué tantos garrotes?"), (14, "Z", "[as if it were obvious] Para despertarme.")],
 "7": [(2, "V", "[condescending, warm] Tranquilo, novato."), (3, "V", "[proud] Yo este juego me lo sé de memoria."), (8, "V", "[deflated] Lo cambiaron de lugar."), (9, "R", "[looking around] ¿Y el novato?")],
 "8": [(1, "R", "[careful, low voice] Con calma. Nada más uno."), (2, "R", "[low voice] ¿Todos listos?"), (6, "V", "[battle cry] ¡Al ataque!"), (14, "R", "[battle cry, cut off] ¡Por la Hor…!"), (17, "V", "[panicking] ¡No corran!"), (24, "V", "[lying down, annoyed] ¿Quién jaló?"), (27, "V", "[resigned] Está ahí."), (29, "R", "[battle cry, finishing] …¡da!"), (30, "R", "[hopeful] ¿Ganamos?")],
 "9": [(1, "V", "[nostalgic] Antes corríamos más lejos."), (4, "R", "[convinced] La última y me voy."), (5, "V", "[tired] La última."), (10, "R", "[lying to himself] Ahora sí, la última."), (21, "R", "[tired, defensive] No me vean así. Ustedes también.")],
 "x": [(620, "R", "[dignified] Tiene dos más de armadura."), (1012, "R", "[outraged] ¡Ése era nuestro!"), (1014, "V", "[firm] No."), (1103, "V", "[confused, low voice] ¿Qué dijo?"), (1118, "V", "[with total faith] Él sabe."), (1014.5, "R", "[firm] No.")],
 "12": [(4, "R", "[disappointed] Son unos pantalones."), (8, "R", "[yawning] Bueno. Me voy a dormir."), (10, "V", "[sleepy, warm] Buenas noches."), (18, "Z", "[loud, revenge] ¡Despierta, peón!"), (24, "R", "[out of breath, eager] ¿Es la fila del jabalí?")]}
def graba(q):
    e, s = q; r = requests.post(f"{E.URL}/text-to-dialogue/with-timestamps?output_format=mp3_44100_128", headers={"xi-api-key": dict(E.cuentas())[4]}, timeout=170, json=dict(model_id="eleven_v4", language_code="es", seed=s, inputs=[dict(text=t, voice_id=VOZ[v]) for _, v, t in D[e]]))
    if r.status_code != 200: return e, s, r.status_code, r.text[:300]
    j = r.json(); open(f"audio/eleven/e{e}_{s}.mp3", "wb").write(base64.b64decode(j.pop("audio_base64"))); json.dump(j, open(f"audio/eleven/e{e}_{s}.json", "w")); return e, s, r.headers.get("character-cost"), [(D[e][x["dialogue_input_index"]][0], round(x["end_time_seconds"] - x["start_time_seconds"], 2)) for x in j.get("voice_segments", [])]
if __name__ == "__main__":
    S = [int(x) for x in sys.argv[2].split(",")]; Q = [(e, s) for e in (sys.argv[3:] or D) for s in S if not os.path.exists(f"audio/eleven/e{e}_{s}.mp3")]; print(len(Q), "peticiones,", sum(len(t) for e, _ in Q for *_, t in D[e]), "letras"); g = "audio/eleven/gasto_todas.json"; G = json.load(open(g)) if os.path.exists(g) else []
    with cf.ThreadPoolExecutor(3) as ex:
        for x in ex.map(graba, Q): print(*x, flush=True); G.append([x[0], x[1], x[2]])
    json.dump(G, open(g, "w")); print("gastado", sum(int(x[2]) for x in G if str(x[2]).isdigit()))
