from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4)
s, _ = m.transcribe("bodega/_maestro_40.wav", language="en", word_timestamps=True, vad_filter=False, condition_on_previous_text=False,
                    initial_prompt="I don't think that I can continue. Continue? To have done the things I have done in the name of progress and healing. It was madness. I can see that now. Madness. Madness? There is no hope. Leave now, leave while you still have hope.")
for g in s:
    for w in g.words: print(f"{w.start:.2f} {w.end:.2f} {w.word}")
