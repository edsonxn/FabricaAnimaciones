# -*- coding: utf-8 -*-
"""Hoja de las animaciones nuevas en 3 momentos (solo procesador)."""
import os, sys
sys.path[:0] = [os.path.abspath("."), os.path.abspath("../../nucleo")]
import cv2, numpy as np
import mg_er_gideon as G
p = lambda s: f"pegatinas/{s}.png"
A = [
 ("interruptor", G.interruptor_inutil([(p("rykard"), "Rykard", (.5, .42), 1.0), (p("malenia"), "Malenia", (.6, .4), 1.0), (p("mohg"), "Mohg", (.5, .25), 1.5)]), [.4, 1.2, 2.0, 3.0, 8.0, 11.5], 15, (5.0, 9.6, 12.0, 14.2)),
 ("dia", G.dia_que_lo_supo([("pantallas/mesa_redonda.jpg", "La Mesa Redonda", (.5, .5), 1.0), (p("godrick"), "Tu primera Gran Runa", (.62, .42), 1.5), ("pantallas/dos_dedos.jpg", "Los Dos Dedos", (.5, .45), 1.1), (p("morgott"), "Morgott", (.45, .33), 1.4)]), [.3, 3.0, 5.2, 9.0, 11.0], 14, (2.4, 4.4, 8.0, 12.6)),
 ("frasco", G.frasco_marioneta(p("pocion_seluvis"), p("marioneta_nepheli"), ((p("seluvis"), (.55, .4), 2.4), (p("gideon"), (.45, .35), 1.5))), [1.0, 2.2, 3.6, 8.0], 12, (1.8, 3.9, 6.0, 9.5)),
 ("tarifa", G.tarifa_informes([(p("yelmo_ensha"), "Ensha, muerto por tu mano", p("medallon_izq"), "Dónde está la otra mitad"), (p("malenia"), "Las raíces del Árbol Hierático", p("fortaleza_divina"), "Fortaleza divina de señor"), (p("miquella"), "Dónde está Miquella", p("ley_causalidad"), "Ley de causalidad")]), [.5, 2.0, 4.0, 8.0], 13, (1.4, 3.4, 5.8, 10)),
 ("ojos", G.ojos_omnisciente(p("yelmo_gideon"), [(p("radahn"), "Radahn", (.62, .22), 2.6), (p("rykard"), "Rykard", (.5, .42), 1.0), (p("morgott"), "Morgott", (.45, .33), 1.4), (p("miquella"), "Miquella", (.5, .6), 1.2)]), [.6, 1.6, 2.6, 4.6, 12.0], 16, (1.2, 5.0, 9.0, 14.0)),
]
F = []
for nom, fn, mk, dur, ts in A:
    f = []
    for t in ts:
        a = fn(t, dur, mk).astype(np.float32); al = a[..., 3:] / 255
        c = np.full((1080, 1920, 3), (120, 130, 110), np.float32)
        h, w = a.shape[:2]; y, x = max(0, (1080 - h) // 2), (1920 - w) // 2
        c[y:y + h, x:x + w] = c[y:y + h, x:x + w] * (1 - al) + a[..., :3] * al
        f.append(cv2.resize(c.astype(np.uint8), (800, 450), interpolation=cv2.INTER_AREA))
    F.append(np.vstack([np.hstack(f[:2]), np.hstack(f[2:])]))
    cv2.imwrite(f"previews/mg_{nom}.jpg", F[-1], [1, 88])
print("ok")
