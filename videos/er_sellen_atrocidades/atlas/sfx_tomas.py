# -*- coding: utf-8 -*-
"""SFX de las tomas Atlas de er_sellen_atrocidades (24-dic-2026; mecanismo de er_zampaheces) → render/<toma>_sfx.json = [[s LOCAL de la toma, ruta, vol]].

Van DEBAJO del narrador (vol .2-.4) y solo en los momentos ★ (lo que se mueve en pantalla). Fuente: C:/FabricaPesados/sfx_biblioteca
(piedra, cadenas, pergamino, magia…); ninguna pieza sonó en las tomas de otro video de Runa (comprobado contra videos/er_*/atlas/render/*_sfx.json).
Cada pieza UNA vez en todo el Atlas (§R58 también en el oído).
    PYTHONUTF8=1 python videos/er_sellen_atrocidades/atlas/sfx_tomas.py
"""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import tomas as T  # noqa: E402

B = r"C:\FabricaPesados\sfx_biblioteca"
S = lambda n: os.path.join(B, f"{n}.mp3")  # noqa: E731
N, H, K, Z = "wow_tres_noches__", "historia_aztecas__", "tes_misiones_nunca__", "ramses_ii__"

# toma → (g0, [(t global, S("pieza"), vol), …]); cada pieza UNA vez
PLAN = {
    "T1_cabeza": (T.T1_G0, [
        (T.tNom_1 + .45, S(N + "lapida"), .34),                 # los cristales revientan el suelo
        (T.tRec_1 - .1, S(N + "sanacion"), .24),                # se levanta la cabeza
        (T.tDano_1 - .4, S(H + "crece_1"), .24), (T.tDano_1 + .3, S(H + "crece_2"), .26),   # la escalera del daño
        (T.tPus_1 + .05, S(H + "impacto_1"), .36),              # se la pone
        (T.tReg_1, S(N + "coro"), .22),                         # las doce estrellas
        (T.tAlg_1 - .3, S(N + "templo"), .24),                  # la sombra
        (T.tDon_1 - .15, S(H + "tambor_1"), .34)]),             # la baliza
    "T2_paradas": (T.T2_G0, [
        (T.tCin_2, S(N + "hundir"), .32),                       # los cinco bustos
        (T.tAdv_2, S(N + "vela"), .26),
        (T.tEli_2, S(H + "brillo_1"), .28), (T.tApa_2, S(H + "brillo_2"), .28),             # la señal dorada
        (T.tCul_2, S(N + "apagar"), .26)]),
    "T3_sotano": (T.T3_G0, [
        (T.tAba_3 - .3, S(Z + "piedra_arrastre_2"), .34),       # se levanta la tapa
        (T.tCab_3 + .22, S("tes_armas_poderosas__golpe_metal"), .32),
        (T.tPue_3 - .1, S(N + "caja"), .26),
        (T.tVel_3 - .1, S(N + "fuego"), .22),
        (T.tDeb_3 - .1, S(H + "golpe_suave_1"), .26),           # otra máscara
        (T.tExp_3 - .1, S(H + "whoosh_1"), .32), (T.tExp_3 + 1.25, S(H + "piedra"), .32),   # la cabeza vuela y rebota
        (T.tBru_3 - .05, S("tes_cosas_nunca__fuego"), .24), (T.tApo_3 - .05, S(K + "sello"), .32),
        (T.tApr_3 + .7, S(N + "losa"), .30)]),                  # la caja se cierra
    "T3b_thops": (T.T3B_G0, [
        (T.tTho_3b - .4, S(N + "libro"), .32),
        (T.tOri_3b, S("wow_estofado_poniente__aleteo"), .20),
        (T.tOlv_3b + .35, S("mc_herobrine__libro_cierra"), .36)]),
    "T3c_catalejo": (T.T3C_G0, [
        (T.tEst_3c - .1, S("polilla_foco__clic_pol"), .30),     # primer tramo del catalejo
        (T.tMis_3c + .1, S("mc_farlands__clic"), .28),          # segundo tramo
        (T.tHec_3c - .05, S("mc_farlands__libro"), .28),        # sube la pila
        (T.tPis_3c + .4, S(N + "madera"), .26),                 # el último libro
        (T.tHac_3c + .2, S(Z + "vela_apaga_2"), .34), (T.tHac_3c + 1.7, S("sonic_exe__apagado"), .20),
        (T.tNom_3c + .5, S("sonic_exe__papel"), .28),           # cae la hoja
        (T.tBru_3c - .55, S("bt_mundos_ranking__bt_pluma"), .28),
        (T.tGua_3c + .3, S(H + "papel_2"), .30)]),                   # se dobla y se esconde
    "T4_cadenas": (T.T4_G0, [
        (T.tPro_4 - .1, S(N + "fantasma"), .26),
        (T.tIma_4 + .7, S(H + "whoosh_3"), .26),    # la imagen se apaga
        (T.tRui_4, S(Z + "tablilla_arcilla"), .28),
        (T.tEnc_4 - .1, S(K + "cadena"), .36),                  # las cadenas llegan y se tensan
        (T.tCol_4, S(Z + "cuerdas_tension"), .26),
        (T.tHab_4 + .3, S(N + "almas"), .24),                   # los que la atormentan
        (T.tExp_4 + .5, S(N + "ceniza"), .24)]),
    "T5a_bodega": (T.T5A_G0, [
        (T.tFal_5 - .1, S(N + "cruzar"), .28),
        (T.tBod_5 + .1, S("wow_estofado_poniente__crujido"), .30),   # suben los muñecos
        (T.tPar_5 + .55, S(N + "tinta2"), .28),
        (T.tEsp_5 - .1, S(N + "campana"), .22)]),
    "T5b_nota": (T.T5B_G0, [
        (T.tRun_5 - .6, S("tes_exploits_rotos__monedas"), .30),
        (T.tNot_5 + .1, S("wow_estofado_poniente__pergamino"), .30),
        (T.tQui_5 - .1, S(N + "pluma"), .24),
        (T.tBru_5 - .25, S(H + "cincel"), .36),                 # se talla el nombre
        (T.tIba_5 - .1, S(H + "pasos_1"), .30), (T.tVen_5 + .6, S(H + "pasos_2"), .26)]),
    "T6_maestros": (T.T6_G0, [
        (T.tGel_6 - .4, S("wow_estofado_poniente__rafaga"), .24),
        (T.tVer_6 - .6, S(H + "crece_3"), .28),
        (T.tCom_6 - .05, S(H + "cometa"), .38),
        (T.tLej_6 - .3, S(N + "portal"), .28),
        (T.tOsc_6 - .3, S(N + "tinta"), .24),
        (T.tObj_6 - .1, S(H + "whoosh_2"), .28),
        (T.tRom_6 + .05, S(H + "impacto_2"), .32),
        (T.W("p3_3", "sello", 1) + .22, S("secreto_ia__cristal"), .38)]),       # revienta
}

if __name__ == "__main__":
    vistos = set()
    for toma, (g0, ev) in PLAN.items():
        out = []
        for t, ruta, vol in ev:
            assert os.path.exists(ruta), ruta
            assert ruta not in vistos, f"SFX repetido: {ruta}"
            vistos.add(ruta)
            out.append([round(t - g0, 3), ruta, vol])
        os.makedirs(os.path.join(AQUI, "render"), exist_ok=True)
        dst = os.path.join(AQUI, "render", toma + "_sfx.json")
        json.dump(out, open(dst, "w", encoding="utf-8"), indent=0)
        print(toma, [o[0] for o in out])
