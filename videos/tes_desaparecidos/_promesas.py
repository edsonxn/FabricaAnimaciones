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

PROMESAS = [   # (frase ancla, + s, qué debería verse) — tes_desaparecidos, 31-dic-2026
    ('un niño ve pasar una carreta', 1.5, 'Haming en el porche de Helgen'),
    ('Minutos después, llega el dragón', 1.2, 'Alduin sobre Helgen'),
    ('Hoy, quince desaparecidos', 2, 'Atlas gancho'),
    ('Uno era el fantasma', 0.8, 'Wyndelio brillando'),
    ('Otra era la jefa', 0.8, 'Fjola'),
    ('hay una mujer que se muere', 1, 'Varona'),
    ('robando cucharas', 0.4, 'saqueando'),
    ('Lo cuenta en el Aserradero', 1, 'Aserradero de Duramen / Grosta'),
    ('detrás de una pared falsa', 1, 'pared falsa y cadena'),
    ('que entró en el túmulo', 1, 'túmulo de Paraje de Ivar'),
    ('El fantasma es él', 1, 'Wyndelio'),
    ('la última página de su diario', 1.5, 'diario (animación)'),
    ('Valdr está sentado', 1.2, 'Valdr herido'),
    ('Venían por una osa', 1, 'osa'),
    ('unos sprigganes', 0.8, 'spriggan'),
    ('te regala su daga', 0.8, 'daga de la suerte'),
    ('hay un cadáver con una nota', 1, 'Firir'),
    ('Los falmer asaltaron', 1, 'falmer'),
    ('hay una Eydis', 0.8, 'Eydis / Viejo Hroldan'),
    ('devolverle a una señora su cucharón', 1.2, 'cucharón'),
    ('tiene una botica en Soledad', 0.8, 'botica / Angeline'),
    ('Pero el capitán Aldis', 0.8, 'Aldis'),
    ('Orlando nos dice', 1.5, 'tarjeta Orlando'),
    ('lo tienen metido en un foso', 1, 'foso / Derkeeto'),
    ('Si consigue ganzúas', 1, 'ganzúas'),
    ('Para Jaguar es su mejor', 1.5, 'tarjeta Jaguar'),
    ('un borracho que se llama Ranmir', 1, 'Ranmir'),
    ('Vex es una mujer', 0.8, 'Vex'),
    ('Está en la Cueva de Hob', 1.5, 'cueva / carta'),
    ('Kiki no entendió', 1.5, 'tarjeta Kiki / espada vinculada'),
    ('Wulf busca a su hermano', 0.8, 'Wulf en la Aldea Skaal'),
    ('se convierte en hombre oso', 0.8, 'Torkild se transforma'),
    ('Gabriel cuenta que', 1.5, 'tarjeta Gabriel'),
    ('atrapada en una telaraña', 0.8, 'Selveni'),
    ('al orfanato de Riften', 0.8, 'orfanato'),
    ('Cosmic Angel lleva', 1.5, 'tarjeta Cosmic Angel'),
    ('Christer está desesperado', 1, 'Christer'),
    ('En pantalla dice', 1.2, 'líder de los bandidos'),
    ('Te da su anillo', 0.8, 'anillo de bodas'),
    ('Tecnowaifu dice', 1.5, 'tarjeta Tecnowaifu'),
    ('hay un viejo que no para', 1, 'Crescio cavando'),
    ('hace ciento noventa', 1.2, '191 rayas (animación)'),
    ('Graciano sale vivo', 0.8, 'Bloodmoon'),
    ('Gabi escribió', 1.5, 'tarjeta Gabi'),
    ('Sibbi Espino Negro', 1, 'Sibbi en la cárcel'),
    ('canta en la posada', 0.8, 'Svidi'),
    ('Zafiro es del Gremio', 1, 'Zafiro'),
    ('Su padre es Glover', 1, 'Glover Mallory'),
    ('Lo confiesa en una carta', 1, 'carta'),
    ('una piedra preciosa', 1, 'zafiro'),
    ('Es la que cuida al mago', 1.2, 'Varona / Neloth'),
    ('con tres monstruos encima', 0.8, 'engendros de ceniza'),
    ('la señal eres tú', 0.5, 'gatillo (animación)'),
    ('Se llama Haming', 0.8, 'Haming'),
    ('Su padre, malherido', 1, 'Torolf'),
    ('la choza de su abuelo', 1, 'Froki y la choza'),
    ('matará a un dragón', 0.8, 'Haming / dragón'),
    ('A cuál de los quince', 2, 'tablero con los 15'),
    ('Un jugador de Brasil', 1.8, 'tarjeta Lobo Alpha'),
    ('Pues para eso está Radio Yermo', 1.5, 'Fallout'),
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
        fo.write("# Promesas visuales — tes_desaparecidos (§R33)\n\nHoja: `previews/promesas_NN.jpg` (`python _promesas.py`).\n\n"
                 "| t | beat | la voz dice | debe verse |\n|---|---|---|---|\n")
        for frase, t, bid, que in filas:
            fo.write(f"| {int(t // 60)}:{t % 60:04.1f} | {bid} | {frase} | {que} |\n")
    for frase, t, bid, que in filas:
        print(f"{int(t // 60)}:{t % 60:04.1f}\t{bid}\t{frase}\t{que}")


if __name__ == "__main__":
    main()
