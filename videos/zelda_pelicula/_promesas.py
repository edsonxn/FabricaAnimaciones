# -*- coding: utf-8 -*-
"""PROMESAS VISUALES (regla 5-nov-2026): cuadro real (clip + capa de efectos) en el segundo en que la voz dice cada frase.
previews/promesas_NN.jpg (12 por hoja). Las frases y lo que debería verse: PROMESAS de abajo (copiadas a promesas.md).
    python _promesas.py            (desde la carpeta del video)"""
import sys; sys.stdout.reconfigure(encoding="utf-8")
import os
import sys

import cv2
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
sys.path.insert(0, AQUI)   # el efectos.py del video, no nucleo/efectos.py
import secuencia_fx as SF  # noqa: E402

PROMESAS = [   # (frase ancla, + s, qué debería verse) — zelda_pelicula, 22-dic-2026 (= promesas.md)
    ('Un castillo blanco', 0.5, 'castillo del tráiler (abanico) + clip del castillo de BotW'),
    ('Una Luna de Sangre', 0.5, 'Luna de Sangre del tráiler'),
    ('Y un Link rubio', 0.6, 'Link rubio del tráiler'),
    ('Miyamoto lo presentó en persona', 0.6, 'Miyamoto'),
    ('Sabiduría es Zelda', 0.8, 'triángulo 1 + cara de Zelda'),
    ('poder es Ganondorf', 0.8, 'triángulo 2 + cara de Ganondorf'),
    ('y valor es Link', 0.8, 'Trifuerza completa con Link'),
    ('desde Ocarina of Time', 0.8, 'sello FIEL + Trifuerza de Ocarina'),
    ('Una Luna de Sangre, roja', 1.5, 'comparador tráiler vs Luna de Sangre de BotW'),
    ('una espada clavada en su pedestal', 0.6, 'espada en pedestal del tráiler'),
    ('islas de roca flotando', 1.5, 'comparador islas tráiler vs TotK'),
    ('un goron de piedra', 0.5, 'goron (tráiler) + clip goron'),
    ('Impa, la sheikah', 1.0, 'carta de Dichen Lachman / Impa + clip de Impa'),
    ('Simon Helberg', 0.8, 'carta de Simon Helberg / Beedle'),
    ('Tú dime si no es él', 0.4, 'comparador Beedle + sello ¿ES ÉL? sobre clip de Beedle'),
    ('lo interpreta Sam Neill', 0.6, 'Sam Neill 1947 – 2026'),
    ('Gritos, suspiros', 0.3, 'Link de Ocarina (y se oyen sus gritos)'),
    ('Esa sigue en el aire', 0.4, 'sello EN EL AIRE en la pregunta 1'),
    ('Zelda sale de azul', 0.6, 'Zelda de azul en el tráiler + sello CUMPLIÓ'),
    ('se filtró un nombre', 0.8, 'Uli Latukefu'),
    ('su poderoso Ganondorf gerudo', 0.4, 'Ganondorf del tráiler + sello CUMPLIÓ'),
    ('Esta melodía la reconoces', 0.8, 'Zelda 1 en pantalla (y suena el tema)'),
    ('Esta sigue en el aire', 0.4, 'sello EN EL AIRE en la música'),
    ('Zelda es Bo Bragason', 0.8, 'cara de Zelda del tráiler + ficha'),
    ('a Link lo interpreta', 0.8, 'cara de Link del tráiler + ficha'),
    ('Link sale rubio', 0.4, 'Link rubio y Zelda de trenza (tráiler)'),
    ('La dirige Wes Ball', 0.6, 'Wes Ball'),
    ('la fecha ya bailó dos veces', 1.5, 'calendario con fechas tachadas'),
    ('la vara está altísima', 1.5, 'barras de taquilla de Mario'),
    ('Y el tráiler lo deja en pantalla', 0.8, 'cartón APRIL 30, 2027 IMAX'),
    ('En 1989', 0.6, 'tira de cine 1989 + caricatura'),
    ('Iwata, el presidente de Nintendo', 0.5, 'Iwata'),
]


def main():
    capa = SF.cargar()
    S = capa.S
    minis = []
    mw, mh = 480, 270
    filas = []
    for frase, dt, que in PROMESAS:
        try:
            t = capa.ancla(frase) + dt
        except Exception as e:
            print("NO ENCONTRADA:", frase, e)
            continue
        k = next((i for i, b in enumerate(capa.bs) if b["t0"] <= t < b["t1"]), len(capa.bs) - 1)
        b = capa.bs[k]
        f = capa.aplicar(capa.envolver(S._fuente(b, k, True, capa), b).cuadro(t), t)
        m = cv2.resize(f, (mw, mh), interpolation=cv2.INTER_AREA)
        cv2.rectangle(m, (0, mh - 26), (mw, mh), (20, 18, 18), -1)
        txt = f"{int(t // 60)}:{t % 60:04.1f} {b['id'][6:]} {que}"
        cv2.putText(m, txt.encode("ascii", "replace").decode(), (6, mh - 7), cv2.FONT_HERSHEY_SIMPLEX, .5, (90, 214, 255), 1,
                    cv2.LINE_AA)
        minis.append(m)
        filas.append((frase, t, b["id"], que))
    cols, n = 4, 12
    for h in range(0, len(minis), n):
        g = minis[h:h + n] + [np.zeros_like(minis[0])] * (-len(minis[h:h + n]) % cols)
        ruta = f"previews/promesas_{h // n + 1:02d}.jpg"
        cv2.imwrite(ruta, np.vstack([np.hstack(g[i:i + cols]) for i in range(0, len(g), cols)]))
        print(ruta)
    for frase, t, bid, que in filas:
        print(f"{int(t // 60)}:{t % 60:04.1f}\t{bid}\t{frase}\t{que}")


if __name__ == "__main__":
    main()
