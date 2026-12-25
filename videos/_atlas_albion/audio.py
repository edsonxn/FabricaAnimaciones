# Efectos nuevos y mezcla de la prueba de Albion (24-dic-2026): python audio.py sfx | python audio.py mezcla <video> <master>
import json, os, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A + "/../../nucleo"); B = "C:/FabricaPesados/sfx_biblioteca/"; FIN = 31.95
NUEVOS = {"monedas_hoyo": ("Huge pile of heavy silver coins sliding and draining down into a deep hole in a wooden table, continuous metallic cascade", 3.0),
 "tierra": ("Massive slab of rock and earth rising out of the ground, deep stone grinding and falling pebbles, epic fantasy", 2.5),
 "emboscada": ("Medieval ambush: two fast blade swings hitting leather armor, body falls on dirt, no voices", 1.6),
 "estacas": ("Rapid series of thick wooden palisade logs slamming into the ground one after another, medieval fort construction", 1.8),
 "techo": ("Large wooden roof lifted off a medieval hall, creaking timber and a rush of air", 1.4),
 "arrebata": ("Items snatched one by one into a leather sack, quick soft cloth and metal clinks, stealthy", 2.0),
 "daga": ("Dagger thrown and stabbed hard into a wooden wall, sharp thud with short blade vibration", 0.9),
 "vitoreo": ("Small group of medieval men cheering and clapping briefly, warm welcome, no words", 2.2)}
def sfx():
    import requests, tts_eleven as T
    from concurrent.futures import ThreadPoolExecutor
    k = dict(T.cuentas())[4]
    def uno(n):
        p = f"{A}/audio/{n}.mp3"
        if os.path.exists(p): return n, "ya"
        r = requests.post(f"{T.URL}/sound-generation?output_format=mp3_44100_128", headers={"xi-api-key": k}, timeout=180, json=dict(text=NUEVOS[n][0], duration_seconds=NUEVOS[n][1], prompt_influence=.5))
        if r.status_code == 200: open(p, "wb").write(r.content)
        return n, r.status_code, r.headers.get("character-cost")
    with ThreadPoolExecutor(3) as e: print(*e.map(uno, NUEVOS), sep="\n")
b = lambda n: B + n + ".mp3"; a = lambda n: f"{A}/audio/{n}.mp3"
# (archivo, segundo, dB, recorte)  -- todo bajo la voz
PISTA = [(a("monedas_hoyo"), 2.1, -6, 3), (b("mods_ia_fusion__golpe"), 3.36, -15, 1.4), (a("tierra"), 7.2, -12, 2.4), (a("emboscada"), 8.28, -10, 1.6), (a("arrebata"), 9.7, -15, 1.9), (a("estacas"), 11.75, -12, 1.8), (a("techo"), 13.6, -13, 1.4),
 (b("duo_promo_60__caen"), 14.25, -17, 1.4), (a("vitoreo"), 17.2, -17, 2.0), (b("duo_promo__xp_2"), 19.5, -20, .8), (b("duo_promo__xp_2"), 20.2, -19, .8), (b("er_malenia_atrocidades__sello"), 21.5, -13, 1.6), (b("wow_estofado_poniente__grillos"), 22.3, -24, 5.6),
 (a("arrebata"), 22.95, -10, 1.9), (b("tes_cosas_nunca__cofre_vacio"), 24.0, -13, 1), (a("daga"), 25.27, -9, .9), (b("wow_tres_noches__papel"), 25.5, -13, 1.4), (a("tierra"), 28.1, -16, 2.0), (b("tes_exploits_rotos__monedas"), 29.0, -17, 2), (b("freno_enojo__golpe"), 30.7, -11, 1.2)] + [(b("duo_promo__xp_2"), t, -23, .5) for t in (28.62, 28.84, 29.06, 29.28)]
MUS = "C:/FabricaPesados/musica_biblioteca/er_miquella_atrocidades__lyria_tramo5.mp3"; MUS0 = 0
def gan(p, d, db):                             # ganancia para que los 0,4 s más fuertes del recorte queden en `db` dBFS (con techo de pico)
    import numpy as np
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-t", str(d), "-ac", "1", "-ar", "24000", "-f", "f32le", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout, np.float32); n = min(len(y), 9600)
    e = max(np.sqrt((y[i:i + n] ** 2).mean()) for i in range(0, max(1, len(y) - n + 1), 1200)); return min(db - 20 * np.log10(e + 1e-6), -3 - 20 * np.log10(abs(y).max() + 1e-6))
def mezcla(v, m):
    e = ["-i", v, "-i", A + "/voz/voz.wav", "-ss", str(MUS0), "-i", MUS]; f = []; n = 3
    for p, t, db, d in PISTA:
        e += ["-i", p]; f.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{d},asetpts=PTS-STARTPTS,volume={gan(p, d, db - 5):.1f}dB,afade=t=out:st={max(0, d-.15):.2f}:d=0.15,adelay={int(t*1000)}:all=1[s{n}]"); n += 1
    f += ["[1:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:%s,asplit=2[vz][ll]" % FIN,
          f"[2:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{FIN},volume=-9dB,afade=t=in:d=0.4,afade=t=out:st={FIN-1.1:.2f}:d=1.1[mu]",
          "".join(f"[s{i}]" for i in range(3, n)) + f"amix=inputs={n-3}:normalize=0:duration=longest,apad,atrim=0:{FIN}[fx]", "[mu][fx]amix=inputs=2:normalize=0[fo]",
          "[fo][ll]sidechaincompress=threshold=0.03:ratio=3:attack=15:release=260[fd0];[fd0]asplit=2[fd][solo]", f"[vz][fd]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000,alimiter=limit=0.84:level=false[o]"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", *e, "-filter_complex", ";".join(f), "-map", "0:v", "-map", "[o]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-t", str(FIN), "-movflags", "+faststart", m, "-map", "[solo]", "-t", str(FIN), A + "/audio/_fondo.wav"], check=True, stdin=subprocess.DEVNULL)
    print(m)
if __name__ == "__main__": sfx() if sys.argv[1] == "sfx" else mezcla(*sys.argv[2:4])
