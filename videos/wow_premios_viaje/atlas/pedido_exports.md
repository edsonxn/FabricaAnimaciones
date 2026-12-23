# Exports del Atlas · wow_premios_viaje (21-dic, Gavilán)
**Edson no tiene que hacer nada a mano:** salen por el puente de wow.export que prestó el Ajolote (127.0.0.1:9444). Avisarle al terminar (`local_3c6f815d-9b93-4cd0-a072-f22f819bdada`): él lo cierra y devuelve la configuración.

- Cómo: `exports/saca.py` (`lista` · `suelos` · `modelos`) y `exports/criaturas.py`. Se puede repetir: salta lo que ya existe. Lo que Forever no trae: `exports/fallos_modelos.json`.

| Qué | Estado |
|---|---|
| Suelos de las 14 zonas (`wx/tileset/`) | ✔ (los 142 primeros vistos en `previews/modelos/suelos.jpg`; los 59 de las zonas nuevas, sin ver) · Mulgore usa los de Baldíos |
| Mapas 4K de las 14 zonas (`mapas/`) | ✔ |
| Edificios, puentes, barcos, cuevas, plantas | ✔ salvo 16 que Forever no trae (la plataforma petrolífera grande entre ellos: queda `oilplatformsmall`) |
| Criaturas (`wx/npc_ok/pv_*.glb`, ya aligeradas) | ✔ 29 |
| Zepelín entero y estrellado; tarántula, gorgojo, recolector y mecha (incluidos en los 29) | ✔ sin ver en imagen |
| Hoja con luz PRO | ◐ en la fila de GPU |

Ojo: el aspecto de las criaturas sale de los datos de Classic (existe en Forever, sin comprobar que cada una lo use). Sin aspecto conocido: tejedora altopenumbra (araña parecida), Smotts, Amaryllis, Nami.

**Hoja «pantano» vista (21-dic, 19:52):** 51 de 53 modelos bien. `waterhut01/02` salen azules y translúcidos: no usarlos. `swampplant04` y los `canopytree` son planos de pocas caras: solo lejos. El puente bueno para P3A es `bridgestranglethorn`.

**Hoja «criaturas» vista (21-dic, 20:26):** las 29 salen con textura y de pie. Las 3 arañas (y las aletas de los gigantes) necesitan recorte: usar `con_alfa.criatura("pv_…")`, no el GLB directo. El gorgojo y el recolector son el mismo escarabajo con otro color; Mok'rash y Negolash, el mismo gigante: distinguirlos con su nombre. El mecha trae un goblin a los mandos: en P2A enterrarlo hasta la cabina o no enseñarla.
