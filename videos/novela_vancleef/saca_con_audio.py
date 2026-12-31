"""python saca_con_audio.py <escena> […] → salida/<escena>_con_sonido.mp4 (720p con voz, golpes y música; lo enseña el panel en «Con audio»)."""
import os, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__))
for e in sys.argv[1:]: subprocess.run([sys.executable, "-X", "utf8", os.path.join(A, "post.py"), "trozo"], env={**os.environ, "ESC": e}, check=True)
