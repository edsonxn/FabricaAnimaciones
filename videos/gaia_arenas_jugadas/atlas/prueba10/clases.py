"""Hoja de TODAS las clases del kit de pie en la arena: escribe clases.json (1 s).
python nucleo/atlas3d/turno.py --yo gaia_arenas_jugadas "python nucleo/atlas3d/render.py <esta carpeta>/clases.json <esta carpeta>/cuadros/d --cuadros 0.5" """
import json, sys
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[3] / "nucleo" / "atlas3d"))
from arenas import Arena, CLASES
A = Arena("lordaeron")
capas = [A.mundo(oculta="fk_plaguebarrel|slimebubbles|web"), A.luces(max=6, radio=75)]
capas += [A.jugador(c, c, "aliado" if i % 2 else "rival", [(0, 1650 + (i % 2) * 3.2, 1279.5 + i * 1.45)],
                    nombre=c.replace("_", " ").upper(), mira=180) for i, c in enumerate(CLASES)]
capas += [dict(tipo="ambiente", cielo=dict(arriba="#141d38", abajo="#8a6a6e", nubes=True)),
          dict(tipo="pro", muestras=4, color=dict(exposicion=1.6))]
base = json.loads((AQUI / "toma.json").read_text(encoding="utf-8"))
base.update(a=1, capas=capas, camara=[A.cam(t, 1651.5, 1287, 17, 12, 270, 44) for t in (0, 1)])
(AQUI / "clases.json").write_text(json.dumps(base, ensure_ascii=False), encoding="utf-8")
