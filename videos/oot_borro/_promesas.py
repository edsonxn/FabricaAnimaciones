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

PROMESAS = [   # (frase ancla, + s, qué debería verse) — oot_borro, 11-dic-2026 (= promesas.md)
    ("Un juego de carreras", 0.4, "cartucho F-ZERO X + pegatina F-Zero X"),
    ("había otra cosa", 0.8, "escáner: el espacio que sobraba → OCARINA OF TIME"),
    ("hay una medalla que te convertía en Navi", 0.8, "medalla del Espíritu con el hada"),
    ("Una posada que atendía Ingo", 0.4, "Ingo"),
    ("Y minas que explotaban al pisarlas", 1.0, "texto japonés de las minas"),
    ("Borrado, si ya no queda nada", 0.4, "sello BORRADO"),
    ("Y volvió en el remake", 0.6, "los tres sellos"),
    ("aparece una mujer hylian", 0.5, "clip de 1996-97 con la mujer"),
    ("Los fans tuvieron que rearmarla", 0.8, "clip del modelo rearmado moviéndose"),
    ("Soy Saria, de los Kokiri", 0.6, "texto beta de Saria (japonés + traducción)"),
    ("tan a medio hacer que Link se cae al vacío", 0.8, "clip del Bosque Kokiri viejo de 2020"),
    ("Como las minas terrestres", 0.6, "texto beta de las minas"),
    ("a ocho por ochenta rupias", 0.6, "contador 80 rupias"),
    ("Son tus flechas de luz", 0.5, "abanico de flechas + ficha"),
    ("ocho piezas, no cuatro", 0.3, "contador de piezas 4 → 8"),
    ("Silbaba con una hoja de hierba", 0.6, "Link y Epona / clip a caballo"),
    ("cuando quieras montar", 0.5, "texto beta de la hierba completo"),
    ("unas hierbas en forma de herradura", 0.5, "Twilight Princess + hierba de herradura"),
    ("que bajaba a un desierto lleno de Leevers", 0.6, "mapa del valle con el desierto + Leever"),
    ("detrás de la fortaleza", 0.4, "mapa del juego final con la fortaleza"),
    ("con los arbustos planos", 0.6, "clip del mapa de pruebas de flechas a caballo"),
    ("Yo soy el encargado, Ingo", 0.6, "texto beta de la Posada Preciosa"),
    ("a diez mil rupias cada uno", 0.5, "tienda: leche y huevo a 10 000"),
    ("llega a quinientas", 0.4, "cartera 500 / NO TE ALCANZA"),
    ("con una espada así en la mano", 0.6, "arte oficial de Sheik con espada"),
    ("Toca el arpa", 0.5, "clip de Sheik con el arpa / destello"),
    ("Sheik pelea con espada contra el monstruo", 0.8, "clip del remake: Sheik con espada"),
    ("Epona saltaba entre las llamas", 0.4, "mapa del rancho Lon Lon + Ingo"),
    ("Navi se ponía roja", 0.5, "clip de mayo de 1997: Navi y mira rojas"),
    ("Navi vuelve a brillar en rojo", 0.6, "clip del remake: Navi roja"),
    ("perdían su brillo", 0.5, "piedras que se apagan"),
    ("La puerta no se abre", 0.4, "puerta cerrada + texto beta"),
    ("hay una nave de Star Fox sesenta y cuatro", 0.6, "Arwing + Star Fox 64 / clip del Arwing en Hyrule"),
    ("con tres tiros de la resortera", 0.5, "clip del Arwing derribado + resortera"),
    ("cómo volaba Volvagia", 0.5, "Volvagia"),
    ("La de Fuego lanzaba un hechizo de fuego", 0.6, "medalla de Fuego encendida con llamas"),
    ("La de Hielo congelaba todo", 0.6, "medalla con copos"),
    ("Y la del Espíritu te convertía en Navi", 0.8, "medalla del Espíritu con el hada"),
    ("el Fuego de Din y el Viento de Farore", 0.5, "Fuego de Din + Viento de Farore"),
    ("a un adorno en el menú", 0.8, "medallas a gris + «adorno en el menú» + sello BORRADO"),
    ("o la leche de diez mil rupias", 0.4, "medalla + leche"),
    ("aquí tienes ese video", 0.6, "miniatura del video de lo eliminado del remake"),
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
