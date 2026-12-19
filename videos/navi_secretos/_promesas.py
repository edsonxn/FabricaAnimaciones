# -*- coding: utf-8 -*-
"""PROMESAS VISUALES (regla 5-nov-2026): cuadro real (clip + capa de efectos) en el segundo en que la voz dice cada frase.
previews/promesas_NN.jpg (12 por hoja). Las frases y lo que debería verse: PROMESAS de abajo (copiadas a promesas.md).
    python _promesas.py            (desde la carpeta del video)"""
import sys; sys.stdout.reconfigure(encoding="utf-8")
import os
import sys

import cv2
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
sys.path.insert(0, AQUI)   # el efectos.py del video, no nucleo/efectos.py
import secuencia_fx as SF  # noqa: E402

PROMESAS = [   # (frase ancla, + s, qué debería verse) — navi_secretos, 18-dic-2026 (= promesas.md)
    ('Esta hada te gritó', 0.6, 'Navi (reliquia) + clip de Navi gritando'),
    ('Y su propio creador', 0.5, 'Miyamoto'),
    ('sin ver los nombres', 0.5, 'audición a ciegas: casillas ACTOR ?'),
    ('volvió a elegir a alguien de 1998', 0.8, 'la casilla volteada N64 · 1998'),
    ('Empecemos por el bosque', 0.6, 'Link niño + Kokiri + Saria / clip del Bosque Kokiri'),
    ('una lucecita que se ve desde lejos', 0.4, 'hadas sobre el bosque a oscuras'),
    ('El niño aparece cuando te acercas', 0.8, 'los Kokiri aparecen bajo sus hadas'),
    ('el protagonista es el único que no', 0.6, 'Link SIN HADA'),
    ('lo llamó Sistema de Navegación de Hadas', 0.8, 'SISTEMA DE NAVEGACIÓN DE HADAS tecleado'),
    ('Un compañero lo resumió', 1.0, 'N-A-V-I saltan y forman NAVI'),
    ('Él quería una niña hada', 0.8, 'boceto de niña hada → bola de luz con alas'),
    ('El Retoño del Árbol Deku te cuenta', 0.5, 'Retoño del Árbol Deku'),
    ('una hylian herida en una guerra', 0.6, 'ficha: Link es hylian'),
    ('Amarillo para los enemigos', 0.5, 'Navi amarilla sobre el Keese'),
    ('Azul para la gente', 0.5, 'Navi azul sobre Saria'),
    ('Y verde para todo', 0.5, 'Navi verde sobre el cofre'),
    ('exactamente del mismo amarillo', 0.6, 'Rey Dodongo = Keese, MISMO AMARILLO'),
    ('un modo extra llamado Navi Trackers', 0.5, 'Four Swords Adventures + ficha Navi Trackers'),
    ('es Tetra, la pirata de Wind Waker', 0.4, 'Tetra'),
    ("Tetra's Trackers", 0.5, "ficha Tetra's Trackers"),
    ("En Majora's Mask tu hada es Taya", 0.6, 'Taya y Navi en abanico'),
    ('Pero Taya tiene un hermano, Tael', 0.4, 'Tael'),
    ('ya andaba con el Skull Kid', 0.5, 'Skull Kid'),
    ('Los niños de la banda de los Bombers', 0.8, 'los Bombers / clip de Ciudad Reloj'),
    ('qué hace Taya contigo', 0.8, 'caja: ¿Qué hace Taya contigo?'),
    ('Navi no. Falso', 0.5, 'sello FALSO'),
    ('En lo alto del Castillo de Ganon', 0.8, 'mapa: Castillo de Ganon'),
    ('Navi te avisa que no puede acercarse', 0.8, 'caja: no puedo acercarme'),
    ('Sin Navi, no hay a quién fijar', 0.4, 'ficha Fijar = hada'),
    ('contra Ganon, la bestia', 0.5, 'Ganon / clip de la pelea'),
    ('Shigeru Miyamoto', 0.3, 'Miyamoto (puesto n.º 5)'),
    ('En una entrevista de 1999', 0.6, 'legajo Miyamoto 1999'),
    ('la dejaron tonta a propósito', 0.4, 'ficha Tonta a propósito'),
    ('Eiji Aonuma la defendió', 0.5, 'Aonuma'),
    ('Gastón Berjano nos dejó esto', 0.8, 'tarjeta del comentario de @GastonBerjano'),
    ('Si vas a subir, cuidado', 0.6, 'caja: el aviso de la barca'),
    ('En la Caverna de Hielo', 0.5, 'ficha Caverna de Hielo'),
    ('Y en el Templo del Fuego', 0.5, 'ficha Templo del Fuego'),
    ('qué tanto estás mirando', 0.5, 'caja: ¿qué tanto estás mirando?'),
    ('Navi sale volando por la ventana', 0.6, 'mapa Templo del Tiempo / clip de Navi saliendo'),
    ('buscando a un amigo querido', 0.5, "legajo: prólogo de Majora's Mask"),
    ('Link vagó meses buscándola', 0.4, 'ficha Meses buscándola'),
    ('Navi estaba celosa de Zelda. Que dentro', 0.4, 'Navi y Zelda en abanico'),
    ('Link, te quiero', 0.5, 'caja del manga: Link… te quiero'),
    ('la escena del jardín del castillo', 0.6, 'Zelda / clip del jardín'),
    ('Escuchaban sin saber', 0.5, 'audición del remake: casillas boca abajo'),
    ('había hecho el mismo personaje', 0.6, 'casilla volteada N64 · 1998'),
    ('Kaori Mizuhashi', 0.5, 'ficha Kaori Mizuhashi (sin confirmar)'),
    ('Navi por fin regresó', 0.3, 'Navi 1998 → 2026'),
    ('los 12 mitos del recreo', 0.6, 'miniatura del video de los mitos'),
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
