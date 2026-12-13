# Kit ATLAS 3D: el flujo completo, del guion a las tomas dentro del video (2-dic-2026)

Este documento dice **cómo** se hace: de dónde sale cada archivo, qué comando lo produce y en qué orden. **Qué** es cada capa y qué campos tiene está en `docs/estilo_atlas3d.md` § «Escena». Todo sale del código real: `nucleo/atlas3d/*`, `nucleo/mg_atlas.py`, `nucleo/secuencia_fx.py`, `videos/_kit_atlas3d/` y `videos/wow_bandas_9dic/atlas/` (el primer video del canal con el estilo nuevo; la toma **K10_guarida** es el ejemplo a copiar en el MÉTODO, no en la forma, regla 7; su JSON tiene el fallo del `abre` en tiempo global, §5.8). Los bloques de código de este doc marcados «probado el 2-dic» se corrieron contra el código real; donde el código de `wow_bandas_9dic` difiere, se dice.
Lenguaje que se calca: «Azeroth Mapped Out», `https://youtu.be/7flHDUYyEo4`. Análisis escena por escena: `docs/referencia_azeroth_mapped_out.md`. Reglas: RGC §R51, y además §R34 (todo lo nombrado se ve), §R44 (caras y mapas) y §R48 (≥ 3 animaciones nuevas).

---

## 0. LO QUE NO SE NEGOCIA (leer antes de tocar una toma)

