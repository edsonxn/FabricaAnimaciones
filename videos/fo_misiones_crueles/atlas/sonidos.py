# -*- coding: utf-8 -*-
"""SONIDO DE LAS TOMAS 3D de fo_misiones_crueles (28-dic-2026): todo sale de «Fallout - Sound.bsa» de New Vegas (atlas/sonidos/crudo), anclado a las palabras.
    python -X utf8 videos/fo_misiones_crueles/atlas/sonidos.py            prepara atlas/sonidos/at_*.mp3 y escribe atlas/tomas/_sonidos.json
En efectos.py:   PISTAS += json.load(open("atlas/tomas/_sonidos.json"))["PISTAS"]     y copiar atlas/sonidos/at_*.mp3 a sfx/
Niveles: cada mp3 se normaliza a -20 dBFS (RMS de 200 ms más fuerte); `dif` = dB por DEBAJO de la voz que debe quedar en la mezcla."""
import glob, json, os, sys
import numpy as np, librosa, soundfile as sf, subprocess
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
CR = os.path.join(AQ, "sonidos", "crudo"); SR = 48000
# nombre: (archivo, desde, dura, entra, sale)
R = dict(
    viento=("amb_windgust_mellow_02", 0, 6.5, .02, 1.6), viento_b=("amb_canyonwind_02", 0, 6.0, .6, 1.6), brota=("phy_bodyfall_h_01", 0, 1.0, 0, .3), ladra=("npc_dog_bark_03", 0, .9, 0, .15), corre=("npc_dog_barkrun_02", 0, .9, 0, .15), corre_b=("npc_dog_barkrun_04", 0, .9, 0, .15),
    pata_a=("npc_dog_foot_04", 0, .3, 0, .06), pata_b=("npc_dog_foot_05", 0, .3, 0, .06), grave=("amb_windgust_deep_02", 0, 4.6, .8, 1.4), plato=("fx_melee_sledge_metal_03", 0, 1.0, 0, .4),
    **{f"tapa_{i}": (f"phy_bottlecap_0{i}", 0, .45, 0, .1) for i in range(1, 8)}, bolsa=("ui_items_bottlecaps_up_02", 0, 1.1, 0, .2), jadeo=("npc_dog_bark_07", 0, .9, 0, .2), mision=("ui_popup_questnew", 0, 2.2, 0, .5), exp=("ui_popup_experienceup", 0, 1.6, 0, .4),
    caja=("phy_bodyfall_h_01", 0, .9, 0, .3), carton=("drs_cardboardbox_open_01", 0, 1.0, 0, .2), paredes=("drs_cardboardbox_close_01", 0, 1.0, 0, .2), hueso=("fx_melee_sledge_conc_01", 0, 1.0, 0, .3))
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


def eventos(toma=None):
    import tomas as K
    J = lambda n: json.load(open(os.path.join(AQ, "tomas", n), encoding="utf-8")); K.LISTA.update(J("_lista.json")); K.VENTANAS.update(J("_ventanas.json")); Z = []
    for T, L_ in EVT.items():
        if T in K.LISTA and (toma or T) == T: Z += [(max(K.LISTA[T][0] + 1 / 30, t(K)), n, k) for n, t, k in L_]
    VE = [v for L_ in K.VENTANAS.values() for v in L_]                 # lo que cae dentro de un clip real no suena (ahí manda el audio del clip)
    return sorted(z for z in Z if not any(a_ - .1 < z[0] < b_ - .1 for a_, b_, _ in VE))


