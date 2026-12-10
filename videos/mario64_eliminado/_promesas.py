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

PROMESAS = [   # (frase ancla, + s, qué debería verse) — mario64_eliminado, 9-dic-2026 (= promesas.md)
    ("hay una llave", 0.8, "MG llave del HUD: panel JAPÓN con la llave"),
    ("En la versión europea", 1.0, "panel EUROPA con la Ü"),
    ("Y en la americana", 1.0, "panel EE. UU. con el garabato"),
    ("Hoy te traigo 12 cosas", 0.8, "demo de 1995 + ficha 12 cosas"),
    ("Queda en el código, si sobrevivió", 0.4, "sellos BORRADO + QUEDA EN EL CÓDIGO"),
    ("Y volvió, si Nintendo", 0.5, "los tres sellos"),
    ("Rainbow Ride, el nivel de las alfombras", 1.0, "alfombra sobre las nubes + pegatina RR"),
    ("lo llaman fire bubble dos", 0.4, "código: fire bubble 2 resaltado"),
    ("Y en japonés, Lethal Lava Land", 0.8, "código Fire Bubble Land + pegatina LLL"),
    ("Cambiaron el fuego por un arcoíris", 0.8, "alfombra cruzando el arcoíris"),
    ("el número 38", 0.4, "nivel 38 restaurado + código stage38"),
    ("Su nombre en el código es Cave Dungeon", 0.8, "código: Cave Dungeon resaltado"),
    ("En el disco oficial de la banda sonora", 0.8, "pegatina del disco OST"),
    ("Su música se quedó a trabajar", 0.6, "Hazy Maze Cave + pegatina HMC"),
    ("Número 10. La máquina de peluches", 0.6, "Dire, Dire Docks bajo el agua + puesto 10"),
    ("Solo una nota", 0.8, "código: UFO_catcher resaltado / máquina de garra real"),
    ("llamado U F O", 0.3, "código: e_ufo"),
    ("los postes que suben y bajan", 0.6, "postes amarillo-negro de DDD"),
    ("cajas de Gorra de Metal en el fondo del mar", 0.6, "cajas verdes en el fondo de JRB"),
    ("el cuadro de Jolly Roger Bay es agua con burbujas", 0.6, "cuadro JP de burbujas + mapa del castillo"),
    ("por un barco hundido con marco", 0.4, "cuadro US del barco + pegatinas JP/US"),
    ("la estrella del pilar de piedra estaba a la vista", 0.4, "estrella sobre el pilar + mapa JRB"),
    ("la metieron dentro de una caja", 0.4, "caja «!» sobre el pilar"),
    ("Super Mario 64 DS volvió a poner las burbujas", 1.0, "cuadro de burbujas en SM64 DS + sello VOLVIÓ"),
    ("alguien escribió que conocía muy pocos", 0.4, "comentario de Cristopher"),
    ("tenía un minimapa en la esquina", 0.6, "demo con el minimapa"),
    ("En la feria de Nintendo de 1995", 0.6, "la feria Shoshinkai (gente jugando)"),
    ("Mario empezaba con dos vidas", 0.6, "×2 vidas, marcador plano"),
    ("lo puso en la pantalla de abajo", 0.4, "pantalla táctil de la DS con el mapa"),
    ("Recuerdas la carta de Peach", 0.8, "la carta en el juego + pegatinas de la carta"),
    ("queda un título en japonés", 0.6, "código: おいしいケーキ"),
    ("como un nivel donde se camina", 0.2, "Mario caminando sobre el pastel"),
    ("las estrellas de cien monedas", 0.6, "texto de la estrella de 100 monedas"),
    ("Nos dieron una pantalla", 0.3, "pantalla final del pastel"),
    ("Takashi Tezuka contó", 0.6, "legajo Tezuka + Tall, Tall Mountain"),
    ("si Mario atrapaba a uno", 0.6, "Mario agarra a Ukiki"),
    ("Ukiki saliendo volando", 0.6, "animación sin usar de Ukiki + código monky_down"),
    ("Hoy solo queda un mono", 0.6, "Ukiki con Mario + silueta"),
    ("Esa carrera de Koopa el Rápido", 0.8, "carrera con tiempo + Koopa el Rápido"),
    ("competir contra un conejo", 0.4, "llegada a la meta / pegatina"),
    ("Mario también podía lanzar al conejo", 0.4, "MIPS en el sótano + pegatina MIPS"),
    ("la animación de MIPS siendo lanzado", 0.6, "animación sin usar de MIPS lanzado"),
    ("alguien escribió que las peleas contra Klungo", 0.6, "comentario de carlosodd23"),
    ("se ve un castillo de piedra", 0.6, "castillo de piedra de 1995"),
    ("stage uno, castle", 0.6, "código STAGE 1 castle"),
    ("arriba de una plataforma azul", 0.2, "stage99: plataforma azul con la estrella"),
    ("El huevo de Hoot, el búho", 0.6, "huevo restaurado + Hoot"),
    ("Se llama player fire", 0.6, "código e_plfire"),
    ("Aparece trescientas unidades", 1.0, "código: 300 resaltado"),
    ("al derrotar a un Big Boo", 0.6, "Big Boo + pegatinas Big Boo / llave"),
    ("se cancelaron en marzo de 1996", 0.6, "línea del tiempo: marzo 1996"),
    ("hay un librero que se mueve", 0.6, "librero de la casa embrujada"),
    ("En Europa lo taparon", 0.6, "MG llave del HUD (regreso)"),
    ("te espera Yoshi", 0.4, "Yoshi en el tejado"),
    ("le preguntaron a Miyamoto", 0.6, "camafeo Miyamoto"),
    ("Que había un evento con Yoshi", 0.6, "Yoshi y Mario + ficha Miyamoto"),
    ("un modelo más viejo de Yoshi", 0.6, "modelo beta de Yoshi + pegatina"),
    ("en realidad era del búho", 0.3, "huevo con el búho"),
    ("al que dejaron saludar en la salida", 0.4, "Yoshi + sello BORRADO"),
    ("lo que eliminó del remake de Ocarina", 0.6, "miniatura del video del remake"),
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
