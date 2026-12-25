# -*- coding: utf-8 -*-
"""SONIDO DE LAS TOMAS 3D de fo_secretos_15 (24-dic-2026): todo sale de «Fallout - Sound.bsa» de New Vegas (atlas/sonidos/crudo), anclado a las palabras.
    python -X utf8 videos/fo_secretos_15/atlas/sonidos.py            prepara atlas/sonidos/at_*.mp3 y escribe atlas/tomas/_sonidos.json
En efectos.py:   PISTAS += json.load(open("atlas/tomas/_sonidos.json"))["PISTAS"]     y copiar atlas/sonidos/at_*.mp3 a sfx/
Niveles: cada mp3 se normaliza a -20 dBFS (RMS de 200 ms más fuerte); `dif` = dB por DEBAJO de la voz que debe quedar en la mezcla."""
import glob, json, os, sys
import numpy as np, librosa, soundfile as sf, subprocess
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
CR = os.path.join(AQ, "sonidos", "crudo"); SR = 48000
# nombre: (archivo, desde, dura, entra, sale)
R = dict(
    billetes=("ui_items_bottlecaps_up_02", 0, 1.2, 0, .2), luz_off=("ui_pipboy_light_off", 0, .8, 0, .1), tabla_1=("sfx_woodplankcreakbang_os_01", 0, 1.4, 0, .3), tabla_2=("sfx_woodplankcreakbang_os_03", 0, 1.4, 0, .3),
    torreta=("obj_turretgenerator_disable", 0, 2.2, 0, .8), menu=("ui_pipboy_mode", 0, .8, 0, .1), marca=("ui_pipboy_select", 0, .6, 0, .1), laser=("fx_laser_beam_01", 0, 1.0, 0, .3), cae=("phy_bodyfall_h_01", 0, 1.2, 0, .3),
    rifle_1=("wpn_varmintriflefire2d_01", 0, 1.6, 0, .6), rifle_2=("wpn_varmintriflefire2d_02", 0, 1.6, 0, .6), flama=("wpn_flamer_fire_2d_lpm", 0, 1.4, .1, .45), metal=("sfx_metalcreak_os_2", 0, 2.9, 0, .7),
    jeringa=("npc_human_using_stimpak", 0, 1.2, 0, .2), cazadores=("npc_cazadore_wingflap_fwd01|npc_cazadore_wingflap_back01", 0, 1.2, 0, .3), pala=("npc_moelrat_digidle_01", 0, 1.1, 0, .3),
    estatica=("sfx_radiostaticsoft_lp", 0, 4.5, .4, 1.2), botellas=("npc_idle_bartend_bottles_03", 0, 1.2, 0, .3), viento=("amb_canyonwind_02", 0, 8.5, 1.2, 2.0),
    forastero=("mus_mysteriousstranger_a_01", 0, 5.4, 0, 1.0), magnum=("wpn_44revolv_fire_2d_02", 0, 2.4, 0, .9), vats=("ui_vats_enter", 0, 1.6, 0, .3), vats_sel=("ui_vats_selecttargetpart|ui_vats_selecttarget", 0, .8, 0, .1),
    tumba=("sfx_grave_os_02", 0, 9.5, .6, 1.6), ficha=("fol_gmble_chiponfelt_02", 0, .36, 0, .05), despegue=("repcon_rockets_launching", 0, 6.5, .1, 1.6), paneles=("helios_panels_tilting_up", 0, 1.1, 0, .2),
    turbina=("helios_turbineloop", 0, 3.4, .5, 1.0), bomba=("fx_explosion_nuke_small_2d", 0, 5.8, 0, 2.0))


