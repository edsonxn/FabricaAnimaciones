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

PROMESAS = [   # (frase ancla, + s, qué debería verse) — tes_parejas_nunca, 17-dic-2026
    ("En Skyrim no existe el divorcio", 0.8, "boda en el Templo de Mara (clip)"),
    ("El código para una segunda boda", 0.8, "ficha SEGUNDA BODA · nunca conectada"),
    ("Hoy, quince parejas de Skyrim", 0.8, "Atlas gancho: 15 cordones del lazo de Mara"),
    ("solo se casa contigo si antes", 0.6, "Muiri (pegatina)"),
    ("Todo empieza en Riften", 1.0, "Maramal / Templo de Mara (clip)"),
    ("tu pareja abre una tienda", 0.6, "MG votos: tienda / comida / cama"),
    ("te llega una carta con su herencia", 0.6, "carta de la herencia"),
    ("Número quince. Onmund", 0.6, "Onmund"),
    ("No debimos perturbar Saarthal", 0.6, "Saarthal / Onmund repitiendo"),
    ("Nicolás nos cuenta", 0.8, "comentario de Nicolás"),
    ("Número catorce. Brelyna", 0.6, "Brelyna"),
    ("te convierte en caballo", 0.6, "transformación (clip o Atlas)"),
    ("te dice que vuelve al Colegio", 0.6, "MG votos Brelyna: CAMA perdida"),
    ("Ander dice", 0.8, "comentario de Ander"),
    ("Número trece. Sondas", 0.6, "Sondas Drenim"),
    ("Sondas cuida de Hrefna", 0.8, "Hrefna"),
    ("Abraham estaba jugando", 0.8, "comentario de Abraham"),
    ("Número doce. Angrenor", 0.6, "Angrenor"),
    ("te sigue pidiendo limosna", 0.6, "Angrenor pidiendo limosna"),
    ("La boda más barata", 0.8, "MG dote: 1 moneda"),
    ("Roberto nos dejó su crítica", 0.8, "comentario de Roberto"),
    ("Número once. Ysolda", 0.6, "Ysolda"),
    ("Ysolda trafica savia", 0.8, "Savia de Árbol Somnoliento"),
    ("José lleva jugando", 0.8, "comentario de José"),
    ("Número diez. Mjoll", 0.6, "Mjoll"),
    ("te casas con dos", 0.8, "MG triángulo Mjoll + Aerin"),
    ("Racing escribe", 0.8, "comentario de Racing"),
    ("Número nueve. Camila", 0.6, "Camila Valerio"),
    ("Viene con dos exnovios", 0.8, "MG triángulo Faendal + Sven"),
    ("Adiós a las cien monedas", 0.6, "MG votos Camila: TIENDA perdida"),
    ("Mario es nuevo en Skyrim", 0.8, "comentario de Mario"),
    ("Número ocho. Anwen", 0.6, "Anwen"),
    ("Te casas con la sacerdotisa", 0.8, "ficha templo sin camas"),
    ("Número siete. Benor", 0.6, "Benor"),
    ("su casa es el cuartel", 0.8, "MG informe Benor"),
    ("Crimson dice", 0.8, "comentario de Crimson"),
    ("Número seis. Jordis", 0.6, "Jordis"),
    ("el bono de dormir juntos se rompe", 0.6, "MG votos Jordis: CAMA perdida"),
    ("Número cinco. Uthgerd", 0.6, "Uthgerd"),
    ("puede atacarte al entrar", 0.6, "MG paciencia Uthgerd: TE ATACA"),
    ("Somos siete mil ochocientos", 0.6, "campaña: suscríbete"),
    ("Número cuatro. Revyn", 0.6, "Revyn Sadri"),
    ("Y es él o Viola", 0.8, "MG triángulo: corazón roto con Viola"),
    ("Número tres. Vilkas", 0.6, "Vilkas"),
    ("cerca de él, puede atacarte", 0.6, "MG mal_bien Vilkas"),
    ("Carlos dice", 0.8, "comentario de Carlos Lobo"),
    ("Número dos. Taarie", 0.6, "Taarie"),
    ("necesitas la ventaja de Inversor", 0.8, "ficha Inversor + 500"),
    ("esas quinientas monedas", 0.6, "MG inversión: al cofre equivocado"),
    ("Y el número uno. Muiri", 0.6, "Muiri"),
    ("Te pide matar a Alain", 0.6, "Alain Dufont"),
    ("matar también a Nilsine", 0.6, "MG dote: DOS VIDAS"),
    ("Nilsine era la única hija", 1.0, "Tova Escudo Quebrado"),
    ("unos bandidos la pueden secuestrar", 0.6, "secuestro Hearthfire 5 000"),
    ("Con Farkas", 0.4, "Farkas (la única que sí)"),
    ("No se puede morir", 0.6, "MG Muiri contra Farkas"),
    ("le tiene miedo a las arañas", 0.6, "Farkas y arañas (clip)"),
    ("Radio Yermo, nuestro canal hermano", 0.8, "promo Radio Yermo"),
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
