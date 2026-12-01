# -*- coding: utf-8 -*-
"""PROMESAS VISUALES (regla 5-nov-2026): cuadro real (clip + capa de efectos) en el segundo en que la voz dice cada frase.
previews/promesas_NN.jpg (12 por hoja). Las frases y lo que debería verse: PROMESAS de abajo (copiadas a promesas.md).
    python _promesas.py            (desde la carpeta del video)"""
import os
import sys

import cv2
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
sys.path.insert(0, AQUI)   # el efectos.py del video, no nucleo/efectos.py
import secuencia_fx as SF  # noqa: E402

PROMESAS = [   # (frase ancla, + s, qué debería verse)
    ('Ningún actor lo grabó', 3.0, 'gameplay Dorthe + Embry (g_frio)'),
    ('Una niña de Cauce Boscoso', 1.0, 'mapa Cauce Boscoso + Dorthe'),
    ('Le hablas al micrófono', 1.5, 'ficha micrófono'),
    ('Cincuenta y cinco mil vistas', 0.5, 'ficha 55 580 / 48 608'),
    ('El truco de entonces se llamaba Mantella', 2.0, 'pantalla Mantella'),
    ('ya existía Herika', 1.5, 'clip Herika + ficha'),
    ('como CHIM y SkyrimNet', 1.0, 'pantalla SkyrimNet'),
    ('Luego, una inteligencia artificial', 1.5, 'MG relevos'),
    ('Fernando nos escribió', 2.0, 'comentario Fernando'),
    ('por una llamada telefónica', 1.0, 'MG relevos → llamada'),
    ('quién está cerca y a cuántos metros', 0.5, 'MG nota del juego'),
    ('Y treinta y cinco gestos', 1.0, 'ficha 6 órdenes / 35 gestos'),
    ('Entro a la tienda de los Valerius', 1.0, 'mapa tienda'),
    ('Camilla abrió el mostrador', 1.5, 'ficha mostrador / menú de trueque'),
    ('Pappa nos escribió', 2.0, 'comentario Pappa'),
    ('Frodnar es un niño', 1.0, 'Frodnar cara'),
    ('Jan Droyt nos escribió', 2.0, 'comentario Jan'),
    ('Le pedí a Lucan', 1.0, 'Lucan cara'),
    ('Y el cronómetro corre', 8.0, 'MG cronómetro Lucan'),
    ('Medimos todas las respuestas', 3.0, 'MG latencias'),
    ('se fueron veintisiete mil cuatrocientos', 1.0, 'ficha 27 425 créditos'),
    ('Un plan de ciento treinta y un mil', 4.0, 'MG créditos'),
    ('Andrés nos escribió', 2.0, 'comentario Andrés'),
    ('Diez dólares', 1.0, 'ficha recarga'),
    ('Funciona en la calle', 1.0, 'mapa afuera'),
    ('cuánto tarda Gerdur', 9.0, 'MG cronómetro Gerdur'),
    ('lo cambió por uno más rápido', 1.5, 'ficha modo rápido'),
    ('Medimos veinte respuestas', 6.0, 'MG tira de tiempos'),
    ('el jefe dejó de usar nombres', 6.0, 'gameplay zanahoria + Frodnar'),
    ('Faendal nunca contestó', 1.0, 'ficha Faendal'),
    ('propuso ir a la posada', 1.0, 'El Gigante Dormido'),
    ('una pregunta seria', 2.0, 'gameplay pollo + gallina'),
    ('no necesitas una computadora poderosa', 3.0, 'MG nube'),
    ('ataquen al pollo', 0.5, 'pegatina pollo'),
    ('Nvidia presentó compañeros', 2.0, 'pantalla Nvidia ACE / PUBG'),
    ('Ubisoft enseñó un experimento', 2.0, 'pantalla Teammates'),
    ('Y Todd Howard', 2.0, 'clip Todd + ficha'),
    ('Xelian nos escribió', 2.0, 'comentario Xelian'),
    ('La personalidad de Embry', 4.0, 'MG nota personalidad'),
    ('Y Brian nos escribió', 2.0, 'comentario Brian'),
    ('un segundo canal', 1.0, 'ficha nuevo canal'),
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
