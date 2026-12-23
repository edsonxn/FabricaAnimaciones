# -*- coding: utf-8 -*-
"""Atajo en Python de las capas de Mapped in Blocks (capas_mc.js; Ajolote, 23-dic-2026; docs/estilo_atlas3d.md §11.5).
  import aire
  toma = aire.pon(toma, hora="dia")                         # cielo del juego + mundo vivo en cualquier toma voxel, vieja o nueva
  toma = aire.pon(toma, hora=[[0, "dia"], [14, "dorada"]])  # la hora cambia con la voz
  toma["capas"].append(aire.texto("1.8", en=[64, 20, 40], t0=3.2, t1=7.5, bloque="gold_block"))
  python nucleo/atlas3d/minecraft/aire.py toma.json salida.json [hora]      lo mismo desde la terminal (no toca la original)
"""
import copy
import json
import sys

MODULO = "/nucleo/atlas3d/minecraft/capas_mc.js"
HORAS = ("dia", "dorada", "noche", "nether", "end")


def pon(toma, hora="dia", nubesY=60, vida=True, **aire):
    """copia de la toma con `aire_mc` (en lugar de `cielo_mc`, del que hereda `op` y `dir`) y `vida_mc` tras la última voxel."""
    for h in [hora] if isinstance(hora, str) else [k[1] for k in hora]:
        if h not in HORAS:
            raise ValueError(f"hora «{h}» no existe: {HORAS}")
    t = copy.deepcopy(toma)
    t["modulos"] = [m for m in t.get("modulos", []) if m != MODULO] + [MODULO]
    viejo = next((c for c in t["capas"] if c["tipo"] == "cielo_mc"), {})
    capas = [c for c in t["capas"] if c["tipo"] not in ("cielo_mc", "aire_mc", "vida_mc")]
    a = dict(tipo="aire_mc", hora=hora, nubesY=nubesY)
    a.update({k: viejo[k] for k in ("op", "dir", "solTam", "pixel") if k in viejo})
    a.update(aire)
    vox = [i for i, c in enumerate(capas) if c["tipo"] == "voxel"]
    if vida and vox:
        capas.insert(vox[-1] + 1, dict(tipo="vida_mc", **(vida if isinstance(vida, dict) else {})))
    capas.append(a)
    t["capas"] = capas
    t.setdefault("ambientacion", {})
    if t["ambientacion"] in (True, {}):
        t["ambientacion"] = {"sol": 1.3}          # aire_mc manda; chequeo.py exige que exista
    return t


def texto(txt, en, t0, t1=None, bloque="gold_block", tam=1, **k):
    c = dict(tipo="texto_mc", texto=txt, en=list(en), t0=t0, bloque=bloque, tam=tam, **k)
    if t1 is not None:
        c["t1"] = t1
    return c


if __name__ == "__main__":
    d = json.load(open(sys.argv[1], encoding="utf-8"))
    json.dump(pon(d, *(sys.argv[3:4] or ["dia"])), open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False)
