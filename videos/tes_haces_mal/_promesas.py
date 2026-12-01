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

PROMESAS = [   # (frase ancla, + s, qué debería verse) — tes_haces_mal, 30-nov-2026
    ("Llevas años durmiendo", 0.8, "dormir en una cama de Skyrim"),
    ("Llevas años lanzando hechizos", 0.6, "lanzamiento doble"),
    ("dándole tus mejores flechas a Lydia", 0.6, "Lydia / seguidora"),
    ("Vendes todo el botín", 0.8, "trueque con un mercader"),
    ("hasta que el tendero se queda sin oro", 0.6, "mercader sin oro"),
    ("Un oso te persigue", 0.6, "oso persiguiendo al jugador"),
    ("Y tú retrocedes sin dejar de mirarlo", 0.6, "jugador retrocediendo"),
    ("tus golpes hacen la cuarta parte", 0.6, "combate en Legendario / barras de daño"),
    ("el juego te deja hacerla legendaria", 0.6, "habilidad a 100 / hacer legendaria"),
    ("En un saco de una cueva", 0.6, "saco de dormir"),
    ("o en una cama alquilada en la posada", 0.6, "posada / cama"),
    ("Y esperar sentado en una silla", 0.6, "esperar en una silla"),
    ("Una daga de hierro con una gema", 0.6, "encantar una daga de hierro"),
    ("Disparas a medio tensar", 0.6, "arco a medio tensar"),
    ("La flecha, además, sube", 0.6, "trayectoria de flecha"),
    ("te lo comes, y te muestra", 0.6, "comer ingrediente / alquimia"),
    ("Si mezclas dos que comparten", 0.6, "mesa de alquimia mezclando"),
    ("te bebes tres pociones", 0.6, "bebiendo pociones"),
    ("vas a la piedra de afilar", 0.6, "piedra de afilar"),
    ("Anillo, collar, escudo y poción", 0.6, "equipo de resistencia"),
    ("Una bola de fuego de cien", 0.6, "bola de fuego / aliento de dragón"),
    ("le lanzas Trampa de alma a un conejo", 0.6, "trampa de alma a un conejo"),
    ("La Estrella de Azura", 0.6, "Estrella de Azura"),
    ("Pones la misma bola de fuego en las dos manos", 0.6, "lanzamiento doble de bola de fuego"),
    ("el aturdimiento de Impacto", 0.6, "enemigo aturdido por Impacto"),
    ("no puedes viajar rápido", 0.6, "aviso de sobrecargado"),
    ("Montado a caballo", 0.6, "viajar a caballo"),
    ("Y La piedra del corcel", 0.6, "piedra del corcel"),
    ("Te agachas detrás del bandido", 0.6, "sigilo con martillo"),
    ("Una espada de una mano hace el triple", 0.6, "ataque furtivo x6"),
    ("Cada libro de habilidad", 0.6, "leyendo un libro de habilidad"),
    ("Te quitas el casco", 0.6, "diadema / casco"),
    ("Y te comes el ataque poderoso del draugr", 0.6, "draugr ataque poderoso"),
    ("das un golpe con el escudo", 0.6, "golpe con escudo"),
    ("el golpe con escudo le corta el grito", 0.4, "dragón con el grito cortado"),
    ("con una antorcha en la mano", 0.6, "golpe con antorcha / fuego"),
    ("Todo seguidor lleva un arco de caza", 0.6, "seguidor disparando con arco"),
    ("Tiene fama de ser la mejor piedra", 0.6, "piedra del amante"),
    ("solo compensa a los hombres lobo", 0.6, "hombre lobo"),
    ("Radio Yermo, nuestro canal hermano", 0.8, "pegatina Radio Yermo"),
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