def prepara():
    todos = {os.path.splitext(os.path.basename(f))[0]: f for f in glob.glob(CR + "/**/*.*", recursive=True)}
    D = {}
    for n, (f, a, du, en, sa) in R.items():
        f = next((x for x in f.split("|") if x in todos), None)
        if not f:
            print("FALTA", n); continue
        x, _ = librosa.load(todos[f], sr=SR, mono=False, offset=a, duration=du); x = np.atleast_2d(x); x = np.vstack([x, x]) if x.shape[0] == 1 else x[:2]; N = x.shape[1]
        for t, inv in ((en, 0), (sa, 1)):
            k = min(N, int(t * SR))
            if k:
                r = np.linspace(0, 1, k); x[:, :k] *= r if not inv else 1
                if inv: x[:, -k:] *= r[::-1]
        w = int(.2 * SR); e = np.sqrt(np.convolve((x ** 2).mean(0), np.ones(w) / w, "same")); x = x * 10 ** (-20 / 20) / max(e.max(), 1e-6); pk = np.abs(x).max()
        if pk > .5: x = np.tanh(x / .5) * .5
        i = int(np.argmax(np.abs(x).max(0) > .5 * np.abs(x).max())) / SR
        t = os.path.join(AQ, "sonidos", f"at_{n}.wav"); sf.write(t, x.T, SR); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", t, "-b:a", "192k", t[:-3] + "mp3"], check=True); os.remove(t)
        D[n] = dict(pico=round(i, 3), dura=round(N / SR, 2), max=float(np.abs(x).max()))
    return D


def eventos():
    import tomas as K
    W, F, E = K.W, K.F, K.E
    a, b, c = "p15_1", "p15_2", "p15_3"; Z = []
    s = lambda t, n, dif=9: Z.append((t, n, dif))
    s(W(a, "robo"), "billetes"); s(W(a, "herencia") + .2, "luz_off"); s(W(b, "tapiar") + .16, "tabla_1"); s(W(b, "tapiar") + .72, "tabla_2"); s(W(b, "torretas") + .3, "torreta", 10); s(W(b, "gen"), "menu", 11)
    for q in ("ojos", "masones", "carpinteros", "extraterrestres", "flamencos"): s(W(c, q) - .02, "marca", 11)
    s(W(c, "extraterrestres") + .42, "laser", 10); s(W(c, "extraterrestres") + 1.0, "cae", 9)
    a, b, d = "p14_2", "p14_3", "p14_4"
    for i in (0, 1, 3): s(W(a, "bitter") + .1 + .17 * i, ("rifle_1", "rifle_2")[i % 2], 9)
    s(W(b, "demonios") + .6, "flama", 9); s(W(b, "doblo") + .1, "metal", 7); s(W(b, "dejo") + .45, "jeringa", 9); s(W(d, "pala") + .05, "pala", 8); s(W(d, "cazadores") - .2, "cazadores", 8); s(W(d, "cazadores") + .6, "cazadores", 9)
    s(W(d, "tumba") + .15, "pala", 9)
    a, b = "p13_1", "p13_2"; s(W(a, "lleno"), "estatica", 10); s(W(a, "adentro") - .1, "metal", 9); s(W(a, "botellas"), "botellas", 9); s(W(b, "ido"), "viento", 10); s(W(b, "termine") + .35, "luz_off", 7)
    a, b, d, f_ = "p12_1", "p12_2", "p12_3", "p12_4"; s(W(a, "lago") - .3, "viento", 12); s(W(b, "misterioso") - .1, "forastero", 10); s(W(d, "vida"), "magnum", 8); s(W(d, "vida") + .75, "cae", 9); s(W(f_, "v.a.t.s") - .1, "vats", 8); s(W(f_, "v.a.t.s") + .3, "vats_sel", 9)
    s(W(f_, "matara") + .14, "magnum", 7); s(K.WE(f_, "ti") + .05, "magnum", 6)
    a, b, d, f_ = "p11_1", "p11_2", "p11_3", "p11_4"; s(W(a, "molino"), "metal", 11); s(W(a, "saqueas"), "billetes", 9); s(W(b, "chip") - .05, "ficha", 5); s(W(b, "toco") - .1, "ficha", 5); s(W(d, "campamento") - .1, "menu", 9)
    s(W(f_, "acercas") + .1, "tumba", 5); s(W(f_, "cortaron"), "luz_off", 7)
    a, b, d = "p10_3", "p10_4", "p10_5"; s(W(a, "cubrir") - .5, "viento", 9)
    for i in range(3): s(W(a, "fantasmas") + .35 + .72 * i, ("rifle_1", "rifle_2")[i % 2], 9)
    s(W(a, "luces") - .1, "paneles", 8); s(W(a, "helios") - .3, "turbina", 11); s(W(b, "cohete") - .1, "despegue", 8); s(W(b, "hoover") - .15, "bomba", 6)
    return sorted(Z)


MARGEN = {"at_magnum": 6, "at_bomba": 6, "at_ficha": 6, "at_tumba": 7, "at_forastero": 8}      # dB por debajo de la voz MIENTRAS hay palabra (los demás: 9)


