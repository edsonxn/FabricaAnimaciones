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

PROMESAS = [   # (frase ancla, + s, qué debería verse) — tes_nivel_mal, 24-dic-2026
    ("En Skyrim hay una habilidad", 2.0, "MG inerte: dial sube, daño clavado en 25"),
    ("Hay un entrenador que te cobra", 0.8, "entrenador / menú de entrenamiento"),
    ("Y hay una curación completa", 0.8, "menú de subir de nivel"),
    ("Hoy, quince cosas", 0.8, "habilidades / constelaciones"),
    ("Vamos a cruzar el mapa entero", 1.5, "Atlas gancho: gigantes, Hibernalia, Solstheim"),
    ("Le vendes a Belethor", 1.0, "MG monton: 89 platos, exp. de 1"),
    ("Belethor vendería a su hermana", 0.8, "Belethor (cara)"),
    ("Los lanzas por el camino", 0.6, "curándose con la barra llena (clip)"),
    ("La fragua quema", 0.8, "jugador dentro de la fragua / fuego (clip)"),
    ("En el Colegio de Hibernalia te venden", 1.0, "Atlas at_p13 / Colegio"),
    ("Un cangrejo del barro", 0.6, "cangrejo del barro"),
    ("la espada vinculada enseña", 0.4, "espada vinculada contra arco vinculado"),
    ("En este canal te dijimos", 0.8, "ficha Nos corregimos + menú legendaria"),
    ("Cada cerradura del juego", 0.8, "Atlas at_p12 / minijuego de ganzúa"),
    ("Casco de acero", 0.8, "pegatina casco de acero"),
    ("botas de cuero", 0.6, "pegatina botas de cuero"),
    ("Por eso los campamentos de gigantes", 1.0, "Atlas at_p11 / gigante pega"),
    ("Pero no levantes el escudo", 0.8, "bloquear con escudo"),
    ("solo te manda a la luna", 0.4, "jugador volando por el gigante (clip)"),
    ("Una flecha por la espalda", 0.8, "MG barras sigilo / flecha furtiva"),
    ("te da doce veces más", 0.6, "barras 1 contra 12"),
    ("lo mismo da una daga daédrica", 0.6, "daga daédrica"),
    ("el bandido dormido", 0.8, "PNJ dormido"),
    ("Robe Firius está platinando", 0.8, "tarjeta com Robe"),
    ("Con cinco lingotes de hierro", 1.0, "Atlas at_p9 / forja"),
    ("Y mejor que la daga", 0.8, "anillo de oro"),
    ("Lo que no da nada es fundir", 0.8, "fundidora (clip) + ficha cero"),
    ("Este video lo pidió Un Usuario", 0.8, "tarjeta com UnUsuarioMas"),
    ("Tu seguidor sube de nivel contigo", 0.8, "Lydia (cara)"),
    ("En Jorrvaskr", 1.0, "Atlas at_p8 / Jorrvaskr"),
    ("Y Lydia, en cincuenta", 0.6, "Lydia"),
    ("hay uno que no tiene tope", 1.0, "J'zargo"),
    ("Frea tampoco tiene", 0.4, "Frea"),
    ("Harold llegó aquí", 0.8, "tarjeta com Harold"),
    ("Alquimia no aprende", 0.8, "mesa de alquimia (clip)"),
    ("el dedo del gigante", 0.6, "dedo del gigante"),
    ("En doce campamentos", 0.8, "Atlas at_p7: 12 campamentos"),
    ("las huevas de salmón", 0.6, "huevas de salmón / salmón que salta"),
    ("Ronald dice que esta voz", 0.8, "tarjeta com Ronald"),
    ("Y Magic pregunta", 0.8, "tarjeta com Magic"),
    ("Cada nivel te da cinco clases", 1.5, "MG clases: 5 velas"),
    ("Eorlund, en la Forja del Cielo", 0.8, "Atlas at_p6 / Eorlund"),
    ("Danica, en el templo", 0.6, "Danica"),
    ("Falion, en Morthal", 0.5, "Falion"),
    ("Y Faralda, en el Colegio", 0.5, "Faralda"),
    ("Johan acaba de empezar", 0.8, "tarjeta com Johan"),
    ("La mejoraste en la piedra de afilar", 0.8, "MG solo_base / piedra de afilar"),
    ("La experiencia sale del daño base", 0.8, "MG solo_base: corte en 14"),
    ("Ni los ataques de poder", 0.8, "ataque de poder (clip)"),
    ("Eon se va a hacer un khajiita", 0.8, "tarjeta com Eon"),
    ("Pasar de noventa a noventa y uno", 0.8, "MG esfuerzo"),
    ("no le pegues a mil draugr", 0.6, "draugr (clip)"),
    ("Apócrifo dice que", 0.8, "tarjeta com Apócrifo"),
    ("Somos ocho mil doscientos cuarenta", 0.8, "campaña suscripción"),
    ("Sale el aviso, abres el menú", 0.8, "menú subir de nivel (clip)"),
    ("Al subir de nivel, la salud", 1.5, "MG relleno: 3 barras"),
    ("el dragón te deja con un hilo", 0.8, "dragón / vida baja (clip)"),
    ("En Solstheim, en el Templo de Miraak", 1.0, "Templo de Miraak"),
    ("hay un libro negro", 0.8, "libro negro Sueños en vigilia"),
    ("Cuando derrotas a Miraak", 0.8, "pelea con Miraak"),
    ("Por un alma de dragón", 0.8, "sala de los árboles / ficha"),
    ("Hermaeus Mora, el dios", 0.8, "Hermaeus Mora"),
    ("Eres mago. Llevas cien horas", 0.8, "mago lanzando fuego (clip)"),
    ("El mismo proyectil ígneo", 1.5, "MG inerte destrucción 25"),
    ("El daño no se mueve", 0.8, "inerte: remate"),
    ("El daño está en otra parte", 0.8, "MG barras 25 / 37,5 / 60"),
    ("Y lanzar con las dos manos", 0.8, "hechizo doble (clip)"),
    ("Un saludo a Romedi", 0.8, "tarjeta com Romedi"),
    ("Radio Yermo, nuestro canal", 0.6, "pegatina Radio Yermo"),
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
        fo.write("# Promesas visuales — tes_nivel_mal (§R33)\n\nHoja: `previews/promesas_NN.jpg` (`python _promesas.py`).\n\n"
                 "| t | beat | la voz dice | debe verse |\n|---|---|---|---|\n")
        for frase, t, bid, que in filas:
            fo.write(f"| {int(t // 60)}:{t % 60:04.1f} | {bid} | {frase} | {que} |\n")
    for frase, t, bid, que in filas:
        print(f"{int(t // 60)}:{t % 60:04.1f}\t{bid}\t{frase}\t{que}")


if __name__ == "__main__":
    main()
