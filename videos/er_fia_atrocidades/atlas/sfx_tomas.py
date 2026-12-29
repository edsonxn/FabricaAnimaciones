# -*- coding: utf-8 -*-
"""SFX de las tomas Atlas de er_fia_atrocidades (28-dic-2026; mecanismo de er_sellen) → render/<toma>_sfx.json = [[s LOCAL de la toma, ruta, vol]].

Van DEBAJO del narrador (vol .2-.4) y solo en los momentos ★ (lo que se mueve en pantalla). Fuente: C:/FabricaPesados/sfx_biblioteca
(piedra, cadenas, pergamino, magia…); ninguna pieza sonó en las tomas de otro video de Runa (comprobado contra videos/er_*/atlas/render/*_sfx.json).
Cada pieza UNA vez en todo el Atlas (§R58 también en el oído).
    PYTHONUTF8=1 python videos/er_fia_atrocidades/atlas/sfx_tomas.py
"""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import tomas as T  # noqa: E402

B = r"C:\FabricaPesados\sfx_biblioteca"
S = lambda n: os.path.join(B, f"{n}.mp3")  # noqa: E731
# toma → (g0, [(t global, S("pieza"), vol), …]); cada pieza UNA vez
PLAN = {
    "T1_recibo": (T.T1_G0, [
        (T.tQu - .15, S("estres_cuerpo__suspiro"), .30),        # el calor sale
        (T.tFu, S("duelo_cuerpo__velas"), .30),                 # las velas se apagan en ola
        (T.tVo + .1, S("novela_altar__viento_velas"), .28),
        (T.tSi + .1, S("nervio_vago__latido_lento"), .26),      # la lumbre a ceniza
        (T.tHoy + .5, S("despertar_3am__chimenea"), .20),
        (T.tLas, S("duo_promo_60__magia"), .26)]),              # las cinco brasas
    "T1b_ascua": (T.T1B_G0, [
        (T.tQue - .1, S("heredera_cap2__viento"), .18),
        (T.tToca - .05, S("mc_herobrine__fuego_prende"), .36),  # toca el papel
        (T.tToca + .3, S("jch_poda_arboles__brotar"), .24)]),   # las raíces a contraluz
    "T2_pasillo": (T.T2_G0, [
        (T.T2_G0 + .5, S("sonic_exe__pasos"), .22),
        (T.tChi, S("wow_estofado_poniente__fuego"), .20),
        (T.tSag - .2, S("nervio_vago__coro"), .20),
        (T.tReg - .1, S("robotaller_mes1__brillo"), .26)]),
    "T3_velas": (T.T3_G0, [
        (float(T.sale[0]), S("historia_aztecas__fuego"), .24), (float(T.sale[3]), S("mc_herobrine__fuego"), .24),
        (T.tViv - .3, S("duo_promo__latido"), .30),             # el pabilo al rojo
        (T.tGra - .05, S("er_rennala_atrocidades__t2_academia_er_radagon_atrocidades__campana"), .28),
        (T.tGra + .1, S("historia_aztecas__viento_frio"), .26),
        (T.tEch - .1, S("freno_enojo__exhala"), .26),      # el último humo de la fila
        (T.tFal + .1, S("huanusco_diorama__cristal"), .22), (T.tFal + .75, S("historia_aguascalientes__brillo_2"), .20),      # los dos huecos
        (T.tYca + .2, S("duo45_relampago__fuego"), .28)]),
    "T4_salen": (T.T4_G0, [
        (T.tU1 - .1, S("tequisquiapan__chapuzon"), .32), (T.tO2 - .1, S("duo30_lienzo__agua"), .32), (T.tT3 - .1, S("mc_farlands__agua"), .34),
        (T.tMat + .1, S("wow_tres_noches__monedas"), .26),      # se deshacen en runas
        (T.tSe - .4, S("sonic_exe__agua"), .28), (T.tRog - .2, S("tequisquiapan__luz"), .28)]),
    "T5_velo": (T.T5_G0, [
        (T.tCas - .15, S("ramses_ii__cincel_piedra_1"), .22), (T.tCas + .1, S("terror_ben_drowned__piedra"), .34),
        (T.tLla - .1, S("duo_promo_60__llamada"), .26)]),      # Margit y el hilo caen debajo del clip real: sin sonido
    "T5b_hilo": (T.T5B_G0, [
        (T.tCua - .2, S("telarana_rota_short__hilo_short_tel"), .28), (T.tNoc, S("wow_tres_noches__viento"), .20),
        (T.tLlo + .1, S("tequisquiapan__gotas"), .34)]),
    "T6_padre": (T.T6_G0, [
        (T.tPad - .1, S("cohete_crs30__campana"), .20), (T.tMts + .05, S("tes_cosas_inutiles__monedas_b"), .28),
        (T.tVes - .1, S("jchn_261119_pino_azul__nj_fuego"), .16), (T.tExl - .2, S("cohete_crs30__viento"), .20)]),
    "T7_daga": (T.T7_G0, [
        (T.tRg, S("duo_promo_60__brillo_b"), .28), (T.tDv, S("starship_vuelo15__viento"), .20),
        (T.tOro, S("jch_topes_54__metal"), .24), (T.tPla, S("cocina_oculta__metal"), .24), (T.tTaj, S("duo_promo_60__latido"), .30),
        (T.tRec, S("wow_tres_noches__espada"), .26), (T.tDev, S("utiles_escolares__metal"), .24)]),
}
if hasattr(T, "T8_G0"):
    PLAN["T8_porton"] = (T.T8_G0, [(T.tAbi - .5, S("zelda_oot__puerta"), .32), (T.tSue - .1, S("sonic_exe__latido"), .26)])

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