| # | Regla | Palabras del usuario (2-dic-2026) | Cómo se cumple en el kit |
|---|---|---|---|
| 1 | **Calcar la referencia; el 3D solo cuando hace falta** | «Úsalos como lo usan aquí [https://youtu.be/7flHDUYyEo4]. El 3D no debe ser siempre, solo cuando sea necesario… fusiónalo con nuestro kit actual. Documenta el kit bien. Necesitamos calcar ese estilo.» | El 90 % es el MAPA ORIGINAL inclinado y cerca, con losas, banderas, rutas y rótulos. El 3D grande (diorama o mundo) es ~5 % del video: en uno de 29 min, ~90 s repartidos en tramos de 2 a 14 s. Solo entra si la voz presenta un lugar NUEVO, narra un suceso físico o remata con algo que hay que VER. Nunca sirve para ubicar |
| 2 | **Fondo = mapa ORIGINAL del juego, con sus letras gigantes** | «se ve feo… hay que manejar el mapa ORIGINAL de Kalimdor, el que es como amarillo, de mapa viejo. Y solo cuando hablemos de las zonas importantes pasas al mapa 3D: el mapa de zona con su textura original SOBRE el mapa original». Y con un cuadro de la referencia: «mira, el mapa es el del juego original» | Vista general: `PAPEL()` sobre la pintura ORIGINAL del continente reescalada (`<rect>_papel.jpg` de `papel.py`, con `BORRAR_LETRAS = False`), plana y sin teñir: `gris` ≤ .1, y 0 si la toma lleva diorama. El `<rect>_base.jpg` que usa hoy `wow_bandas_9dic` (detalle de teselas + sepia + `gris .28`) NO es el mapa original: §3, paso 4. Zona o mazmorra: su mapa del juego (zamimg) con `MAPA_ZONA()` (§5.3). **Nunca** todas las zonas en relieve, nunca cada zona de un color |
| 3 | **Glow alrededor de la zona con foco** | (comentario en `atlas.js`, `capaLosa`: «que el espectador sepa a qué zona ver») | Toda `losa` lleva un aura (`auraLosa`): halo aditivo en el papel y un filete de luz en el borde de la cara. Se enciende con su elevación. Dorado `#ffc65a` por defecto; `brillo:"#ff4a2a"` cambia el color, `brilloAncho` (2.2) el ancho, `brilloK` (claves) la intensidad, `brillo:false` lo apaga. Máximo 3 losas arriba |
| 4 | **2D → 3D → 2D vuelve al mapa ORIGINAL con su textura original** | (regla del 2-dic) | `diorama` con `relieve` 1 → 0 queda idéntico al mapa (misma textura, mismas u,v, y `gris` 0 en el mapa: con gris se ve la costura). En `mundo`, el papel recupera `op` 1 mientras el mundo baja a relieve .002. Las losas se hunden (`elev` → 0, `sale` → 0, `op` → 0). **Entre dos tomas seguidas tampoco hay corte:** la cámara final de una es la inicial de la otra (§7.1) |
| 5 | **Dos modos de 3D** | diorama recreado del mapa pintado (Riverglades) y mundo REAL de wow.export (el zoom a Villa del Lago de `videos/_kit_atlas3d/`) | §5.5: recetas de los dos, con su JSON |
| 6 | **REGLA DE ORO: Claude dirige e improvisa** | «debes de proponer siempre nuevas animaciones según el guion lo pida… el kit o estilo es la base pero Claude toma dirección… ese tipo de improvisaciones [la bandera de Farholde Keep] las necesito de ti: improvisar cada escena y que tú dirijas y decidas qué quedaría mejor y cómo» | ≥ 1 elemento propio por toma que salga de lo que dice la voz (K10: el sello del Pirodraco se enciende en el portal, los huevos se abren al paso de la ruta, 4 novas, la sombra de la dragona que rodea la sala y el aliento que la barre). Si hace falta una pieza nueva, se crea como capa nueva en `atlas.js` (§5.3) y se anota en `ESTADO.md` § «Animaciones nuevas» (R48) |
| 7 | **Nunca reciclar la FORMA de una escena 3D** | «No recicles escenarios… hablas de Illidan dentro de una montaña y no era así». Aclaración: «no reciclar la escena; modelos, PNJ y esas cosas sí, obvio, pero la forma de las escenas 3D no» | Los modelos del juego (PNJ, criaturas, utilería) se reutilizan. El escenario, el corte, la maqueta, la composición y el encuadre NO se repiten, ni dentro del video ni entre videos. La capa `corte` genérica queda **prohibida** salvo que el lugar sea así de verdad (§5.6: K2, K2b y K6 son el anti-ejemplo) |
| 8 | **Caras y mapas (R44)** | «Personaje en tarjeta = se le ve la cara. Mapas = original con ícono en cada punto» | Medallones y tarjetas con retrato recortado desde arriba (`caras/` o retrato del modelo, §2.10). Cada punto nombrado lleva su marcador: bandera con emblema, modelo del juego o pin, más su rótulo |
| 9 | **Lo que se nombra se ve (R34) + animaciones nuevas (R48)** | — | Cada efecto se amarra a SU palabra: con `W()` en `tomas.py` (§5.2) y con `marcas` en `efectos.py` (§7.2). ≥ 3 animaciones nuevas por video, mezcladas con clips reales |

### Antes de escribir cada toma: 8 preguntas de dirección
1. ¿Qué tiene que **VER** el espectador en esta frase? (Un lugar, una ruta, una cantidad, un suceso.)
2. ¿Hace falta 3D grande? Solo si es un lugar nuevo, un suceso físico o un remate visual. Si no: mapa original inclinado con losa y glow, banderas, rutas y rótulos.
3. Si hace falta, ¿qué modo? **Diorama** para una zona contada en general (valles, montañas, bosques). **Mundo real** cuando importa la forma verdadera (una ciudad, un pueblo, la entrada de una mazmorra).
4. ¿De dónde sale la **forma real** del lugar? Del mapa del juego, de wow.export o de la wiki. El contorno se saca con cv2 (§5.4), nunca a ojo ni con una elipse.
5. ¿Cuál es mi **improvisación** para esta frase, y por qué la pide la voz?
6. ¿Esta forma (escenario, corte, encuadre) ya salió en este video o en los 2 anteriores del canal? Si salió, se cambia.
7. ¿Cada cosa cae en su palabra? (`W(frase, "palabra")`.)
8. ¿La toma vuelve al mapa 2D ORIGINAL al final?

Escrita la toma: `nucleo/atlas3d/chequeo.py` con **0 ERROR** antes de renderizar (§8.5), y cámara dentro de la tabla de §5.7.

---

## 1. El flujo de un vistazo

```
guion.py → voz → timeline.json (palabras con su segundo)              [flujo normal de fab.py]
      │
      ├─ 1. MATERIAL ORIGINAL   mapas de zona / continente / teselas / mazmorras (zamimg, Wowhead)
      │                         puntos (_lugares.py → _pins.json + _zonas_rect.json) · reescalar.py (4096 px)
      │                         · mosaico.py · wow.export (modelos, mundo)
      ├─ 2. PAPEL               atlas/papel/papel.py → <rect>_papel.jpg (+ _base.jpg solo con su OK) + zonas.json (letras intactas)
      ├─ 3. PREPARAR            preparar.py alturas | zona | diorama | foco
      ├─ 4. TOMAS               atlas/tomas.py → atlas/tomas/<toma>.json + _lista.json (ventanas en segundos globales)
      ├─ 5. RENDER              nucleo/atlas3d/render.py → atlas/render/<toma>.mp4 + .anclas.json (UNA a la vez)
      ├─ 6. INTEGRAR            efectos.py: FX video a cuadro entero + capa 2D anclada (mg_atlas)
      └─ 7. REVISAR             --cuadros en las palabras clave → hoja → arreglar → re-render
            ↓
fab.py <v> fx → mezcla → video → final → verificar → citas Whisper → subir
```

Las tomas dependen de `timeline.json`. Si la voz cambia: se vuelve a correr `tomas.py`, se compara `_lista.json` y se re-renderizan solo las tomas cuya ventana o contenido cambió.

**Carpetas de un video con el kit** (copiar la forma de `videos/wow_bandas_9dic/`):
```
videos/<v>/
  mapas/                 originales del juego (+ _4k.jpg, _alt.png), _fuentes.txt, _rects.json, _zonas_rect.json, mazmorras/
  _lugares.py            vuelca lugares y PNJ del mapa mundial de Wowhead (§2.4)
  _pins.json             puntos en el LIENZO del mapa mundial de Wowhead (con su fuente)
  atlas/
    papel/               papel.py, pinturas del continente (_original + _4k), <rect>_papel.jpg, <rect>_base.jpg, zonas.json
    diorama/             <zona>_rec.jpg, _alt.png, _pin.png, _agua.png, _mont.png
    tomas.py             helpers + una sección por toma
    tomas/               <toma>.json + _lista.json (generados: no se editan a mano)
    render/              <toma>.mp4, .anclas.json, .log (los escribe la cola de §6) · _revision_<fecha>/ (hojas antes|después)
  efectos.py             TOMAS (FX video) + capas 2D ancladas
videos/_kit_atlas3d/wx/  modelos y mundos de wow.export, COMPARTIDOS entre videos (no se versionan)
```
**Rutas dentro del JSON** = URL del servidor local, que sirve la raíz `C:\FabricaAnimaciones` (`servidor.py`): `"/videos/<v>/mapas/x.jpg"`, `"/videos/_kit_atlas3d/wx/..."`. Nunca `C:\...`. Por eso la toma JSON tiene que vivir **dentro** del proyecto: `render.py` arma la URL con `relpath` a esa raíz.

---

## 2. Paso 1: conseguir el material ORIGINAL

En la referencia hay tres escalas, todas con texturas originales del juego. En el kit cada una sale de una fuente:

| Escala en la referencia | En el kit | Fuente |
|---|---|---|
| **MM**, mapa del mundo clásico (pergamino con letras gigantes): continente, rutas largas | `PAPEL(rect)` = `papel.py` | Pintura del continente de Wowhead (§2.2) alineada al lienzo |
| **MZ**, mosaico de mapas de zona: escala región | `mosaico.py` o el recorte de teselas (§2.3) | Mapas de zona pegados en su sitio |
| **ZM**, mapa de la zona: el 60 % del video | `MAPA_ZONA(zona)` (§5.3: plano, relieve 0, `_4k` si existe) | Mapa de zona del juego (§2.1); para mazmorras, §2.5 |

**`MAPA()` NO sirve para un mapa de zona:** siempre añade `altura=<R>/mapas/<nombre>_alt.png` (más `segs 420` y `suavizar`), y los mapas de zona de zamimg no tienen `_alt.png`. El chequeo da ERROR («mapa.altura … NO EXISTE») y `atlas.js` no carga la toma. `MAPA()` es solo para los recortes de teselas que pasaron por `preparar.py alturas` (`hyjal_3d`, `marjal_3d`, `norte_kalimdor`…). K10 escribe a mano el dict plano de su mazmorra: es lo mismo que `MAPA_ZONA()`.

Cada archivo bajado deja una línea en `mapas/_fuentes.txt` (archivo, URL, tamaño). **MIRAR cada mapa bajado** antes de usarlo: hay ids que engañan.

### 2.1 Mapas de zona (con sus rótulos en español)
- **URL (Forever):** `https://wow.zamimg.com/images/wow/classicplus/maps/eses/original/<id>.jpg`, unos 1024x683. El id es el de la zona en Wowhead (el número de `wowhead.com/classic/zone=<id>`).
- **Ids usados el 2-dic:** Estepas Ardientes 46 · Marjal Revolcafango 15 · Cuna del Invierno 618 · Azshara 16 · Montañas Crestagrana 44 · Tierras Inhóspitas 3 · Desolace 405 · Tierras de la Peste del Oeste 28 · Garganta de Fuego 51 · Ventormenta 1519 · Orgrimmar 1637 · Tanaris 440 · Pantano de las Penas 8 · Humedales 11 · Elwynn 12.
- **Monte Hyjal:** el 616 de zamimg es un borrador. Se usa `warcraft.wiki.gg` `File:WorldMap-Hyjal-forever.jpg` (rótulos en inglés).
- **Código que lo hace:** `videos/wow_bandas_9dic/_mapas.py` (`ZONAS = {nombre: id}`) y `_puntos.py` (`NUEVOS`). Copiar y cambiar la tabla. El id es el `area` que `_lugares.py` (§2.4) imprime para cada zona.
- Para un close-up de zona se reescala (§2.6) → `mapas/<zona>_4k.jpg` (4096 px de ancho).

### 2.2 Pinturas del continente (la base «papel»)
- `wow.zamimg.com/images/wow/classicplus/maps/<idioma>/original/<id>.jpg`, con los ids de continente de `docs/estilo_secuencia_yt.md`: **-3** Reinos del Este (eses, 1024x683), **-6** Kalimdor (no existe en eses: enus, 1022x668), **-1** el mundo. Los ids positivos 3 y 4 son ZONAS, no continentes.
- En `wow_bandas_9dic`: `atlas/papel/kalimdor_original.jpg` (Forever enus) y `reinos_este_original.jpg` (eses) → `reescalar.py` → `kalimdor_4k.jpg` y `reinos_este_4k.jpg`. Con eso trabaja `papel.py` (§3).

- **El mapa de los 2 continentes (el de la mesa de «Azeroth Mapped Out»), 13-dic:** `videos/_kit_atlas3d/mapas/mundo/`.
  Base = el mundo de Classic `classic/maps/eses/original/-1.jpg` (`mundo_original.jpg`; en inglés: `interface/worldmap/world/world1-12.blp`
  por wago.tools) → `reescalar.py` → `mundo_4k_base.jpg`. `armar_mundo.py` borra sus rótulos, registra la silueta de cada
  continente (Otsu sobre la saturación + ECC afín, IoU ≈ .86) y pega encima `kalimdor_4k.jpg` y `reinos_este_4k.jpg` con
  sus rótulos enteros → **`azeroth_mundo_4k.jpg`** (+ `.json` con las afines y `_armar_hoja.jpg`). Es el MISMO montaje que
  usa la referencia; úsalo de papel en cualquier toma del mundo entero.

### 2.3 Recortes de teselas del mapa mundial (el lienzo común)
Todas las coordenadas de un video viven en UN lienzo: el del mapa mundial de Wowhead Forever. Así un mismo punto sirve para el papel, la losa, el relieve y las rutas.
- **Configuración y manifiesto:** `https://nether.wowhead.com/forever/data/world-map` (`classicplus.config` + `classicplus.manifest`).
- **Teselas:** `https://wow.zamimg.com/images/wow/classicplus/world-map/v3/<continente>/<zoom>/<fila>/<col>.webp`. A zoom z, una tesela de 256 px cubre 256·2^(7−z) unidades del lienzo.
- **Recorte:** un rect `[[x0, y0], [x1, y1]]` del lienzo, en 16:9, que encuadre lo que cuenta la voz. `_mapas.py` pega las teselas de TODOS los continentes que tocan el rect y guarda `mapas/<rect>.jpg` (3200-3812 px). También escribe `mapas/_rects.json` (`rect`, `zoom`, `tam`, `nota`) y su línea en `_fuentes.txt`.
- Rects de `wow_bandas_9dic`: `norte_kalimdor` z6, `hyjal_3d` z7, `marjal_3d` z6, `reinos_sur` z6 y `mundo_ruta` z4.
- **Qué zoom:** el más bajo que dé ≥ 2500 px de ancho (ancho del recorte = (x1 − x0) / 2^(7−z) px). En la práctica: **z4** para el mundo (los dos continentes), **z6** para una región, **z7** para una zona (7 es el máximo; el mínimo de las teselas es 2).
- **El rect de una zona** no se inventa: es su `rect` de `places` (`_lugares.py`, §2.4). `hyjal_3d` y `marjal_3d` son exactamente eso.
- **Las teselas NO tienen rótulos.** Por eso no son la base de las vistas generales (esa es el papel, §3). Sirven para tres cosas: el relieve (`preparar.py alturas`), el detalle fino del `<rect>_base.jpg` y la textura de la cara de cada losa.

### 2.4 Puntos (`_pins.json`), rects de zona y coordenadas
- **`_pins.json`** = `{"clave": [X, Y, "qué es"], "_fuente": "…"}` en coordenadas del LIENZO. Sale de los `pois`/`places` del mismo `world-map`. Los rects de zona son los `places` con `kind=zone` (o `capital`).
- **Hasta el 2-dic ningún script los escribía:** `_pins.json` de `wow_bandas_9dic` y la tabla `ZR` de su `_puntos.py` (igual que la de `wow_errores_60/_coords_check.py`) se copiaron A MANO. Desde ahora se vuelcan con `_lugares.py` (abajo), que deja la fuente y la fecha.
- **Qué trae el `world-map`** (leído el 2-dic; cada bloque es un `WH.setPageData("wow.worldMap.classicplus.<bloque>", …)`):
  - `places` (894): `name` en INGLÉS, `x`, `y`, `kind` (`zone` 44, `capital` 6, `town`, `subzone`, `landmark`). Las zonas y capitales traen además `rect` (lienzo), `area` (= id del mapa de zona de zamimg, §2.1) y `uiMap` (id de UiMap, §2.9).
  - `pois` (6389): PNJ (`npc`, `name`, `x`, `y`, `category`, `model` = **displayId**, `body` = ModelID) y entradas de mazmorra o banda (`category` `dungeon`/`raid`, `npc` null).
  - `config`: `continents` con `canvasX`, `canvasY`, `originCol`, `originRow` y `pxPerChunk` (512): de ahí salen el `marco` del mundo real y las casillas ADT (§2.9).
- **`_lugares.py`** (probado el 2-dic; copiarlo a `videos/<v>/`, o subirlo al kit como `teselas.py lugares`, §10):
  ```python
  # -*- coding: utf-8 -*-
  """Lugares y PNJ del guion sacados del mapa mundial de Wowhead Forever → _pins.json + mapas/_zonas_rect.json (con su fuente).
      python _lugares.py "Mount Hyjal" "Winterspring" "Onyxia's Lair" npc:1748 npc:9562
  Nombres en INGLÉS, como los trae el mapa. Zonas y capitales: rect del lienzo + area (id de zamimg) + uiMap + marco (capa
  `mundo`) + casillas ADT para wow.export. PNJ: displayId (`model`)."""
  import datetime
  import json
  import os
  import re
  import sys
  import urllib.request

  D = os.path.dirname(os.path.abspath(__file__))
  URL = "https://nether.wowhead.com/forever/data/world-map"
  YD = 533.3333                                           # yardas por casilla ADT


  def datos():
      t = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read().decode("utf-8")

      def pd(n):
          k = f'WH.setPageData("wow.worldMap.classicplus.{n}",'
          return json.JSONDecoder().raw_decode(t, t.index(k) + len(k))[0]
      return pd("config"), pd("places"), pd("pois")


  def continente(cfg, x, y):
      cs = [c for c in cfg["continents"] if c["canvasX"] <= x < c["canvasX"] + c["width"] and c["canvasY"] <= y < c["canvasY"] + c["height"]]
      return min(cs, key=lambda c: c["width"] * c["height"])


  def mundo(c, x, y):
      """lienzo → (Y, X) del juego y casilla ADT (comprobado el 2-dic con Hyjal, Elwynn y Crestagrana contra UiMapAssignment)."""
      cx, cy = c["originCol"] + (x - c["canvasX"]) / c["pxPerChunk"], c["originRow"] + (y - c["canvasY"]) / c["pxPerChunk"]
      return (32 - cx) * YD, (32 - cy) * YD, cx, cy


  def clave(s):
      return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


  def main(pedidos):
      cfg, places, pois = datos()
      hoy = datetime.date.today().isoformat()
      pf, zf = os.path.join(D, "_pins.json"), os.path.join(D, "mapas", "_zonas_rect.json")
      pins = json.load(open(pf, encoding="utf-8")) if os.path.exists(pf) else {}
      zr = json.load(open(zf, encoding="utf-8")) if os.path.exists(zf) else {}
      pins["_fuente"] = (f"{URL} (places/pois del mapa mundial de Wowhead Forever, leído el {hoy}); coordenadas del LIENZO; "
                         "pasar a u,v de cada mapa con mapas/_rects.json")
      for p in pedidos:
          if p.startswith("npc:"):
              hits = [q for q in pois if q.get("npc") == int(p[4:])]
          else:
              hits = [x for x in places if x["name"].lower() == p.lower()] or \
                     [q for q in pois if q.get("name", "").lower() == p.lower() and not q.get("npc")]
          if not hits:
              print("NO ESTÁ en el mapa:", p)
              continue
          x = hits[0]
          que = x.get("kind") or x.get("category")
          extra = f", npc {x['npc']}, displayId {x.get('model')}" if x.get("npc") else ""
          pins[clave(x["name"])] = [x["x"], x["y"], f"{x['name']} ({que}{extra})"]
          print(f"{clave(x['name']):28s} {x['x']:9.1f} {x['y']:9.1f}  {que}{extra}")
          if x.get("rect"):
              (x0, y0), (x1, y1) = x["rect"]
              c = continente(cfg, x["x"], x["y"])
              Yo, Xn, c0, r0 = mundo(c, x0, y0)
              Ye, Xs, c1, r1 = mundo(c, x1, y1)
              zr[clave(x["name"])] = dict(rect=x["rect"], area=x.get("area"), uiMap=x.get("uiMap"), kind=que, continente=c["key"],
                                          marco=[round(Yo, 2), round(Ye, 2), round(Xn, 2), round(Xs, 2)],
                                          casillas=[[int(c0), int(c1)], [int(r0), int(r1)]], fuente=f"{URL} places, {hoy}")
              print(f"{'':28s} rect {x['rect']}  area {x.get('area')}  uiMap {x.get('uiMap')}  marco {zr[clave(x['name'])]['marco']}  "
                    f"casillas x {int(c0)}-{int(c1)} · y {int(r0)}-{int(r1)}")
      json.dump(pins, open(pf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
      os.makedirs(os.path.dirname(zf), exist_ok=True)
      json.dump(zr, open(zf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


  if __name__ == "__main__":
      main(sys.argv[1:])
  ```
  Salida real del 2-dic: `mount_hyjal` rect `[[17270, 10332], [20604, 12554]]`, area 616, uiMap 2482, marco `[-922.92, -4395.83, 6304.17, 3989.58]` · `redridge_mountains` area 44, uiMap 1433, marco `[-1681.25, -3852.08, -8575, -10022.92]`, casillas x 35-39 · y 48-50 · `highlord_bolvar_fordragon` npc 1748, displayId 5566. Un nombre que no está imprime «NO ESTÁ en el mapa».
  - `tomas.py` y `_puntos.py` leen los rects de `mapas/_zonas_rect.json` en vez de su tabla `ZR` copiada a mano. Un rect de zona sirve tal cual como recorte de teselas en `_mapas.py` (`RECORTES`).
- **PNJ:** las coordenadas de su tooltip `nether.wowhead.com/forever/tooltip/npc/<id>` (campo `map.coords`) son el % de la imagen del mapa de zona. Al lienzo se pasan con el rect de la zona.
  - **Sobre el mapa de zona (`MAPA_ZONA`), u,v = coordenadas del tooltip / 100** (35,2 · 61,8 → u .352, v .618), igual en el `_4k`. Es la forma directa: no hace falta pasar por el lienzo.
  - **Ojo, capitales:** el rect del lienzo NO es el marco del mapa de la ciudad (Bolvar daba 81.6, 54.1 contra 80.0, 38.6 del tooltip). Ahí solo vale el tooltip. **Ventormenta** además: el dibujo de zamimg 1519 es el clásico y las coordenadas de Forever usan otro marco → coordenadas del tooltip de Wowhead CLASSIC (nota de `_puntos.py`).
- **En `tomas.py`:** `UV(rect, clave)` pasa del lienzo a u,v del recorte. Un punto que no está en `_pins.json` se añade con `_lugares.py` o, si no está en el mapa, en `PINS.update({...})` con su fuente en el comentario.
- **Rejilla = solo para COMPROBAR:** `python nucleo/mg_mapa.py rejilla <imagen>` deja `<imagen>_rejilla.jpg` con rejilla cada 0,05. Se mira que cada u,v (del tooltip, de `_pins.json` o del contorno) cae donde dice el mapa. A ojo solo se lee un punto que no tiene fuente (una sala de mazmorra, un pasillo) y se dice en el comentario.
- **El dato se comprueba en el mapa del juego antes de la voz:** en la prueba del kit, «por el sur» y «gnolls al oeste» estaban mal.

### 2.5 Mapas ORIGINALES de mazmorra (Guía de mazmorras del juego)
- **URL:** `https://wow.zamimg.com/images/wow/maps/eses/original/<id>-<piso>.jpg`, 1024x683, con el título de la mazmorra pintado en español. **Es la ruta de RETAIL** (sin `classicplus/`), y es la buena: comprobado el 2-dic, `…/classicplus/maps/eses/original/<id>-<piso>.jpg` y `…/classic/maps/…` dan 404 en 2159-1, 1583-1, 2057-1 y 796-1. (`classicplus/…/<id>.jpg` SIN piso existe para algunas mazmorras, pero sale casi negro: no sirve.)
- **id:** el número de la mazmorra en Wowhead (`wowhead.com/classic/zone=<id>`, buscar la mazmorra y leer la URL). **piso:** 1, 2, 3… Se prueba hasta que da 404.
- **Ojo, remodeladas:** como la ruta es la de retail, una mazmorra que Blizzard rehízo (Monasterio Escarlata, Scholomance, Castillo de Colmillo Oscuro, Minas de la Muerte, Sima Ígnea…) puede traer el trazado NUEVO, no el de Classic/Forever. Antes de usarla se compara con una fuente Classic (mapa de la guía de Wowhead Classic o captura del juego) y se anota en `mapas/_fuentes.txt` qué versión es. Las de los videos hechos (Onyxia, Roca Negra) coinciden.
- **Usados:** 2159-1 Guarida de Onyxia · 1584-1/2 Profundidades de Roca Negra · 1583-1…7 Cumbre de Roca Negra. Mirar cada piso en una hoja: el orden de los pisos no siempre es el del recorrido.
- Se guardan en `mapas/mazmorras/` y se reescalan con `reescalar.py` (§2.6) → `<id>-<piso>_4k.jpg` (K10 usa `2159-1_4k.jpg` de base y de textura de la losa de la sala). En `tomas.py` se cargan con `MAPA_ZONA("2159-1", carpeta="mapas/mazmorras")` (§5.3), NO con `MAPA()`.
- **Un lugar real (mazmorra, cueva) se cuenta sobre ESTE mapa**, inclinado, con su contorno real levantado (K10). Nunca con un corte genérico.

### 2.6 Reescalar (Real-ESRGAN ×4, salida a 4096 de ancho; GPU)
```
python nucleo/atlas3d/reescalar.py <mapa.jpg> <salida_4k.jpg> [--lado 4096]
```
- **La salida queda a `--lado` px de ANCHO (4096 por defecto), no ×4 exacto:** la red sube ×4 y luego se redimensiona a ese ancho. Un mapa de zona de 1024x683 queda en 4096x2732; uno más grande (una pintura de continente) se queda en 4096 aunque ×4 diera más. Para más detalle, `--lado 8192`.
- Real-ESRGAN x4plus en fp16, por mosaicos de 256 con margen de 16 (cabe en los 8 GB de la RTX 4060). Mezcla 80/20 con Lanczos para no perder el trazo pintado.
- La red RRDBNet está escrita dentro del script porque `basicsr` no importa en este Python. Pesos: `E:\FabricaAnimaciones\modelos_ia\realesrgan\RealESRGAN_x4plus.pth`.
- Va en todo mapa al que la cámara se acerca: zonas de close-up, mazmorras y pinturas del continente.
- Usa GPU: no se corre a la vez que un render ni que la voz.

### 2.7 Mosaico de mapas de zona (escala región)
```
python nucleo/atlas3d/mosaico.py <config.json>
```
- **Configuración (ejemplo real: `videos/_kit_atlas3d/mapas/mosaico_8k_cfg.json`):** `{"uimap": "zonas/uimap.json", "zonas": {"elwynn": "zonas4k/elwynn.jpg", …}, "continente": "reinos_este_4k.jpg", "mundo": [Y_oeste, Y_este, X_norte, X_sur], "ancho": 8192, "salida": "mosaico_8k.jpg"}`.
  - **`continente` NO se usa** (comprobado el 2-dic en `mosaico.py`): ninguna línea lee esa clave. Donde no hay zona, el script rellena con un pergamino SINTÉTICO (mediana del color de las zonas + ruido), no con la pintura. El docstring de `mosaico.py` (l. 9 y 13) dice lo contrario: manda el código. Si se quiere la pintura de fondo, hay que programarlo (§10).
- `uimap` = el Region de cada zona en coordenadas del mundo: `{"continente": [...], "zonas": {zona: [minX, minY, maxX, maxY]}}` (el script solo lee `"zonas"`), sacado de `UiMapAssignment` con el build de Forever: `https://wago.tools/db2/UiMapAssignment/csv?build=1.60.1.71139` (columnas `Region_0` = minX, `Region_1` = minY, `Region_3` = maxX, `Region_4` = maxY; fila por `UiMapID`, que da `_lugares.py`, §2.4). **Sin `?build=` wago sirve el de retail, donde los UiMap de Classic no existen.** El build vigente de Forever (producto `wowf`) se lee en `https://wago.tools/api/builds`.
- **Salida:** el mosaico y su `.json` con `rect_uv` de cada zona y `poligonos` (contorno GrabCut donde manda la zona) para las losas.
- **Empalme mosaico → zona sin corte** (kit, `CENITAL_A`/`CENITAL_B`): cenital sobre el centro de la zona a distancia d en el mosaico = cenital en (.5, .5) a distancia d / ancho_uv en la toma de la zona. Fundido de 0,6 s.

### 2.8 Modelos del juego con wow.export, y `adelgazar.py`
- **App:** `E:\Herramientas\wow.export\wow.export.exe` (para `request_access`, la ruta completa). Exportar a GLB con animaciones, build Forever, en `videos/_kit_atlas3d/wx/` (compartido, no se versiona).
- **Personajes con equipo** (pestaña Characters): cada exportación PISA `character/<raza>/male/<raza>male_hd.glb`. Hay que renombrarla al momento a `wx/npc/`. Luego:
  ```
  python nucleo/atlas3d/adelgazar.py wx/npc/<x>.glb wx/npc_ok/<x>.glb [Stand Walk Run EmoteTalk ...]
  ```
  Sin lista deja las 23 de `CONSERVAR`. Sin esto el navegador se queda sin memoria: de ~100 MB baja a 5-22 MB. Compara por nombre base y solo la variación 0.
- **Criaturas:** `wx/creature/<x>/<skin>.glb`. **Edificios (WMO):** `wx/world/wmo/azeroth/buildings/…` (Ventormenta entera = `stormwind/stormwind.glb`, 170 MB, carga bien). **Utilería del escritorio:** `wx/utileria/`.
- **Trampas:**
  - `creature/dragon/dragonskin1black.glb` **sale ROJO**. Para negro: `dragonwhelp/dragonwhelpskinblack.glb`, o un modelo que sí salga negro.
  - `big_keep` sale sin textura (usar `tono`).
  - Los ojos de los humanos HD salen blancos.
  - Ctrl/Shift no multiselecciona: se exporta de uno en uno.
  - Hombreras y arma salen sin piel en el origen; `atlas.js` las cuelga de su hueso (`adjuntos`).
- **El frente de los modelos es +X:** para que mire a una cámara con `giro` g, el modelo va en `giro` g − 90 (± 30 para 3/4). Con `camina`, el modelo ya mira hacia donde avanza.

**Inventario de `videos/_kit_atlas3d/wx/` (contado el 2-dic; se ACTUALIZA en cada exportación nueva).** Lo que no está aquí hay que exportarlo antes de escribir la toma:

| Carpeta | GLB que hay | Ojo |
|---|---|---|
| `creature/dragon/` | `dragonskin1black.glb` | sale ROJO |
| `creature/dragonwhelp/` | `dragonwhelpskinblack.glb` | crías negras (K10) |
| `creature/gnoll/` | `gnoll_redridgegnollwhelpskin.glb`, `gnoll_shadowhidegnollwhelpskin.glb` | |
| `creature/elementalearth/`, `fireelemental/`, `gryphon/`, `ogremage/`, `ridingphoenix/` | **ninguno** (solo texturas PNG) | hay que exportar el modelo |
| `npc/` → `npc_ok/` (adelgazados, 17-22 MB) | `bolvar`, `gath`, `grunt`, `morganth`, `solomon` | usar siempre `npc_ok/` |
| `character/human/male/`, `character/orc/male/` | vacías | ahí cae cada exportación de Characters: renombrar a `npc/` al momento |
| `utileria/` | `bigcandle`, `bottle01`, `candle01`, `generalbookstackshort01`, `generalbookstacktall01`, `generalcandelabra01`, `goblet02`, `mug01` | escritorio (§5.3 `escritorio`) |
| `world/wmo/azeroth/buildings/` | `big_keep`, `chapel/redridgechapel`, `redridge_barracks`, `redridge_blacksmith`, `redridge_humantwostory`, `redridge_human_farm`, `redridge_inn`, `redridge_lumbermill`, `redridge_magetower`, `redridge_stable`, `redridge_townhall`, `stormwind/stormwind` · `collidabledoodads/redridge/redridgedamagedbridge` (13) | `big_keep` sin textura |
| `mundo/` | `crestagrana.glb` (110 MB), `crestagrana_antes_2dic.glb`, `prueba_35_48.glb` | §2.9 |

**Receta PNJ → su modelo** (para no exportar «uno que se parece»):
1. **displayId:** el campo `model` del PNJ en los `pois` del `world-map` (`_lugares.py npc:<id>` lo imprime). Si no está en el mapa, en su página de Wowhead (visor 3D / «Ver en 3D») y se comprueba a mano. El tooltip `nether.wowhead.com/forever/tooltip/npc/<id>` NO trae el displayId.
2. **CreatureDisplayInfo** (build de Forever): `https://wago.tools/db2/CreatureDisplayInfo/csv?build=1.60.1.71139`, fila `ID` = displayId → `ModelID` y `ExtendedDisplayInfoID`.
   - `ExtendedDisplayInfoID ≠ 0` = humanoide con equipo → wow.export pestaña **Characters** (raza, sexo y equipo de ese PNJ) y `adelgazar.py`.
   - `= 0` = criatura → sigue al paso 3.
3. **CreatureModelData** (mismo build): fila `ID` = ModelID → `FileDataID` (ej.: 7661 → 1011653).
4. `https://wago.tools/files?search=<FileDataID>` da la ruta del `.m2` → se busca esa ruta en la pestaña **Models** de wow.export, se elige la piel (`skin`) que diga `CreatureDisplayInfo` y se exporta a `wx/creature/<x>/`.
5. Se anota en el `ESTADO.md` del video: PNJ, displayId, ruta del modelo, piel. (Los pasos dentro de la interfaz de wow.export no se han re-comprobado el 2-dic: si cambió algo, corregir aquí.)

### 2.9 Mundo REAL (wow.export Maps → `mundo_glb.py` → capa `mundo`)
1. **wow.export → pestaña Maps → Export OBJ** de las casillas de la zona: por casilla, `adt_X_Y.obj` + `tex_X_Y.png` + `adt_X_Y_ModelPlacementInformation.csv`. Quedan en `E:\FabricaAnimaciones\wowexport\maps\azeroth` (Reinos del Este). wow.export hace una carpeta por mapa del juego: Kalimdor caerá en otra (`…\maps\kalimdor`, por el nombre interno del mapa; el 2-dic solo existe `azeroth`, comprobar el nombre al exportar) y esa carpeta es la que se pasa a `mundo_glb.py`.
2. **Qué casillas:** las imprime `_lugares.py` (§2.4) desde el rect de la zona en el lienzo: `casilla_x = originCol + (x − canvasX) / 512`, `casilla_y = originRow + (y − canvasY) / 512` (`config.continents` del `world-map`). Es lo mismo que, con el marco en coordenadas del mundo, `casilla_x = floor(32 − Y / 533.33)` y `casilla_y = floor(32 − X / 533.33)`.
   - Crestagrana con el marco de Forever (`UiMapAssignment`): x 35-39 · y 48-50. El kit usó 35-38 × 48-50 (12 casillas) con el marco clásico (Y −1570…−3741 → x 34,9…39,0): la columna 39 casi no entra en el mapa, pero con el marco de Forever entra una franja. Ver el ojo del paso 4.
3. **Armar un GLB** (Blender sin ventana + el complemento de wow.export en `E:\Herramientas\wow.export\addon`):
   ```
   "C:/Program Files/Blender Foundation/Blender 4.2/blender.exe" -b -P nucleo/atlas3d/mundo_glb.py -- \
       E:/FabricaAnimaciones/wowexport/maps/azeroth videos/_kit_atlas3d/wx/mundo/<zona>.glb 35_48 36_48 ... [--con-interiores]
   ```
   - Crestagrana: 12 casillas ≈ 115-132 MB, ~11 min.
   - Quita los grupos INTERIORES de cada WMO y sus doodads (`--con-interiores` los deja, para un diorama dentro de un edificio).
   - El modo de mezcla del juego viaja en el nombre del material (`_B<n>`).
   - Utilería suelta (un GLB por modelo): `… -P nucleo/atlas3d/mundo_glb.py -- --doodads <carpeta_salida> <m1.obj> <m2.obj> …`.
4. **`marco` de la capa `mundo`** = rect del mapa de papel de la zona en coordenadas del juego: `[Y izq (oeste), Y der (este), X arriba (norte), X abajo (sur)]`.
   - Es el `WorldMapArea` (LocLeft, LocRight, LocTop, LocBottom), o el `UiMapAssignment` (`[maxY, minY, maxX, minX]`) del build de Forever (`…/db2/UiMapAssignment/csv?build=1.60.1.71139`, §2.7; sin `?build=` da retail). O directo del rect de `places` con la fórmula del lienzo: `_lugares.py` lo escribe en `mapas/_zonas_rect.json` (`marco`). Las dos vías coinciden exacto (comprobado el 2-dic con Hyjal 2482, Elwynn 1429 y Crestagrana 1433).
   - Crestagrana en el kit: `[-1570.83, -3741.67, -8575, -10022.92]` (WorldMapArea clásico).
   - **Ojo, sin resolver:** el `UiMapAssignment` de Forever da para Crestagrana `[-1681.25, -3852.08, -8575, -10022.92]` (110 yardas corrido en Y), y el mapa `crestagrana.jpg` del kit ES el de Forever (zamimg `classicplus` 44, idéntico al de `wow_bandas_9dic`). Cuál de los dos marcos casa con la pintura NO está comprobado: antes de la próxima toma con `mundo`, sacar un cuadro cenital con la capa `mundo` a `op` .5 sobre el papel (`render.py … --cuadros t`) y quedarse con el marco en el que caminos, río y pueblo calzan. Anotar aquí el resultado.
   - Con el marco, **u,v del mundo = u,v del mapa de papel**: sirven los mismos puntos, modelos y cámaras. Sin él, sale girado 180°.
5. La capa carga en ~7 s. La altura del suelo sale de los vértices del terreno (rejilla 512). Con el mundo real sobran casas, fuerte, árboles y faroles hechos a mano.

### 2.10 Retratos, íconos y fuentes
- **Retrato de un PNJ** (para medallones, R44):
  - el mismo modelo en una toma sin mapa, cámara de frente (`giro` de cámara 90 con el modelo en 0);
  - `render.py <toma> <carpeta> --cuadros t --png` (PNG con alfa);
  - recorte DESDE ARRIBA (que se vea la cara, nunca el pecho) → `caras/<slug>.png` del video (la carpeta que lee `Fc(slug)` en `efectos.py`; `wow_bandas_9dic` no tiene `retratos/`).
  - `mg_atlas.medallon()` pide la IMAGEN abierta (`Image.open(Fc("onyxia")).convert("RGBA")`), no la ruta (§7.2).
- **Íconos de objetos:** los de Wowhead (`ico:<icono>` en el kit de mapas).
- **Fuentes:**
  - Cinzel (OFL): `nucleo/datos/fuentes_atlas/`.
  - FRIZQT y MORPHEUS del juego: `E:\FabricaAnimaciones\wowexport\fonts`. **Nunca se versionan.**

---

## 3. Paso 2: el papel del continente CON sus letras (`atlas/papel/papel.py`)

```
python videos/<v>/atlas/papel/papel.py      → papel/_ajuste.json, papel/<rect>_papel.jpg, <rect>_base.jpg, papel/zonas.json
```
Copiar de `videos/wow_bandas_9dic/atlas/papel/papel.py`. Pasos:
1. **AJUSTE** (`ajustar()` → `_ajuste.json`): cada pintura original se alinea con el lienzo de Wowhead por correlación de máscaras de tierra contra `mapas/mundo_ruta.jpg` (un recorte de teselas que contenga los continentes).
   - **Las pinturas y las teselas NO comparten coordenadas.** Exigir `score ≥ .7` y comprobar la superposición.
   - El ajuste queda en caché: si cambias la pintura, borra `_ajuste.json`.
2. **LIMPIEZA** (`limpias()`): borra los rótulos del MAR (`ROTULOS`, px de la pintura original) con inpaint a 1/4 más el grano de un parche de mar limpio (`MAR_LIMPIO`).
   - **`BORRAR_LETRAS = False`: las letras gigantes del continente SE QUEDAN** (regla del usuario; la referencia nunca las borra).
   - **Los rótulos del mar NO tienen razón escrita** para borrarse (ni en el código ni en las notas de `wow_bandas_9dic`), y la regla del usuario es «el mapa es el del juego original». Por defecto, en un video nuevo **`ROTULOS` vacío**: solo se borra un rótulo de mar que la `costura` (paso 3) parte por la mitad o que tapa algo que la toma enseña, y se anota el porqué en el comentario.
   - Con `np.roll` de la imagen entera se copió «THE VEILED SEA» encima de «KALIMDOR»: usar siempre el parche limpio.
3. **PAPEL** (`papel(nombre, ancho)`): arma la pintura ×4 en las MISMAS u,v que el recorte de teselas `<rect>` (`_rects.json`). Así sirven los mismos pines. Entre continentes funde en mar abierto (`costura` en X del lienzo).
4. **BASE** (`base(nombre)` → `<rect>_base.jpg`): el color del papel (desenfocado, Gauss 12) multiplicado por el detalle fino del mapa de zonas en la tierra (`detalle .55`) más un tinte sepia (`sepia .22`). En `wow_bandas_9dic` `PAPEL()` usa este archivo, y además con `gris .28`.
   - **Choca con la regla del usuario** («el mapa de fondo es el ORIGINAL»): la base ya no es la pintura del juego (tierra desenfocada, trazos de las teselas, sepia, y encima gris). **Por defecto, en un video nuevo la vista general usa `<rect>_papel.jpg`** (la pintura original reescalada, con sus letras) y `gris` ≤ .1 (0 si hay diorama: con gris se ve la costura).
   - El detalle de las teselas solo entra donde la cámara se acerca a una zona (en la losa o en el mapa de zona, §5.3 `MAPA_ZONA`), o en toda la base solo si el usuario lo aprueba viendo una hoja antes|después (`_papel.jpg` contra `_base.jpg`, el mismo encuadre, ≤ 640 px).
5. **ZONAS** (`zonas()` → `zonas.json`): `{zona: {"pintura", "area", "lienzo": [[X, Y], …]}}`.
   - Relleno hasta las líneas de frontera de la pintura ORIGINAL, desde una semilla (un pin de la zona, o `(pin, dx, dy)` en px).
   - Las letras del continente tapan la frontera: se cierran por su eje (`LETRAS`).
   - Contorno suavizado ×4 (sin dientes de sierra en la losa).

**Por video hay que ajustar (todo dentro de `papel.py`, comprobado el 2-dic):**
- `PINT` (archivo original, archivo 4K y caja de la tierra), `ROTULOS`, `LETRAS`, `MAR_LIMPIO` y la tabla `ZONAS` (zona → pin semilla).
- **`costura = 30200`** está escrita DENTRO de `papel()` (l. 130), no arriba con el resto: hay que buscarla ahí. Es la X del lienzo a mitad del mar entre Kalimdor y los Reinos del Este.
- **El recorte `mundo_ruta`** es obligatorio con ESE nombre: `MR = RECTS["mundo_ruta"]` y `ajustar()` lee `mapas/mundo_ruta.jpg`. Sin él, el script se cae al arrancar.
- **`PINS.update({...})`** de puntos que no están en `_pins.json` está DUPLICADO en `papel.py` y en `tomas.py` («los mismos que añade tomas.py»): si se añade uno, en los dos. Mejor: meterlos en `_pins.json` con `_lugares.py` (§2.4) y borrar los dos `update`.
- **`__main__`** tiene escritos los recortes y su ancho: `("norte_kalimdor", 4096), ("reinos_sur", 4096), ("mundo_ruta", 4096)`. Cambiarlos por los `_rects.json` del video.

**Revisar las zonas:** desde la carpeta del video, `python atlas/papel/_ver.py norte_kalimdor,reinos_sur` dibuja cada zona de `zonas.json` sobre el papel. Toda losa que se vaya a levantar tiene que verse bien cerrada.
- El `_ver.py` de `wow_bandas_9dic` escribe a 1200 px en una carpeta fija (`atlas/render/_revision_2dic/_v.jpg`) que en un video nuevo no existe, y no avisa si no pudo escribir. Usar esta versión (probada el 2-dic; deja la hoja a 640 px, la regla de imágenes reducidas):
  ```python
  # -*- coding: utf-8 -*-
  """Hoja de revisión de las zonas de zonas.json dibujadas sobre el papel, a ≤ 640 px de ancho (para mirarla).
      python atlas/papel/_ver.py norte_kalimdor,reinos_sur [salida.jpg]      (desde la carpeta del video)
  Sin salida: atlas/render/_revision/_zonas.jpg (crea la carpeta)."""
  import json
  import os
  import sys

  import cv2
  import numpy as np

  ANCHO = 640
  R = json.load(open("mapas/_rects.json", encoding="utf-8"))
  Z = json.load(open("atlas/papel/zonas.json", encoding="utf-8"))
  sal = sys.argv[2] if len(sys.argv) > 2 else os.path.join("atlas", "render", "_revision", "_zonas.jpg")
  filas = []
  for n in sys.argv[1].split(","):
      im = cv2.imread(f"atlas/papel/{n}_papel.jpg")
      h, w = im.shape[:2]
      im = cv2.resize(im, (ANCHO, round(h * ANCHO / w)), interpolation=cv2.INTER_AREA)
      (X0, Y0), (X1, Y1) = R[n]["rect"]
      for z, d in Z.items():
          p = np.array([[(x - X0) / (X1 - X0) * ANCHO, (y - Y0) / (Y1 - Y0) * im.shape[0]] for x, y in d["lienzo"]], np.int32)
          cv2.polylines(im, [p], True, (0, 0, 255), 1, cv2.LINE_AA)
          cv2.putText(im, z, tuple(int(c) for c in p.mean(0)), cv2.FONT_HERSHEY_SIMPLEX, .35, (255, 255, 255), 1, cv2.LINE_AA)
      cv2.putText(im, n, (6, 16), cv2.FONT_HERSHEY_SIMPLEX, .45, (80, 220, 255), 1, cv2.LINE_AA)
      filas.append(im)
  os.makedirs(os.path.dirname(sal) or ".", exist_ok=True)
  if not cv2.imwrite(sal, np.vstack(filas)):
      sys.exit(f"no se pudo escribir {sal}")
  print(sal)
  ```

---

## 4. Paso 3: `preparar.py` (todos sus comandos)

```
python nucleo/atlas3d/preparar.py alturas <mapa.jpg> <salida.png> [--montes 1.0] [--agua 0.4] [--detalle 0.35]
python nucleo/atlas3d/preparar.py zona    <mapa.jpg> u,v [--umbral 0.42] [--eps 1.2]
python nucleo/atlas3d/preparar.py diorama <mapa.jpg> u0,v0,u1,v1 <base> [--lado 1024] [--montes 1] [--agua .6] [--detalle .35]
python nucleo/atlas3d/preparar.py foco    <mapa.jpg> <salida.png> u,v u,v u,v ...
```
**Lo que la línea de comandos NO deja (comprobado el 2-dic en `preparar.py`; mientras no se programe, §10):**
- `alturas` sale SIEMPRE a 1024 de ancho: la función acepta `lado`, pero la CLI solo lee `--montes`, `--agua` y `--detalle`.
- `zona` solo lee `--umbral` y `--eps`. El `cierre` (3 px: cierra los huecos de la línea de frontera) solo se cambia desde Python: `from preparar import zona; zona("mapa.jpg", (.52, .61), cierre=5)`.
- `diorama` sí acepta `--detalle` (el docstring de arriba de `preparar.py` no lo dice).
- **`--montes` significa cosas OPUESTAS:** en `alturas` MULTIPLICA la altura (más = cerros más altos); en `diorama` sube el UMBRAL de la máscara de montaña (más = MENOS montaña).

### 4.1 `alturas`: relieve sacado del dibujo
- Los cerros del mapa de WoW están pintados con trazos café de mucho contraste: suben. Los prados lisos quedan bajos y el agua azul se hunde. Sale un PNG gris de 1024 de ancho.
- Ejemplo: `preparar.py alturas videos/<v>/mapas/hyjal_3d.jpg videos/<v>/mapas/hyjal_3d_alt.png`.
- **Limitación:** la nieve y las montañas verdes salen PLANAS. Se corrige por video con lo que dice el mapa del juego. Ver `videos/wow_bandas_9dic/_relieve.py`: domo en la cima de Hyjal (Nordrassil), nieve que sube en Cuna del Invierno, Marjal ×.55, guardado en PNG de 16 bits.
- En la capa `mapa`, `suavizar` (3-6) quita grumos y burbujas, y `aplanar` hace explanadas bajo ciudades (helper `explanada()`, §5.3).

### 4.2 `zona`: contorno real de una zona en un mapa con fronteras
- Rellena desde u,v hasta las líneas oscuras de frontera y escribe `[[u, v], …]` con el número de vértices y el % del mapa. Ejemplo: `preparar.py zona mapas/reinos_este_4k.jpg .52,.61`.
- **Qué es frontera:** un píxel más oscuro que su entorno (luminancia < media local − .07) o más oscuro que `--umbral` (.42) en absoluto.
- Si se sale por un hueco de la frontera: SUBIR `--umbral` (más píxeles cuentan como línea) o subir el `cierre` (solo desde Python, arriba). Si se queda corto porque toma trazos del dibujo por frontera: bajar `--umbral`. `--eps` = simplificación del contorno en px.
- Para las zonas del papel del continente es mejor `papel.py zonas()`: cierra las letras y suaviza ×4.

### 4.3 `diorama`: la zona que SUBE del mapa pintado (modo Riverglades)
```
python nucleo/atlas3d/preparar.py diorama videos/<v>/mapas/hyjal.jpg .06,.08,.95,.95 videos/<v>/atlas/diorama/hyjal
```
Recorta la caja del mapa y deja cinco archivos con el prefijo `<base>`:

| Archivo | Qué es | Revisar |
|---|---|---|
| `_rec.jpg` | El recorte (a `--lado` px) | Que sea la zona entera, sin el marco dorado del mapa |
| `_mont.png` | Máscara de MONTAÑA: papel café con trazos de cerro | **En blanco tiene que quedar SOLO la montaña dibujada.** Si entra prado o camino, subir `--montes` (sube el umbral: 1.3 = menos montaña; .7 = más) |
| `_alt.png` | Alturas: suben con la distancia al valle, más las crestas del trazo, más una ondulación suave; el agua hundida | Valles abajo, paredes que salen de sus orillas |
| `_pin.png` | PINTURA del terreno: los colores del mapa SIN letras, íconos ni contornos (inpaint), promediados por clase (montaña, valle, agua). Opaca a propósito: con alfa 0 el navegador pierde el color | Que no queden manchas de letras |
| `_agua.png` | Máscara del agua (ríos finos incluidos). La capa la lee sola si se llama igual que `_pin` | Lagos y ríos sí; íconos azules no |

- La consola imprime el % de agua, de montaña y de trazos.
- **La `caja` del comando tiene que ser la MISMA que la `caja` de la capa `diorama`, sobre el MISMO mapa** que la capa `mapa` de esa toma. Así, con relieve 0, el diorama es idéntico al mapa.
- `--lado 2048` desde el `_4k` da una pintura más nítida (la geometría se muestrea a ≤ 768 px de todos modos).
- Prueba completa: `videos/wow_bandas_9dic/atlas/diorama/prueba_hyjal.json` → `prueba_hyjal.mp4` y `cuadros/`.

### 4.4 `foco`: máscara para apagar lo de fuera
- `preparar.py foco <mapa.jpg> <salida.png> u,v u,v …` → polígono blanco difuminado.
- En la capa `mapa`: `foco: "<ruta>"` y `focoK` (claves). `gris` y `oscuro` se aplican solo fuera del polígono.
- **Úsalo poco:** en la referencia, resaltar es LEVANTAR (losa con glow), no oscurecer.

---

## 5. Paso 4: `atlas/tomas.py`

### 5.1 Esqueleto
Copiar las líneas 1-210 de `videos/wow_bandas_9dic/atlas/tomas.py` (helpers) y escribir debajo una sección por toma, como K10. **Al copiarlas, cuatro cambios** (los tres primeros probados el 2-dic; `wow_bandas_9dic` sigue con la versión vieja):
1. **`toma()` se reemplaza ENTERA por la de §5.8** (la de `wow_bandas_9dic` deja tiempos globales en la toma: los huevos de K10 nunca se abren).
2. **Se añaden `MAPA_ZONA()` y `EMPALME()`** (debajo de `MAPA`), y se lee `mapas/_zonas_rect.json` (lo escribe `_lugares.py`, §2.4):
   ```python
   ZRECT = json.load(open(os.path.join(V, "mapas", "_zonas_rect.json"), encoding="utf-8"))


   def MAPA_ZONA(nombre, carpeta="mapas", **kw):
       """Mapa de ZONA o de MAZMORRA, plano y sin _alt.png (MAPA() pide un _alt.png que estos mapas no tienen)."""
       hd = os.path.exists(os.path.join(V, carpeta, nombre + "_4k.jpg"))
       c = dict(tipo="mapa", textura=f"{R}/{carpeta}/{nombre}{'_4k' if hd else ''}.jpg", relieve=0, segs=64, orla=.35,
                falda="#0d0b08")
       c.update(kw)
       return c


   def EMPALME(rect_a, zona, q):
       """Clave de cámara de la toma B (MAPA_ZONA de `zona`) que repite el encuadre q de la toma A (recorte `rect_a`).
       Vale porque el mapa de zona cubre justo el rect de la zona (los dos en proporción 1,5). Mismo incl y giro."""
       (x0, y0), (x1, y1) = ZRECT[zona]["rect"]
       (X0, Y0), (X1, Y1) = RECTS[rect_a]["rect"]
       u0, u1 = (x0 - X0) / (X1 - X0), (x1 - X0) / (X1 - X0)
       v0, v1 = (y0 - Y0) / (Y1 - Y0), (y1 - Y0) / (Y1 - Y0)
       return dict(q, u=round((q["u"] - u0) / (u1 - u0), 4), v=round((q["v"] - v0) / (v1 - v0), 4),
                   dist=round(q["dist"] / (u1 - u0), 2))
   ```
   Salida probada: `MAPA_ZONA("hyjal")` → `hyjal_4k.jpg` (existe el 4K); `MAPA_ZONA("desolace")` → `desolace.jpg`; `MAPA_ZONA("2159-1", carpeta="mapas/mazmorras")` → `2159-1_4k.jpg`. `EMPALME("norte_kalimdor", "mount_hyjal", dict(t=5, u=.30, v=.55, dist=30, incl=55, giro=-10))` → `u .5639, v .4448, dist 67.49`. **`EMPALME` no se ha probado aún en un render:** comprobarlo con `--cuadros` del último cuadro de A y el primero de B, lado a lado (§7.1). Los objetos de A también cambian de escala (×1/(u1−u0)): que no haya ninguno en el cuadro del empalme, o que se escalen igual.
3. **`PAPEL()` apunta a `atlas/papel/<rect>_papel.jpg` con `gris` ≤ .1** (0 con diorama), no a `_base.jpg` con `gris .28` (§3 paso 4, regla del mapa ORIGINAL).
4. **`PINS.update({...})`** fuera: esos puntos van a `_pins.json` con `_lugares.py` (§2.4), y así `papel.py` y `tomas.py` dejan de llevar cada uno su copia.
- **Constantes:** `R = "/videos/<v>"`, `WX = "/videos/_kit_atlas3d/wx"`, rutas de modelos (`NPC + "bolvar.glb"`…) y la paleta de bando: `AZUL #2f5fd0` (Alianza o Ventormenta), `ROJO #c62a1e` (Horda), `VERDE #2fae4a`, `ORO #d8a23f`, `MORADO #8a4cff` (culto), `BRONCE #b07a2a`.
- **Lee:** `timeline.json` (frases y palabras), `mapas/_rects.json`, `mapas/_zonas_rect.json` (§2.4), `_pins.json` y `atlas/papel/zonas.json`.
- **Escala:** el mapa mide **100 unidades de ancho** (fondo = 100·alto/ancho de su textura). `alto` y `dist` van en esas unidades.
  - Banderas: 4,5-6 en vistas generales (2,6 se pierden).
  - Personajes: 1,6-1,8 sobre un mapa de zona.
  - Crías: 1,6-2,2. Dragón: 6.

### 5.2 Tiempos amarrados a la voz: `F`, `E`, `W`
Todo se escribe en **segundos GLOBALES** del video, leídos de `timeline.json`: `FR = {frase["key"]: frase}`, con `words = [{"w", "s", …}]`. Si la voz cambia, se vuelve a correr y todo cae en su sitio.

| Helper | Firma | Devuelve | Ejemplo |
|---|---|---|---|
| `F` | `F(k)` | Inicio de la frase `k` | `g0 = F("o_fases_0") - .2` |
| `E` | `E(k)` | Final de la frase `k` | `g1 = E("t_donde_5") + .4` |
| `W` | `W(k, pal, n=0)` | Inicio de la n-ésima palabra (desde 0) de la frase `k` que EMPIEZA por `pal`, sin acentos. `KeyError` si no está | `tHu = W("o_fases_0", "huevos")` |

- **Ojo:** `W` compara por prefijo: `W(k, "Lo")` también agarra «Lord». Usa palabras largas o `n=`.
- El `w()` del kit (`_kit_atlas3d/montaje.py`) busca primero la palabra exacta (y cuenta n desde 1).
- **Palabra que quizá no está** (Whisper la escribió distinto), patrón de K10:
  `tAm = W("o_fases_0", "amuleto") if any(_n(w["w"]).startswith("amuleto") for w in FR["o_fases_0"]["words"]) else g0 + .6`.

### 5.3 Helpers (firma, qué hace, ejemplo)

| Helper | Firma | Qué hace |
|---|---|---|
| `UV` | `UV(rect, clave)` | Pin del lienzo (`_pins.json`) → `[u, v]` en el recorte `rect` |
| `MAPA` | `MAPA(nombre, **kw)` | **Solo para recortes de TESELAS que tienen `_alt.png`** (`norte_kalimdor`, `reinos_sur`, `mundo_ruta`, `hyjal_3d`, `marjal_3d` en `wow_bandas_9dic`): `mapas/<nombre>.jpg` + `_alt.png`, `segs 420`, `suavizar` (de `SUAV`), `orla .35`, `falda #0d0b08` y las explanadas de ese mapa. **Llamar `explanada()` ANTES**: `MAPA` copia la lista en ese momento. Un mapa de zona o de mazmorra NO tiene `_alt.png`: con `MAPA()` la textura de altura no existe y la toma no se renderiza (chequeo n.º 5) → `MAPA_ZONA` |
| `MAPA_ZONA` | `MAPA_ZONA(nombre, carpeta="mapas", **kw)` | Mapa de zona (`mapas/hyjal`) o de mazmorra (`carpeta="mapas/mazmorras"`, `"2159-1"`), PLANO (`relieve 0`, `segs 64`, `orla .35`, `falda #0d0b08`); usa el `_4k.jpg` si existe. Código en §5.1. K10 escribe este dict a mano |
| `EMPALME` | `EMPALME(rect_a, zona, q)` | Clave de cámara de la toma del mapa de zona que repite el encuadre `q` de la toma anterior sobre el recorte `rect_a` (§5.1, §7.1) |
| `explanada` | `explanada(mapa, *uv, r=2.5)` | Explanada bajo cada ciudad o asentamiento que se nombra (si no, las casas se entierran o la ciudad se «derrite»). Ciudades grandes, r 6-9 |
| `PAPEL` | `PAPEL(rect, **kw)` | **Base de toda vista general.** En `wow_bandas_9dic`: `atlas/papel/<rect>_base.jpg` con `gris .28`. **En un video nuevo: `<rect>_papel.jpg` (la pintura original) con `gris` ≤ .1** (§3 paso 4, §5.1); `relieve 0`, `segs 64`, `orla .35` |
| `POLZ` | `POLZ(rect, zona)` | Contorno de `zonas.json` (lienzo) → `[[u, v], …]` del recorte |
| `_dentro` | `_dentro(pol, u, v)` | Punto dentro del polígono |
| `adentro` | `adentro(rect, zona, uv, paso=.15)` | Si un pin cae en la frontera o sobre las letras, lo acerca al centro de la zona hasta que cae dentro. Ej.: `M["rexxar"] = adentro(MR, "desolace", M["rexxar"])` |
| `ZONA` | `ZONA(rect, zona, [(t_sube, t_baja), …], elev=2.0, grosor=1.2, ancla=None, puntos=())` | Losa de la zona con la textura del recorte de teselas (su mapa de zona en las mismas u,v), `tinteK .03`, canto oscuro y **glow por defecto**. Sube en cada `t_sube` (elev en 0,8 s) y se hunde después de `t_baja` (`None` = hasta el final). Añade el `polvo` del borde al subir. Imprime `AVISO` si un punto de `puntos` cae fuera (esa bandera no subiría con la losa). En el mapa del mundo, losa baja: `elev 1.3, grosor .8` |
| `toma` | `toma(nombre, g0, g1, capas, camara, **escena)` | Escribe `tomas/<nombre>.json` pasando a tiempo LOCAL lo que lleva tiempo (§5.8) y anota la ventana en `LISTA` → `_lista.json` |
| `polvo` | `polvo(t0, dur=.9, **kw)` | Bocanadas y terrones cuando algo sale de la tierra: `poligono=` (borde de losa), `area=` o `u, v, radio` (anillo). «Esos efectos sencillos son los que dan la diferencia» |
| `bandera` | `bandera(t0, uv, color, emblema="ojo", alto=4.5, giro=20, ancla=None)` | Bandera que sale de la tierra en 0,7 s (`dy` desde −alto) con su anillo de polvo. Devuelve `[capa, polvo]` (para marcarla ★: `b = bandera(…); b[0]["estrella"] = True`). Emblemas: `montana`, `leon`, `ojo`. El ancla de su rótulo va arriba: `anclas=dict(id=[u, v, 5.3-6.8])`. **Es solo ASTA + paño con emblema dibujado en canvas** (campos de `capaBandera`: `u`, `v`, `alto`, `color`, `orla`, `emblema`, `emblemaColor`, `t0`, `t1`, `dy`, `giro`, `ancla`): no lleva imagen de emblema propia ni hay estandarte COLGANTE. Para el escudo real de una facción o un estandarte que cuelga: o el modelo del juego con `tipo: "modelo"` (exportado con wow.export, §2.8), o una capa nueva en `atlas.js` (§9, §10) |
| `flecha` | `flecha(de, a, t0, color, dur=1.3, ancho=1.2, arco=3.0, curva=0.0, **kw)` | Cinta 3D con filete de oro, bisel, sombra y punta de lanza; se dibuja en arco limpio sobre el relieve. Color por bando |
| `crias` | `crias(t0, uv, n=3, alto=2.2, dy=5, semilla=0)` | n crías del Vuelo Negro volando en grupo (`entra="escala"`, `vuela`). Patrón para cualquier bandada |

**Ejemplo: K1 CORREGIDO** (vista general del norte de Kalimdor, «tres entradas»). **El código actual de `wow_bandas_9dic` aún NO está así:** allí la toma dura 42,8 s, arranca cenital (`incl` 88, `fov` 35), baja a `incl` 40-48 en los close-up, no lleva `desenfoque` ni ★, y el chequeo del 2-dic (23 h) le da 4 ERROR (sin desenfoque, sin ★, huecos de 8,9 s y 20 s sin nada que entre) y 4 AVISO (cenital al arrancar, hueco de 6 s, Azshara que se sale del cuadro, `incl` 40 sin 3D). Esta versión se probó el 2-dic con la `toma()` de §5.8 y `PAPEL` a `_papel.jpg`: **chequeo 0 ERROR / 0 AVISO** (con los dos eventos 2D de abajo declarados en `_eventos2d.json`).
```python
NK = "norte_kalimdor"
P_HY, P_CU, P_FA = UV(NK, "entrada_bandas_hyjal"), UV(NK, "cuna"), UV(NK, "bastion_faucenegra")
g0, g1 = F("t_donde_1") - .2, E("t_donde_3") + .4          # «ocupa más terreno…» y «tres puertas» van en OTRA toma (★ de escala)
tM1 = W("t_donde_1", "Monte")                 # Hyjal sube la PRIMERA vez que se nombra (así lo hace el código real)
tE = W("t_donde_1", "tres")                   # «tres entradas»: se encienden las tres puertas
tH, tC, tF = W("t_donde_2", "Monte"), W("t_donde_2", "Cuna"), W("t_donde_3", "Faucenegra")
tN, tNE = W("t_donde_2", "nevada"), W("t_donde_2", "noreste")
tPu = W("t_donde_3", "puertas")
capas = [PAPEL(NK)]                           # _papel.jpg = la pintura original con sus letras, gris ≤ .1
capas += ZONA(NK, "hyjal", [(tM1, None)], elev=2.4, grosor=1.4, puntos=[P_HY])
capas += ZONA(NK, "cuna_invierno", [(tC - .3, tF - .6)], elev=2.4, grosor=1.4, puntos=[P_CU])     # se hunde al pasar a Azshara
capas += ZONA(NK, "azshara", [(tF - .3, None)], elev=2.4, grosor=1.4, puntos=[P_FA])
capas += [dict(tipo="sello", u=p[0], v=p[1], radio=1.4, color="#ffd27a", t0=tE + i * .25, dur=.9, gira=4)    # «tres entradas»
          for i, p in enumerate((P_HY, P_CU, P_FA))]
b_hy = bandera(tH, P_HY, VERDE, "montana", alto=6, ancla="hyjal")
b_hy[0]["estrella"] = True                    # la capa ★ (la escena lleva el texto en `estrella=`)
capas += b_hy + bandera(tC, P_CU, AZUL, "ojo", alto=6, ancla="cuna") + bandera(tF, P_FA, BRONCE, "montana", alto=6, ancla="faucenegra")
capas += [dict(tipo="ventisca", u=P_CU[0], v=P_CU[1], radio=4, alto=4, n=500, t0=tN, op=[[tF - .9, 1], [tF - .3, 0]]),   # «tierra nevada»
          dict(tipo="ruta", ruta=[P_HY, P_CU], t0=tNE, dur=1.0, color="#9fd0ff", borde="#10243a", ancho=.22, guion=.5, hueco=.35, dy=.6),
          flecha(P_FA, P_HY, tPu, BRONCE, dur=1.2, arco=4.0)]                                  # «una de las puertas… detrás de su último jefe»
cam = [dict(t=g0, u=.45, v=.55, dist=74, incl=62, giro=-6),              # arranca YA inclinado (nunca cenital 88)
       dict(t=tM1 - .3, u=P_HY[0], v=P_HY[1], dist=56, incl=60, giro=-10),
       dict(t=tE, u=.47, v=.52, dist=70, incl=62, giro=-4),             # las tres puertas a la vista
       dict(t=tH - .3, u=P_HY[0], v=P_HY[1], dist=40, incl=55, giro=-14),
       dict(t=tC - .2, u=(P_HY[0] + P_CU[0]) / 2, v=(P_HY[1] + P_CU[1]) / 2, dist=48, incl=57, giro=-6),
       dict(t=tF - .3, u=(P_CU[0] + P_FA[0]) / 2, v=(P_CU[1] + P_FA[1]) / 2, dist=60, incl=58, giro=6),
       dict(t=tPu, u=(P_FA[0] + P_HY[0]) / 2, v=(P_FA[1] + P_HY[1]) / 2, dist=72, incl=62, giro=8),
       dict(t=g1, u=(P_FA[0] + P_HY[0]) / 2, v=(P_FA[1] + P_HY[1]) / 2, dist=76, incl=63, giro=6)]
toma("K1_kalimdor", g0, g1, capas, cam, sol=[-40, 80, 30], desenfoque=7, focoRango=.2,
     estrella="«Una, desde el propio Monte Hyjal» → la bandera verde brota en esa puerta, y a cada «Otra» la de la suya → principio n.º 1",
     anclas=dict(hyjal=[*P_HY, 6.8], cuna=[*P_CU, 6.8], faucenegra=[*P_FA, 6.8]))
```
`atlas/tomas/_eventos2d.json` de esta toma (lo que mete encima la capa 2D anclada, §7.2): `{"_tiempos": "local", "K1_kalimdor": [[3.0, "rótulo MONTE HYJAL"], [20.6, "tarjeta-foto FURBOLG («los furbolgs»)"]]}`.
- Algo ENTRA cada 2-4 s: losa (1,0), rótulo 2D (3,0), sellos (6,6), bandera ★ (9,9), losa y bandera de Cuna (12,1-12,4), ventisca (14,1), ruta «al noreste» (15,1), losa y bandera de Azshara (18,5-18,8), tarjeta-foto (20,6), flecha (23,2).
- Este código es la forma de ESTA toma y ya se usó: no se copia en otra (regla 7). Lo que se copia es el método: una clave de cámara por idea, cada sustantivo de la voz con su objeto, `incl` 55-63, `desenfoque` siempre, ★ declarado.

**Capas del motor que nacieron para un guion (2-dic) y ya son del kit:** `sello` (círculo de runas que gira: portal, prisión, acceso), `pozo` (agua encendida), `arbol_mundo` (Nordrassil que crece entre `crecer` [t0, t1]), `aliento` (cono de fuego que barre), `huevos` (nidada que tiembla y se abre en `abre` + i·`cada`), `nova` (anillo de fuego que se repite), `ventisca` (remolino de copos que se abre en `abre`), modelo con `soloSombra: true` (solo su sombra: la dragona que rodea la sala sin enseñarla).
- **`arbol_mundo` está SIN ESTRENAR** (comprobado el 2-dic, 23 h: existe en `atlas.js`, l. 568, y ninguna toma de ningún video la usa). **`pozo`** (l. 543) solo sale en la prueba `videos/_atlas_yermo` (toma `limpia`, del mismo 2-dic). La primera vez que entren en un video, mirarlas en un cuadro (`--cuadros`) antes de dar la toma por buena.
- Campos: en el comentario de cada `capaX` de `atlas.js`.
- Se reutilizan como piezas; **nunca la composición** de la escena que las estrenó.
- Una improvisación que no existe se escribe como capa nueva y paramétrica en `atlas.js` (determinista con `t`, con `t0`/`dur`/`op` en claves) y se documenta en `estilo_atlas3d.md` § «Escena».

### 5.4 Contorno REAL de una sala o zona con cv2 (como `SALA_POL` en K10)
El área que sube tiene la forma que dibuja el mapa del juego, nunca una elipse (`ELIPSE()` sigue en `tomas.py`, pero no se usa para lugares reales). Receta, probada el 2-dic sobre `2159-1.jpg`: da el mismo contorno que `SALA_POL`.
```python
import cv2, numpy as np
im = cv2.imread("videos/<v>/mapas/mazmorras/2159-1.jpg"); h, w = im.shape[:2]
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
m = cv2.inRange(hsv, (8, 110, 150), (32, 255, 255))                  # el amarillo/naranja de la sala (ajustar al mapa)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
n, lab = cv2.connectedComponents(m)
z = (lab == lab[int(.37 * h), int(.675 * w)]).astype(np.uint8)        # la mancha que contiene la semilla u,v = (.675, .37)
cs, _ = cv2.findContours(z, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
c = cv2.approxPolyDP(max(cs, key=cv2.contourArea), 2.0, True)[:, 0, :]   # 2-4 px: 30-75 vértices
print([[round(float(x) / w, 4), round(float(y) / h, 4)] for x, y in c])
```
- Si el lugar no tiene un color propio sino un borde oscuro, sirve el relleno de `preparar.py zona` (§4.2).
- **Siempre se dibuja el contorno encima del mapa y se mira** antes de pegarlo en `tomas.py`.
- La losa con ese polígono usa como `textura` el MISMO mapa de la base (K10: `2159-1_4k.jpg`), con `tinteK .03`. Lo que sube es el dibujo original.

### 5.5 Recetas de los dos modos de 3D

**A) DIORAMA del mapa pintado (Riverglades).** **NO copiar `atlas/diorama/prueba_hyjal.json`:** es una prueba TÉCNICA (arranca y acaba cenital a `incl` 88 y `dist` 95, con `desenfoque` 0 en los extremos y sin ★) y el chequeo la rechaza. Esta receta sí pasa (probada el 2-dic con el chequeo actual: **0 ERROR / 0 AVISO**); las banderas y el ★ son de la prueba, en un video se dirigen según la voz:
```json
{"ancho": 1920, "alto": 1080, "de": 0, "a": 12, "sol": [-50, 60, -20],
 "estrella": "«la cima» → el estandarte de los vigías se clava en la cumbre que acaba de subir → principio n.º 1",
 "capas": [
  {"tipo": "mapa", "textura": "/videos/<v>/mapas/hyjal_4k.jpg", "segs": 64, "relieve": 0, "orla": 0.35, "falda": "#0d0b08"},
  {"tipo": "diorama", "caja": [0.06, 0.08, 0.95, 0.95],
   "altura": "/videos/<v>/atlas/diorama/hyjal_alt.png", "pintura": "/videos/<v>/atlas/diorama/hyjal_pin.png",
   "alto": 7, "zocalo": 0.9, "relieve": [[1.2, 0], [4.4, 1], [8.8, 1], [10.2, 0]],
   "arboles": {"n": 700, "tam": 0.42, "coniferas": 0.85}},
  {"tipo": "bandera", "u": 0.55, "v": 0.47, "alto": 4.5, "t0": 3.4, "color": "#2fae4a", "emblema": "montana", "giro": 20,
   "dy": [[3.4, -4.7], [4.1, 0]], "ancla": "valle"},
  {"tipo": "bandera", "u": 0.62, "v": 0.42, "alto": 5, "t0": 6.6, "color": "#2f5fd0", "emblema": "ojo", "giro": 10,
   "dy": [[6.6, -5.2], [7.3, 0]], "ancla": "cima", "estrella": true},
  {"tipo": "bandera", "u": 0.40, "v": 0.60, "alto": 4.5, "t0": 10.4, "color": "#d8a23f", "emblema": "leon", "giro": 20,
   "dy": [[10.4, -4.7], [11.1, 0]], "ancla": "marcador"}],
 "camara": [{"t": 0, "u": 0.47, "v": 0.55, "dist": 82, "incl": 56, "giro": 0},
            {"t": 4.4, "u": 0.55, "v": 0.47, "dist": 50, "incl": 38, "giro": -16},
            {"t": 6.6, "u": 0.59, "v": 0.44, "dist": 46, "incl": 36, "giro": -10},
            {"t": 8.8, "u": 0.62, "v": 0.42, "dist": 48, "incl": 42, "giro": -4},
            {"t": 11.2, "u": 0.5, "v": 0.5, "dist": 80, "incl": 64, "giro": 0}],
 "desenfoque": [[0, 5], [4.4, 9], [8.8, 9], [10.4, 5]], "focoRango": 0.2}
```
- El mapa de la toma es el MISMO dibujo del que salió el diorama (`hyjal.jpg` o su `_4k`, mismas u,v) y con la misma `caja`: con relieve 0 no se nota la costura.
- La cámara arranca y acaba INCLINADA (56 → 64), baja a 36-42 solo mientras `relieve` ≈ 1, y el `desenfoque` nunca baja de 4 (5 en los extremos, 9 arriba).
- Las banderas que caen dentro de la `caja` se asientan solas sobre el terreno que sube (`sueloTerreno`).
- **Tiempos de la referencia:** sube LENTO (3-5 s, con la cámara girando 30-40° y bajando a rasante, `incl` 34-40), se queda ~3 s (empuje lento) y **baja RÁPIDO (1,2-1,5 s)**. Al bajar, `relieve` vuelve a 0: los árboles se encogen y la pintura vuelve al mapa ORIGINAL.
- **El 2D de antes y de después:** inclinado (`incl` 55-70) y cerca, con deriva. `prueba_hyjal.json` arranca cenital (88) solo por ser prueba técnica: en un video, nunca.
- **Dirección:** rótulo serif dorado flotando sobre la zona (capa 2D anclada, §7.2) y UN elemento del juego donde la voz lo pide (edificio, criatura, estandarte). Al volver al 2D entran los marcadores (I, II, III o pines).
- **`zocalo`** sube la zona entera como bloque con paredes de estratos. El mar o papel de alrededor **nunca sube**.

