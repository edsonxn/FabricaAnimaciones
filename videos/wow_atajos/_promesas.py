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

PROMESAS = [   # (frase ancla, + s, qué debería verse) — wow_atajos, 1-ene-2027
    ('cambias de continente caminando', 0.5, 'barco volador / Zephras'),
    ('Te bajas de un barco volador', 1, 'barco volador'),
    ('tienes que estar muerto', 0.5, 'espíritu'),
    ('hay un abalorio que te lleva a Tanaris', 1, 'abalorio / Tanaris'),
    ('Estos son doce atajos', 1.5, 'anuncio de la lista'),
    ('Es un talento de Legado', 1, 'talento Volador frecuente'),
    ('Todas las rutas de vuelo', 1.5, 'grifo volando, mitad'),
    ('un veinte por ciento más rápido', 0.5, '+20 %'),
    ('unas piedras de encuentro', 1, 'piedra de encuentro'),
    ('es un brujo de nivel veinte', 1, 'brujo'),
    ('abre el portal', 0.8, 'portal de invocación'),
    ('Saimon nos mandó', 2, 'tarjeta Saimon'),
    ('la entrada de Loch Modan', 1, 'reja de Loch Modan'),
    ('esa reja te pide una llave', 1, 'llave'),
    ('al sur de Kargath', 0.8, 'mapa Tierras Inhóspitas'),
    ('ya estás en la Garganta', 0.5, 'Garganta de Fuego'),
    ('Jorge nos reclamó', 2, 'tarjeta Jorge'),
    ('Es un barco que va en sentido', 1, 'barco de la Alianza'),
    ('Sale del puerto de Menethil', 1, 'Menethil'),
    ('De Menethil a Costasur', 1, 'ruta en mapa'),
    ('no hay regreso directo', 0.5, 'ruta Auberdine'),
    ('los Claros del Río', 0.6, 'Claros del Río'),
    ('Tocan cuatro zonas', 1.5, 'cuatro zonas'),
    ('un barco que llega desde Tanaris', 1, 'barco / Tanaris'),
    ('vanfors nos escribió', 2, 'tarjeta vanfors'),
    ('la Llave de taller', 0.6, 'Llave de taller'),
    ('La suelta el Electrocutor', 1, 'Electrocutor 6000'),
    ('abres la puerta de atrás', 0.8, 'puerta trasera Gnomeregan'),
    ('la Llave de Forjatiniebla', 0.6, 'Llave de Forjatiniebla'),
    ('Se llama Franclorn Forjador', 1, 'Franclorn'),
    ('buscarlo en forma de espíritu', 0.6, 'espíritu junto a Franclorn'),
    ('a Finoso Virunegro', 0.6, 'Finoso Virunegro'),
    ('un martillo que se llama Ferrovil', 0.8, 'Ferrovil'),
    ('Arnoldo nos contó', 2, 'tarjeta Arnoldo'),
    ('el Cetro de Celebras', 0.6, 'Cetro'),
    ('la princesa Theradras', 0.5, 'Theradras'),
    ('la vara y el diamante', 0.6, 'dos piezas'),
    ('ayudas a Celebras el Redimido', 1, 'Celebras'),
    ('apareces en las Cascadas', 1, 'Cascadas del Canto de la Tierra'),
    ('el Transpondedor goblin', 0.6, 'Transpondedor'),
    ('Habla con Nogg', 0.8, 'Nogg'),
    ('habla con Sovik', 0.8, 'Sovik'),
    ('te manda con Scooty', 0.8, 'Scooty'),
    ('Te subes a la plataforma', 0.8, 'plataforma goblin'),
    ('dos abalorios de esos', 1, 'los dos abalorios'),
    ('te lleva a Gadgetzan', 0.6, 'Gadgetzan'),
    ('te lleva a Vista Eterna', 0.6, 'Vista Eterna'),
    ('Se buscan en la subasta', 1, 'subasta'),
    ('Y como jano', 2, 'tarjeta jano'),
    ('lo maneja un muerto', 0.5, 'guardián fantasma'),
    ('son una banda con dos entradas', 1, 'Cavernas del Túmulo'),
    ('hay un guardián fantasma', 0.6, 'guardián'),
    ('a la entrada de Hyjal', 0.5, 'Hyjal'),
    ('el puente de la Isla Zephras', 0.6, 'Zephras'),
    ('en su pueblo, Valanaar', 0.8, 'Valanaar'),
    ('viene de Dalaran', 0.8, 'Dalaran'),
    ('El del muelle oeste', 1, 'Mulgore'),
    ('Cruzas de un muelle al otro', 0.8, 'los dos muelles'),
    ('Si eres de la Alianza', 1, 'guardias de la Horda'),
    ('Doce atajos: un talento', 1.5, 'resumen'),
    ('los diez premios ocultos', 0.8, 'cierre'),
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
        fo.write("# Promesas visuales — wow_atajos (§R33)\n\nHoja: `previews/promesas_NN.jpg` (`python _promesas.py`).\n\n"
                 "| t | beat | la voz dice | debe verse |\n|---|---|---|---|\n")
        for frase, t, bid, que in filas:
            fo.write(f"| {int(t // 60)}:{t % 60:04.1f} | {bid} | {frase} | {que} |\n")
    for frase, t, bid, que in filas:
        print(f"{int(t // 60)}:{t % 60:04.1f}\t{bid}\t{frase}\t{que}")


if __name__ == "__main__":
    main()
