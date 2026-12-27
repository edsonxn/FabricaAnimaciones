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

PROMESAS = [   # (frase ancla, + s, qué debería verse) — fls_fricks, 26-dic-2026
    ('over a billion silver', 0.6, 'T1: la bóveda se vacía sola + 1,000,000,000+'),
    ('Nobody drew a sword', 0.6, 'T1: guardias con armas guardadas'),
    ('The guild voted them in', 0.6, 'T1: el pasillo aplaude'),
    ('they left a note', 0.8, 'T1: el pergamino al atril'),
    ('wearing, and everything', 0.4, 'T2a: le quitan la ropa'),
    ('Your sword', 0.4, 'T2a: la espada cambia de mano'),
    ('almost nobody lasts out here alone', 1, 'un jugador emboscado'),
    ('You join a guild', 0.6, 'grupo de gremio montado'),
    ('build their own bases', 0.8, 'T2b: escondites en el mapa + THE QUEEN UPDATE'),
    ('with a bank inside', 0.6, 'T2b: el banco por dentro'),
    ('Walls keep your enemies out', 0.6, 'T2b: asalto al portón'),
    ('was called Fricks', 0.6, 'letrero FRICKS + gremio reunido'),
    ('It took in beginners', 0.6, 'T3a: novatos'),
    ('an alliance called CLAP', 0.8, 'T3a: telas CLAP'),
    ('runs on applause', 0.5, 'T3a: candado por palmada'),
    ('One member turned out', 1.2, 'un jinete dentro del escondite, sin nombre'),
    ('They joined the events', 0.6, 'T3b: torneo'),
    ('Then came the vote', 0.6, 'T3b: votación'),
    ('votes had been bought', 0.4, 'T3b: monedas + SUSPECTED'),
    ('stores start going empty', 0.8, 'T4a: estantes vacíos'),
    ('Nobody storms the gate', 0.6, 'T4a: puerta en calma'),
    ('An officer is moving', 0.8, 'T4a: carreta saludada'),
    ('in their own Discord', 0.4, 'banco del gremio (clip)'),
    ('past one billion silver', 0.6, 'cifra 1,000,000,000+'),
    ('five hundred of them', 0.6, 'T4b: 500 novatos + cifra'),
    ('Now, the note', 1, 'caballero leyendo un pergamino'),
    ('robbing it had been', 0.6, 'la nota, 2.a línea'),
    ('the alliance had enemies', 0.8, 'la nota + guarida enemiga'),
    ('many rats in', 0.6, 'la nota, cita en rojo'),
    ('remove their Discord permissions', 0.8, 'la nota, última línea'),
    ('has to have principles', 0.4, 'letrero: robado / perdonado'),
    ('a master spy', 0.6, 'figuras encapuchadas de noche'),
    ('lost a mammoth in battle', 0.8, 'T5a: cae el mamut'),
    ("shut out of the guild's", 1, 'balanza + gran batalla'),
    ('stormed off for five days', 0.8, 'balanza, 3.a tira'),
    ('an open chest', 0.4, 'cofre + balanza'),
    ('A spy who waited', 0.8, 'T5b: cuarto del paciente'),
    ('exactly as empty', 0.4, 'T5b: el cofre vacío'),
    ("every bank robber's", 0.8, 'buey cargado de botín'),
    ('The community banned them', 0.8, 'letrero BANNED + mercado'),
    ('The big guilds said no', 0.6, 'jinete solo'),
    ('three day cooldown', 0.6, 'letrero 3-DAY COOLDOWN'),
    ('cheating, or exactly', 0.6, 'emboscada'),
    ('filled its chests with gear', 0.6, 'T6: cofres llenándose'),
    ('Bring it back', 0.6, 'THE DEAL, 3 sellos'),
    ('Then a hundred', 0.8, 'recompensa ×100'),
    ('was zero', 0.7, 'SETS RETURNED: 0'),
    ("They hadn't died", 0.4, 'pelea / muerte'),
    ('Because I can', 0.5, 'letrero BECAUSE I CAN'),
    ('The guild is called EQMS', 0.6, 'grabación, nombres tapados'),
    ('Watch the number at the bottom', 1.2, 'valor del cofre, acercándose'),
    ('Three point six billion', 0.6, '3.62 b'),
    ('One point eight', 0.6, '1.85 b'),
    ('Eight hundred million', 0.6, '810 m'),
    ('Weapons Empty', 0.6, 'tabla: armas EMPTY'),
    ('more than nine billion', 0.6, 'tabla: 9.28 B'),
    ("It's destroyed", 0.6, 'ventana «destroy the item»'),
    ('Guildmates ride past', 0.8, 'compañero montado, nombre tapado'),
    ("the guild's own guards send", 1.6, 'línea de los guardias en el chat'),
    ('title says fifteen billion', 0.8, 'TITLE SAYS 15 B'),
    ('let you hire an army', 0.6, 'ejército'),
    ('deadliest weapon is trust', 0.7, 'R: la llave'),
    ('the sore loser Tell', 0.4, 'jugadores en la nieve'),
    ('subscribe', 0.8, 'botón SUBSCRIBE'),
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
        fo.write("# Promesas visuales — fls_fricks (§R33)\n\nHoja: `previews/promesas_NN.jpg` (`python _promesas.py`).\n\n"
                 "| t | beat | la voz dice | debe verse |\n|---|---|---|---|\n")
        for frase, t, bid, que in filas:
            fo.write(f"| {int(t // 60)}:{t % 60:04.1f} | {bid} | {frase} | {que} |\n")
    for frase, t, bid, que in filas:
        print(f"{int(t // 60)}:{t % 60:04.1f}\t{bid}\t{frase}\t{que}")


if __name__ == "__main__":
    main()
