"""Hook PreCompact (26-nov-2026): lo que imprime se vuelve instrucciones para el resumen de la compactación.

Desde el 26-nov Claude Code compacta hacia los 350 mil tokens (`autoCompactWindow` en .claude/settings.json),
así que en un video largo compacta 1-2 veces antes del MASTER. Esto le dice qué no puede perder.
Nunca bloquea: siempre sale con 0. Detalle: docs/sesiones.md §8.
9-dic: punto 6 (mapa de trabajo con líneas) para que el hilo no relea el código entero tras cada compactación.
"""
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")  # Windows escribe cp1252 por defecto y Claude Code lee UTF-8
except Exception:
    pass

print("""Al resumir esta sesión de la Fábrica de Animaciones, conserva SIEMPRE, con nombres y rutas exactos:
1. El alias del video en curso (videos/<v>/), su canal y el paso exacto del flujo en que va (voz, montaje, render, subida...).
2. Lo que falta para llegar al MASTER y subirlo, en orden, y la sección «## En curso» de su ESTADO.md si se tocó.
3. Las decisiones y correcciones que dio el usuario en esta sesión, con sus palabras cuando importen.
4. Procesos lanzados que siguen corriendo (render, Flow, subidas): qué son, dónde escriben y cómo saber que acabaron.
5. Archivos creados o editados en esta sesión y errores ya resueltos (para no repetirlos).
6. MAPA DE TRABAJO (9-dic: tras compactar, releer código era el 65 % de lo que llenaba el hilo; efectos.py se releyó 279 veces en 18 h):
   por cada archivo que se está editando (efectos.py, guion.py, tomas.py, mg_*.py...), las funciones/secciones en juego con su
   NÚMERO DE LÍNEA, los ids/tiempos/valores que se están moviendo y el estado de cada uno (hecho / falta). Así el hilo siguiente
   lee solo las líneas exactas (`sed -n 'A,Bp'`) en vez de volver a recorrer el archivo con grep/sed/Read.
No copies documentos enteros ni salidas largas de comandos; del código, solo el mapa del punto 6.""")
sys.exit(0)
