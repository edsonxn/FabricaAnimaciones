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

PROMESAS = [   # (frase ancla, + s, qué debería verse) — tes_seguidores_nunca, 25-dic-2026
    ("En Skyrim hay un mercenario", 1.5, "Belrand / mercenario en la posada"),
    ("Y no se sabe ni un solo hechizo", 0.8, "MG cartel roto: cero hechizos"),
    ("Hay otro que se queda agachado", 0.8, "seguidor agachado (Golldir)"),
    ("Y hay una que carga con todas", 1.5, "iniciada / inventario"),
    ("Hoy, quince seguidores", 0.8, "seguidores"),
    ("Vamos a buscarlos uno por uno", 2.0, "Atlas gancho"),
    ("Quédate hasta el número uno", 1.0, "Serana insinuada"),
    ("Lo encuentras en la Tumba de Hillgrund", 0.8, "Golldir / tumba"),
    ("puede quedarse agachado", 0.8, "Golldir agachado"),
    ("Está en El Skeever Travieso", 0.8, "Soledad / posada / Belrand"),
    ("Su mejor habilidad es Destrucción", 1.0, "MG cartel / destrucción"),
    ("Lleva coraza pesada", 0.6, "coraza de acero"),
    ("El bardo de Cauce Boscoso", 0.8, "Sven"),
    ("Alquimia, Encantamiento y Herrería", 0.8, "alquimia/encantamiento/herrería"),
    ("Pero lo peor es la flauta", 1.0, "Sven toca la flauta"),
    ("Un dragón quemando el pueblo", 0.8, "dragón"),
    ("Es el guardia de una caravana", 0.8, "Kharjo"),
    ("La caravana va y viene", 1.0, "ruta Lucero del Alba–Riften"),
    ("el amuleto de su madre", 0.6, "amuleto de la luna"),
    ("Mercenario de Ventalia", 0.8, "Stenvar"),
    ("Cinco despedidas", 0.8, "cuenta de monedas"),
    ("Rodro preguntó", 0.8, "tarjeta com Rodro"),
    ("Exploradora retirada", 0.8, "Annekke"),
    ("Dale una espada y un pico", 1.0, "pico"),
    ("Y tiene una hija, Sylgja", 0.8, "Sylgja"),
    ("Aprendiz de mago en Tel Mithryn", 0.8, "Talvas / Tel Mithryn"),
    ("Está fijo en el nivel veinticinco", 1.0, "MG tope fijo 25"),
    ("Julisimo pregunta", 0.8, "tarjeta com Julisimo"),
    ("Una maga de hielo", 0.8, "Illia / torre"),
    ("aprende la tormenta de hielo", 0.8, "tormenta de hielo"),
    ("Roberto dice", 0.8, "tarjeta com Roberto"),
    ("Es un perro de guerra", 0.8, "Vigilancia"),
    ("Ve a un enemigo, sale corriendo", 0.8, "perro ladrando"),
    ("Kereika recreó", 0.8, "tarjeta com Kereika"),
    ("La caníbal de Markarth", 0.8, "Eola"),
    ("Y el plato principal", 0.8, "Verulus / cena"),
    ("Eola se queda muda", 1.0, "MG voz muda"),
    ("Mery cuenta", 0.8, "tarjeta com Mery"),
    ("El orco que te recluta", 0.8, "Durak"),
    ("si tu recompensa en La Grieta", 1.0, "MG umbral"),
    ("Robas unos quesos", 1.0, "quesos"),
    ("El Terrestre Sin Manos", 0.8, "tarjeta com Terrestre"),
    ("Roca del Cuervo, en Solstheim", 0.8, "Teldryn / Roca del Cuervo"),
    ("invocar un atronach", 0.8, "atronach de llamas"),
    ("Se vuelve contra ti", 0.6, "atronach ataca"),
    ("Ian convirtió", 0.8, "tarjeta com Ian"),
    ("Somos ocho mil trescientos", 1.0, "MG campaña"),
    ("En el santuario de Lucero del Alba", 0.8, "santuario / iniciados"),
    ("Hasta que abres su inventario", 1.0, "MG inventario borrado"),
    ("Y si les dices que esperen", 0.8, "iniciado esperando"),
    ("Avento Aretino nos puso", 0.8, "tarjeta com Avento"),
    ("El bufón de la Hermandad", 0.8, "Cicerón"),
    ("Le ordenas algo, lo hace", 0.8, "MG órdenes"),
    ("Tu única oportunidad de matarlo", 0.8, "Cicerón herido"),
    ("Y el número uno. Serana", 2.0, "Serana"),
    ("Serana levanta cadáveres", 0.8, "cadáver levantado"),
    ("se vuelven ceniza", 0.3, "montón de ceniza"),
    ("Con sol, no recupera", 0.8, "Serana al sol"),
    ("Si te cruzas en su hechizo", 0.8, "drenar vida"),
    ("Si la despides, puede que", 1.0, "MG opción borrada"),
    ("Alejandro dice", 0.8, "tarjeta com Alejandro"),
    ("Pasó siglos encerrada", 0.8, "cripta de Serana"),
    ("Ya viste a los quince", 1.5, "MG salón de topes"),
    ("El Hámster Centurión", 0.8, "tarjeta com Hámster"),
    ("Suscríbete, que vamos", 0.8, "suscripción"),
    ("Y si prefieres viajar solo", 1.0, "Runa Caída / Elden Ring"),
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
        fo.write("# Promesas visuales — tes_seguidores_nunca (§R33)\n\nHoja: `previews/promesas_NN.jpg` (`python _promesas.py`).\n\n"
                 "| t | beat | la voz dice | debe verse |\n|---|---|---|---|\n")
        for frase, t, bid, que in filas:
            fo.write(f"| {int(t // 60)}:{t % 60:04.1f} | {bid} | {frase} | {que} |\n")
    for frase, t, bid, que in filas:
        print(f"{int(t // 60)}:{t % 60:04.1f}\t{bid}\t{frase}\t{que}")


if __name__ == "__main__":
    main()