**B) MUNDO REAL de wow.export (el zoom a Villa del Lago del kit).** Copiar de `videos/_kit_atlas3d/tomas.py` (toma B, `MUNDO = True`).
```python
MARCO = [-1570.83, -3741.67, -8575, -10022.92]                         # WorldMapArea de Crestagrana
capas = [dict(tipo="mapa", textura=R + "/mapas/crestagrana_4k.jpg", segs=100, relieve=0,
              op=[[t0 + .7, 1], [t0 + 1.9, 0], [t1 - 1.2, 0], [t1 - .3, 1]]),           # el papel se va y VUELVE
         dict(tipo="mundo", gltf=WX + "/mundo/crestagrana.glb", marco=MARCO,
              relieve=[[t0, .002], [t0 + .4, .002], [t0 + 2.9, 1], [t1 - 1.6, 1], [t1 - .1, .002]],
              op=[[t0 + .4, 0], [t0 + 1.5, 1], [t1 - 1.0, 1], [t1 - .2, 0]])]
# + modelos (PNJ con u,v del papel), rutas, banderas…; cámara: entra con la MISMA clave en que acabó la toma anterior
#   (empalme, §7.1; si es cenital, < 2 s) → incl 62 dist 50 → cerca (dist 7-12, incl 30-40 mientras el mundo está arriba;
#   con un personaje en una cima: `sobre=.9`) → sale inclinada (incl 60-66) sobre el papel que vuelve
```
- **Ojo, la receta del kit es anterior al chequeo:** `videos/_kit_atlas3d/tomas.py` baja a `incl` 26-34 en el mundo real y empalma en cenital (`CENITAL_A`/`CENITAL_B`, `incl` 89). Con el chequeo actual, `incl` < 30 con 3D es AVISO y < 25 es ERROR (se ve el horizonte vacío), y cenital (> 80) ≥ 2 s es ERROR. Copiar la estructura de capas, no esa cámara.
- **Las crestas reales tapan a lo que camina:** seguirlo con la cámara alta (`incl` 60-70; por encima de 70 avisa el chequeo) o buscar claros reales (cuadro cenital de prueba con rejilla u,v, solo para mirar, no en la toma).
- De noche: `noche` en claves a nivel de escena.

