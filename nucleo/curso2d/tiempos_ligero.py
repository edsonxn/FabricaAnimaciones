# -*- coding: utf-8 -*-
"""Tiempos de las voces de piezas cortas con UNA toma por frase, sin el selector completo (que ocupa ~6 GB): recorta, empareja
el volumen a -20 LUFS, mide cada palabra con Whisper turbo en el procesador (~1,5 GB) y arma timeline.json con `linea_tiempo`.
  python nucleo/curso2d/tiempos_ligero.py curso_v_capas curso_v_estilos      (dentro de turno.py)
Avisa si lo que oyó no se parece al guion: ahí sí hay que escuchar la toma."""
import difflib, glob, json, os, re, subprocess, sys, unicodedata
import librosa, numpy as np, pyloudnorm as pyln, soundfile as sf
from faster_whisper import WhisperModel
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); SR = 48000
norm = lambda s: "".join(c for c in unicodedata.normalize("NFKD", s.lower()) if c.isalnum())
W = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4); mal = 0
for v in sys.argv[1:]:
    q = os.path.join(R, "videos", v, "voz"); os.makedirs(q + "/final", exist_ok=True); P = {}
    for k, txt in json.load(open(q + "/textos.json", encoding="utf-8")).items():
        txt = re.sub(r"\[[^\]]*\]\s*", "", txt); f = max(glob.glob(f"{q}/cands/{k}_s*.wav"), key=os.path.getmtime)
        y, sr = librosa.load(f, sr=None); y = librosa.resample(y, orig_sr=sr, target_sr=SR); iv = librosa.effects.split(y, top_db=45, frame_length=2048, hop_length=256)
        y = y[max(0, iv[0][0] - int(.04 * SR)):min(len(y), iv[-1][1] + int(.12 * SR))].astype(float); a, b = int(.006 * SR), int(.05 * SR); y[:a] *= np.linspace(0, 1, a); y[-b:] *= np.linspace(1, 0, b) ** 2
        y = pyln.normalize.loudness(y, pyln.Meter(SR).integrated_loudness(y), -20.0); sale = f"{q}/final/{k}.wav"; sf.write(sale, y.astype("f4"), SR, subtype="FLOAT"); d = len(y) / SR
        o = [(norm(w.word), w.start, w.end) for s in W.transcribe(sale, language="es", word_timestamps=True, condition_on_previous_text=False)[0] for w in s.words if norm(w.word)]
        ws = txt.split(); g = [norm(w) for w in ws]; T = [None] * len(ws); m = difflib.SequenceMatcher(None, g, [x[0] for x in o], autojunk=False)
        for i, j, n in m.get_matching_blocks():
            for z in range(n): T[i + z] = [o[j + z][1], o[j + z][2]]
        i = 0
        while i < len(T):  # lo que se oye escrito distinto se reparte por largo de palabra
            if T[i]: i += 1; continue
            j = i
            while j < len(T) and not T[j]: j += 1
            a0 = T[i - 1][1] if i else .04; b0 = T[j][0] if j < len(T) else d - .1; tot = sum(max(1, len(x)) for x in g[i:j]); c = a0
            for z in range(i, j): e = c + max(.05, b0 - a0) * max(1, len(g[z])) / tot; T[z] = [c, e]; c = e
            i = j
        sim = difflib.SequenceMatcher(None, "".join(g), "".join(x[0] for x in o)).ratio(); print(f"{v} {k} {d:.2f} s parecido {sim:.2f}" + ("" if sim > .85 else "   <<< OJO: " + " ".join(x[0] for x in o)), flush=True)
        P[k] = dict(dur=round(d, 3), take=os.path.basename(f), cer=round(1 - sim, 4), sim=0, words=[dict(w=w, s=round(float(x), 3), e=round(float(z), 3)) for w, (x, z) in zip(ws, T)])
    json.dump(P, open(q + "/palabras.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    mal |= subprocess.run([sys.executable, "fab.py", v, "tiempo"], cwd=R).returncode
sys.exit(mal)
