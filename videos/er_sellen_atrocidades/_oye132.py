import os,subprocess
from faster_whisper import WhisperModel
subprocess.run("ffmpeg -v error -y -i medios/scene-132.mp4 -vn -ac 1 -ar 16000 previews/_s132.wav",shell=True)
m=WhisperModel("small",device="cuda",compute_type="int8_float16")
for s in m.transcribe("previews/_s132.wav",language="en",word_timestamps=True)[0]:
    print([(w.word,round(w.start,2),round(w.end,2)) for w in s.words])
os.remove("previews/_s132.wav")