**C) Lo que NO es 3D grande pero se ve 3D** (el 90 % del tiempo):
- papel o mapa de zona plano, con losas que suben unos milímetros con glow;
- banderas, minis del juego (PNJ con su placa), rutas y flechas que se dibujan;
- el `desenfoque` de siempre.

### 5.6 Anti-ejemplos (NO copiar)
- **`corte_hyjal()` (K2, K2b), `corte_rn()` (K6a, K6b, K6c), `orcos()` y `crias_corte()`** del `tomas.py` de `wow_bandas_9dic`: el MISMO corte lateral genérico de montaña con galerías y faroles en 6 tomas. Es lo que el usuario rechazó («hablas de Illidan dentro de una montaña y no era así»). Esas tomas se están rediseñando.
- **Vista general con todas las zonas en relieve y cada una de su color** (la K1 de antes): «se ve feo».
- **Losas teñidas que tapan el mapa** (`tinteK` alto), fantasmas, siluetas y brillos en personajes («se ven transparentes / morados / con filtro amarillo»).
- **Regiones teñidas grandes de cerca:** de cerca son una sábana de color (`opMax` ≤ .2 y apagarlas antes de acercarse).
- **Una elipse o un rectángulo** en lugar del contorno real de un lugar.

### 5.7 Cámara
- **Claves:** `{t, u, v, dist, incl, giro[, y, fov, sobre]}`.
  - `incl` = grados sobre el horizonte (90 = cenital).
  - `giro` en grados. Sin `y`, mira al terreno promediado.
  - `sobre` = mira a esa altura sobre el suelo EXACTO del punto.
