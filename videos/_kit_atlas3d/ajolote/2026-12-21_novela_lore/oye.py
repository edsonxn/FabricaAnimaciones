import sys, glob, os
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cuda", compute_type="float16")
for p in sys.argv[1:]:
    for f in sorted(glob.glob(p)):
        s, i = m.transcribe(f, beam_size=5, word_timestamps=True)   # idioma libre a propósito: si sale otro, la voz no sirve
        s = list(s); print(os.path.basename(f), i.language, f"{i.language_probability:.2f}", "|", " ".join(x.text.strip() for x in s), "|", " ".join(f"{w.word.strip()}@{w.start:.2f}" for x in s for w in x.words))
