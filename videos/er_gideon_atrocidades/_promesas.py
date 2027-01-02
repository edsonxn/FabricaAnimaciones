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

PROMESAS = [   # (frase ancla, + s, qué debería verse) — er_gideon_atrocidades, 1-ene-2027
    ('Acabas de contarle a Gideon', 1, 'Gideon en su escritorio'),
    ('Escucha qué contento', 1.2, 'Gideon hablando, con su voz del juego'),
    ('Te felicitó, te pagó', 0.6, 'la recompensa'),
    ('cinco atrocidades de Sir Gideon', 1, 'Gideon, anuncio de cinco'),
    ('detrás de un escritorio', 0.5, 'Gideon tras el escritorio'),
    ('La Mesa Redonda es tu casa', 1, 'la Mesa Redonda'),
    ('Ahí mejoras la espada', 0.4, 'la forja de Hewg'),
    ('a la Forja de los Gigantes', 0.6, 'la Forja de los Gigantes'),
    ('el Árbol Áureo empieza a arder', 0.8, 'el Árbol en llamas'),
    ('Hay fuego en los pasillos', 0.8, 'pasillo ardiendo'),
    ('Hewg, el herrero, sigue', 0.8, 'Hewg'),
    ('Roderika te pide', 0.8, 'Roderika'),
    ('entras al despacho de Gideon', 0.8, 'el despacho'),
    ('Ese fuego lo llevaste tú', 0.6, 'Melina en llamas / el fuego'),
    ('Erwin nos escribió', 2, 'tarjeta de Erwin'),
    ('La de los albináuricos', 0.8, 'la aldea'),
    ('el despacho está vacío', 0.8, 'silla vacía'),
    ('Nepheli Loux. La guerrera', 1, 'Nepheli, cara'),
    ('contra Godrick en el Castillo', 0.8, 'Godrick'),
    ('Ese padre es Gideon', 0.6, 'Gideon'),
    ('Porque era ingenua', 0.8, 'Nepheli'),
    ('en la aldea de los albináuricos, furiosa', 0.8, 'Nepheli en la aldea'),
    ('una Lectora de Dedos, que', 0.8, 'Lectora de Dedos'),
    ('Nepheli se enfrenta', 0.8, 'la pelea en la aldea'),
    ('más allá de la forja', 0.6, 'Nepheli en el suelo'),
    ('las cenizas del Rey de los halcones', 0.8, 'las cenizas'),
    ('la verás gobernando en Velo', 0.8, 'Nepheli en el trono'),
    ('Reinier nos aclaró', 2, 'tarjeta de Reinier'),
    ('te permite matarla', 0.5, 'Nepheli muere'),
    ('Seluvis, el hechicero que', 0.8, 'Seluvis'),
    ('La Poción de Seluvis', 0.6, 'el frasco'),
    ('te pide el frasco', 0.5, 'Gideon pide el frasco'),
    ('Carlos nos corrigió', 2, 'tarjeta de Carlos'),
    ('La segunda fase de esa pelea', 0.8, 'pelea de Rennala'),
    ('de su hija Ranni', 0.5, 'Ranni'),
    ('Y fíjate en esa palabra', 1.4, 'animación frasco y marioneta'),
    ('En el sótano de Seluvis', 0.8, 'cuarto de las marionetas'),
    ('la de Dolores', 0.6, 'Dolores'),
    ('Jorge nunca ha jugado', 2, 'tarjeta de Jorge'),
    ('Ensha. El de la armadura', 0.8, 'Ensha'),
    ('medio medallón secreto', 0.6, 'medio medallón'),
    ('Ensha te ataca', 0.6, 'pelea con Ensha'),
    ('Reúne las Grandes Runas', 0.6, 'Gran Runa'),
    ('delante de dos dedos gigantes', 0.6, 'los Dos Dedos'),
    ('una anciana te fue traduciendo', 0.6, 'Enia'),
    ('La Fortaleza divina de señor', 0.8, 'el encantamiento'),
    ('cuando vences a Malenia', 0.6, 'Malenia'),
    ('Ofm la acaba de vencer', 2, 'tarjeta de Ofm + Malenia'),
    ('que ya solo temblaban', 0.3, 'los Dedos'),
    ('Y el Árbol Áureo también', 0.6, 'el Árbol Áureo'),
    ('Fue después de Morgott', 0.6, 'Morgott'),
    ('una pared de espinas', 0.5, 'las espinas del Árbol'),
    ('cruzando la nieve', 0.5, 'nieve de las Cumbres'),
    ('En la capital cubierta de ceniza', 0.8, 'Leyndell de ceniza'),
    ('con el cetro en la mano', 0.5, 'Gideon con el cetro'),
    ('Que la reina Márika quiere', 0.8, 'Márika'),
    ('El de Rykard', 0.4, 'calaveras de fuego de Rykard'),
    ('El de Malenia', 0.4, 'flor de Malenia'),
    ('El de Mohg', 0.4, 'sangre de Mohg'),
    ('en la armadura que le quitas', 0.6, 'la armadura en pantalla'),
    ('Víctor preguntó', 2, 'tarjeta de Víctor'),
    ('Ahí siguen Parches', 1, 'votación'),
    ('Y suscríbete', 0.6, 'suscripción'),
    ('vencer a Mohg, el Señor', 0.6, 'Mohg'),
    ('antes de vencer a Maliketh', 0.5, 'Maliketh'),
    ('De Radahn, de Rykard', 0.5, 'Radahn y Rykard'),
    ('solo quedaba un cascarón', 0.6, 'el capullo vacío'),
    ('Bajaste al Palacio de Mohgwyn', 0.8, 'Palacio de Mohgwyn'),
    ('Cruzaste el lago', 0.6, 'lago de sangre'),
    ('viste el capullo', 0.6, 'el capullo y el brazo'),
    ('Haspi hace justo', 2, 'tarjeta de Haspi'),
    ('Cuando encuentra a Lusat', 0.6, 'Lusat'),
    ('no se lo dice a Sellen', 0.6, 'Sellen'),
    ('en una bola de cabezas', 0.4, 'la bola de cabezas'),
    ('la Ley de causalidad', 0.6, 'el encantamiento'),
    ('dormido en su capullo', 0.5, 'el capullo'),
    ('Y entonces dice esto', 2.6, 'Gideon, con su voz del juego'),
    ('si jugaste la expansión', 0.8, 'Miquella de la expansión'),
    ('en Crónicas de Tamriel, nuestro', 0.8, 'logo de Crónicas de Tamriel'),
    ('Y Gideon, a ti', 0.8, 'Gideon'),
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
        fo.write("# Promesas visuales — er_gideon_atrocidades (§R33)\n\nHoja: `previews/promesas_NN.jpg` (`python _promesas.py`).\n\n"
                 "| t | beat | la voz dice | debe verse |\n|---|---|---|---|\n")
        for frase, t, bid, que in filas:
            fo.write(f"| {int(t // 60)}:{t % 60:04.1f} | {bid} | {frase} | {que} |\n")
    for frase, t, bid, que in filas:
        print(f"{int(t // 60)}:{t % 60:04.1f}\t{bid}\t{frase}\t{que}")


if __name__ == "__main__":
    main()