- **Movimiento:** las claves se unen con una curva monótona. Pasa por cada una SIN frenar y solo frena al principio y al final de la toma (`"curva": false` = modo viejo). Una clave por idea de la voz; dos claves con el mismo `t` no.

**UNA sola tabla, la misma que mide `chequeo.py`** (constantes `INCL_MIN`/`INCL_MAX` 45/70, `INCL_MIN_3D` 30, `INCL_HORIZONTE` 25, `INCL_CENITAL` 80, `DESENFOQUE_MIN` 4, `DIST_GENERAL` 50, `FOCO_ZONA` .35-.80, `FOCO_CONTINENTE` .12-.80; leídas el 2-dic). Antes este doc daba rangos que el chequeo rechazaba (close-up a `incl` 40, mundo real a 26, empalme cenital a 88-89, `desenfoque` 0 = apagado): esta tabla los sustituye.

| Plano | `dist` | `incl` | `desenfoque` | Notas |
|---|---|---|---|---|
| General de continente (papel) | 60-90 | 55-70 | 5-8 | Con dist > 90 se ven los bordes del mapa flotando en el vacío; `orla .35` siempre. La zona con foco, al 15-25 % del ancho |
| Región o zona | 30-50 | 50-65 | 6-8 | La zona protagonista ocupa del 50 al 70 % del ancho (chequeo: aviso fuera de 35-80 %) |
| Close-up de un punto | 16-28 | 45-55 | 8-10 | Cerca del borde del mapa, `incl` ≥ 50 (con 24-34 se veía el cielo) |
| Diorama en su punto alto | 40-52 | 34-40 (mínimo 30) | 9 | La rasante solo mientras `relieve` ≈ 1; antes y después, 55-66 |
| Mundo real (wow.export) | 7-20 | 30-45 de cerca; 60-70 para seguir a los que caminan | 8-10 | `sobre .9` para personajes |
| Empalme (cambio de mapa) | la clave final de A = la inicial de B (§7.1) | igual en las dos | igual en las dos | Si el empalme es cenital (> 80), menos de 2 s |