w = lambda k, p, n=0, d=0: (lambda K: K.W(k, p, n) + d)
f = lambda k, d=0: (lambda K: K.F(k) + d)
EVT = dict(T1=[("viento", lambda K: 1 / 30, 11), ("brota", f("intro_0", .35), 9), ("ladra", w("intro_0", "algo", 0, .1), 8), ("corre", w("intro_0", "viene", 0, .25), 9), ("corre_b", w("intro_1", "lo", 0, -.35), 9)]
    + [("pata_a" if i % 2 else "pata_b", w("intro_0", "y", 0, .08 + .19 * i), 10) for i in range(13)] + [("grave", w("intro_1", "muerte", 0, -.5), 8)]
    + [("bolsa", w("intro_1", "pagar", 0, -.05), 8)] + [(f"tapa_{1 + i % 7}", w("intro_1", "pagar", 0, .26 + .21 * i), 8) for i in range(11)] + [("plato", w("intro_1", "tu", 0, .15), 11), ("jadeo", w("intro_1", "otro", 0, .1), 11)]
    + [("mision", f("intro_2", .85), 8), ("exp", w("intro_2", "experiencia", 0, -.1), 8), ("caja", w("intro_2", "en", 0, -.1), 8), ("carton", w("intro_2", "regalo"), 8), ("paredes", w("intro_2", "regalo", 0, .75), 7), ("hueso", w("intro_2", "calavera", 0, .05), 10), ("viento_b", w("intro_2", "uno"), 12)])


# 30-dic · T2-T6
R.update(rafaga=("amb_windgust_high_02", 0, 3.4, .1, 1.2), rafaga_b=("amb_windgust_mellow_01", 0, 4.0, .1, 1.4), rafaga_c=("amb_windgust_high_04", 0, 3.2, .1, 1.2), rafaga_d=("amb_windgust_mellow_03", 0, 4.2, .1, 1.4), despegue=("repcon_rockets_launching", 0, 8.5, .1, 2.0), cohetito=("amb_repconhq_rocket_lp", 0, 3.0, .3, .9), foso=("amb_roomtone_water_01_lp", 0, 9.0, .8, 1.6),
    llave_a=("npc_idle_repairwall02_screw_01", 0, 1.0, 0, .2), llave_b=("npc_idle_repairwall02_screw_03", 0, 1.0, 0, .2), llave_c=("npc_idle_repairwall02_screw_05", 0, 1.0, 0, .2), chispa=("amb_vault_spark_02", 0, .9, 0, .2), chispa_b=("amb_vault_spark_04", 0, .9, 0, .2), sello=("ui_hacking_passbad", 0, .9, 0, .2), clic=("ui_hacking_charenter_01", 0, .4, 0, .08), clic_b=("ui_hacking_charenter_02", 0, .4, 0, .08), tecla=("ui_hacking_charmultiple_02", 0, .7, 0, .15), tecla_b=("ui_hacking_charmultiple_04", 0, .7, 0, .15),
    contador=("ui_pipboy_radiation_a_01", 0, 1.4, 0, .3), contador_b=("ui_pipboy_radiation_b_02", 0, 1.4, 0, .3), contador_c=("ui_pipboy_radiation_c_01", 0, 1.8, 0, .4), gota=("amb_drippuddle_02", 0, .9, 0, .2), gota_b=("amb_drippuddle_05", 0, .9, 0, .2), santo=("ui_popup_questcomplete", 0, 2.4, 0, .6), luces=("obj_switch_electricalbox_on", 0, 1.0, 0, .25), marca=("ui_popupmapmarkeradded", 0, 1.4, 0, .3),
    seca=("fst_grass_walk_03", 0, .5, 0, .1), seca_b=("fst_grass_walk_07", 0, .5, 0, .1), agua=("amb_cavewatery_lp", 0, 9.5, .6, 1.5), alarma=("qst_klaxon_a_lp", 0, 5.0, .3, 1.5), grillo=("amb_insects_wasteland_cricket_03", 0, 1.6, .05, .3), grillo_b=("amb_insects_wasteland_cricket_08", 0, 1.6, .05, .3), madera=("phy_wood_m_03", 0, .8, 0, .2), saca=("phy_wood_m_01", 0, .8, 0, .2),
    neon=("sfx_electricaltower_lp", 0, 5.0, .4, 1.4), gime=("npc_dog_whimper_01", 0, 1.3, 0, .3), gime_b=("npc_dog_whimper_03", 0, 1.3, 0, .3), grunido=("npc_dog_growl_03", 0, 1.3, 0, .3), ladra_b=("npc_dog_bark_05|npc_dog_bark_04", 0, .9, 0, .15), ladra_c=("npc_dog_bark_01|npc_dog_bark_02", 0, .9, 0, .15), jauria=("npc_dog_barkrun_03|npc_dog_barkrun_01", 0, 1.0, 0, .2), portazo=("drs_woodsinglelightold_01_open", 0, 1.2, 0, .3), apaga=("ui_pipboy_light_off", 0, .5, 0, .1),
    casino=("amb_tops_casinoa_lp", 0, 9.0, .8, 2.0), casino_b=("amb_gomorrah_casinoa_lp", 0, 8.0, .8, 2.0), arrastra=("ambr_metal_scrape_05", 0, 1.6, .05, .4), servo=("amb_securitronvault_servo_02", 0, 1.2, 0, .25), servo_b=("amb_securitronvault_servo_05", 0, 1.2, 0, .25), servo_c=("amb_securitronvault_servo_07", 0, 1.2, 0, .25), alerta=("amb_thestripgate_alarm_02", 0, 2.6, .05, .8), palanca_s=("sfx_slots_insertcoin_02", 0, .9, 0, .2), gana=("sfx_slots_win_small", 0, 2.0, 0, .6),
    rio=("amb_waterlapping_lp", 0, 9.5, .8, 1.8), reja=("sfx_chainlink_os_03", 0, 1.6, .02, .4), reja_b=("sfx_wirefence_os_02", 0, 1.4, .02, .4), pitido=("emtmedicalbeep01", 0, .5, 0, .1), raspa=("ambr_metal_scrape_02", 0, 1.0, .02, .2), raspa_b=("ambr_metal_scrape_09", 0, 1.0, .02, .2), raspa_c=("ambr_metal_scrape_13", 0, 1.0, .02, .2), lona=("sfx_cavastent_os_03", 0, 2.4, .05, .6), lona_b=("sfx_cavastent_os_06", 0, 2.4, .05, .6),
    **{f"paso_{i}": (f"fst_dirt_walk_0{i}", 0, .4, 0, .08) for i in range(1, 7)}, **{f"piso_{i}": (f"fst_metal_sheet_walk_0{i}", 0, .4, 0, .08) for i in range(1, 5)})


