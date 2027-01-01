# -*- coding: utf-8 -*-
"""Voz GUÍA local y gratis (Chatterbox) imitando las tres voces diseñadas para la serie; NO es la voz final (esa va en ElevenLabs cuando haya créditos).
python voz_guia.py [clave…] → audio/guia/<clave>_<n>.wav (dos tomas por frase). Dentro de turno.py."""
import os, sys, torch, torchaudio as ta
F = dict(t1=("roko", "¿Es la fila del jabalí?", .75), c1=(None, "Sí. Va después del trol.", .35), o1=("zog", "¡Siguiente!", .9), v1=("viejo", "Antes hacíamos fila dos días.", .5), t2=("roko", "¿Y valía la pena?", .5), v2=("viejo", "No.", .35), v3=("viejo", "Eran buenos tiempos.", .4))
REF = dict(l.split("=") for l in os.environ.get("REF", "roko=roko_1,zog=zog_1,viejo=viejo_1").split(","))
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
m = ChatterboxMultilingualTTS.from_pretrained(device="cuda", t3_model="v3")
for k in sys.argv[1:] or F:
    q, x, ex = F[k]
    for n in (1, 2):
        torch.manual_seed(100 + n); w = m.generate(x, language_id="es", exaggeration=ex, cfg_weight=.5, **({"audio_prompt_path": f"audio/diseno/{REF[q]}.mp3"} if q else {})); ta.save(f"audio/guia/{k}_{n}.wav", w, m.sr); print(k, n, f"{w.shape[-1] / m.sr:.2f}s", flush=True)