- **Límites duros del chequeo:** `incl` < 25 = ERROR (se ve el horizonte vacío); < 45 sin 3D grande o < 30 con 3D = AVISO; > 80 durante ≥ 2 s = ERROR (cenital = «página web»); > 70 = AVISO. Para cambiar un rango, se cambia la constante en `chequeo.py` y esta tabla a la vez.
- **`desenfoque`** (a nivel de escena; px a 1080p; acepta claves): **siempre ≥ 4, nunca 0** (la profundidad de campo es parte del estilo; con menos de 4 el chequeo avisa). El foco es el punto al que mira la cámara; `focoRango` (.18-.22) es la franja nítida. K10: `desenfoque=8, focoRango=.2`.

### 5.8 Generar las tomas
```
PYTHONUTF8=1 python videos/<v>/atlas/tomas.py              (Git Bash)
$env:PYTHONUTF8 = '1'; python videos/<v>/atlas/tomas.py     (PowerShell)
```
- **`PYTHONUTF8=1`:** sin él, la consola cp1252 de Windows revienta con los «→» y «·» que imprime (sobre todo si la salida va a un `.log`). Igual para `render.py`.
- **Salida:** `atlas/tomas/<toma>.json` por toma y `atlas/tomas/_lista.json` (`{toma: [g0, g1]}` en segundos globales). Al final imprime la ventana de cada toma y el total de segundos de 3D.
- **Qué pasaba a tiempo local la `toma()` de `wow_bandas_9dic` (y la del kit):**
  - `t0`, `t1`, `t`;
  - las claves `[[t, valor], …]` de `relieve`, `elev`, `sale`, `op`, `gris`, `tinteK`, `dy`, `intensidad`, `zoom` y `oscuro`;
  - `camina`, `crecer` y la `noche` de la escena.
- **Lo que NO pasaba a local:** `abre` (huevos, ventisca), `brilloK`, `focoK`, `sat`, `quema`, `papel`, `pinturaK`, `vineta`, `faroles_k` y el `desenfoque` en claves de la escena.
  - **Fallo real del 2-dic (lección, se queda):** en `tomas/K10_guarida.json`, `huevos.abre = 1335,33` en una toma de 20,4 s. **Los huevos nunca se abren.** La toma se escribió con tiempos globales y nadie lo vio hasta revisar el JSON.
- **Arreglo: esta `toma()` reemplaza a la vieja** (probada el 2-dic en una toma con `abre`, `desenfoque` en claves, `camina`, `crecer` y un centinela). En vez de una lista fija, lee de `atlas.js` qué parámetros son claves (`claves(c.xxx…)` de las capas y `claves(E.xxx…)` de la escena), así una capa nueva entra sola; y AVISA de todo tiempo que caiga fuera de la toma:
  ```python
  RAIZ = os.path.dirname(os.path.dirname(V))          # C:/FabricaAnimaciones (V = carpeta del video)
  _JS = open(os.path.join(RAIZ, "nucleo", "atlas3d", "atlas.js"), encoding="utf-8").read()
  ANIM = set(re.findall(r"claves\(\s*c\.(\w+)", _JS)) | {"dy", "papel"}       # claves [[t, v], …] que lee cada capa
  ANIM_ESC = set(re.findall(r"claves\(\s*E\.(\w+)", _JS)) | {"noche", "desenfoque"}
  T_SUELTOS = ("t0", "t1", "t", "abre")                                        # segundos sueltos


  def _es_claves(v):
      return isinstance(v, list) and bool(v) and all(isinstance(p, (list, tuple)) and len(p) >= 2 and
                                                      isinstance(p[0], (int, float)) for p in v)


  def toma(nombre, g0, g1, capas, camara, **EX):
      """escribe tomas/<nombre>.json pasando a tiempo LOCAL todo lo que lleva tiempo; avisa si algo cae fuera de la toma."""
      g0, g1 = round(g0, 3), round(g1, 3)
      a = round(g1 - g0, 3)
      L = lambda x: round(x - g0, 3)
      fuera = []

      def mira(x, donde):
          if x < 5e4 and (x > a + .01 or x < -5):            # ≥ 5e4 = centinela «nunca» a propósito
              fuera.append(f"{donde}={x:.2f}")

      def loc(c, donde):
          c = dict(c)
          for k, v in list(c.items()):
              if k in T_SUELTOS and isinstance(v, (int, float)):
                  c[k] = L(v); mira(c[k], f"{donde}.{k}")
              elif k == "camina" and v:
                  c[k] = [[L(p[0]), *p[1:]] for p in v]; mira(c[k][0][0], f"{donde}.camina")
              elif k == "crecer" and v:
                  c[k] = [L(x) for x in v]; mira(c[k][0], f"{donde}.crecer")
              elif k in ANIM and _es_claves(v):
                  c[k] = [[L(p[0]), *p[1:]] for p in v]; mira(c[k][0][0], f"{donde}.{k}")
          return c

      for k in ANIM_ESC:
          if _es_claves(EX.get(k)):
              EX[k] = [[L(p[0]), *p[1:]] for p in EX[k]]; mira(EX[k][0][0], f"escena.{k}")
      capas_l = [loc(c, f"{c.get('tipo')}#{i}") for i, c in enumerate(capas)]
      cam_l = [loc(q, f"camara#{j}") for j, q in enumerate(camara)]
      if fuera:
          print(f"  AVISO {nombre}: tiempos fuera de la toma (0-{a}): " + ", ".join(fuera))
      EX.update(ancho=W_, alto=H_, de=0, a=a, capas=capas_l, camara=cam_l)
      os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
      json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
      LISTA[nombre] = [g0, g1]
  ```
  - Solo convierte los nombres que `atlas.js` lee con `claves()` y los tiempos sueltos: `poligono`, `ruta`, `puntos` y demás listas de u,v tienen la misma forma `[[número, número], …]`, pero no están en `ANIM` y no se tocan.
  - Un tiempo ≥ 5e4 es un centinela «nunca» (una luz que no se enciende) y se deja tal cual.
  - Si una capa nueva lee un tiempo suelto con otro nombre (como `abre`), añadirlo a `T_SUELTOS`.
- **Comprobación:** `chequeo.py` también avisa de tiempos fuera de la toma (§8.5). Ningún tiempo de la toma JSON debe pasar de su `a`.

---

## 6. Paso 5: `render.py`

```
python nucleo/atlas3d/render.py <toma.json> <salida.mp4> [--fps 30]        video + <salida>.anclas.json
python nucleo/atlas3d/render.py <toma.json> <carpeta> --cuadros 0 2.5 6      JPEG sueltos: <carpeta>/a3d_<toma>_<t>.jpg
python nucleo/atlas3d/render.py <toma.json> <carpeta> --cuadros 3 --png      PNG con ALFA (retratos, piezas sueltas)
python nucleo/atlas3d/render.py <toma.json> <salida.mp4> --png               <base>_color.mp4 + <base>_alfa.mp4 + .anclas.json
python nucleo/atlas3d/render.py <toma.json> --url                            dirección para verla en vivo (&vivo=1)
```
- **Cómo funciona:** Edge sin ventana (Playwright, ANGLE d3d11, GPU) abre `atlas.html?escena=…`. Por cada cuadro llama a `window.cuadro(t)` (determinista) y a `window.anclas()`. ffmpeg en x264, CRF 15.
- **`--cuadros`:** los tiempos son LOCALES de la toma (las JSON empiezan en 0).
- **`.anclas.json`:** `{"fps": 30, "de": 0, "anclas": [{"id": [x, y, visible], …} por cuadro]}`.
  - `visible` = 1 si el punto está delante de la cámara y dentro de ±1,2 del cuadro (un 10 % de margen fuera de la pantalla). Para poner un rótulo, comprobar además `0 ≤ x < 1920` y `0 ≤ y < 1080`.
  - Fuentes de anclas: `anclas=dict(id=[u, v, dy])` y `anclasXYZ` en la escena, y `ancla=` en `losa`, `region`, `bandera` y `modelo`.
- **`--url`** espera un Enter (`input()`): solo sirve en una terminal del usuario, no desde la herramienta Bash de Claude.
- **Tiempos medidos el 2-dic (1080p, RTX 4060):**
  - 15-23 cuadros/s: K10 611 cuadros en 27 s · K1 1283 en 73 s · K5 2441 en 166 s (muchos modelos).
  - Las 13 tomas de `wow_bandas_9dic` (406,8 s de 3D según su `_lista.json` del 2-dic a las 23 h; la cifra cambia cada vez que se rehace una toma): ~12 min.
  - Un `mundo` tarda ~7 s más en cargar.
  - **`render.py` escribe en la CONSOLA** (avance cada 150 cuadros, errores del navegador con `[navegador]`). No hay `.log` salvo que se redirija: `… render.py <toma.json> <salida.mp4> > render/<toma>.log 2>&1` (lo hace la cola de abajo).
- **UN RENDER A LA VEZ:**
  - Antes de lanzar, mirar que no corra otro (`render.py`, `fab.py … video`, Whisper, Chatterbox, Edge sin ventana de otro kit). En PowerShell: `Get-CimInstance Win32_Process -Filter "name='python.exe'" | Select-Object CommandLine`.
  - Si hay otro: esperar. **Nunca matar procesos de otra sesión** (ni el panel).
  - **Para varias tomas, en fila.** No copiar `videos/wow_bandas_9dic/atlas/_render_todas.sh`: su lista de tomas está escrita a mano y ya está vieja (pide `K10_corte_guarida`, que hoy se llama `K10_guarida`: esa vuelta falla sin aviso visible). Esta cola lee `_lista.json`, así siempre son las tomas que escribió `tomas.py`, en orden de aparición (probada el 2-dic en seco, cambiando `render.py` por `echo`):
    ```bash
    #!/bin/bash
    # videos/<v>/atlas/_render_cola.sh — UNA toma tras otra (un render a la vez), en el orden de atlas/tomas/_lista.json, log por toma.
    #   bash videos/<v>/atlas/_render_cola.sh            todas las de _lista.json
    #   bash videos/<v>/atlas/_render_cola.sh K3 K10     solo esas (nombre exacto de la toma)
    A=$(cd "$(dirname "$0")" && pwd)                     # carpeta atlas/ del video
    cd /c/FabricaAnimaciones
    mkdir -p "$A/render"
    TOMAS=${@:-$(python -c "import json,sys; L=json.load(open(sys.argv[1])); print(' '.join(sorted(L, key=lambda n: L[n][0])))" "$A/tomas/_lista.json")}
    for n in $TOMAS; do
      s=$(date +%s)
      PYTHONUTF8=1 python nucleo/atlas3d/render.py "$A/tomas/$n.json" "$A/render/$n.mp4" > "$A/render/$n.log" 2>&1
      echo "$n codigo=$? $(( $(date +%s) - s )) s"
    done
    echo FIN
    ```
    Se lanza en segundo plano (`run_in_background`) y no se vigila. Una toma con `codigo=1`: leer su `render/<toma>.log`.
- **Al terminar:** `python fab.py avisar "…"` (R26). No vigilar el render.

---

## 7. Paso 6: integración en el video (`efectos.py`, motor SECUENCIA YT)

