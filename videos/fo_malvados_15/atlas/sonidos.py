# -*- coding: utf-8 -*-
"""SONIDO DE LAS TOMAS 3D de fo_malvados_15 (28-dic-2026): todo sale de «Fallout - Sound.bsa» de New Vegas (atlas/sonidos/crudo), anclado a las palabras.
    python -X utf8 videos/fo_malvados_15/atlas/sonidos.py            prepara atlas/sonidos/at_*.mp3 y escribe atlas/tomas/_sonidos.json
En efectos.py:   PISTAS += json.load(open("atlas/tomas/_sonidos.json"))["PISTAS"]     y copiar atlas/sonidos/at_*.mp3 a sfx/
Niveles: cada mp3 se normaliza a -20 dBFS (RMS de 200 ms más fuerte); `dif` = dB por DEBAJO de la voz que debe quedar en la mezcla."""
import glob, json, os, sys
import numpy as np, librosa, soundfile as sf, subprocess
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
CR = os.path.join(AQ, "sonidos", "crudo"); SR = 48000
# nombre: (archivo, desde, dura, entra, sale)
R = dict(
    grillos=("sfx_crickets_lp", 0, 7.0, 1.2, 1.8), puerta=("drs_metalheavysingle_01_open", 0, 1.8, 0, .4), caja=("drs_safe_open", 0, 1.8, 0, .3), chapas=("ui_items_bottlecaps_up_01", 0, 1.2, 0, .2), papel=("npc_human_testpaper_dropoff_01", 0, .9, 0, .15),
    marca=("ui_pipboy_select", 0, .6, 0, .1), menu=("ui_pipboy_mode", 0, .8, 0, .1), sniper=("wpn_sniperrifle_mod_fire_2d_01", 0, 1.8, 0, .7), cae=("phy_bodyfall_h_01", 0, 1.2, 0, .3), ropa=("ui_items_clothing_up_01", 0, .8, 0, .15),
    laser_1=("wpn_laserrifle_fire_2d_01", 0, 1.2, 0, .3), plasma_1=("wpn_plasmarifle_fire_2d_01", 0, 1.3, 0, .3), ceniza=("fx_disintegration_01", 0, 2.2, 0, .6), fuego=("fx_fire_medium_01_lp", 0, 3.4, .3, 1.2), brahman=("npc_brahmin_attack_01", 0, 1.6, 0, .4),
    antena=("sfx_radiotower_os_01", 0, 2.4, .05, .6), estatica=("sfx_radiostaticsoft_lp", 0, 4.6, .2, .8), luz_on=("sfx_breakerflip_os_01", 0, 1.0, 0, .3), tren=("amb_thestrip_monorail_01", 0, 6.5, .5, 1.4), bip=("sfx_loaderbeep_os_02|sfx_loaderbeep_os_03", 0, .5, 0, .1),
    baul=("drs_footlockermetal_open", 0, 1.3, 0, .3), pieza=("npc_human_testpaper_dropoff_02", 0, .6, 0, .1), neon=("sfx_neonbuzz_01_lp", 0, 4.5, .5, 1.2), moneda=("sfx_slots_insertcoin_01", 0, .8, 0, .15), moneda_b=("sfx_slots_insertcoin_03", 0, .8, 0, .15),
    apaga=("ui_pipboy_light_off", 0, .8, 0, .1), lejos_1=("fx_nellis_distant_explo_01", 0, 2.6, 0, .9), lejos_2=("fx_nellis_distant_explo_03", 0, 2.6, 0, .9), gas=("sfx_steamburst_os_01", 0, 3.4, .1, 1.2), vapor=("amb_steamdraft_lp", 0, 5.0, .8, 1.6),
    tos_f=("amb_ul_femalecough_01", 0, 1.6, 0, .3), tos_m=("amb_ul_malecough_01", 0, 1.6, 0, .3), revolver=("wpn_fire_357revolver_2d_01", 0, 1.6, 0, .6), amartilla=("wpn_357revolver_cock", 0, .7, 0, .1),
    marcha=("amb_thefort_marching_01", 0, 5.2, .3, 1.2), marcha_b=("amb_thefort_marching_03", 0, 5.2, .3, 1.4), espada=("fx_melee_sledge_conc_01", 0, 1.2, 0, .3), corte=("fx_swing_large_01", 0, .8, 0, .15), golpe=("phy_bodyfall_h_01", 0, .7, 0, .2),
    casco=("fx_melee_sledge_metal_03", 0, 1.4, 0, .5), viento=("amb_canyonwind_02", 0, 7.5, 1.2, 2.0), apagon=("fx_swing_medium_01", 0, .7, 0, .1))
