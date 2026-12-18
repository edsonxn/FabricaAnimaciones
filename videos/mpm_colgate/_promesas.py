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

PROMESAS = [   # (frase ancla, + s, qué debería verse) — mpm_colgate, 18-dic-2026 (= promesas.md)
    ('sale una tira perfecta', 1.5, 'pasta con rayas (comercial MX)'),
    ('Y alguna vez te preguntaste', 1.5, '3D rayas'),
    ('adentro hay un solo hueco', 0.5, '3D rayas: un solo hueco'),
    ('por la parte de abajo', 0.4, 'tubos de cabeza / 3D llenado'),
    ('nueve mil millones de tubos al año', 0.4, 'cifra 9 000 millones'),
    ('ese contador son los tubos', 0.6, 'contador de la esquina'),
    ('Todo empieza en Nueva York', 0.8, 'mapa Nueva York'),
    ('Un joven, William Colgate', 0.8, 'retrato William Colgate'),
    ('venía en un frasco', 0.6, 'frasco 1873'),
    ('la pasta en tubo plegable', 0.6, 'tubo plegable 1896'),
    ('De estaño, y luego de plomo', 0.4, 'sellos ESTAÑO / PLOMO'),
    ('la del jabón Palmolive', 0.4, 'jabón Palmolive'),
    ('empieza a cotizar en la bolsa', 0.8, 'bolsa de Nueva York'),
    ('suscríbete', 0.4, 'SUSCRÍBETE'),
    ('Cofia, bata y zapatos', 0.6, 'cofia, bata, zapatos'),
    ('Estación uno: los ingredientes', 0.5, 'plano de la línea · estación 1'),
    ('en tolvas de acero', 0.4, 'tolvas Servolift (Morristown)'),
    ('Es agua', 0.4, 'vaso: capa de agua'),
    ('piedra caliza molida muy fina', 0.4, 'vaso: carbonato + piedra caliza'),
    ('Estación dos: el pesado', 0.5, 'estación 2 · báscula'),
    ('junto con sorbitol o glicerina', 0.4, 'pasos base líquida'),
    ('se quede quieta sobre el cepillo', 0.3, 'tira sobre el cepillo'),
    ('se hace grumos', 0.5, 'grumo tachado'),
    ('Aquí entra el flúor', 0.6, 'pasos activos: flúor'),
    ('y la sacarina', 0.5, 'sacarina'),
    ('se mezcla al vacío', 0.4, '3D mezcla al vacío'),
    ('las burbujas suben y desaparecen', 0.3, '3D burbujas'),
    ('Sí, detergente', 0.4, 'detergente / espuma'),
    ('Cuántos tubos de pasta de dientes', 1.0, 'trivia A/B/C'),
    ('en su propio tanque', 0.4, 'tanques por color'),
    ('lo patentó un inventor estadounidense en 1955', 0.6, 'patente 1955'),
    ('La propia Colgate patentó su versión', 0.8, 'patente 1990'),
    ('Ni tubitos', 0.5, 'sellos SIN TUBITOS'),
    ('acomodados como rebanadas de pizza', 0.3, '3D rayas: rebanadas'),
    ('avanza en bloque', 0.3, 'AVANZA EN BLOQUE'),
    ('llenan tubos transparentes de prueba', 0.6, 'mapa Inglaterra + tubos de prueba (CNN)'),
    ('medio gris', 0.3, 'MEDIO GRIS'),
    ('una capa delgadísima de aluminio', 0.3, '3D tubo / lámina'),
    ('se suelda la orilla', 0.3, '3D tubo soldado'),
    ('Estación nueve: el cuadrito', 0.6, 'estación 9 · cuadrito'),
    ('un sensor de luz encuentra', 0.6, '3D ojo: sensor'),
    ('el tubo se va para afuera', 0.4, 'rechazo'),
    ('Los tubos van de cabeza', 0.5, '3D llenado de cabeza'),
    ('unas mordazas la aplastan', 0.3, 'mordazas de sellado'),
    ('un robot las acomoda en tarimas', 0.4, 'robot paletizador'),
    ('está en Morristown, Tennessee', 0.4, 'mapa Morristown'),
    ('Son unos diecisiete mil tubos por minuto', 0.6, 'cuenta 17 000 por minuto'),
    ('cuarenta y uno de', 0.6, '41 de cada 100'),
    ('Solo detrás de Coca-Cola', 0.4, 'podio Kantar 2018'),
    ('seis de cada diez hogares', 0.5, 'hogares 6 de 10'),
    ('un detergente la pasó', 0.4, 'podio 2025'),
    ('veinte mil trescientos ochenta y dos millones', 0.8, 'cifra 20 382 M'),
    ('Es comida para perro y gato', 0.4, 'barras + Hill\'s'),
    ('unos sesenta le quedan', 0.5, 'cuenta del margen'),
    ('Su gran rival es Crest', 0.6, 'Crest'),
    ('casi cuatro mil ochocientos millones', 0.6, 'mapa Latinoamérica / México'),
    ('cumplió cien años en el país', 0.3, '100 AÑOS'),
    ('su planta de Guanajuato', 0.6, 'mapa Guanajuato'),
    ('cien mil metros cuadrados', 0.6, 'CEDIS 100 000 m2'),
    ('incluso sale pasta para Estados Unidos', 0.4, 'HECHA EN MÉXICO PARA EE. UU.'),
    ('se le dice la Colgate', 0.4, 'LA COLGATE'),
    ('nada menos que Hugo Sánchez', 0.6, 'Hugo Sánchez grande'),
    ('la Colgate Total Clean Mint', 0.5, 'Clean Mint + COFEPRIS'),
    ('En Uruguay', 0.6, 'Uruguay'),
    ('el verde significa natural', 0.5, 'ojo mito: colores'),
    ('Es la marca para el sensor', 0.5, 'ojo mito: FALSO / sensor'),
    ('Un solo hueco, y la física', 0.6, 'UN SOLO HUECO'),
    ('el jugo de naranja sabe horrible', 0.6, 'jugo de naranja'),
    ('Por el detergente de la espuma', 0.6, 'pasos jugo'),
    ('ocho de cada diez dentistas', 0.6, '8 de 10 dentistas'),
    ('es de unos chicles sin azúcar', 0.4, 'chicles'),
    ('un escudo invisible llamado Gardol', 0.4, 'Gardol (comercial)'),
    ('tenías que entregar el tubo viejo', 0.4, 'tubo viejo / guerra'),
    ('La respuesta de la trivia: la B', 0.6, 'trivia: B'),
    ('Y el contador de la esquina', 0.6, 'MÁS DE 200,000'),
    ('dime cuál en los comentarios', 0.4, 'comenta'),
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
