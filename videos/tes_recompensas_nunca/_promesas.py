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

PROMESAS = [   # (frase ancla, + s, qué debería verse) — tes_recompensas_nunca, 16-dic-2026
    ("tu Desgarradora gélida congela con cinco", 0.8, "Desgarradora + 5 de escarcha (Atlas gancho)"),
    ("Brynjolf te regala este amuleto", 0.8, "Brynjolf / amuleto"),
    ("Hay siete versiones", 0.8, "7 versiones del amuleto (Atlas ruleta)"),
    ("la Hoja de Falkreath, la de Haafingar", 0.8, "armas de thane"),
    ("Hugo, aquí tienes las nueve comarcas", 1.0, "las 9 comarcas con su arma en el mapa (promesa a Hugo)"),
    ("Balgruuf te nombra thane", 0.6, "Balgruuf / el hacha"),
    ("Róbale antes de ir a la Atalaya", 0.6, "robar a Balgruuf"),
    ("Falk Barba de Fuego te encarga", 0.6, "Falk / Palacio Azul"),
    ("A nivel bajo, diez por ciento", 0.8, "Escudo 10 % → 30 % (Atlas tramos)"),
    ("Está en la armería del Templo", 0.8, "Azote sobre la mesa de la armería"),
    ("Sara nos escribió", 0.8, "comentario de Sara"),
    ("matas a Miraak en Apocrypha", 0.6, "pelea final con Miraak"),
    ("se fijan cuando aparece el cadáver", 0.6, "cadáver de Miraak / tramos"),
    ("Está en la Cripta del Páramo Gélido", 0.8, "Cripta / Filo Lívido"),
    ("si la vuelves a dejar en su pedestal", 0.8, "pedestal del Filo Lívido"),
    ("Te la da Karliah en Respuestas difíciles", 0.6, "Karliah da la Hoja"),
    ("Vexxjess ya va por el nivel", 0.6, "comentario de Vexxjess"),
    ("Coraza, guantes, capucha y botas", 0.6, "armadura de Ruiseñor"),
    ("el set se fija al empezar", 0.8, "MG fijación: se fija al empezar la misión"),
    ("Y las botas: a nivel bajo", 1.0, "botas 295 → 5 434"),
    ("Jesús volvió a Skyrim", 0.6, "comentario de Jesús"),
    ("Fernando dice que es una pena", 0.6, "comentario de Fernando"),
    ("Somos siete mil ochocientos", 0.6, "campaña: suscríbete"),
    ("Karliah te lo da al terminar Percepción ciega", 0.6, "Arco de Ruiseñor / Irkngthand"),
    ("Suena como uno normal", 0.6, "ficha oculta: suena como arco normal"),
    ("Fafebb nos escribe desde Brasil", 0.6, "comentario de Fafebb"),
    ("Se lo quitas a Sigdis Gauldurson", 0.8, "pelea con Sigdis"),
    ("El hermano que se multiplica en clones", 0.6, "clones de Sigdis"),
    ("te lo da Savos Aren", 0.6, "Savos Aren da el aro"),
    ("le toca la peor versión", 0.6, "MG congelado: aro +20"),
    ("en una vitrina de la Hacienda", 0.6, "vitrina de la Desgarradora / Riftweald"),
    ("saltar al tejado desde el templo de Mara", 0.8, "salto al tejado"),
    ("José se bajó Skyrim", 0.6, "comentario de José"),
    ("Se la quitas a Mikrul Gauldurson", 0.6, "pelea con Mikrul"),
    ("los espíritus de los hermanos vuelven a pelear", 0.8, "espíritus de los Gauldur en la Roca de la Cuenca"),
    ("Las armas de los Gauldur no se fijan", 0.8, "armas de los Gauldur"),
    ("A Saarthal, por ejemplo", 1.5, "MG cascada: 4 mazmorras a la vez"),
    ("Savos Aren te da el aro de alumno", 0.6, "Savos / aro"),
    ("la Hoja de ébano y la Hoja del juramento", 0.8, "los falsos: Hoja de ébano / Bolar"),
    ("Eumir pregunta", 0.6, "comentario de Eumir"),
    ("y Darian pide videos de mods", 0.6, "comentario de Darian"),
    ("Runa Caída, nuestro canal hermano", 1.0, "Runa Caída + Elden Ring"),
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
