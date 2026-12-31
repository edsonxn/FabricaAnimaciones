"""python oido_d.py [final] (dentro de turno.py; final = oye una por una las líneas ya cortadas de audio/voz_n) → audio/dialogo/oido.json {toma: {linea: [parecido, lo que se oye]}}: Whisper con palabras fechadas, repartidas por voice_segments."""
import glob, json, os, sys
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE"); A = os.path.dirname(os.path.abspath(__file__)); os.chdir(A)
import difflib, re, unicodedata
from faster_whisper import WhisperModel
from libreto import E
nor = lambda s: re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFD", re.sub(r"\[.*?\]", "", s).lower().replace("…", " ")).encode("ascii", "ignore").decode()).split()
TX = {l[0]: l[2] for e in E.values() for l in e["lineas"]}; P = "audio/dialogo/oido.json"; O = json.load(open(P, encoding="utf-8")) if os.path.exists(P) else {}
m = WhisperModel("large-v3", device="cuda", compute_type="int8_float16")
for f in sorted(glob.glob("audio/dialogo/*.mp3")):
    k = os.path.basename(f)[:-4]
    W = f[:-4] + "_w.json"
    if os.path.exists(W) or sys.argv[1:] == ["final"]: continue
    seg = json.load(open(f[:-4] + ".json")); w = [x for s in m.transcribe(f, language="es", beam_size=5, word_timestamps=True, condition_on_previous_text=False)[0] for x in s.words]
    json.dump([[x.word.strip(), round(x.start, 3), round(x.end, 3)] for x in w], open(W, "w", encoding="utf-8"), ensure_ascii=False)
    O[k] = {s["id"]: [round(difflib.SequenceMatcher(None, nor(TX[s["id"]]), nor(t := "".join(x.word for x in w if s["a"] <= (x.start + x.end) / 2 < s["b"]).strip())).ratio(), 2), t] for s in seg}
    r = [v[0] for v in O[k].values()]; print(f"== {k} media {sum(r) / len(r):.2f}", *[f"\n   {i} {v[0]} «{v[1]}» · va: {re.sub(chr(92) + '[.*?' + chr(92) + ']', '', TX[i])}" for i, v in O[k].items() if v[0] < .95], flush=True)
json.dump(O, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
if sys.argv[1:] == ["final"]:
    NU = json.loads('{"1":"uno","2":"dos","3":"tres","40":"cuarenta","41":"cuarenta y uno","60":"sesenta","95":"noventa y cinco","96":"noventa y seis","97":"noventa y siete","98":"noventa y ocho","99":"noventa y nueve","100":"cien"}'); J = lambda t: "".join(nor(re.sub(r"\b(\d+)\b", lambda m: NU.get(m[1], m[1]), t))); mal = 0
    for e in E:
        for l in E[e]["lineas"]:
            if not os.path.exists(f"audio/voz_n/{l[0]}.wav"): continue
            t = " ".join(x.text.strip() for x in m.transcribe(f"audio/voz_n/{l[0]}.wav", language="es", beam_size=5, condition_on_previous_text=False)[0]); r = difflib.SequenceMatcher(None, J(l[2]), J(t)).ratio()
            if r < .93: mal += 1; print(f"{l[0]} {r:.2f} «{t}» · va: {l[2]}", flush=True)
    print("por revisar:", mal)
