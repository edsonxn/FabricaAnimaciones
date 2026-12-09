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

PROMESAS = [   # (frase ancla, + s, qué debería verse) — tes_tesoros_escondidos, 9-dic-2026
    ("una choza junto al camino", 0.6, "Guarda Pineda por fuera"),
    ("Ahí abajo hay un botón", 0.6, "botón en la pared del sótano"),
    ("con cerradura de nivel adepto", 0.4, "puerta de Guarda Pineda / cerradura"),
    ("Púlsalo, y la estantería", 0.8, "la estantería que se abre al túnel"),
    ("Su jefa, Rigel Brazo Fuerte", 0.6, "Rigel"),
    ("Dentro, en un sarcófago", 0.6, "sarcófago con el botín"),
    ("Y ahí viven dos trols", 0.4, "trols en el risco"),
    ("un cadáver con nombre", 0.6, "cadáver de Frofnir"),
    ("Lleva un martillo de guerra", 0.6, "el martillo Azote de trols"),
    ("hay un barco encallado", 0.4, "naufragio del Martillo del Mar"),
    ("un esqueleto en su cama", 0.4, "esqueleto aplastado por el cofre"),
    ("Junto a una roca sumergida", 0.6, "cofre bajo el agua"),
    ("hay un islote en el mar helado", 0.4, "islote helado"),
    ("Bajo una bandera hay", 0.6, "bandera y esqueleto"),
    ("hay una choza destrozada", 0.4, "choza de Lorenzo con el árbol"),
    ("Dentro está Lorenzo", 0.6, "Lorenzo bajo el árbol"),
    ("El mapa te manda a una cascada", 0.6, "cascada junto a la Hondonada"),
    ("son unas ruinas tomadas", 0.4, "Punta de la Arpía"),
    ("ahí están Gracia de depredador", 0.6, "botas Gracia de depredador"),
    ("En la mano de una bruja muerta", 0.6, "bruja muerta con Espina sangrienta"),
    ("hay un laberinto de muros de piedra", 0.6, "Laberinto de Shalidor"),
    ("Dentro hay un cadáver calcinado", 0.6, "cadáver calcinado con la nota"),
    ("un dremora y sus atronachs", 0.4, "dremora / atronachs"),
    ("El premio es la Diadema", 0.6, "Diadema de sabio"),
    ("hay una mina abandonada", 0.4, "Mina de la Posibilidad Fugaz"),
    ("Ahora sube a la repisa", 0.6, "repisa detrás de la cascada de la mina"),
    ("Y un esqueleto bajo un derrumbe", 0.4, "esqueleto de Bern con su pico"),
    ("espera el Señor de la guerra Gathrik", 0.6, "Gathrik en su trono"),
    ("Ahí está el Hacha de combate", 0.6, "el hacha detrás del trono"),
    ("hay unas ruinas sin nombre", 0.6, "Ruinas de los pilares"),
    ("Gira los pilares", 0.6, "pilares girando / palanca"),
    ("están las ruinas enanas de Kagrumez", 0.6, "Kagrumez"),
    ("Cada combinación de gemas abre", 0.6, "arena con autómatas enanos"),
    ("Dentro, diamantes, y el arco", 0.6, "Arco negro enano del destino"),
    ("hay dos cazadores muertos", 0.6, "cazadores y horkers muertos"),
    ("bajo el agua del río Karth", 0.4, "cofre bajo el río Karth"),
    ("aparece un mercader dunmer", 0.6, "Falas Selvayn"),
    ("le metes un arma en el bolsillo", 0.6, "carterismo inverso"),
    ("un fantasma sale corriendo", 0.6, "fantasma de Kjenstag"),
    ("donde dos bandidos saquean una tumba", 0.6, "bandidos en el túmulo"),
    ("con una estatua de Talos al fondo", 0.6, "estatua de Talos en la gruta"),
    ("A sus pies, una katana akaviri", 0.6, "la Hoja del juramento"),
    ("Cada golpe quita veinticinco", 0.6, "golpe con la espada"),
    ("solo queda matar a Sinding", 0.6, "Sinding / hombre lobo"),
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
