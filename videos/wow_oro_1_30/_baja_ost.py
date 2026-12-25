import os, subprocess, sys, time
D = "videos/wow_oro_1_30/audio/wow"; seg = 0
for i in ("IxEzjtH4s_E", "DZmGIpL-DIo", "MDMa49NrQPM", "g2SZuqyjKtA", "R7FGebBI8JM", "g773QJgNj8o", "DUA1B3A1ZnY"):
    if os.path.exists(f"{D}/{i}.wav"): continue
    r = subprocess.run([sys.executable, "-m", "yt_dlp", "-q", "-f", "ba", "-x", "--audio-format", "wav", "--postprocessor-args", "-ar 48000 -ac 2", "-o", f"{D}/{i}.%(ext)s", "--", i], capture_output=True, text=True, errors="replace")
    ok = os.path.exists(f"{D}/{i}.wav"); print(i, "ok" if ok else r.stderr[-160:], flush=True)
    seg = 0 if ok or "not a bot" not in r.stderr else seg + 1
    if seg >= 2: print("YouTube pide verificación: paro"); break
    time.sleep(15)
