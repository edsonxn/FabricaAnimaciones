import sys; sys.argv = ["x"]
from toma8 import S, V, D, C, q, PEGA, VOLT, OLA, DESC, V17, KO, CAE, POC; from son import *; VUELVE = V[29]
abre(S, "mus_orgm1", .2); E_ = .5
def coro(t0, t1, db=-15, cada=.45): [pon(t, f, db + (i % 3) * 1.5, vel=.9 + .13 * (i % 4), eco=.35) for i, (t, f) in enumerate(zip(np.arange(t0, t1, cada), ["imp_order01", "imp_funny", "imp_order02", "imp_dismiss02", "imp_kill02", "imp_dismiss03", "imp_kill01"] * 20))]
ambiente("amb2", -20, 0, C[32]); pon(.15, "imp_funny", -19, dur=1.4, eco=.8, sale=.4)
pasos(C[0], C[1], .42, -18, .9); voz(1, eco=.25); voz(2, eco=.25); voz(3, eco=.2); pon(C[3] + .40, "v_paso_c", -8, vel=.8); pon(V[3] + .6, "agua_c", -16, dur=.5)
voz(4, eco=.2); voz(5, eco=.2); pon(V[6] - .02, "zum_m", -12); voz(6, 2, eco=.4)
pon(PEGA - .1, "zum_c", -8); pon(PEGA, "maza2", 0); pon(PEGA + .04, "imp_kill03", -6, dur=.5, sale=.1)
for i, h in enumerate(VOLT): pon(h, "alarma" if i == 0 else "ui_boton", -9 if i == 0 else -30, dur=.5, sale=.2); pon(h, "zum_c", -9, vel=1.3 + .2 * i); pon(h + .08, "imp_order01", -9 + 2 * i, vel=1 + .12 * i, dur=.35, sale=.08)
for i, h in enumerate(sorted(OLA)[3:]): pon(h, "zum_c", -20 + .4 * i, vel=1.2 + .03 * i, dur=.15, sale=.05)
coro(C[11] + .35, C[12], -13, .2); pon(C[12] + .2, "o_suspiro", -14)
pone("mus_orgi", 4); tema(C[13], DESC, 12, 1., (-1, 0), .05, .04); pasos(C[13], C[14], .16, -8, 1.); pon(C[14], "zum_g", -5, vel=.6); voz(14, 1, eco=.4)
pon(DESC, "ui_falla", 1); pon(DESC + .02, "ui_error", -8)
pon(C[16] + .1, "amb1", -18, dur=1.2, entra=.3, sale=.4); [pon(C[16] + .62 + .12 * i, "imp_funny", -16, vel=1.15 + .1 * i, dur=.4, sale=.1) for i in range(2)]
tema(C[17] + .15, C[23], 2, 1.12, (-8, -4), .1, .05)                     # el desastre lleva música; se calla con los muertos
t = C[17]; pon(t + .15, "fogata", -3, dur=1.8, entra=.1, sale=.4); pon(t + .15, "hechizo_f", -9, dur=1.2, sale=.4); pasos(t + .15, t + 1.9, .14, -11, 1.3); voz(17, 0, "8_17", V17["s"]); coro(t + .4, C[18], -17, .32)
for d in (.55, 1.30, 2.05): pon(t + 1.75 + d, "recoge", -2, vel=1.05); pon(t + 1.75 + d, "ui_boton", -9)
voz(17, 0, "mio_4", V17["m"]); voz(17, 0, "curita_7", V17["c"]); pasos(t + 1.8, t + 4.4, .17, -14, 1.2); pasos(t + 2.75, C[18], .42, -14, .9)
[pon(t + .3 + .62 * i, "lanza_s", -17, dur=.3, sale=.1) for i in range(7)]; pon(KO, "poc2", -4); pon(KO + .05, "imp_kill04", -9, dur=.6, sale=.2)
h = [q(C[n] + .14) for n in (18, 19, 20, 21)]; pon(h[0], "maza1", 0); pon(h[0] + .03, "o_herida1", -7); pon(h[1], "maza_crit", -1); pon(h[1] + .03, "o_herida3", -7); pon(C[20] + .02, "o_no2", -5, dur=.45, sale=.08); pon(h[3], "agua_g", -3, dur=.6, sale=.2); pon(h[3] + .02, "t_ataque1", -16, dur=.3, sale=.1)
coro(C[22], C[23], -9, .11); [pon(C[22] + .1 * i, ("maza1", "poc2", "maza2")[i % 3], -6, vel=.9 + .05 * i) for i in range(8)]; pon(C[22] + .3, "o_muere", -6, dur=.6, sale=.1); pon(C[22] + .6, "t_muere", -8, dur=.35, sale=.05)
pon(C[23] + .05, "caida_b", -5); pon(C[23] + .55, "mus_fantasma", -24, dur=6.8, entra=.4, sale=.5)
for p in (24, 25, 26, 27): voz(p, eco=.2)
pon(C[28] + .3, "imp_funny", -12, eco=.5, dur=1.2, sale=.3); pon(C[28] + 1.2, "tf_suspiro", -18)
voz(29, 2, eco=.4); pon(VUELVE - .04, "ui_pestana", -4); pon(VUELVE, "zum_c", -9)
voz(30, eco=.3); pon(C[31] + .02, "zum_g", -8, vel=1.5); pon(CAE, "caida_c", 0); pon(CAE + .02, "maza1", -4, vel=.7); coro(CAE + .06, C[32], -10, .09)
[pon(p, ("poc1", "poc2", "poc3")[i], 1 - i) for i, p in enumerate(POC)]
cierra(cola=.1)
