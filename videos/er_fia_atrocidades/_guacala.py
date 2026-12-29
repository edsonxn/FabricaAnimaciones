# -*- coding: utf-8 -*-
"""29-dic (Edson: «el acento debe ser en la primera»): p4b_6 decia «guacala» aguda/llana. Se graba SOLO la primera oracion con
«guacala» acentuada y se empalma la palabra en la toma aprobada; nada mas se mueve.  python _guacala.py graba"""
import io, json, os, sys, time
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [os.getcwd(), "../../nucleo"]
import librosa, soundfile as sf
import tts_eleven as T
B = "Raúl nos dejó su reseña completa: narración con IA, "
if "graba" not in sys.argv: sys.exit("ya grabado: voz/_guacala/; el empalme lo hace _guacala_empalma.py")
sal = T.saldos(); print("saldo antes", sal)
T._activa = next(i for i, (n, s) in enumerate(sal) if n == 4)
log = json.load(open(T.LOG, encoding="utf-8")); tot = 0
for nom, txt, seed in (("a1", B + "guácala.", 1), ("a2", B + "guácala.", 2), ("b1", B + "¡guácala!", 1), ("b2", B + "¡Guácala!", 2)):
    mp3, c = T.tts(txt, seed); y, sr = librosa.load(io.BytesIO(mp3), sr=None, mono=True); sf.write(f"voz/_guacala/{nom}.wav", y, sr)
    tot += c; print(nom, round(len(y) / sr, 2), "s costo", c)
    log.append(dict(key="p4b_6", seed=nom, chars=len(txt), costo=c, cuenta=T.cuentas()[T._activa][0], modelo=T.modelo(), t=time.strftime("%Y-%m-%d %H:%M")))
json.dump(log, open(T.LOG, "w", encoding="utf-8"), ensure_ascii=False, indent=1); print("gastado", tot)