def pasos(k, p, n, d, cuantos, cada, db=13, fam="paso", m=6):
    return [(f"{fam}_{1 + i % m}", w(k, p, n, d + cada * i), db) for i in range(cuantos)]


EVT["T2"] = ([("rafaga", lambda K: K.LISTA["T2"][0], 10), ("cohetito", w("p15_0", "vuela", 0, -.1), 9), ("brota", w("p15_1", "centro", 0, -.6), 9), ("foso", w("p15_1", "secta", 0, -.3), 14), ("marca", w("p15_1", "novac", 0, -.1), 11), ("llave_a", w("p15_1", "mecanico"), 10), ("llave_b", w("p15_1", "chris", 0, -.5), 10), ("llave_c", w("p15_1", "chris", 0, .45), 10),
        ("clic", w("p15_1", "porque", 0, .15), 11), ("clic_b", w("p15_1", "tambien"), 11), ("sello", f("p15_2", .05), 9), ("rafaga_b", w("p15_3", "reactor", 0, -.7), 11), ("contador", w("p15_3", "reactor", 0, .1), 10), ("contador_b", w("p15_3", "refugio", 0, -.1), 11), ("gota", w("p15_3", "empezo", 0, .85), 10), ("gota_b", w("p15_3", "pelo", 0, .6), 10), ("contador_c", w("p15_3", "conclusiones", 0, -.2), 12)]
    + pasos("p15_3", "no", 1, -.05, 6, .27) + [("foso", w("p15_4", "cruel", 0, -.1), 14)] + pasos("p15_4", "cruel", 0, .15, 5, .28, 13, "piso", 4)
    + [("marca", w("p15_4", "humano", 0, -.05), 11), ("llave_a", w("p15_4", "necesitan", 0, .1), 10)] + [("luces", w("p15_4", "despegar", 0, -.3 + .3 * i), 11) for i in range(3)] + [("despegue", w("p15_4", "dia", 0, -.05), 7), ("despegue", w("p15_4", "premio", 0, 0), 8), ("santo", w("p15_4", "santo", 0, -.1), 9)])
