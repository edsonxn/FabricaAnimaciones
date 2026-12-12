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

PROMESAS = [   # (frase ancla, + s, qué debería verse) — tes_dialogos_cambian, 11-dic-2026
    ("Número veinte: Hadvar", 2.0, "Hadvar (Atlas o clip)"),
    ("Al principio del juego, al bajar de la carreta", 1.0, "Hadvar con la lista en Helgen"),
    ("En el mercado de Riften, Brynjolf", 1.0, "Brynjolf en el mercado"),
    ("Y si en ese primer encargo", 1.0, "Brynjolf + caja de diálogo"),
    ("En La Abeja y el Aguijón", 1.0, "Vulwulf / la posada"),
    ("Si eres imperial", 1.0, "selector Vulwulf: Imperial"),
    ("Te muerde un vampiro, y Skyrim", 1.5, "at_p18: cédula tachada + «Trámites para dejar de ser nórdico»"),
    ("En Jorrvaskr, con los Compañeros", 1.0, "Jorrvaskr / el Círculo"),
    ("Pregúntale a Aela", 0.5, "Aela"),
    ("Hasta Nazeem tiene más variedad", 0.5, "Nazeem"),
    ("Isran, el jefe, te mira", 1.0, "Isran"),
    ("busca a Falion", 0.4, "Falion"),
    ("Harkon te ofrece su sangre", 0.5, "Harkon"),
    ("en el muelle, antes de entrar", 0.6, "Serana en el muelle"),
    ("aparece una opción que dice", 1.0, "menú con «Estoy casado. (Mentira)»"),
    ("junto a la estatua de Talos, Heimskr", 1.0, "Heimskr predicando"),
    ("El borracho", 0.6, "selector desnudo: Borracho + clip de desnudo"),
    ("Muiri te pide", 0.6, "Muiri"),
    ("Los guardias lo reconocen", 0.6, "guardia de Ventalia / Aegisbane"),
    ("te toca hablar con Delvin", 0.6, "Delvin en el Flagon"),
    ("la Penitus Oculatus", 0.6, "armadura Penitus Oculatus"),
    ("Mago Dragón nos escribió", 0.6, "comentario de Mago Dragón"),
    ("reformar el santuario de Lucero del Alba", 0.8, "santuario reformado"),
    ("un guardia mira la puerta negra", 0.8, "puerta negra / guardia de Lucero del Alba"),
    ("Casi todos conocen a Maven", 0.6, "Maven"),
    ("en su torre de Tel Mithryn, Neloth", 0.8, "Neloth / Tel Mithryn"),
    ("en el Templo de Mara, en Riften", 0.6, "boda en el Templo de Mara"),
    ("los guardias de todo Skyrim tienen frases nuevas", 0.6, "guardia"),
    ("primero alguien tiene que matar a Grelod", 0.6, "Grelod / orfanato"),
    ("Luego Constance, la nueva cuidadora", 0.8, "Constance"),
    ("Tsun guarda el puente de hueso de ballena", 0.8, "Tsun / el puente"),
    ("o Ruiseñor del Gremio", 0.6, "currículum con las facciones"),
    ("ahí están. Galmar te reconoce", 0.6, "Galmar en Sovngarde"),
    ("Ulfric, en cambio", 0.6, "Ulfric en Sovngarde"),
    ("Radio Yermo, nuestro canal hermano", 0.8, "Radio Yermo"),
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