### 7.1 La toma a cuadro entero (FX `video`)
Copiar de `videos/wow_bandas_9dic/efectos.py`:
```python
_LUGARES = {   # lo que se VE en cada toma: va en `nombre` → hoja de promesas visuales (R33) y `fx --seco`
    "K1_kalimdor": "Kalimdor Monte Hyjal Cuna del Invierno Bastión Faucenegra Azshara furbolgs tres entradas",
    "K10_guarida": "Guarida de Onyxia mapa de la mazmorra huevos crías guardas onyxianos nova de fuego sala aliento de llamas",
}
_TOMAS = _json.load(open(os.path.join(_D, "atlas", "tomas", "_lista.json"), encoding="utf-8"))
TOMAS = [dict(tipo="video", ruta=os.path.join(_D, "atlas", "render", n + ".mp4"), de=t0, a=t1, entra=.4, sale=.4,
              nombre=f"toma 3D {n} {_LUGARES.get(n, '')}".strip())
         for n, (t0, t1) in sorted(_TOMAS.items(), key=lambda kv: kv[1][0])]
FX = [<fondo de marca de Overgear si aplica>] + TOMAS + [ ...el resto de FX... ]
```
- **Sin `ancho`** = cuadro entero. Por orden de inicio: la siguiente se funde sobre la anterior.
- **Qué queda encima y qué debajo (comprobado el 2-dic en `nucleo/secuencia_fx.py`):** el motor NO dibuja en el orden de la lista `FX`. Primero ordena por TIPO (`ORDEN`, l. 69; `sort` en l. 126) y solo dentro del mismo tipo respeta el orden de la lista:
  `fondo → zoom → latido → temblor → desaturar → tinte → neon → tv → vineta → sirena → oscurecer → rec → video → pantalla → imagen → mg → destello`
  - Un `video` a cuadro entero, ya entrado, REEMPLAZA el cuadro: **todo lo que va antes de `video` en `ORDEN` se pierde debajo de una toma** (`fondo`, `zoom`, `latido`, `temblor`, `desaturar`, `tinte`, `neon`, `tv`, `vineta`, `sirena`, `oscurecer`, `rec`). Un zoom o un tinte sobre una toma 3D se hace DENTRO de la toma (`zoom` en claves del `mapa`, `gris`, `oscuro`), no con FX.
  - Se ven encima: `pantalla`, `imagen`, `mg` (pegatinas `pv()`/`pt()`, la capa 2D anclada de §7.2) y `destello`, pongas donde pongas su línea en `FX`.
  - Entre `video`s manda la lista: las tomas van ANTES que cualquier otro FX `video` (clips del juego en recuadro) para que esos queden encima.
- **Encima de una toma:** solo piezas chicas (`pt()` arriba a la derecha) o la capa 2D anclada (§7.2). **Nunca** mapas ni pantallas: taparían la toma.
- **Empalme entre dos tomas seguidas (regla 4 de §0: sin cortes).** Si una toma empieza ≤ 0,5 s después de que acaba la anterior (en `wow_bandas_9dic`: K2b→K3, K6c→K8, K8→K9), la primera clave de cámara de la segunda es la ÚLTIMA de la primera:
  - **mismo mapa de base:** la misma clave (`u`, `v`, `dist`, `incl`, `giro`, `desenfoque`) copiada, no reescrita a ojo; lo más seguro es que la segunda toma empiece con `dict(camA[-1], t=g0_B)`;
  - **cambio de mapa** (del papel o un recorte al mapa de la zona): `EMPALME(rect_a, zona, camA[-1])` (§5.1) da la clave equivalente sobre el mapa de zona (mismo `incl` y `giro`, `u`, `v` y `dist` escalados). Es la generalización del `CENITAL_A`/`CENITAL_B` del kit, que solo lo hacía en cenital; fundido `entra=.4`-`.6`;
  - **comprobación:** `render.py … --cuadros <a de A>` y `--cuadros 0` de B, lado a lado a ≤ 640 px: el mismo encuadre.
  - **Otra vía, sin probar:** una sola toma con DOS capas `mapa` (el papel y el mapa de zona encima, a la misma altura) y fundido con `op`. Ojo: `capaMapa` fija la variable global `D` (fondo del mapa) y gana la ÚLTIMA capa `mapa`: las u,v de todo lo demás se miden contra esa. Probar en cuadros antes de usarla.
  - El chequeo aún NO mira esto (propuesta en §10): hoy se revisa a mano.
- **Caché:** `fx` firma cada archivo con su fecha (`_sig`). Re-renderizar `<toma>.mp4` con el mismo nombre rehace su tramo solo.
- **Ojo con `chequeo`:** `nucleo/chequeo_yt.py` (`clase()`) solo cuenta como gráfico los FX `mg`/`pantalla`. El chequeo de narración NO lee el `nombre` de las tomas `video`: las palabras propias dichas durante una toma salen como «faltan» aunque se vean. Se revisan con `_promesas.py` (que sí las lee) y a mano.

### 7.2 Capa 2D ANCLADA: piezas de `mg_atlas.py` pegadas a los puntos 3D
Las anclas de cada cuadro están en `render/<toma>.anclas.json`. En SECUENCIA YT se dibujan con un FX `mg` a cuadro entero, que devuelve un BGRA de 1920x1080, en el mismo rango que la toma.
- Hoy no está en `nucleo`: copiarlo al `efectos.py` del video, o subirlo al kit (§10).
- **El boceto que había aquí (`capa_anclas`, hasta el 2-dic) NO funcionaba tal cual** (comprobado contra el código): usaba `W_()`, que no existe en `efectos.py`; `W` y `F`/`E` ya son otra cosa allí (`F(slug)` = ruta de pegatina, `E` = `mg_wow_estilos`), así que pegar los helpers de `tomas.py` en `efectos.py` los pisa; el retrato iba a `retratos/` (la carpeta es `caras/`); y `medallon` recibía una RUTA cuando pide la imagen abierta (`AttributeError: 'str' object has no attribute 'convert'`).
- **Versión corregida, `fx_anclas`** (probada el 2-dic: pieza por pieza sobre las anclas reales de `render/K10_guarida.anclas.json`, cuadros a 8,2 y 11,4 s). Los tiempos salen de las `marcas` del propio motor, así no hace falta ningún `W`:
```python
import mg_atlas as MA
import numpy as np
from PIL import Image


def fx_anclas(toma, piezas, marcas=()):
    """FX mg a cuadro entero sobre la toma 3D: cada pieza = f(img, dt, P, M); dt = segundo dentro de la toma,
    P(id) = (x, y) del ancla en ese cuadro o None, M[i] = segundo (dentro de la toma) de la marca i."""
    g0, g1 = _TOMAS[toma]
    ruta = os.path.join(_D, "atlas", "render", toma + ".anclas.json")   # re-render con el mismo nombre → rehace el tramo
    cache = {}

    def fn(dt, dur, M):
        if "an" not in cache:
            A = _json.load(open(ruta, encoding="utf-8")); cache["an"], cache["fps"] = A["anclas"], A["fps"]
        an = cache["an"]; k = min(max(int(round(dt * cache["fps"])), 0), len(an) - 1)

        def P(i):
            v = an[k].get(i)
            return (v[0], v[1]) if v and v[2] and 0 <= v[0] < 1920 and 0 <= v[1] < 1080 else None
        img = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
        for p in piezas:
            p(img, dt, P, M)
        return np.ascontiguousarray(np.asarray(img)[..., [2, 1, 0, 3]])
    return dict(tipo="mg", de=g0, a=g1, fn=fn, marcas=list(marcas), x=.5, y=.5, nombre=f"anclas {toma} " + _LUGARES.get(toma, ""))


RET_ONYXIA = Image.open(Fc("onyxia")).convert("RGBA")          # medallon pide la IMAGEN (PIL), no la ruta; caras/ = se ve la CARA (R44)
FX += [fx_anclas("K10_guarida", [
    lambda img, dt, P, M: MA.rotulo(img, dt - M[0], P("guardas"), "GUARDAS ONYXIANOS", "nova de fuego", dur=4.0, lado="izq"),
    lambda img, dt, P, M: MA.medallon(img, dt - M[1], P("sala"), RET_ONYXIA, "ONYXIA", "Señora del Vuelo Negro", dur=3.5, lado="abajo"),
], marcas=["cuatro guardas", "Onyxia tiene tres fases"])]
```
- **Cómo resuelve el motor las `marcas`** (`secuencia_fx.ancla`): busca esas palabras SEGUIDAS en la transcripción de TODO el video, desde el principio, y da el inicio de la primera vez (`"texto#2"` = la segunda vez; `"texto|fin"` = el final de esas palabras; un número = segundo global tal cual). Luego le resta el `de` del FX: `M[i]` llega en segundos de la toma. Si la voz no dice esas palabras, `efectos.py` se para con «la voz no dice…».
  - **Una palabra sola casi nunca sirve:** en `wow_bandas_9dic`, `"Onyxia"` cae en el segundo 19,6 (la intro), no en K10; `"Onyxia tiene tres fases"` cae en 1340,8, dentro de la toma. Usar 3-4 palabras de la frase, o `#n`, y comprobar en `timeline.json` (las `words` de la frase) que su segundo cae dentro de `[de, a]` de la toma (`_lista.json`).
- **`lado` según dónde cae el ancla:** con el ancla en la franja de arriba (y < ~300 px), `lado="abajo"` (con `"arriba"` el medallón de Onyxia se salía del cuadro: su ancla `sala` está en y ≈ 157). `rotulo` acepta `lado` `"arriba"`, `"abajo"`, `"der"` o izquierda (cualquier otro valor); `medallon`, `"arriba"` o `"abajo"`.
- **Que el chequeo cuente lo que mete esta capa:** cada pieza 2D se apunta en `atlas/tomas/_eventos2d.json` (`{"_tiempos": "global", "K10_guarida": [[1337.6, "rótulo GUARDAS"], [1340.8, "medallón ONYXIA"]]}`, o `"local"`). Si no, el chequeo ve huecos que no lo son (§8.5).
- **Piezas de `mg_atlas.py` que se anclan:** `rotulo(img, t, xy, titulo, sub, dur, lado)` (siempre nombre + dato, nunca solo el nombre), `rotulo_zona(xy, titulo, etiqueta)` (etiqueta que se estampa: «TOMADO», «NO AYUDARÁ»), `medallon(img, t, xy, retrato_PIL, nombre, sub, dur, lado)` (se ve la CARA), `sello(img, t, xy, texto)` (se estampa en el punto), `cartel_busca`, `conector(a_xy, b_xy, texto)` (punteado con flecha), `vuela(a_xy, b_xy, icono)` y `tarjeta_foto` (§7.3, cuando suba al kit).
- **Piezas fijas:** `insignia` («HOY · WOW: FOREVER», arriba a la izquierda), `rastreador_capitulos`, `tarjeta_capitulo`, `mision`, `carta`, `dialogo`, `rastreador`, `tooltip`, `cita`, `tablero` y `esquematico`.
- **Reglas de composición:**
  - dos rótulos o sellos separados ≥ 300 px;
  - los rótulos cerca del rastreador, con `lado="izq"` (en `rotulo`, todo valor que no sea `"arriba"`, `"abajo"` o `"der"` cae a la izquierda; `"izq"` se escribe por claridad);
  - cada amenaza o idea con SU pieza (nunca la misma dos veces seguidas).

### 7.3 Tarjeta-foto con línea guía punteada (técnica n.º 5 de la referencia, ~25 veces en su video)
- **Cómo es en la referencia:** captura del juego con marco crema de 6-8 px, sombra, girada 1-3°, pie «NOMBRE / HOY · WOW: FOREVER». Una línea guía oscura, fina y punteada se dibuja en ~0,4 s desde la esquina de la tarjeta hasta el lugar.
- Va arriba a la izquierda o arriba a la derecha, sin tapar la losa.
- **No existe todavía en `mg_atlas.py`.** El boceto de abajo se probó el 2-dic sobre un cuadro de K10 y sirve como pieza del §7.2. Hay que subirlo a `mg_atlas.py` con ESTE nombre y ESTA firma (§10): **`tarjeta_foto(img, t, xy, foto, titulo, sub="HOY · WOW: FOREVER", caja=(1330, 90), ancho=440, dur=4.0, giro=-2.0)`** (antes se llamaba `foto_anclada` aquí y `mg_atlas.foto_anclada(...)` en §10: es la misma pieza). `caja` = esquina de arriba a la izquierda de la tarjeta; (1330, 90) = arriba a la derecha.
- Dentro de `fx_anclas` (§7.2): `lambda img, dt, P, M: tarjeta_foto(img, dt - M[2], P("vigias"), F("campamento_vigias"), "CAMPAMENTO DE LOS VIGÍAS")` (`F(slug)` del `efectos.py` = ruta de la pegatina; la foto se abre dentro).
```python
from PIL import ImageDraw, ImageOps

def tarjeta_foto(img, t, xy, foto, titulo, sub="HOY · WOW: FOREVER", caja=(1330, 90), ancho=440, dur=4.0, giro=-2.0):
    a = MA.env(t, dur, .3, .3)
    if a <= 0 or xy is None:
        return
    f = ImageOps.fit(Image.open(foto).convert("RGBA"), (ancho, int(ancho * .6)))
    fT, fS = MA.fuente("cinzel", 26, "Black"), MA.fuente("friz", 18)
    m = Image.new("RGBA", (ancho + 16, f.height + 16 + (70 if sub else 44)), (238, 228, 205, 255))
    m.alpha_composite(f, (8, 8)); d = ImageDraw.Draw(m)
    d.text((12, f.height + 14), titulo.upper(), font=fT, fill=MA.CAFE_O + (255,))
    if sub:
        d.text((12, f.height + 46), sub, font=fS, fill=(150, 112, 50, 255))
    m = m.rotate(giro, expand=True, resample=Image.BICUBIC)
    s, mg = MA.sombra(m, 8, .55)
    x0, y0 = caja
    ex, ey = (x0 if xy[0] < x0 + m.width / 2 else x0 + m.width), y0 + m.height      # esquina de abajo más cercana
    k, n = MA.suave((t - .25) / .4), 40
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0)); dc = ImageDraw.Draw(capa)
    for i in range(0, int(n * k), 2):                                                # línea punteada que se dibuja
        dc.line(((ex + (xy[0] - ex) * i / n, ey + (xy[1] - ey) * i / n),
                 (ex + (xy[0] - ex) * (i + 1) / n, ey + (xy[1] - ey) * (i + 1) / n)), fill=(24, 16, 10, int(220 * a)), width=3)
    if k > .98:
        dc.ellipse((xy[0] - 6, xy[1] - 6, xy[0] + 6, xy[1] + 6), fill=MA.ORO + (int(255 * a),), outline=MA.CAFE_O + (int(255 * a),), width=2)
    img.alpha_composite(capa)
    MA.pegar(img, s, x0 - mg, y0 - mg, a)
```
- La foto es REAL: pegatina de la wiki o captura, comprobada por identidad (R32).
- Ejemplo de improvisación que el usuario puso como modelo (Farholde Keep): la subzona sube y brilla, la tarjeta-foto se une al lugar con la línea punteada y a un lado cuelga un ESTANDARTE porque la voz hablaba de estandartes.
  - Ojo: el estandarte que CUELGA no existe en el kit (la capa `bandera` es un asta con paño, §5.3). Para repetir esa idea: el estandarte del juego exportado con wow.export como `modelo`, o una capa nueva en `atlas.js` (§9, §10).

### 7.4 Demo sin el motor SECUENCIA
`videos/_kit_atlas3d/montaje.py` monta tomas sueltas con su 2D (`capa2d(img, g, A)`), con `TRAMOS` y dos transiciones: «empalme» (fundido de 0,6 s cuando las cámaras coinciden) y «zambullida» (zoom-blur de 0,45 s). Encima pone `tiltshift` + `gradacion`, y mezcla voz, OST y SFX. Sirve para pruebas del kit. **En los videos del canal se integra con `efectos.py`.**

---

## 8. Paso 7: revisión (antes de dar una toma por buena)

1. **Cuadros en las palabras clave**, no a intervalos ciegos. Local = global − g0:
   ```python
   g0 = json.load(open("atlas/tomas/_lista.json"))["K10_guarida"][0]
   ts = [round(x - g0, 2) for x in (W("o_fases_0", "huevos") + 1.5, W("o_fases_0", "guardas") + .6, W("o_fases_2", "aliento") + 1)]
   ```
   `python nucleo/atlas3d/render.py videos/<v>/atlas/tomas/K10_guarida.json videos/<v>/atlas/render/_K10 --cuadros <ts…>`
