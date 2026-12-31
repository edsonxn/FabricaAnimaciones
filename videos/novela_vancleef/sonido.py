# -*- coding: utf-8 -*-
"""python sonido.py → audio/prueba.wav: efectos de la prueba del camarote (15 s), todos de la biblioteca o ya sacados del juego para el capítulo 1. Sin voces ni música."""
import os, subprocess
A = os.path.dirname(os.path.abspath(__file__)); J = A + "/../novela_ermitano/audio/juego/%s.ogg"; B = "C:/FabricaPesados/sfx_biblioteca/%s.mp3"; os.makedirs(A + "/audio", exist_ok=True)
# (archivo, segundo, dB, tono: >1 más agudo y corto, corte s)
L = [(B % "wow_tres_noches__olas", 0, -10, 1, 10), (B % "wow_tres_noches__olas", 8.5, -10, 1, 6.5)]
L += [(J % f"madera{i % 4 + 1}", .08 + i * .24, 2, .92, 1) for i in range(8)] + [(J % f"madera{(i + 2) % 4 + 1}", .16 + i * .2, -7, 1.35, 1) for i in range(9)]      # Edwin pesado, ella ligera
L += [(J % "tela1", 2.25, -4, 1, 1.5), (J % "tela2", 3.05, -5, 1, 1.2), (J % "puerta", 4.3, -10, .9, 2), (J % "tela1", 5.2, -5, 1.1, 1)]
L += [(B % "wow_tres_noches__espada", 6.45, -14, 1, 1.2), (B % "wow_tres_noches__golpes_espada", 6.9, -14, 1, 2.9)]
L += [(J % f"madera{i % 4 + 1}", 6.7 + i * .37, -13, .9, 1) for i in range(8)]
L += [(J % "madera4", 9.75 + t, g + 1, 2.3 + .15 * (i % 3), .12) for i, (t, g) in enumerate([(0, -9), (.17, -9), (.31, -10), (.44, -11), (.58, -12), (.7, -14), (.82, -16), (.95, -19)])]      # dados
L += [(J % "madera1", 10.0, 1, .95, 1), (J % "madera3", 10.42, -1, .95, 1), (J % "madera2", 10.85, 0, .9, 1), (J % "tela2", 11.0, -7, .9, 1.2)]
if __name__ == "__main__":
    c = ["ffmpeg", "-y", "-v", "error"]; F = []
    for i, (f, t, g, k, d) in enumerate(L): c += ["-i", f]; F.append(f"[{i}]aresample=48000,asetrate={int(48000 * k)},aresample=48000,atrim=0:{d},afade=t=out:st={max(0, d - .1)}:d=0.1,volume={g}dB,adelay={int(t * 1000)}:all=1,aformat=channel_layouts=stereo[a{i}]")
    F.append("".join(f"[a{i}]" for i in range(len(L))) + f"amix={len(L)}:normalize=0:duration=longest,alimiter=limit=0.8,apad,atrim=0:15,afade=t=out:st=14.6:d=0.4[o]")
    subprocess.run(c + ["-filter_complex", ";".join(F), "-map", "[o]", "-ar", "48000", A + "/audio/prueba.wav"], check=True); print("audio/prueba.wav", len(L), "sonidos")
