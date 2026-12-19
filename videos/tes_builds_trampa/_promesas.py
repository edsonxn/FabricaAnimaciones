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

PROMESAS = [   # (frase ancla, + s, qué debería verse) — tes_builds_trampa, 18-dic-2026
    ("En Skyrim hay un error de suma", 0.8, "MG suma_mal: aguja ×1 → placas de las 2 ventajas"),
    ("tus espadas van más rápido", 0.8, "suma_mal: aguja en zona roja ×3,05 + sello"),
    ("Hay un escudo que para entero", 0.8, "Anulador de hechizos (pegatina) / aliento de dragón"),
    ("Y un hombre lobo que se transforma", 0.8, "hombre lobo / anillo de Hircine"),
    ("Hoy, diez builds de Skyrim", 0.8, "Atlas gancho: Skyrim con los 10 lugares"),
    ("Número diez. El gato boxeador", 0.6, "aviso n.º 10 + khajiita"),
    ("pegan cinco veces y media", 0.4, "barras garras: 4 / 16 / 22 MENTIRA"),
    ("Bajo Riften, en La Ratonera", 1.0, "Atlas La Ratonera / Gian el Puño"),
    ("Cincuenta por golpe", 0.4, "Atlas at_p10: 50 / 100 a fuego"),
    ("no sirven para los puños", 0.4, "MG build gato resumen + A UNA MANO NO SUMA"),
    ("Y un truco", 1.0, "Atlas at_p10: daga + puño"),
    ("Número nueve. El berserker", 0.6, "aviso n.º 9"),
    ("Su poder racial, la Ira del berserk", 0.8, "ficha Ira del berserk / orco con hacha"),
    ("En Solstheim, en el Túmulo de Kolbjorn", 1.0, "Atlas Kolbjorn / libro negro"),
    ("Súmale Limpieza", 0.8, "Atlas at_p9: barra de aguante que no se mueve"),
    ("Y un error que nadie arregló", 0.8, "ficha hacha orca 8 s / sangrado"),
    ("Mariano dice que casarse", 0.8, "tarjeta com Mariano"),
    ("Número ocho. El arsenal de Oblivion", 0.6, "aviso n.º 8"),
    ("Un bretón con Arco vinculado", 0.8, "bretón + Arco vinculado"),
    ("El tomo está en la prisión", 1.0, "Atlas Fuerte Amol / cubo y linterna"),
    ("cada disparo hace cuarenta y ocho", 0.4, "Atlas at_p8: flechas a cárcel / Cidhna / embajada"),
    ("el arco espanta a los no muertos", 0.4, "MG build arsenal resumen"),
    ("Pokethor se ofreció", 0.8, "tarjeta com Pokethor"),
    ("Número siete. El cazador del Alba", 0.6, "aviso n.º 7"),
    ("ya pega diecinueve", 0.4, "barras ballesta 19 / 19 / 22"),
    ("En el Fuerte Guardia del Alba", 1.0, "Atlas Fuerte Guardia del Alba / Sorine"),
    ("Cada virote ignora la mitad", 0.8, "Atlas at_p7: 4 dianas, caen 3"),
    ("el doble de la armadura máxima", 0.4, "MG tope: 667 → 1 334"),
    ("Davi nos escribe desde Brasil", 0.8, "tarjeta com Davi"),
    ("Número seis. El petrificador", 0.6, "aviso n.º 6"),
    ("toda la sala cae al suelo", 0.4, "Parálisis masiva funcionando (clip)"),
    ("la piedra ofidia", 0.8, "Atlas piedra ofidia"),
    ("la armadura de Ahzidal", 0.8, "Atlas / Ahzidal"),
    ("les puedes robar lo que sea", 0.4, "robo a paralizado (clip) + ficha 0 %"),
    ("Rey Martillo cuenta", 0.8, "tarjeta com Rey"),
    ("Número cinco. El ejército", 0.6, "aviso n.º 5"),
    ("En la Vigilia de Saering", 1.0, "Atlas Vigilia de Saering + dragón"),
    ("Súmale a Durnehviir", 0.8, "Durnehviir (pegatina)"),
    ("Y la piedra ritual", 1.0, "Atlas piedra ritual / muertos peleando"),
    ("Francisco dice que nos equivocamos", 0.8, "tarjeta com Francisco"),
    ("Número cuatro. La voz", 0.6, "aviso n.º 4"),
    ("el Amuleto de Talos", 0.4, "MG recarga 45 → 36"),
    ("Esta build espera dieciocho segundos", 0.6, "Barbas Grises / grito"),
    ("Y la máscara Morokei", 0.8, "Morokei (pegatina)"),
    ("viajas al pasado por Konahrik", 0.8, "Konahrik (pegatina)"),
    ("tu Fus Ro Dah desintegra", 0.6, "grito que desintegra (clip)"),
    ("Somos siete mil novecientos", 0.8, "campaña suscripción"),
    ("Arpegius volvió a jugar Skyrim", 0.8, "tarjeta com Arpegius"),
    ("Número tres. El muro", 0.6, "aviso n.º 3"),
    ("lo ganas matando a Orchendor", 0.8, "Orchendor / Bthardamz"),
    ("Al bloquear, levanta una custodia", 0.8, "ficha custodia 50 + bloqueo de aliento (clip)"),
    ("te entran seis", 0.4, "MG filtro: 1 000 → 6"),
    ("ni siquiera te mueve", 0.2, "Fus Ro Dah draugr contra el escudo (clip)"),
    ("Xavier nos recuerda", 0.8, "tarjeta com Xavier"),
    ("Número dos. El torbellino", 0.6, "aviso n.º 2"),
    ("En el Cráter del Diente de Dragón", 1.0, "Cráter + muro de palabras"),
    ("El juego te da el triple", 0.4, "suma_mal torbellino ×3,05 TRAMPA"),
    ("se recarga en dieciocho segundos", 0.6, "MG recarga ciclo 15/3"),
    ("Virginia dice que no hagamos caso", 0.8, "tarjeta com Virginia"),
    ("Y el número uno. El lobo de Hircine", 0.6, "aviso n.º 1"),
    ("en la Gruta del Hombre Hinchado", 0.8, "Gruta / cacería de Hircine"),
    ("a doscientos cuarenta", 0.3, "barras zarpazo 80 / 160 / 240"),
    ("La forma dura dos minutos", 0.8, "ficha 2:30 + devorar cadáver (clip)"),
    ("Y el Aspecto de dragón", 0.4, "MG build bestia (manto, ébano, aspecto)"),
    ("Un hombre lobo en llamas", 0.8, "hombre lobo en llamas (clip)"),
    ("Y la ironía", 0.8, "ficha la ironía / khajiita"),
    ("Runa Caída, nuestro canal hermano", 0.8, "pegatina Runa Caída"),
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