2. **Hoja de cuadros** (para mirarla, ≤ 640 px de ancho: 2 columnas de 320x180):
   ```python
   import cv2, glob, numpy as np
   ims = [cv2.resize(cv2.imread(f), (320, 180)) for f in sorted(glob.glob("atlas/render/_K10/*.jpg"))]
   ims += [np.zeros_like(ims[0])] * (len(ims) % 2)
   cv2.imwrite("atlas/render/_K10/_hoja.jpg", np.vstack([np.hstack(ims[i:i + 2]) for i in range(0, len(ims), 2)]))
   ```
   Al rehacer una toma: hoja **antes|después** en `render/_revision_<fecha>/<toma>_antes_despues.jpg`.
3. **Qué mirar en cada cuadro:**
   - **Mapa original:** se ven sus letras y su textura. Ninguna zona coloreada a mano. Al final de la toma, el mapa 2D original otra vez.
   - **Foco:** solo la zona de la que habla la voz está arriba (≤ 3), con su glow. Las demás, hundidas.
   - **Puntos:** cada lugar nombrado tiene su marcador DENTRO de su losa (sin `AVISO` de `ZONA`) y en su sitio real.
   - **Caras:** los medallones y tarjetas enseñan la cara.
   - **Modelos:**
     - con su textura (nada transparente ni morado);
     - del color correcto: el dragón negro no sale rojo. Hoy Brasaliza sale ROJA en K8/K9 (`dragonskin1black`, comprobado en `render/_revision_2dic/K8_antes_despues.jpg`);
     - de frente o en la dirección en que avanzan;
     - con la armadura puesta (no tirada a los pies);
     - los dragones en `Fly`.
   - **Terreno:** casas no enterradas, ciudades no derretidas, sin grumos.
   - **Flechas:** con arco limpio, sin cruzar la cámara.
   - **Cámara:** nunca se ve el vacío café ni el cielo detrás del borde. No tiembla. El foco del `desenfoque` cae en lo que importa.
   - **Tiempos:** cada efecto cae en SU palabra. Ningún evento queda fuera de `[0, a]` (el `abre` de K10).
   - **Dirección:** hay al menos una improvisación propia, y la forma de la escena no repite otra del video ni de los 2 anteriores.
4. **Prueba del vacío (magenta):** copia de la toma con `"fondo": "#ff00ff"` a nivel de ESCENA (junto a `capas` y `camara`: lo lee `atlas.js` como `E.fondo`) y `"falda": "#ff00ff"` en cada capa `mapa` (`c.falda`). Puesto `fondo` dentro de la capa, `atlas.js` no lo lee y la prueba no enseña nada. Guardarla DENTRO del proyecto, p. ej. `atlas/tomas/_magenta_<toma>.json`: el servidor solo sirve esa raíz (el chequeo salta las que empiezan por «_»).
   - Render de 6-8 cuadros con `--cuadros`.
   - Un cuadro con > 0,3 % de píxeles magenta (`(R > 200) & (G < 60) & (B > 200)`) enseña el vacío: acercar la cámara, subir `incl` o subir `orla`.
5. **Chequeo automático de las tomas, ANTES de renderizar:** `PYTHONUTF8=1 python nucleo/atlas3d/chequeo.py videos/<v>/atlas/tomas [--canal <alias>]` (solo lee; código 1 si hay ERROR; `--estrellas` = solo la lista de ★). Con un ERROR no se renderiza.
   - Mide: cámara (tabla de §5.7), `desenfoque` ≥ 4, huecos (> 4 s AVISO, > 6 s ERROR, contando solo lo que ENTRA y los eventos de `_eventos2d.json`), 3D grande ≤ 14 s por tramo y ≤ 8 % del video, `corte` y formas repetidas (también contra los videos del canal con `--canal`), archivos que no existen, parámetros que la capa no lee, glow y ≤ 3 losas, ★ declarado, mapa de teselas como vista general, encuadre de la zona con foco, mapa original opaco al final y tiempos fuera de la toma.
   - **Las cifras cambian con cada versión del chequeo** (se está ajustando estos días): sobre `wow_bandas_9dic/atlas/tomas` dio 30 ERROR / 54 AVISO con una versión del 2-dic y **55 ERROR / 34 AVISO** con la de las 23 h del mismo día (sin cambiar las tomas). Al citar una cifra, poner fecha y hora; lo que importa es llegar a 0 ERROR.
6. **Ya integradas:**
   - `python fab.py <v> fx --seco`: cada FX con su segundo.
   - `FAB_FX_FINAL=1 python fab.py <v> fx hoja`: R04 (8), cada animación en su cuadro final.
   - `python videos/<v>/_promesas.py`: lo que se ve en cada frase.
   - `python fab.py <v> chequeo`.
   - **En el MASTER**, que cada cita que la voz manda escuchar se oiga (R04 (10)).

---

## 9. Trampas conocidas (cada una costó una vuelta)

- **Rutas y servidor:**
  - En el JSON las rutas van como URL `/videos/...`, nunca `C:\`.
  - La toma JSON tiene que estar dentro de `C:\FabricaAnimaciones`.
  - `--url` necesita una terminal interactiva.
- **Tiempos:**
  - La `toma()` vieja (la de `wow_bandas_9dic` y la del kit) no pasa a local `abre`, `brilloK`, `focoK`, `sat`, `quema`, `papel`, `pinturaK` ni el `desenfoque` en claves: los huevos de K10 nunca se abren. Usar la `toma()` de §5.8, que además avisa.
  - `explanada()` va antes de `MAPA()`.
  - `W()` compara por prefijo.
  - Las `marcas` de un FX buscan las palabras en TODO el video desde el principio: una palabra sola cae en la primera vez que se dice (la intro) → 3-4 palabras o `#n` (§7.2).
- **Integración (`efectos.py`):**
  - El motor ordena los FX por TIPO antes que por la lista: bajo una toma a cuadro entero se pierden `zoom`, `tinte`, `vineta`, `oscurecer`… (§7.1).
  - `W`, `F` y `E` de `tomas.py` chocan con los de `efectos.py` (`F` = pegatina, `E` = `mg_wow_estilos`): no se pegan allí; los tiempos van por `marcas`.
  - `mg_atlas.medallon` pide la imagen abierta (`Image.open(...).convert("RGBA")`), no la ruta. Ancla arriba (y < ~300 px) → `lado="abajo"`.
- **Mapas:**
  - Las pinturas de Wowhead y las teselas no comparten coordenadas: alinear por máscaras de tierra (score ≥ .7).
  - Las teselas no tienen rótulos.
  - El Hyjal de zamimg es un borrador.
  - En las capitales, el rect del lienzo no es el marco del mapa de la ciudad.
  - `MAPA()` es solo para recortes de teselas con `_alt.png`; mapa de zona o de mazmorra → `MAPA_ZONA()` (§5.3).
  - Mapas de mazmorra: la ruta buena es la de retail (`…/wow/maps/eses/original/<id>-<piso>.jpg`); la de `classicplus` da 404. Las remodeladas pueden traer el trazado nuevo (§2.5).
  - La `_base.jpg` de `papel.py` no es el mapa original (tierra desenfocada + teselas + sepia, y `gris .28` encima): la vista general va en `_papel.jpg` con `gris` ≤ .1 (§3).
  - `UiMapAssignment` de wago sin `?build=` es el de retail: los UiMap de Classic no salen (§2.7).
  - `mosaico.py` no usa la clave `continente` (§2.7).
- **Relieve:**
  - El de `alturas` sale del color: nieve y montes verdes salen planos (corregir como `_relieve.py`).
  - Sin `suavizar` hay burbujas.
  - Una losa plana sobre un relieve se entierra: ahí va `region`.
- **Losas:**
  - Contornos reales siempre (`zonas.json`, `preparar.py zona`, cv2).
  - Máximo 3 arriba; `pisa: false` si una losa no debe contar como suelo.
  - Un pin en la frontera → `adentro()`.
- **`corte`:** los huecos (`camaras`) no pueden tocarse, superponerse ni salir del contorno (se rompe la triangulación). Además está prohibido como plantilla (§0, regla 7).
- **Modelos:**
  - El frente es +X.
  - `dragonskin1black` sale rojo; `big_keep` sale sin textura (`tono`); los ojos HD salen blancos.
  - Varias carpetas de `wx/creature/` solo tienen texturas, sin GLB (inventario de §2.8): mirar el inventario antes de escribir la toma.
  - `bandera` es solo asta + paño con emblema de canvas (montaña, león, ojo): ni escudo real ni estandarte colgante (§5.3).
  - Characters pisa el GLB.
  - Sin `adelgazar` el navegador se queda sin memoria.
  - `fantasma`, `silueta` y `brillo` no se usan en personajes.
- **Mundo real:**
  - Sin `marco` sale girado 180°.
  - Las crestas tapan: cámara alta (`incl` 60-70).
  - El marco de Crestagrana del kit (WorldMapArea clásico) y el de Forever (UiMapAssignment) difieren 110 yardas en Y: comprobar cuál calza con la pintura antes de la próxima toma con `mundo` (§2.9).
  - Blender 4.2 ya no saca MASK: lo arregla el nodo ROUND de `mundo_glb.py`.
  - Los interiores de los WMO se emparejan por el nombre de grupo MÁS LARGO.
- **Cámara:**
  - Los rangos son los de la tabla de §5.7 (los mismos que mide el chequeo). Este doc daba antes otros (vista general `incl` 60-76, close-up 40-50, mundo real 26-70, empalme cenital 88-89, `desenfoque` 0): con ellos el chequeo da AVISO o ERROR.
  - `desenfoque` nunca 0 (mínimo 4). Cenital (> 80) menos de 2 s.
- **Vistas generales:**
  - dist 60-90, incl 55-70, `orla .35`;
  - banderas de 4,5-6 con su ancla en dy 5,3-6,8;
  - regiones `opMax` ≤ .2.
- **Máquina:**
  - Un render a la vez.
  - `reescalar.py` y Whisper también usan GPU.
  - Whisper con `mkl_malloc` = memoria comprometida llena: cerrar wow.export y usar `int8_float16`.
  - `wx/`, `render/`, las fuentes del juego y los GLB no se versionan; `tomas.py` y `papel.py` sí (son código).

---

## 10. PROPUESTA: helpers que deben subir al kit (`nucleo/atlas3d/`) para no copiarlos de video en video

*(Solo propuesta, no hecha. Hoy cada video copia las líneas 1-210 de su `tomas.py` y `papel.py`, con los cambios de §5.1. Los bloques probados el 2-dic que están en este doc — `toma()` de §5.8, `MAPA_ZONA`/`EMPALME` de §5.1, `_lugares.py` de §2.4, `_ver.py` de §3, la cola de §6, `fx_anclas` de §7.2 y `tarjeta_foto` de §7.3 — son los primeros candidatos.)*

| Propuesta | Qué sube | De dónde | Por qué |
|---|---|---|---|
| `nucleo/atlas3d/tomas_kit.py` → `Voz(timeline)` | `F`, `E`, `W` (primero la palabra exacta, después el prefijo; `n` desde 0) y `hay(k, pal)` | `tomas.py` + `w()` de `_kit_atlas3d/montaje.py` | Hoy hay dos versiones con reglas distintas (prefijo contra exacta, n desde 0 contra desde 1) |
| `toma()` del kit | Paso a local **automático**: lo que `atlas.js` lee con `claves()` (capas y escena) y los escalares `t0`, `t1`, `t`, `abre`, `camina`, `crecer`. **Avisa** si queda un tiempo > `a` o < 0. **Ya escrita y probada en §5.8**: falta subirla | `toma()` de los dos `tomas.py` | El fallo de `abre` en K10 (los huevos no se abren) |
| `Lienzo(rects, pins)` | `UV`, `PINS.update` con fuente obligatoria (uno solo, no uno en `papel.py` y otro en `tomas.py`) | `tomas.py`, `papel.py` | Igual en todo video de WoW |
| `MAPA` + `explanada` | La lista de explanadas se resuelve al escribir la toma, no al llamar `MAPA()` | `tomas.py` | Quita la trampa del orden |
| `MAPA_ZONA`, `EMPALME` | §5.1 | Este doc | El error de `MAPA()` con mapas de zona; empalmes sin corte al cambiar de mapa |
| `PAPEL`, `POLZ`, `_dentro`, `adentro`, `ZONA` | Igual que hoy (con `PAPEL` en `_papel.jpg`), y `ZONA` comprueba sola que nunca haya más de 3 losas arriba a la vez | `tomas.py` | Son la REGLA del papel original + glow |
| `polvo`, `bandera`, `flecha`, `bandada(gltf, t0, uv, n, …)` | `crias()` generalizado a cualquier criatura | `tomas.py` | Piezas del idioma, sin forma de escena |
| **NO suben** | `corte_hyjal`, `corte_rn`, `orcos`, `crias_corte`, `ELIPSE` | — | Plantillas de escena: prohibidas por R51 |
| `preparar.py contorno <mapa> u,v [--hsv h0,s0,v0,h1,s1,v1] [--eps]` | La receta de §5.4, con la hoja de comprobación (contorno dibujado sobre el mapa) | K10 `SALA_POL` | El contorno real de salas y lugares sin color propio de zona |
| `nucleo/atlas3d/papel.py <config.json>` | `papel.py` con config por video (pinturas, `ROTULOS` vacío por defecto, `LETRAS`, `MAR_LIMPIO`, `costura` fuera de `papel()`, `ZONAS`, recortes de `__main__`), `BORRAR_LETRAS=False` fijo, `_ver.py` (§3) como `--ver`, y `base()` solo bajo pedido (por defecto, `_papel.jpg`) | `wow_bandas_9dic/atlas/papel/` | Todo video de WoW necesita el papel de Kalimdor o de los Reinos del Este: hacerlo UNA vez y guardar `<continente>_papel` reutilizable por rect |
| `nucleo/atlas3d/teselas.py` (con `teselas.py lugares`) | Recorte del mapa mundial de Wowhead (config + manifiesto + teselas → `<rect>.jpg`, `_rects.json`, `_fuentes.txt`), mapas de zona y mazmorra de zamimg por id y piso, y el volcado de lugares y PNJ de `_lugares.py` (§2.4) | `_mapas.py`, `_puntos.py`, `_lugares.py` | Hoy se copia de video en video y los rects de zona se copiaban a mano |
| `mg_atlas.fx_anclas(toma, piezas, marcas)` y `mg_atlas.tarjeta_foto(img, t, xy, foto, titulo, …)` | §7.2 y §7.3 (nombres y firmas de ahí; `foto_anclada` era el nombre viejo de `tarjeta_foto`) | Probados el 2-dic sobre K10 | La capa 2D anclada y la tarjeta-foto son el 30 % del lenguaje de la referencia y hoy no se usan en SECUENCIA YT |
| `render.py --todas <carpeta>` | Cola de render que lee `_lista.json` (como la de §6), comprueba que no corre otro render, salta las tomas cuyo JSON no cambió (hash) y escribe el log por toma | `_render_todas.sh` (lista a mano, vieja) | Un render a la vez sin pensar; no re-renderizar lo que no cambió |
| `chequeo.py`: EMPALME | Para tomas seguidas en `_lista.json` (la siguiente empieza ≤ 0,5 s después de que acaba la anterior): con el mismo mapa de base, comparar la última clave de A con la primera de B (`u`, `v`, `dist`, `incl`, `giro`, `desenfoque`); con otro mapa, al menos `incl` y `giro`. ERROR si no coinciden | §7.1 | Regla 4 de §0 (sin cortes). No se hizo el 2-dic porque `chequeo.py` lo estaba reescribiendo otro hilo |
| `preparar.py`: CLI completa | `--cierre` en `zona`, `--lado` en `alturas`, `--detalle` en el docstring de `diorama`, y un nombre distinto para el `--montes` de `diorama` (hoy hace lo contrario que en `alturas`) | §4 | Que la línea de comandos haga lo que dice el doc |
| `mosaico.py`: `continente` | Usar la pintura del continente donde ninguna zona manda (hoy la clave se ignora y rellena con pergamino sintético), o quitarla del docstring | §2.7 | El docstring promete algo que el código no hace |
| `chequeo_yt.clase()` | Contar como gráfico un FX `video` cuyo `nombre` empiece por «toma 3D» | `nucleo/chequeo_yt.py` | Que el chequeo de narración vea lo que enseñan las tomas |
| `render.py --magenta` | La prueba del vacío de §8.4 automática | Revisión del 2-dic | Hoy se hace a mano |
