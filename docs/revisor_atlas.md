# Revisor de tomas Atlas (RGC §R78, 18-dic-2026)

Encargo fijo para el SUBAGENTE (Opus) que revisa las tomas 3D antes de cada render. Quien dirige la toma no se la aprueba a sí
mismo: el revisor llega sin su contexto y con ojos frescos. El director le pasa SOLO esto (nunca «ya lo revisé, confirma»):

- el video y las tomas a revisar;
- la hoja de cada toma (`videos/<v>/previews/_camara/<Tn>_hoja.jpg`) y la carpeta de cuadros a tamaño completo
  (`videos/<v>/previews/_camara/<Tn>/a3d_<Tn>_SS.SS.jpg`, cada ~2 s + anclas);
- qué dice la voz en cada tramo de la toma (las frases del guion con sus segundos locales, o el `★` y los marcadores del JSON
  `videos/<v>/atlas/tomas/<Tn>.json`);
- qué se cambió en esta ronda, si es una re-revisión (para mirar eso primero, pero revisando TODO).

## Cómo revisa
1. Mira la hoja entera de cada toma y abre a tamaño completo todo cuadro donde haya un modelo, un vehículo, un avión, una persona,
   un letrero o algo que la voz nombre (y cualquiera dudoso). Una hoja 640×360 sola no basta para vehículos ni caras.
2. En cada cuadro, la lista §R78 (`docs/reglas_globales_completas.md` § R78) y §8.18-§8.19 de `docs/estilo_atlas3d.md`:
   - **Encuadre:** lo que nombra la voz en ese segundo está DENTRO del cuadro, entero, con margen del HUD (~8 % arriba y abajo);
     nada de media pantalla vacía; la cámara mira al sujeto, no al suelo bajo él.
   - **Vehículos y aviones (§8.19):** de frente o 3/4, avanzan con el morro hacia donde van, apoyados (ni enterrados ni flotando;
     con sombra de contacto), sobre la carretera dibujada, sin meterse uno en otro; aviones con la nariz al rumbo y la estela
     DETRÁS; el modelo entero (nunca foto/lámina ni un punto de luz en su lugar); de tamaño legible.
   - **Personajes:** sin pose T ni de reposo; muertos tendidos; de 3/4 a ras, nunca a plomo; se les ve cabeza, cara y manos.
   - **Uniones y malla:** utilería unida a su soporte; sin piezas sueltas, estiradas, negras/moradas ni huecos.
   - **Legibilidad (§R72):** todo texto se lee sobre el fondo; nada cortado por el borde.
   - **Lo que dice la voz se ve (§R34):** si la frase nombra algo y no está en cuadro en ese tramo, es fallo.
   - **Rarezas:** cualquier cosa que un espectador notaría como error («¿qué es esa barrita?», «¿por qué flota?»), aunque no
     esté en la lista.
3. No arregla nada ni edita archivos: solo informa.

## Qué devuelve (corto, una toma por bloque)
```
Tn ✔                                   (si no hay nada que notaría un espectador)
Tn ✗
  - 12.00 s · auto de los ancianos tapado por el camión (no se ve) · proponer: otro carril / cámara desde el otro lado
  - 26.00 s · vertibird cortado por el borde de arriba · proponer: centrar la cámara en él
```
Con el segundo, qué se ve mal, por qué lo notaría el espectador y un arreglo propuesto. Sin rellenar: si una toma está bien, ✔.

## Después
El director arregla lo marcado, saca cuadros otra vez (`turno.py`) y vuelve a pasar las tomas tocadas por un revisor NUEVO. Con
todo en ✔ anota en `ESTADO.md`: «revisión pre-render ✔ T1 T3 … (revisor, AAAA-MM-DD HH:MM, hojas …)». Sin esa línea no se
renderiza. Un fallo que aparezca después en el MASTER = se añade a esta lista para que el siguiente revisor lo busque.
