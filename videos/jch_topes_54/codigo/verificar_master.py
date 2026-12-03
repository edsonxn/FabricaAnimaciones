"""Whisper sobre la mezcla FINAL del MASTER: ¿se entiende cada palabra del guion sobre la música y los SFX?
python codigo/verificar_master.py  (con turno de GPU) → previews/whisper_master.txt (+ _palabras.json)
Compara de corrido (Whisper escribe cifras y el guion letras; las ventanas por frase cortan la 1.ª palabra)."""
import difflib, json, os, re, subprocess, sys, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path

V = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(V))
import guion  # noqa: E402

TI = json.loads((V / "codigo/tiempos.json").read_text(encoding="utf-8"))
MASTER = V / "salida/jch_topes_54_MASTER.mp4"
JS = V / "previews/whisper_master_palabras.json"

norm = lambda s: re.sub(r"[^a-z0-9ñ ]", " ", "".join(c for c in unicodedata.normalize("NFD", s.lower())
                                                    if unicodedata.category(c) != "Mn" or c == "̃")).split()
NUM = {"18": "dieciocho", "50": "cincuenta", "6": "seis", "24": "veinticuatro", "7": "siete", "29": "veintinueve", "8": "ocho",
       "15": "quince", "4": "cuatro", "10": "diez", "54": "cincuenta y cuatro"}
pals = lambda tx: " ".join(NUM.get(x, x) for x in norm(tx)).split()

if "--cache" in sys.argv and JS.exists():
    pal = json.loads(JS.read_text(encoding="utf-8"))
else:
    from faster_whisper import WhisperModel
    WAV = V / "previews/_master16k.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(MASTER), "-ac", "1", "-ar", "16000", str(WAV)], check=True)
    m = WhisperModel("large-v3", device="cuda", compute_type="int8_float16")
    segs = list(m.transcribe(str(WAV), language="es", word_timestamps=True, vad_filter=False)[0])
    pal = [(w.word, w.start, w.end) for s in segs for w in s.words]
    JS.write_text(json.dumps(pal, ensure_ascii=False), encoding="utf-8")
    os.remove(WAV)

textos = {f"{e['id']}_{i}": t for e in guion.ESCENAS for i, t in enumerate(e["frases"])}
G = pals(" ".join(textos[k] for k in TI["frases"]))
O = pals(" ".join(p for p, s, e in pal))
dif = [f"{op}: guion «{' '.join(G[i1:i2])}» → oído «{' '.join(O[j1:j2])}»"
       for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, G, O, autojunk=False).get_opcodes() if op != "equal"]
lineas = [f"De corrido: {len(G)} palabras del guion, {len(O)} oídas, {len(dif)} diferencias"] + dif
(V / "previews/whisper_master.txt").write_text("\n".join(lineas) + "\n", encoding="utf-8")
print("\n".join(lineas))
