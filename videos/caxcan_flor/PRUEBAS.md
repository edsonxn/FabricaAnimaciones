# «La flor que no se rindió» · 5 pruebas cortas de diseño (Edson, 1-ene-2027)

Edson: «que sea completamente tomas 3D, meter al Ajolote para que mejore el escenario y las animaciones» · «Preséntame 5 propuestas de
diseño nuevas sobre lo que ya tenemos, algún estilo que le quede bien» · «Dame 5 pruebas cortas».

## El video (para que la prueba sirva)
Concurso regional Caxcan Pro: «belleza, identidad y riqueza del Cañón de Juchipila». Horizontal 1920x1080, ~2:50, narración con la voz de Edson.
UNA sola toma: una flor baja flotando por el cañón y el valle cambia de época debajo de ella: hoy al amanecer → la ciudad del Cerro de las
Ventanas se arma piedra por piedra → guerra del Mixtón (todo se oscurece, ceniza) → la danza del Xúchitl en la plaza (pañolón rojo).

## Las 5 pruebas: EL MISMO MOMENTO, cinco acabados
Cada una ~6 s, 24 cps, misma flor, misma ruta de cámara y misma acción, para comparar parejo:
la flor cruza cerca de cámara girando, vuela sobre el valle real con su río, y en el Cerro de las Ventanas la ciudad se levanta piedra por piedra.

1. **Cantera tallada.** Todo el valle es una pieza labrada en cantera, con huella de cincel, polvo que cae y luz rasante. La flor es lo único vivo y con color.
2. **Papel amate.** Libro desplegable: cerros en capas de papel grueso recortado a mano, con fibras y cantos, sombras entre capas y luz por detrás.
3. **Barro pintado.** Artesanía de barro bruñido y policromado, con pinceladas, brillo de bruñido y huellas de dedo.
4. **Cine al amanecer.** Realista: monte seco y verde, neblina en el río, sol bajo, profundidad de campo, polen en el aire.
5. **Noche de luz.** Valle oscuro como obsidiana pulida; donde pasa la flor se encienden río, terrazas y piedras, con luciérnagas.

## Datos reales obligatorios
- Relieve: `videos/campana_dc_agua/fuente/dem_N21W104.tif` (Copernicus GLO-30, 30 m, todo el cañón). Código de ejemplo: `campana_dc_agua/datos.py`
  (proyección local, origen en la plaza de Juchipila 21.4088359, -103.1163234) y `campana_dc_turismo/mapa3d.py` (Blender 4.2). El río y las calles salen de
  `campana_dc_agua/datos/valle.json`. Zona arqueológica ≈ 4-4,7 km al SUR de la plaza, cerca de El Remolino: comprobar en el relieve cuál es el risco.
- Cerro de las Ventanas (INAH): ciudadela arriba, terrazas con casas, pirámide, juego de pelota, monolitos circulares y, en el risco, un muro de piedra
  con huecos que parecen ventanas. Pirámide escalonada sobria de piedra y argamasa: NO maya, NO Chichén Itzá, NO Teotihuacan.
- La flor: **xacalaxúchitl / cacaloxóchitl = Plumeria rubra, flor de mayo**: 5 pétalos anchos que se traslapan en espiral, blanco crema con centro amarillo.
- Nada de modelos de videojuegos ni material ajeno: el video concursa como obra inédita. Todo hecho por código.
