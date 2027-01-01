"""Qué tan llena está cada pieza de Durotar por tramos: el nivel cada 2 s (para escoger de dónde entra)"""
import sys, numpy as np; sys.path.insert(0, "../novela_comica_prueba"); from snd import lee
for f in ("mus_seca1", "mus_seca2", "mus_seca3", "mus_des1", "mus_des2"):
    x = lee(f"audio/juego/{f}.mp3"); x = x / np.abs(x).max(); n = 96000; print(f, f"{len(x)/48000:.0f}s", " ".join(f"{20*np.log10(np.sqrt((x[i:i+n]**2).mean())+1e-6):.0f}" for i in range(0, len(x) - n, n)))
