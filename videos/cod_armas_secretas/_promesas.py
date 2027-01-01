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

PROMESAS = [   # (frase ancla, + s, qué debería verse) — cod_armas_secretas, 1-ene-2027
    ('se tragó a una mujer', 0.8, 'Pack-a-Punch'),
    ('La Thundergun lleva pintada', 1.5, 'Thundergun en la mano'),
    ('te insulta con números', 0.3, 'pistola mejorada'),
    ('cae en el Himalaya', 0.5, 'Baby Gun / coordenadas'),
    ('hay letras rusas', 1, 'letras rusas en la Thundergun'),
    ('precaución, lobo feroz', 0.8, 'frase traducida'),
    ('La Colt del principio', 1, 'Colt'),
    ('Cambia los números por letras', 2, 'números que se vuelven letras'),
    ('El mono bomba toca los platillos', 1, 'mono bomba'),
    ('hay un horno encendido', 1, 'horno de Der Riese'),
    ('Creeper nos dejó la pista', 2, 'tarjeta Creeper'),
    ('infla a los zombis', 1, 'Wave Gun inflando'),
    ('suena un timbre', 0.5, 'zombi explota'),
    ('cuatro piezas, regadas', 1, 'piezas de la Jet Gun / TranZit'),
    ('El letrero empezaba', 1.5, 'letrero'),
    ('Stneyder insiste', 2, 'tarjeta Stneyder'),
    ('El bastón del rayo de Origins', 1, 'bastón del rayo'),
    ('Y Kimat es su perro', 0.6, 'Kimat'),
    ('La HS-10 entra', 1.5, 'forja Typhoid / Mary'),
    ('Mary Mallon, cocinera', 1.5, 'foto de Mary Mallon'),
    ('La encerraron en una isla', 1.5, 'línea de tiempo'),
    ('abre un agujero negro', 1, 'Gersh'),
    ('brincan solitos', 0.3, 'monos espaciales'),
    ('¿Y Gersh, el inventor?', 1.5, 'Gersh'),
    ('El Scavenger, el francotirador', 1.5, 'Scavenger'),
    ('el doctor Harvey Yena', 0.8, 'Harvey Yena'),
    ('los espiaba para Estados Unidos', 0.5, 'Yena / Grupo 935'),
    ('Kiomi es el suscriptor', 2, 'tarjeta Kiomi'),
    ('La meta: dos mil', 1, 'contador de la meta'),
    ('se vuelve la DG-3', 1, 'Wunderwaffe'),
    ('iniciales de Jimmy Zielinski', 1, 'Jimmy Zielinski'),
    ('La Campana', 0.5, 'Die Glocke'),
    ('la voz de la radio', 0.5, 'PM63'),
    ('se parte en dos: Tokyo', 1.5, 'Tokyo y Rose'),
    ('la fecha en que la fabricaron', 1, '1972'),
    ('La Sliquifier, de Die Rise', 1, 'Sliquifier'),
    ('hay una versión mejorada', 1, 'nombre mejorado'),
    ('Jack nos reclama', 2, 'tarjeta Jack'),
    ('un escorpión gigante', 1, 'Death of Orion'),
    ('lo mató un escorpión', 0.5, 'Orión'),
    ('el beso de Serket', 0.5, 'Kiss of Serket'),
    ('hay una sala de pruebas', 1, 'sala de armas de Five'),
    ('Y dejaron el arma ahí', 0.5, 'Thundergun en Five'),
    ('tiene un nombre que nadie se aprende', 1, 'Baby Gun'),
    ('Y el nombre se convierte en coordenadas', 1, 'coordenadas'),
    ('Jesús extraña', 2, 'tarjeta Jesús'),
    ('construyes un arma biológica', 1, 'KT-4'),
    ('La Unidad siete treinta y uno', 1.5, 'Unidad 731'),
    ('Maxwell Porter', 1, 'Ray Gun / Porter'),
    ("se llama Porter's X2", 1, "Porter's X2"),
    ('La tonada de la máquina', 1, 'Pack-a-Punch'),
    ('Tag der Toten, de Black Ops 4', 0.8, 'Tag der Toten'),
    ('La desenterró', 1.5, 'Jeb'),
    ('Tocando el piano', 0.3, 'fantasma al piano'),
    ('Es la mansión de Buried', 0.8, 'mansión de Buried'),
    ('es el fantasma que te persigue', 0.8, 'el fantasma'),
    ('deja tu número abajo: vamos', 0.8, 'cierre'),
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
    with open("promesas.md", "w", encoding="utf-8") as fo:
        fo.write("# Promesas visuales — cod_armas_secretas (§R33)\n\nHoja: `previews/promesas_NN.jpg` (`python _promesas.py`).\n\n"
                 "| t | beat | la voz dice | debe verse |\n|---|---|---|---|\n")
        for frase, t, bid, que in filas:
            fo.write(f"| {int(t // 60)}:{t % 60:04.1f} | {bid} | {frase} | {que} |\n")
    for frase, t, bid, que in filas:
        print(f"{int(t // 60)}:{t % 60:04.1f}\t{bid}\t{frase}\t{que}")


if __name__ == "__main__":
    main()
