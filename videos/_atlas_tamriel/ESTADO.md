# _atlas_tamriel — PRUEBA del Kit Atlas 3D en Crónicas de Tamriel (2-dic-2026)

**No es un video del canal:** es una demo de ~2 min, no se sube a YouTube ni se registra en `cronicas_tamriel`.
Tema: «La Garganta del Mundo». Voz: el Profeta (8 de 10), 11 frases y 105 s de voz.
Salida: `salida/atlas_tamriel_PRUEBA.mp4` (1080p).

## Cómo se rehace
```
python videos/_atlas_tamriel/voz.py [n ...]                       # voz (ElevenLabs, Profeta) + palabras con Whisper
python videos/_atlas_tamriel/atlas/tomas.py                       # 7 tomas JSON + _lista.json
bash videos/_atlas_tamriel/atlas/render_todo.sh [toma ...]        # render 3D (uno a uno)
python videos/_atlas_tamriel/_turno.py "python videos/_atlas_tamriel/montaje.py"   # espera GPU libre → mezcla + 2D + MASTER
python videos/_atlas_tamriel/montaje.py --cuadros 12.5 30 ...     # revisión: JPEG en atlas/rev_montaje/
```

## Fuentes
- Mapa: UESP `File:SR-map-Skyrim.jpg` (`mapas/_fuentes.txt`).
- Coordenadas: `gamemap.uesp.net` con afín local (`mapas/_coords.json`).
- Retratos de UESP (`retratos/_fuentes.json`).
- Datos: UESP, en `voz.py`.

## Tomas (★ = improvisación nacida de la frase)
| Toma | Tramo | Qué pasa |
|---|---|---|
| A_cumbre | 0-26 s | papel general · ★ faroles en los pueblos · el macizo sube en losa · ★ MIRADA a Soledad y Ventalia |
| B_escalones | 26-40 s | Ivarstead → Alto Hrothgar · contador 7000 → 732 |
| C_pasos | 40-49 s | ★ HUELLAS hasta la plaza de Carrera Blanca + contador · el macizo se hunde |
| D_tablillas | 49-59 s | 10 faroles = 10 tablillas (I-X) · foto del troll |
| E_diorama | 59-81 s | papel → DIORAMA → papel · ★ onda del Thu'um + DOVAHKIIN · ★ VENTISCA que se abre · Paarthurnax y Alduin |
| F_herida | 81-92 s | ★ estandartes de los antiguos nórdicos · sello azul de la herida del tiempo |
| G_cerro | 92-116 s | vista rasante · regla de 766 m · sello CERRO DE 700 M · tarjeta final |

## Animaciones nuevas (R48)
1. `huellas` (atlas.js): pisadas a paso constante, en sincronía con un contador 2D.
2. `mirada` (atlas.js): rayo desde la cumbre a lo que «se ve».
3. `ventisca` (atlas.js): remolino que se abre con la Voz.
4. 2D: medallón con línea punteada a su punto 3D, DOVAHKIIN que tiembla con la onda del Thu'um y regla de altura pie → tope.

## Lecciones
En `docs/estilo_atlas3d.md` §10 y `docs/atlas3d_capas.md` §5.2, §5.10 y §5.19.

## Sesiones
- 2-dic-2026: sesión lateral de la madre `local_723c4b0e…`. Hizo de la investigación al MASTER.
