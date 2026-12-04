# -*- coding: utf-8 -*-
"""Lo que dice la voz en cada toma de la demo (segundos GLOBALES por palabra), para los directores del flujo
disenar-tomas-3d: atlas/_voz_tomas.txt. Las ventanas salen de atlas/_tomas_ideas.md (mismas fórmulas F/E/W).

  PYTHONUTF8=1 python videos/_demo_atlas_poniente/atlas/voz_tomas.py
"""
import os
import sys

AQ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQ)
from tomas import FR, F, E, W  # noqa: E402

VENTANAS = [
    ("A_reinos", 0.0, W(1, "O") + .25, "abre el video; mapa M de los Reinos del Este → Poniente"),
    ("B_granjas", F(2) - .35, E(5) + .3, f"clips encima: gólems [{W(2, 'gólems'):.2f}, {E(2) + .25:.2f}] y granja en ruinas "
                                         f"[{F(5):.2f}, {W(5, 'Y', 1) - .1:.2f}]"),
    ("C_albaniles", F(7) - .35, E(10) + .35, f"la frase 6 (antes) es clip; clip Defias encima [{W(9, 'Si'):.2f}, {E(9) + .2:.2f}]"),
    ("D_viaje", F(11) - .35, W(11, "Minas") + .45, "VIAJE U17 al mundo real; termina en niebla → clip"),
    ("E1_minas", F(12) - .25, W(12, "puerta") + .3, "mapa de mazmorra 1; el resto de la 12 y la 13 = clips"),
    ("E2_cala", F(14) - .25, E(15) + .35, f"mapa de mazmorra 2; clip del barco encima [{W(14, 'construido'):.2f}, {E(14) + .25:.2f}]; "
                                          "la 16 = clip de VanCleef"),
    ("F_regreso", F(17) - .45, E(19) + 1.6, f"REGRESO U17; clip de la torre encima [{W(18, 'Gryan'):.2f}, {E(18) + .2:.2f}]; cierre"),
]


def main():
    out = ["# Voz de la demo por toma (segundos GLOBALES; palabra@inicio). Usa W(frase, palabra) con estas palabras.\n"]
    for nom, t0, t1, nota in VENTANAS:
        out.append(f"## {nom} · [{t0:.2f}, {t1:.2f}] ({t1 - t0:.1f} s) · {nota}")
        for i, d in sorted(FR.items()):
            a, b = d["inicio"], d["inicio"] + d["dur"]
            if b < t0 or a > t1:
                continue
            pals = [f"{w}@{a + s:.2f}" for w, s, e in d["palabras"] if t0 - .05 <= a + s <= t1 + .05]
            out.append(f"  frase {i} [{a:.2f}-{b:.2f}] «{d['texto']}»")
            out.append("    " + " ".join(pals))
        out.append("")
    clips = []
    for (n0, _, b0, _), (n1, a1, _, _) in zip(VENTANAS, VENTANAS[1:]):
        if a1 - b0 > .05:
            clips.append(f"  clip entre {n0} y {n1}: [{b0:.2f}, {a1:.2f}] ({a1 - b0:.1f} s)")
    out.append("## Huecos entre tomas = CLIPS reales del juego (U13)\n" + "\n".join(clips))
    total = max(d["inicio"] + d["dur"] for d in FR.values())
    out.append(f"\nVoz total: {total:.1f} s")
    open(os.path.join(AQ, "_voz_tomas.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
