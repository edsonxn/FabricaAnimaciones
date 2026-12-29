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

PROMESAS = [   # (frase ancla, + s, qué debería verse) — tes_enemigos_mal, 29-dic-2026
    ('En Skyrim hay un enemigo completamente ciego', 1.5, 'falmer'),
    ('Y tú apagas la antorcha', 0.8, 'antorcha / cueva oscura'),
    ('Hay otro que se cura', 1.0, 'trol'),
    ('Y hay un gigante de metal', 1.2, 'centurión enano'),
    ('Hoy, quince enemigos', 2.2, 'Atlas: los 15 brotan del mapa'),
    ('Están por todo el mapa', 2.0, 'Atlas gancho'),
    ('Quédate hasta el número uno', 1.0, 'dragón'),
    ('Se abre el ataúd', 1.0, 'draugr saliendo del sarcófago'),
    ('Mientras se levanta, no puede', 1.5, 'draugr levantándose + página'),
    ('Y guarda el veneno', 1.0, 'veneno / draugr'),
    ('Le das el último espadazo', 1.5, 'atronach de llamas'),
    ('explota siempre que muere', 0.8, 'explosión del atronach'),
    ('Hielo, que es lo que más le duele', 1.5, 'página atronach / hielo'),
    ('Ves unas lucecitas', 1.0, 'fuegos fatuos'),
    ('lo que hace salir a la madre', 1.0, 'madre fatua'),
    ('Con ellas, se copia', 1.2, 'madre fatua y sus sombras'),
    ('Es un bicho gigante que escupe', 1.0, 'cascarudo'),
    ('El escupitajo te sigue', 1.0, 'cascarudo escupe'),
    ('Busca agua', 1.0, 'agua / arco / página'),
    ('a los robots enanos, rayo', 0.6, 'bastón de rayos / esfera'),
    ('El rayo le hace exactamente', 1.5, 'página esfera'),
    ('la araña enana, también explota', 0.8, 'araña enana'),
    ('veneno en la espada, y ajo', 0.8, 'ajo / vampiro'),
    ('hay un vampiro que vende', 1.0, 'Feran Sadri'),
    ('Lo que funciona es el fuego', 1.5, 'página vampiro'),
    ('cualquier arma de plata', 0.8, 'espada de plata'),
    ('Thunderking no piensa', 1.5, 'tarjeta Thunderking / Serana'),
    ('Sales corriendo en línea recta', 1.0, 'gato sable'),
    ('Corre muchísimo, pero gira', 1.5, 'página gato sable'),
    ('Milo convenció', 1.5, 'tarjeta Milo / gallina'),
    ('Esa gallina ha retirado', 0.8, 'gallina'),
    ('Se agacha, empieza a brillar', 0.8, 'spriggan curándose'),
    ('de cada golpe solo le entra', 1.5, 'MG una de diez'),
    ('Cuando termine, fuego', 0.8, 'página spriggan / fuego'),
    ('Gotik nos dice', 1.5, 'tarjeta Gotik'),
    ('Y si oyes un oso', 0.8, 'oso'),
    ('Apagas la antorcha, te arrimas', 1.0, 'cueva oscura / falmer'),
    ('Es ciego. Lo único', 0.8, 'falmer'),
    ('Y lo que te delata es correr', 1.5, 'MG oído'),
    ('Gavy escribe', 1.5, 'tarjeta Gavy'),
    ('Y él flota hacia atrás', 1.0, 'sacerdote dragón'),
    ('arrincónalo', 0.8, 'página sacerdote'),
    ('la tapa sale volando', 0.6, 'tapa del sarcófago'),
    ('Ozzymandiaz nos pide', 1.5, 'tarjeta Ozzymandiaz'),
    ('Lo ves despertar', 1.0, 'centurión enano'),
    ('Pégate a él', 1.5, 'página centurión'),
    ('el grito de Fuerza implacable', 0.8, 'grito / centurión'),
    ('Le pegas, te alejas', 1.0, 'trol'),
    ('El trol se cura solo', 1.5, 'MG la vida que regresa'),
    ('además le frena la curación', 0.8, 'MG con fuego'),
    ('Pirulo Tropical lleva a', 1.5, 'tarjeta Pirulo / Farkas'),
    ('Y Andrés nos escribió', 1.5, 'tarjeta Andrés'),
    ('Ves una estatua', 1.0, 'gárgola de piedra'),
    ('El truco es Trampa de alma', 2.5, 'MG escáner'),
    ('Te busca cuando llegas', 1.0, 'guerrero de ébano'),
    ('Y el que se muere eres tú', 1.5, 'MG rebote'),
    ('la Cuchilla de Mehrunes', 1.0, 'Cuchilla de Mehrunes'),
    ('Aterriza, corres hacia él', 1.0, 'dragón aterrizando'),
    ('ahí es donde muerde', 0.8, 'MG dragón desde arriba'),
    ('Ponte a un lado', 1.4, 'MG: tu sitio'),
    ('Cuando le quitas la mitad', 1.0, 'dragón cae'),
    ('Pablo nos pidió', 1.5, 'tarjeta Pablo / dragón legendario'),
    ('Quince enemigos, y a casi todos', 3.0, 'MG hoja para captura'),
    ('Zuko dice', 1.5, 'tarjeta Zuko / Serana'),
    ('Radio Yermo, nuestro canal', 1.0, 'Fallout + logo Radio Yermo'),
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
        fo.write("# Promesas visuales — tes_enemigos_mal (§R33)\n\nHoja: `previews/promesas_NN.jpg` (`python _promesas.py`).\n\n"
                 "| t | beat | la voz dice | debe verse |\n|---|---|---|---|\n")
        for frase, t, bid, que in filas:
            fo.write(f"| {int(t // 60)}:{t % 60:04.1f} | {bid} | {frase} | {que} |\n")
    for frase, t, bid, que in filas:
        print(f"{int(t // 60)}:{t % 60:04.1f}\t{bid}\t{frase}\t{que}")


if __name__ == "__main__":
    main()