D_BSA = "C:/Program Files (x86)/Steam/steamapps/common/Fallout New Vegas/Data/Fallout - Sound.bsa"


def extrae():
    """los .wav/.ogg que faltan salen del .bsa del juego a atlas/sonidos/crudo_m (carpeta propia; sonidos/crudo son enlaces de otro video)."""
    sys.path.insert(0, "C:/FabricaAnimaciones/nucleo/atlas3d/bethesda"); import bsa
    b = bsa.abrir([D_BSA])[0]; L = {}
    for x in b.lista():
        x = str(x).lower().replace("\\", "/")
        if "/voice/" not in x: L.setdefault(os.path.splitext(os.path.basename(x))[0], x)
    for n, (f, *_) in R.items():
        for q in f.split("|"):
            if q in L: b.saca(L[q], os.path.join(AQ, "sonidos", "crudo_m")); break
        else: print("NO ESTÁ EN EL JUEGO", n, f)


def prepara():
    todos = {os.path.splitext(os.path.basename(f))[0]: f for f in glob.glob(os.path.join(AQ, "sonidos", "crudo_m") + "/**/*.*", recursive=True)}
    D = {}
    for n, (f, a, du, en, sa) in R.items():
        f = next((x for x in f.split("|") if x in todos), None)
        if not f:
            print("FALTA", n); continue
        x, _ = librosa.load(todos[f], sr=SR, mono=False, offset=a, duration=du); x = np.atleast_2d(x); x = np.vstack([x, x]) if x.shape[0] == 1 else x[:2]; x = np.tile(x, (1, int(np.ceil(du * SR / x.shape[1]))))[:, :int(du * SR)] if "_lp" in f or "steamdraft" in f else x; N = x.shape[1]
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
    W, F, E = K.W, K.F, K.E; Z = []; s = lambda t, n, dif=9: Z.append((t, n, dif)); H = json.load(open(os.path.join(AQ, "tomas", "_hud.json"), encoding="utf-8"))
    # T1 · Novac
    z, a, b, d, e_, f_ = (f"p15_{i}" for i in range(6))
    for h in H["T1"]:
        if h.get("tipo") == "recibo":
            for q in h.get("filas", []):
                if q[0] > h["t0"]: s(q[0], "marca", 9)
    for n, t, k in T1_: s(t(K), n, k)
    for T in ("T2", "T3", "T4", "T5"):
        for n, t, k in EVT[T]: s(t(K), n, k)
        for h in H[T]:
            if h.get("tipo") == "sella": s(h["t0"] + .06, "casco" if T == "T5" else "luz_on", 10)
            if h.get("tipo") == "dialogo": s(h["t_elige"], "menu", 9)
            if h.get("tipo") == "cuenta_quince":
                for i, t in enumerate(h["marcas"]):
                    if i % 3 == 0: s(t, "corte" if i % 2 else "golpe", 10)
            if h.get("tipo") == "nomina":
                for i, t in enumerate(h["marcas"]): s(t, "moneda_b" if i % 2 else "moneda", 9)
            if h.get("tipo") == "cuenta_gas":
                for q in h["filas"]: s(q[0], "marca", 10)
    VE = [v for L_ in K.VENTANAS.values() for v in L_]                 # lo que cae dentro de un clip real no suena (ahí manda el audio del clip)
    return sorted(z for z in Z if not any(a_ - .1 < z[0] < b_ - .1 for a_, b_, _ in VE))