EVT["T1"] = EVT["T1"] + pasos("intro_2", "secundaria", 0, -.75, 4, .3, 14)      # 31-dic: el mensajero entra caminando
EVT["T3"] = ([("rafaga_c", lambda K: K.LISTA["T3"][0], 10)] + pasos("p14_0", "catorce", 0, 0, 12, .33) + [("brota", w("p14_1", "treinta", 0, -.3), 9)] + [("clic" if i % 2 else "clic_b", w("p14_1", "abajo", 0, .02 + .19 * i), 11) for i in range(9)] + [("viento_b", f("p14_2", -.5), 11), ("grillo", w("p14_2", "republica", 0, -.2), 13), ("grillo_b", w("p14_2", "contratan", 0, .2), 13)]
    + [("seca" if i % 2 else "seca_b", w("p14_2", "mueren", 0, -.12 + .1 * i), 10) for i in range(12)] + [("contador_c", w("p14_2", "sigues", 0, 0), 9), ("contador_b", w("p14_2", "radiacion", 0, .1), 9), ("contador", w("p14_2", "hasta", 0, .1), 9), ("brota", w("p14_2", "ese", 0, -.5), 9)]
    + [("agua", f("p14_3", -.4), 13), ("agua", f("p14_3", 7.6), 13), ("alarma", w("p14_3", "mi", 0, -.1), 14)] + [("tecla" if i % 2 else "tecla_b", w("p14_3", "mi", 0, .55 * i), 11) for i in range(11)] + [("sello", w("p14_3", "ayuda", 0, -.05), 11)]
    + [("lona", f("p14_5", -.4), 11)] + pasos("p14_5", "salvas", 0, 0, 7, .3) + [("lona_b", f("p14_6", -.4), 12)] + pasos("p14_6", "cierto", 0, 0, 9, .31, 11) + [("saca", w("p14_6", "escoges", 0, .1), 9), ("madera", w("p14_6", "verduras", 0, .05), 8), ("mision", w("p14_6", "verduras", 0, .4), 10)])
EVT["T4"] = ([("rafaga", lambda K: K.LISTA["T4"][0], 10), ("brota", f("p13_0", .4), 9), ("neon", w("p13_0", "perro", 0, -.4), 14), ("jadeo", w("p13_1", "rex", 0, -.35), 9)] + pasos("p13_1", "mecanico", 0, -.2, 5, .3) + [("chispa", w("p13_1", "le", 0, 0), 9), ("chispa_b", w("p13_1", "cerebro", 0, 0), 9), ("gime", w("p13_1", "cerebro", 0, .5), 9),
        ("clic", w("p13_1", "otro", 0, 0), 11), ("chispa", w("p13_1", "cerebro", 1, .1), 12), ("clic_b", w("p13_1", "de", 3, 0), 11)] + [("marca", w("p13_2", "donantes", 0, .14 * i), 12) for i in range(3)] + [("rafaga_c", w("p13_2", "violetta", 0, -.6), 12), ("grunido", w("p13_2", "violetta", 0, .3), 8), ("ladra_b", w("p13_2", "violetta", 0, .75), 8), ("rafaga_b", w("p13_2", "lupa", 0, -.9), 12), ("ladra_c", w("p13_2", "madre", 0, 0), 8), ("gime_b", w("p13_2", "madre", 0, .8), 11), ("rafaga_c", w("p13_2", "rey", 0, -.9), 12), ("jadeo", w("p13_2", "gibson", 0, .4), 9)]
    + [("viento_b", w("p13_2", "al", 0, -.05), 12), ("ladra", w("p13_2", "venden", 0, 0), 10), ("gime", w("p13_3", "mayor", 0, -.05), 9), ("jauria", w("p13_3", "otros", 0, -.4), 8), ("ladra_b", w("p13_3", "otros", 0, .5), 9), ("ladra_c", w("p13_3", "perros", 0, .5), 9)] + [("pata_a" if i % 2 else "pata_b", w("p13_3", "otros", 0, -.4 + .11 * i), 11) for i in range(16)]
    + [("viento_b", w("p13_4", "precio", 0, -.1), 12)] + [("pata_a" if i % 2 else "pata_b", w("p13_4", "perfecto", 0, -.05 + .16 * i), 10) for i in range(5)] + [("gime_b", w("p13_4", "perfecto", 0, .8), 9), ("neon", f("p13_5", -.3), 14), ("portazo", f("p13_5", -.05), 10)] + [("pata_a" if i % 2 else "pata_b", w("p13_5", "cura", 0, .1 * i), 11) for i in range(9)] + [("ladra", w("p13_5", "y", 0, .05), 8), ("jadeo", w("p13_5", "temido", 0, .2), 9)]
    + [("grave", f("p13_6", -.4), 9), ("plato", w("p13_6", "rey", 0, -.05), 10), ("grillo", w("p13_6", "dueno", 0, -.2), 12)] + pasos("p13_6", "dueno", 0, 0, 7, .36, 14) + [("grillo_b", w("p13_6", "tambien", 0, .2), 12), ("apaga", w("p13_6", "mejor", 0, .08), 8), ("viento_b", w("p13_6", "mejor", 0, .1), 11)])
