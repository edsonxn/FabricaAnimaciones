"""APROBADO por Edson (27-dic, versión con interrupciones): plática grabada junta con ElevenLabs Text to Dialogue (eleven_v4, cuenta 3) para que no suene por turnos.
python dialogo.py <escena,escena> [semillas] → audio/dialogo/<escena>_<semilla>.mp3 + .json (voice_segments: a qué línea y segundo toca cada trozo)."""
import base64, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, "C:/FabricaAnimaciones/nucleo"]
import requests, tts_eleven
from libreto import E
from voces import vid, USA
KEY = dict(tts_eleven.cuentas())[3]
# acotaciones de la versión hablada (las palabras son las del libreto; b5 = coro, aquí solo da el pie y se cambia por el coro grabado)
VIVA = dict(
 b2="[jumping in, confused] ¿Cuál paga?", b8="[jumping in, firm] No es lo mismo.", b9="[deadpan] Tres meses.", b10="[defensive, quickly] Lo de ellos fue un robo. Lo mío es un atraso.",
 b11="[jumping in, deadpan] Los nobles también le decían «atraso».", b18="[quickly, firm] A dormir, Vanessa.", b19="[jumping in, serious] ¿Qué tiene?",
 d2="[amused] Porque fui el último en entrar.", d3="[jumping in, curious] ¿Cuándo?", d5="[jumping in, curious] ¿Y cómo te llamas?", d9="[jumping in, curious] ¿Y si no se pasa?",
 f2="[tired] Fue mi mejor amigo. Se quedó en la ciudad. Le dieron oficina. [short pause] Con ventana.", f7="[jumping in, calm] Mándala.", f8="[quickly, firm] Mañana.", q3="[cutting in, calm] Se les dejó aviso.",
 g3="[jumping in, deadpan] Con tus cobijas.",
 h2="[jumping in, confused] ¿Asesinado… asesinado?", h4="[jumping in, casually] Luego ponen «detenido» y a uno se le pasa la mano.", h5="[jumping in, casually] ¿Y la paga?", h8="[jumping in, suspicious] ¿De quién eran?",
 h11="[jumping in, annoyed] Primero hay que matarlo, Eustaquio.", h12="[jumping in, offended] Sombra. Quedamos en que en el trabajo soy Sombra.", h14="[quickly, calm] Ladrones.",
 i2="[jumping in, casually] ¿Todos?", i3="[quickly, nervous] Los que me conocen.", i5="[jumping in, tired] ¿Y el hambre?", i11="[tense] Es aquí. Detrás de esa pared. Oigan… en el barco hay una—", i12="[jumping in, loud, tense] ¡Arriba! ¡En el techo!",
 j4b="[jumping in, serious] ¿El de los Cejade también?", j4d="[quickly, confident] Fue por pan. Mañana cobra, y mañana vuelve. Así es la gente cuando le pagan.", j9="[jumping in, surprised] ¿Cuándo?",
 l2="[quickly, scared] Hasta cien.", l11c="[jumping in, sincere] Somos cinco.", l11d="[jumping in, breathless] Seis y seis.", l11e="[jumping in, sincere] ¿Qué dice?",
 o4="[jumping in, firm] Tiene hambre. Lo demás es chisme.", o6="[jumping in, warmly] A mí me pasó igual contigo.", o9="[jumping in, confused] ¿Y eso qué es?", o11="[jumping in, confused] ¿A la esperanza?",
 p3="[jumping in, confused] ¿Perdón?", p5="[quickly, tense] Yo no te conté eso.",
 i15="[jumping in, casually] Una trampa.", i16="[jumping in, hopeful] Una letrina. Ojalá.")
def graba(esc, s, lineas=None, sufijo=""):
    L = lineas or [(l[0], "nuevo" if l[1] == "todos" else l[1], VIVA.get(l[0], l[2]).replace(" ★", "")) for l in E[esc]["lineas"]]
    r = requests.post(f"{tts_eleven.URL}/text-to-dialogue/with-timestamps?output_format=mp3_44100_128", headers={"xi-api-key": KEY}, timeout=170,
                      json=dict(inputs=[dict(text=t, voice_id=vid(q, USA[q][0])) for _, q, t in L], model_id="eleven_v4", language_code="es", seed=s, settings=dict(stability=.5)))
    if r.status_code != 200: return f"ERROR {esc} {s} {r.status_code} {r.text[:250]}"
    d = r.json(); b = f"{A}/audio/dialogo/{esc}{sufijo}_{s}"; open(b + ".mp3", "wb").write(base64.b64decode(d["audio_base64"]))
    seg = [dict(id=L[v["dialogue_input_index"]][0], a=v["start_time_seconds"], b=v["end_time_seconds"]) for v in d["voice_segments"]]
    json.dump(seg, open(b + ".json", "w"), indent=0); g = sorted(round(y["a"] - x["b"], 2) for x, y in zip(seg, seg[1:]))
    return f"{esc}{sufijo} {s} · {seg[-1]['b']:.1f} s · costo {r.headers.get('character-cost')} · {sum(len(t) for *_, t in L)} letras · {len(seg)}/{len(L)} · huecos {g}"
if __name__ == "__main__":
    S = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "1,2").split(",")]
    with ThreadPoolExecutor(2) as ex: print("\n".join(ex.map(lambda x: graba(*x), [(e, s) for e in sys.argv[1].split(",") for s in S])))