w = lambda k, p, n=0, d=0: (lambda K: K.W(k, p, n) + d)
f = lambda k, d=0: (lambda K: K.F(k) + d)
T1_ = [("caja", w("p15_3", "recibo", 0, -.1), 8), ("papel", w("p15_3", "recibo", 0, .15), 10), ("chapas", w("p15_3", "sabe", 0, .45), 9), ("chapas", w("p15_3", "clausula", 0, .45), 9), ("chapas", w("p15_3", "otras", 0, .35), 9), ("papel", f("p15_5", .1), 10), ("grillos", f("p15_1", .2), 13), ("puerta", f("p15_2", -.1), 9), ("grillos", f("p15_4", .4), 14), ("ropa", w("p15_4", "boina", 0, .1), 10), ("sniper", w("p15_4", "resto", 0, .16), 6), ("cae", w("p15_4", "resto", 0, .95), 9)]
EVT = dict(
    T2=[("viento", f("p14_1", .2), 13), ("brahman", f("p14_1", .5), 12)]
       + [x for k, (p, arma) in enumerate((("cassidy", "laser_1"), ("griffin", "plasma_1"), ("durable", "laser_1"))) for x in ((arma, w("p14_2", p, 0, 0), 7), (arma, w("p14_2", p, 0, .2), 9), ("fuego", w("p14_2", p, 0, .35), 10))] + [("plasma_1", w("p14_2", "durable", 0, .1), 9)]
       + [x for p, d_, arma in (("hombres", -.15, "laser_1"), ("hombres", .55, "plasma_1"), ("tres", -.1, "laser_1")) for x in ((arma, w("p14_2", p, 0, d_ - .02), 7), ("ceniza", w("p14_2", p, 0, d_ + .1), 8))]
       + [("chapas", w("p14_4", "nombre", 0, .1), 9)] + [("golpe", w("p14_6", p, 0, -.05), 9) for p in ("reducir", "competencia", "montoncitos")],
    T3=[("antena", w("p13_1", "espia", 0, .3), 10), ("luz_on", w("p13_3", "prende"), 7), ("estatica", w("p13_3", "prende", 0, .35), 11), ("tren", f("p13_4", -.1), 10)]
       + [("bip", w("p13_4", "bomba", 0, .02 + .55 * i), 9) for i in range(4)] + [("baul", w("p13_4", "piezas", 0, -.12), 8), ("cae", w("p13_4", "muerto", 0, .88), 9)] + [("pieza", w("p13_4", "piezas", 0, .45 + .32 * i), 10) for i in range(3)],
    T4=[("neon", f("p12_0", .4), 12), ("antena", w("p12_1", "gomorra", 0, -.6), 11), ("lejos_1", w("p12_2", "batalla"), 8), ("lejos_2", w("p12_2", "presa", 0, .2), 9)] + [("apaga", w("p12_2", "gente", 0, -.05 + .55 * i), 7) for i in range(3)]
       + [("gas", w("p12_3", "gas", 0, -.1), 8), ("vapor", w("p12_3", "gas", 0, .5), 11), ("tos_m", w("p12_3", "cloro", 0, .5), 9), ("tos_f", w("p12_3", "cloro", 0, 1.0), 9), ("cae", w("p12_3", "cloro", 0, 1.8), 10),
          ("amartilla", w("p12_5", "eran", 0, -.3), 8), ("revolver", w("p12_5", "bien", 0, .28), 6), ("revolver", w("p12_5", "bien", 0, .37), 8)],
    T5=[("cae", w("p11_2", "quince", 0, .45), 9), ("cae", w("p11_2", "quince", 0, .95), 9), ("viento", f("p11_0", .3), 13), ("espada", w("p11_1", "espada", 0, .17), 7), ("marcha", w("p11_2", "legion", 0, -.2), 10), ("ropa", w("p11_2", "rindio"), 10), ("casco", w("p11_3", "acepto", 0, .02), 7), ("marcha", f("p11_4", -.1), 13),
        ("ropa", w("p11_4", "muere", 0, .3), 9), ("marcha_b", w("p11_5", "explicas"), 11), ("viento", w("p11_5", "monstruo", 0, -.4), 13), ("marcha", w("p11_5", "retira", 0, -.2), 9)])


MARGEN = {"at_sniper": 6, "at_revolver": 6, "at_espada": 7, "at_casco": 7, "at_ceniza": 7, "at_luz_on": 7}      # dB por debajo de la voz MIENTRAS hay palabra (los demás: 9)


_TL = os.path.join(os.path.dirname(AQ), "timeline.json")
PALABRAS = [] if not os.path.exists(_TL) else [(w["s"], w["e"]) for e in json.load(open(_TL, encoding="utf-8"))["escenas"] for f in e["frases"] for w in f["words"]]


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
    extrae(); D = prepara(); sys.path.insert(0, os.path.dirname(AQ)); import guion as G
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