EVT["T5"] = ([("rafaga_d", lambda K: K.LISTA["T5"][0], 10), ("brota", f("p12_0", .3), 9), ("casino", f("p12_0", 1.0), 14), ("neon", w("p12_1", "strip", 0, -.2), 15), ("marca", w("p12_1", "walter", 0, -.05), 12), ("marca", w("p12_1", "ethel", 0, -.05), 12), ("caja", w("p12_1", "magnate", 0, -.35), 10), ("arrastra", w("p12_1", "quito", 0, 0), 8), ("saca", w("p12_1", "rancho", 0, .25), 9), ("rafaga", w("p12_1", "vinieron", 0, -.1), 12)] + pasos("p12_1", "vinieron", 0, .1, 9, .32)
    + [("casino_b", f("p12_3", -.4), 15)] + pasos("p12_3", "tu", 0, -.2, 4, .3) + [("madera", w("p12_3", "walter", 0, 0), 10), ("neon", w("p12_3", "pone", 0, -.1), 13), ("clic", w("p12_3", "su", 0, 0), 11), ("clic_b", w("p12_3", "su", 1, 0), 11), ("gana", w("p12_3", "yo", 0, .05), 9), ("palanca_s", w("p12_3", "yo", 0, -.1), 9)]
    + [("servo", f("p12_5", -.2), 9), ("servo_b", w("p12_5", "forma", 0, .6), 9), ("casino", w("p12_5", "y", 1, .1), 15), ("alerta", w("p12_5", "seguridad", 0, -.15), 10), ("servo_c", w("p12_5", "seguridad", 0, 0), 9), ("servo", w("p12_5", "seguridad", 0, .4), 10), ("tecla", w("p12_5", "acusado", 0, -.1), 10), ("tecla_b", w("p12_5", "persona", 0, -.1), 10), ("sello", w("p12_5", "persona", 0, .35), 10)]
    + pasos("p12_6", "lo", 0, .1, 13, .37, 13) + [("viento_b", f("p12_6", -.1), 12)] + [(f"tapa_{1 + i % 7}", w("p12_6", "paquete", 0, .14 + .105 * i), 9) for i in range(16)])
EVT["T6"] = ([("rafaga_b", lambda K: K.LISTA["T6"][0], 10), ("rio", f("p9_0", .5), 13), ("lona", w("p9_0", "left", 0, -.1), 11), ("rafaga_c", w("p9_1", "legion", 0, -.2), 12)] + pasos("p9_1", "legion", 0, 0, 12, .3, 12) + pasos("p9_1", "salio", 0, -.05, 9, .2, 10) + [("rafaga_d", w("p9_1", "pide", 0, 0), 11), ("brota", w("p9_2", "encuentras", 0, .1), 8), ("rio", w("p9_2", "rio", 0, 0), 12), ("reja", w("p9_2", "jaula", 0, -.1), 9)]
    + [("pitido", w("p9_2", "collares", 0, .1 + .8 * i), 12) for i in range(10)] + pasos("p9_2", "explosivos", 0, 0, 6, .3, 12) + [("reja_b", w("p9_2", "dice", 0, .3), 10), ("raspa", w("p9_2", "quita", 0, 0), 8), ("raspa_b", w("p9_2", "quita", 0, .18), 8), ("raspa_c", w("p9_2", "quita", 0, .36), 8)]
    + [("rafaga_c", f("p9_4", -.3), 11), ("lona_b", w("p9_4", "legion", 0, -.1), 11)] + pasos("p9_4", "ya", 0, 0, 7, .2, 11) + [("grave", w("p9_4", "de", 0, -.2), 7)] + pasos("p9_4", "de", 0, -.2, 4, .19, 10) + [("lona", f("p9_5", 0), 11)] + pasos("p9_5", "regresas", 0, .1, 4, .32) + [("grave", f("p9_6", -.05), 7), ("viento_b", f("p9_6", .1), 11)])