PALABRAS = [(w["s"], w["e"]) for e in json.load(open(os.path.join(os.path.dirname(AQ), "timeline.json"), encoding="utf-8"))["escenas"] for f in e["frases"] for w in f["words"]]


def voz_real(hasta=440):
    """la narración de la mezcla (timeline.json + voz/final a -16 LUFS)."""
    import pyloudnorm as pyln
    V = os.path.dirname(AQ); TL = json.load(open(os.path.join(V, "timeline.json"), encoding="utf-8")); v = np.zeros(int((hasta + 20) * SR))
    for e in TL["escenas"]:
        for f in e["frases"]:
            if f["t0"] < hasta:
                x, sr = sf.read(os.path.join(V, "voz", "final", f["key"] + ".wav")); x = x if x.ndim == 1 else x.mean(1); i = int(f["t0"] * SR); v[i:i + len(x)] += x[:len(v) - i]
    return v * 10 ** ((-16 - pyln.Meter(SR).integrated_loudness(v)) / 20)


def agacha(x, en, voz, margen, ganancia):
    """el sonido suena entero en los huecos y se agacha a `margen` dB por debajo de la palabra que pisa (banda del habla 300-4000 Hz)."""
    from scipy.signal import butter, sosfiltfilt
    from scipy.ndimage import uniform_filter1d, minimum_filter1d
    sos = butter(3, [300, 4000], "bandpass", fs=SR, output="sos"); n = x.shape[1]; i = int(en * SR)
    env = lambda y: np.sqrt(uniform_filter1d(y ** 2, int(.09 * SR)) + 1e-12)
    ev = env(sosfiltfilt(sos, voz[i:i + n])); ex = env(sosfiltfilt(sos, x.mean(0))) * ganancia
    vb = sosfiltfilt(sos, voz[i:i + n]); hay = ev > 10 ** (-36 / 20)
    for s, e in PALABRAS:                                                 # toda palabra cuenta, también las que se dicen bajito
        a, b = max(0, int((s - en) * SR)), min(n, int((e - en) * SR))
        if b - a > .03 * SR: ev[a:b] = np.maximum(ev[a:b], .7 * max(np.sqrt((vb[a:b] ** 2).mean()), 10 ** (-40 / 20))); hay[a:b] = True
    g = np.where(hay, np.minimum(1, ev * 10 ** (-margen / 20) / ex), 1.0)
    g = minimum_filter1d(g, int(.05 * SR)); g = uniform_filter1d(g, int(.04 * SR))
    return x * np.maximum(g, .03)


if __name__ == "__main__":
    D = prepara(); sys.path.insert(0, os.path.dirname(AQ)); import guion as G
    M = getattr(G, "MEZCLA", {}); duck = (M.get("fx_bajo_voz") or (0, 0))[0]; fx = M.get("fx", -6.0); VOZ = -13.5                 # voz a -16 LUFS: su 200 ms fuerte ~ -13,5 dBFS
    voz = voz_real(); P = []; SO = os.path.join(AQ, "sonidos")
    for f in glob.glob(os.path.join(SO, "at_[0-9][0-9]_*.mp3")): os.remove(f)
    for k, (t, n, dif) in enumerate(e for e in eventos() if e[1] in D):
        x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(SO, f"at_{n}.mp3"), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).T.astype(float)
        vol = round(min(.95 / D[n]["max"], 10 ** ((VOZ - dif + 20 - fx) / 20)), 3); en = round(t - D[n]["pico"], 3); no = f"at_{k:02d}_{n}"
        x = agacha(x, en, voz, max(0, MARGEN.get("at_" + n, 9) - duck), vol * 10 ** (fx / 20))
        w = os.path.join(SO, no + ".wav"); sf.write(w, x.T, SR); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-b:a", "192k", w[:-3] + "mp3"], check=True); os.remove(w); P.append(dict(sfx=no, en=en, vol=vol))
    json.dump(dict(PISTAS=P, _nota="segundos absolutos; copiar atlas/sonidos/at_NN_*.mp3 a sfx/; ya van agachados contra la voz real"), open(os.path.join(AQ, "tomas", "_sonidos.json"), "w", encoding="utf-8"), indent=1)
    print(len(P), "sonidos; duck de la mezcla", duck, "vol", min(p["vol"] for p in P), "-", max(p["vol"] for p in P))