MARGEN = {}      # dB por debajo de la voz MIENTRAS hay palabra (los demás: 9)


_TL = os.path.join(os.path.dirname(AQ), "timeline.json"); _TL = _TL if os.path.exists(_TL) else os.path.join(AQ, "_tl_prov.json")
_FR = [f for e in json.load(open(_TL, encoding="utf-8"))["escenas"] for f in e["frases"]]
PALABRAS = [(w["s"], w["e"]) for f in _FR for w in f["words"]]


def voz_real(hasta=520):
    """la narración de la mezcla (timeline + voz/final, o la candidata mientras no haya final) a -16 LUFS."""
    import pyloudnorm as pyln
    V = os.path.dirname(AQ); v = np.zeros(int((hasta + 20) * SR))
    for f in _FR:
        if f["t0"] < hasta:
            q = [x for x in [os.path.join(V, "voz", "final", f["key"] + ".wav")] + sorted(glob.glob(os.path.join(V, "voz", "cands", f["key"] + "*.wav"))) if os.path.exists(x)]
            if not q: print("sin voz", f["key"]); continue
            x, sr = librosa.load(q[0], sr=SR); i = int(f["t0"] * SR); v[i:i + len(x)] += x[:len(v) - i]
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
    INI = list(json.load(open(os.path.join(AQ, "tomas", "_lista.json"), encoding="utf-8")).values())             # el que abre la toma entra en su 1/30, sin correrlo a su pico
    voz = voz_real(); P = []; SO = os.path.join(AQ, "sonidos")
    for f in glob.glob(os.path.join(SO, "at_[0-9][0-9]_*.mp3")): os.remove(f)
    for k, (t, n, dif) in enumerate(e for e in eventos() if e[1] in D):
        x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(SO, f"at_{n}.mp3"), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).reshape(-1, 2).T.astype(float)
        vol = round(min(.95 / D[n]["max"], 10 ** ((VOZ - dif + 20 - fx) / 20)), 3); en = round(max(1 / 30, t - D[n]["pico"]), 3); en = next((round(g0 + 1 / 30, 3) for g0, _ in INI if abs(t - g0) < .05), en); no = f"at_{k:02d}_{n}"
        x = agacha(x, en, voz, max(0, MARGEN.get("at_" + n, 9) - duck), vol * 10 ** (fx / 20))
        w = os.path.join(SO, no + ".wav"); sf.write(w, x.T, SR); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-b:a", "192k", w[:-3] + "mp3"], check=True); os.remove(w); P.append(dict(sfx=no, en=en, vol=vol))
    json.dump(dict(PISTAS=P, _nota="segundos absolutos; copiar atlas/sonidos/at_NN_*.mp3 a sfx/; ya van agachados contra la voz real"), open(os.path.join(AQ, "tomas", "_sonidos.json"), "w", encoding="utf-8"), indent=1)
    if P: print(len(P), "sonidos; duck de la mezcla", duck, "vol", min(p["vol"] for p in P), "-", max(p["vol"] for p in P))
    import tomas as K
    for T, (g0, g1) in K.LISTA.items():                                                       # contrato de entrega: [segundo LOCAL, ruta, vol]
        L_ = [[round(max(p["en"] - g0, 1 / 30), 3), f"atlas/sonidos/{p['sfx']}.mp3", p["vol"]] for p in P if g0 - .5 <= p["en"] < g1]
        json.dump(L_, open(os.path.join(AQ, "tomas", f"{T}_sfx.json"), "w", encoding="utf-8"), indent=1); print(T, len(L_), "sonidos; el primero en", L_[0][0] if L_ else None)
