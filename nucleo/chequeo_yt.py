# -*- coding: utf-8 -*-
"""Chequeo de capas del motor SECUENCIA YT (el usuario, 30-oct-2026: «no debes sustituir una cosa con otra» y «lo que se ve debe
reflejar lo que dice la narración»). No renderiza ni gasta nada; solo avisa, nunca bloquea.
  1. DENSIDAD: fichas, MG, mapas, pegatinas y comentarios por minuto contra la mediana de los últimos videos del canal.
     + VARIEDAD de animación de las pegatinas (peg_anim / peg_estilos / clásica; 5-nov-2026).
  2. NARRACIÓN ↔ IMAGEN: frases que nombran algo o prometen algo visible y que ni el clip ni un efecto enseñan.
  3. CLIP DE OTRO JUEGO: títulos de fuentes.json sin el nombre del juego o con el de otro (habría cazado «Sinh, the Slumbering
     Dragon», Dark Souls II, en tes_secretos_40); los «(fijado a mano)» salen como revisar.
  4. SONIDO NOMBRADO (el usuario, 31-oct-2026, todos los canales): frases que nombran un sonido («escucha la diferencia», una
     música, una voz, un grito) sin audio del clip alto ni pausa de la voz para oírlo, y «leíste bien» donde se oye.
  5. IDIOMA DE LA VOZ (el usuario, 10-nov-2026, REGLA: la voz nunca habla en otro idioma): lee voz/idioma.json de
     `nucleo/idioma_voz.py` (oración por oración); si falta o es más viejo que voz/final, lo corre (Whisper en la GPU, ~5 min).
       python fab.py <v> chequeo        (también corre solo antes de `video`; salida completa en previews/chequeo_narracion.md)
  6. FUENTE CITADA (el usuario, 12-nov-2026): la voz no dice «según UESP», «la wiki»…; experiencia propia o el dato a secas.
       python -m chequeo_yt sonidos     solo los puntos 4 y 6; corre solo antes de `voz` en todo video (sin timeline: solo el texto)
Receta: docs/estilo_secuencia_yt.md § LISTA DE CONTROL. La pista es de texto: lo que marca se revisa a mano, no es un veredicto.
"""

import glob
import importlib.util
import json
import os
import re
import statistics
import sys

import secuencia_fx as F

CAPAS = ("fichas", "mg", "mapas", "pegatinas", "comentarios")   # los avisos «Secreto · número N» no cuentan: son numeración
UMBRAL = .75                                                    # por debajo del 75 % de la mediana del canal = aviso
N_REF = 6
PROMETE = re.compile(r"\b(se ve|se ven|se alcanza a ver|alcanzas a ver|puedes ver|podrás ver|verás|mira|miren|fíjate|fijate|"
                     r"aquí está|ahí está|aparece|aparecen|como ves|así se ve|esta es|este es)\b", re.I)


SUENA = re.compile(r"(escuch\w*|\bsuena[ns]?\b|sonid\w*|m[uú]sica\w*|canci[oó]n\w*|\boye[sn]?\b|\bo[ií]r\b|o[ií]do\w*|o[ií]ste|"
                   r"\bgrit\w*|melod[ií]\w*|tema musical|silb\w*|ruido\w*|\bvoz de\b|\bcon voz\b|en voz alta|[oó]pera\b)", re.I)
LEER = re.compile(r"\b(le[ií]ste|leyeron)\b", re.I)   # quien ve el video la OYE: «sí, oíste bien»
AUDIBLE = .8      # ambiente_por desde el que el sonido del clip ES el punto
PAUSA = 1.5       # s de voz callada tras la frase para oírlo


OTROS = re.compile(r"(dark souls|elden ring|sekiro|bloodborne|witcher|baldur|dragon age|dragon's dogma|dragons dogma|fallout|starfield|"
                   r"minecraft|genshin|monster hunter|god of war|diablo|runescape|final fantasy)", re.I)
ALIAS = {"skyrim": ("skyrim", "tesv", "elder scrolls", "dovahkiin", "dawnguard", "dragonborn", "tamriel", "solstheim"),
         "world of warcraft": ("warcraft", "wow", "azeroth"), "elden ring": ("elden ring", "shadow of the erdtree", "erdtree")}


def clase(d):
    """Capa a la que pertenece un FX, o None si no es gráfico (temblor, destello…)."""
    if d.get("tipo") not in ("mg", "pantalla"):
        return None
    n = (d.get("nombre") or "").lower()
    for pref, c in (("aviso", "avisos"), ("pegatina com_", "comentarios"), ("pegatina", "pegatinas"), ("mapa", "mapas"),
                    ("pantalla", "pantallas"), ("ficha", "fichas")):
        if n.startswith(pref):
            return c
    return "mg"


def contar(carpeta):
    """{capa: por minuto} de un video, o None si su efectos.py no carga."""
    previo = os.getcwd()
    try:
        os.chdir(carpeta)
        sys.path.insert(0, carpeta)
        total = json.load(open("timeline.json", encoding="utf-8"))["total"]
        sp = importlib.util.spec_from_file_location("efectos_ref", "efectos.py")
        m = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(m)
        cuenta = {}
        for d in getattr(m, "FX", []):
            c = clase(d)
            if c:
                cuenta[c] = cuenta.get(c, 0) + 1
        return {c: cuenta.get(c, 0) / (total / 60) for c in CAPAS}
    except (Exception, SystemExit):
        return None
    finally:
        sys.path.remove(carpeta)
        os.chdir(previo)


def canal_de(estado):
    m = re.search(r"^- canal:\s*(\w+)", open(estado, encoding="utf-8").read(), re.M)
    return m.group(1) if m else None


def referencia(carpeta):
    """Mediana por capa de los últimos videos del mismo canal."""
    estado = os.path.join(carpeta, "ESTADO.md")
    canal = canal_de(estado) if os.path.exists(estado) else None
    if not canal:
        return None, 0
    otros = []
    for e in glob.glob(os.path.join(os.path.dirname(carpeta), "*", "ESTADO.md")):
        c = os.path.dirname(e)
        if c != carpeta and "_plantilla" not in c and canal_de(e) == canal and os.path.exists(os.path.join(c, "efectos.py")):
            otros.append(c)
    otros.sort(key=lambda c: os.path.getmtime(os.path.join(c, "efectos.py")), reverse=True)
    filas = [f for f in (contar(c) for c in otros[:N_REF]) if f]
    if not filas:
        return None, 0
    return {c: statistics.median(f[c] for f in filas) for c in CAPAS}, len(filas)


def densidad(carpeta):
    este = contar(carpeta)
    if not este:
        print("  (efectos.py no carga: sin chequeo de densidad)")
        return
    ref, n = referencia(carpeta)
    print(f"DENSIDAD (por minuto; canal = mediana de sus últimos {n} videos)")
    for c in CAPAS:
        r = ref[c] if ref else 0
        baja = bool(ref) and r > 0 and este[c] < r * UMBRAL
        print(f"  {c:12s} {este[c]:4.1f}   canal {r:4.1f}" + (f"   ⚠ BAJÓ {100 - este[c] / r * 100:.0f} %" if baja else ""))


def estilo_peg(d):
    """Animación de una pegatina: «entrada+estancia+salida/marco» (peg_anim), el estilo de peg_estilos o «clásica»."""
    fn = d.get("fn")
    if getattr(fn, "anim", None):
        return fn.anim
    q = getattr(fn, "__qualname__", "") or ""
    base = q.split(".<locals>")[0]
    return "clásica" if base in ("pegatina", "") else base


def variedad(carpeta):
    """Variedad de animación de las pegatinas (el usuario, 5-nov-2026: «muchas más formas para que no se sientan repetidas»)."""
    previo = os.getcwd()
    try:
        os.chdir(carpeta)
        sys.path.insert(0, carpeta)
        sp = importlib.util.spec_from_file_location("efectos_var", "efectos.py")
        m = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(m)
        pegs = sorted((d for d in getattr(m, "FX", []) if clase(d) == "pegatinas"), key=lambda d: d.get("de", d.get("en", 0)) if isinstance(d.get("de", d.get("en")), (int, float)) else 0)
    except (Exception, SystemExit):
        return
    finally:
        if carpeta in sys.path:
            sys.path.remove(carpeta)
        os.chdir(previo)
    if not pegs:
        return
    est = [estilo_peg(d) for d in pegs]
    entradas = [e.split("+")[0] for e in est]
    clasicas = sum(e == "clásica" for e in est)
    seguidas = sum(a == b for a, b in zip(entradas, entradas[1:]))
    print(f"VARIEDAD DE PEGATINAS: {len(pegs)} · {len(set(entradas))} entradas distintas · clásicas {clasicas} · repetidas seguidas {seguidas}")
    if clasicas > len(pegs) * .34 or seguidas > len(pegs) * .15:
        print("  ⚠ se sienten repetidas: usa pv()/filav()/pil() (nucleo/peg_anim.py) o los estilos de peg_estilos;"
              " docs/estilo_secuencia_yt.md § CATÁLOGO DE ANIMACIONES DE PEGATINAS")


def nombres(frases):
    """Nombres propios del guion: mayúscula a media oración (al inicio solo si también sale a media oración en otra parte)."""
    medios, veces = set(), {}
    for fr in frases:
        for m in re.finditer(r"(?<![.!?…:¿¡]\s)(?<!^)\b[A-ZÁÉÍÓÚÑ][\wáéíóúñü'-]{2,}", fr["texto"]):
            medios.add(F._norm(m.group()))
    for fr in frases:
        for w in set(F._norm(x) for x in re.findall(r"[\wáéíóúñü'-]+", fr["texto"])):
            if w in medios:
                veces[w] = veces.get(w, 0) + 1
    return {w for w in medios if w and veces.get(w, 0) <= max(4, len(frases) * .06)}   # lo que sale a cada rato (Skyrim) no dice nada


def narracion(carpeta):
    # densidad()/variedad() ejecutan efectos.py de OTROS videos: alguno deja su carpeta en sys.path y `import efectos`
    # cargaba el ajeno (10-nov-2026: «la voz no dice "murió por una caída"» venía de wow_errores_forever).
    sys.path.insert(0, carpeta)
    sys.modules.pop("efectos", None)
    capa = F.cargar()
    if not capa:
        print("  (sin efectos.py: sin chequeo de narración)")
        return
    tl = json.load(open("timeline.json", encoding="utf-8"))
    frases = [fr for e in tl["escenas"] for fr in e["frases"]]
    propios = nombres(frases)
    fuentes = json.load(open("fuentes.json", encoding="utf-8")) if os.path.exists("fuentes.json") else {}
    graficos = [d for d in capa.fx if clase(d) not in (None, "avisos")]
    promete, sueltos = [], []
    for fr in frases:
        ini, fin = fr["t0"], fr["t1"]
        medio = (ini + fin) / 2
        beat = next((b for b in capa.bs if b["t0"] <= medio <= b["t1"]), capa.bs[-1])
        fu = fuentes.get(beat["id"], {}) if isinstance(fuentes.get(beat["id"]), dict) else {}
        activos = [d.get("nombre") or "" for d in graficos if d["de"] <= fin and d["a"] >= ini]
        visto = set(F._norm(w) for w in re.findall(r"[\wáéíóúñü'-]+", " ".join(activos + [fu.get("q", ""), fu.get("titulo", "")]).replace("_", " ")))
        faltan = sorted({w for w in (F._norm(x) for x in re.findall(r"[\wáéíóúñü'-]+", fr["texto"])) if w in propios} - visto)
        if not faltan:
            continue
        fila = (ini, beat["id"], fr["texto"], faltan, fu.get("q", ""), activos)
        (promete if PROMETE.search(fr["texto"]) else sueltos).append(fila)
    salida = os.path.join("previews", "chequeo_narracion.md")
    os.makedirs("previews", exist_ok=True)
    with open(salida, "w", encoding="utf-8") as f:
        f.write("# Narración ↔ imagen: revisar a mano (pista de texto, no veredicto)\n")
        for tit, filas in (("La voz PROMETE algo visible", promete), ("Nombre sin pegatina ni clip que lo diga", sueltos)):
            f.write(f"\n## {tit} ({len(filas)})\n")
            for t, b, tx, fa, q, ac in filas:
                f.write(f"- {int(t // 60)}:{int(t % 60):02d} {b} · falta: {', '.join(fa)}\n  voz: {tx}\n  clip: {q or '?'} · efectos: {', '.join(ac) or 'ninguno'}\n")
    print(f"NARRACIÓN ↔ IMAGEN: {len(promete)} frases prometen algo visible y {len(sueltos)} nombran algo sin apoyo → {salida}")
    for t, b, tx, fa, q, ac in promete[:10]:
        print(f"  ⚠ {int(t // 60)}:{int(t % 60):02d} {b} [{', '.join(fa)}] clip «{q or '?'}»: {tx[:90]}")


def otro_juego():
    """Beats cuyo clip viene de un video que no parece del juego. Solo avisa: hay que mirar el clip."""
    if not os.path.exists("fuentes.json"):
        return
    import guion
    sufijo = ((getattr(guion, "SECUENCIA", {}) or {}).get("yt") or {}).get("sufijo", "").lower()
    if not sufijo:
        return
    nombres_ = ALIAS.get(sufijo, (sufijo,))
    fuentes = json.load(open("fuentes.json", encoding="utf-8"))
    beats = {b["id"] for b in json.load(open("beats.json", encoding="utf-8"))}
    otros, a_mano = [], []
    for k in sorted(fuentes):
        r = fuentes[k]
        if k not in beats or not isinstance(r, dict):
            continue
        t = r.get("titulo", "")
        if t == "(fijado a mano)":
            a_mano.append(k)
        elif OTROS.search(t) or not any(n in t.lower() for n in nombres_):
            otros.append((k, r.get("video", ""), t))
    print(f"CLIP DE OTRO JUEGO: {len(otros)} títulos sin «{sufijo}» o de otro juego · {len(a_mano)} fijados a mano por revisar")
    for k, v, t in otros:
        print(f"  ⚠ {k} {v}: {t[:80]}")
    if a_mano:
        print("  a mano: " + " ".join(k[6:] for k in a_mano))
    # 13-dic-2026 (RGC §R71): `evitar_*` solo filtra búsquedas nuevas; un clip YA bajado de un video/canal vetado sigue en el video
    yt = ((getattr(guion, "SECUENCIA", {}) or {}).get("yt") or {})
    ev_v = set(yt.get("evitar_videos", []))
    ev_c = {c.lower() for c in yt.get("evitar_canales", [])}
    vetados = [k for k in sorted(fuentes) if k in beats and isinstance(fuentes[k], dict)
               and (fuentes[k].get("video") in ev_v or (fuentes[k].get("canal") or "").lower() in ev_c)]
    if vetados:
        print(f"  ⛔ {len(vetados)} clips siguen saliendo de un video/canal VETADO (BLOQUEA LA ENTREGA): " + " ".join(k[6:] for k in vetados)
              + " → dales otra fuente en busquedas.json y `bajar N --rehacer`")


def sonidos():
    """Frases que nombran un sonido y no dejan oírlo. Con timeline: audio del clip (ambiente_por) y pausa de voz tras la frase;
    sin timeline (antes de `voz`): solo el texto, para decidir `post` y `ambiente_por` antes de cortar los beats."""
    try:
        import guion
    except Exception:
        return
    amb = ((getattr(guion, "SECUENCIA", {}) or {}).get("ambiente_por") or {})
    if os.path.exists("timeline.json") and os.path.exists("beats.json"):
        tl = json.load(open("timeline.json", encoding="utf-8"))
        frases = [(fr["t0"], fr["t1"], fr["texto"]) for e in tl["escenas"] for fr in e["frases"]]
        bs = json.load(open("beats.json", encoding="utf-8"))
    else:
        frases = [(None, None, re.sub(r"\[[^\]]*\]\s*", "", tx)) for e in getattr(guion, "ESCENAS", [])
                  for tx in e.get("frases", []) if isinstance(tx, str)]
        bs = []
    sin_oir, leer, total = [], [], 0
    for i, (ini, fin, tx) in enumerate(frases):
        if LEER.search(tx):
            leer.append((ini, tx))
        if not SUENA.search(tx):
            continue
        total += 1
        if ini is None:
            sin_oir.append((None, "", tx, "decidir post + ambiente_por"))
            continue
        # el sonido puede ir en el beat de la frase o en el que sigue justo después
        ids = [b["id"] for b in bs if b["t0"] <= (ini + fin) / 2 <= b["t1"] or b["t0"] <= fin + .5 <= b["t1"]]
        alto = max((amb.get(k, 0) for k in ids), default=0)
        pausa = (frases[i + 1][0] - fin) if i + 1 < len(frases) else 99
        if alto < AUDIBLE or pausa < PAUSA:
            falta = []
            if alto < AUDIBLE:
                falta.append(f"audio del clip {alto:.1f}" if alto else "sin audio del clip")
            if pausa < PAUSA:
                falta.append(f"voz callada {pausa:.1f} s")
            sin_oir.append((ini, ids[0] if ids else "", tx, " · ".join(falta)))
    if not total and not leer:
        return
    print(f"SONIDO NOMBRADO: {total} frases nombran un sonido; {len(sin_oir)} no dejan oírlo "
          f"(≥ {AUDIBLE} de ambiente_por y ≥ {PAUSA} s de voz callada) · {len(leer)} «leíste» donde se oye")
    for ini, b, tx, falta in sin_oir:
        t = f"{int(ini // 60)}:{int(ini % 60):02d} {b} " if ini is not None else ""
        print(f"  ⚠ {t}[{falta}]: {tx[:100]}")
    for ini, tx in leer:
        t = f"{int(ini // 60)}:{int(ini % 60):02d} " if ini is not None else ""
        print(f"  ⚠ {t}«leíste» → «oíste»: {tx[:100]}")
    if sin_oir:
        print("  regla: docs/estilo_secuencia_yt.md § Sonido original → «Si la voz nombra un sonido»")


CITA = re.compile(r"(\buesp\b|\bwiki\w*|fandom|wowhead|fextralife|\bign\b|seg[uú]n (la|las|los|el) (fuentes?|p[aá]ginas?|gu[ií]as?|"
                  r"comunidad|foros?|datamine\w*)|lo (le[ií]|revis[eé]|investigu[eé]) en|revis[eé] los videos)", re.I)


def fuentes():
    """REGLA (el usuario, 12-nov-2026, tes_builds_rotas dijo «UESP» 11 veces): la voz NO cita sus fuentes («según UESP», «la wiki
    dice»); suena a que no sabemos y solo leemos. Se narra como experiencia propia o el dato se dice a secas; las fuentes, en la
    descripción. Solo texto de guion.py (corre antes de `voz` y en `chequeo`)."""
    try:
        import guion
    except Exception:
        return
    malas = [(e.get("id", "?"), re.sub(r"\[[^\]]*\]\s*", "", tx)) for e in getattr(guion, "ESCENAS", [])
             for tx in e.get("frases", []) if isinstance(tx, str) and CITA.search(re.sub(r"\[[^\]]*\]", "", tx))]
    if not malas:
        return
    print(f"FUENTE CITADA EN LA VOZ: {len(malas)} frases («según UESP», «la wiki»…): reescribir como experiencia propia "
          "o el dato a secas; las fuentes van en la descripción")
    for k, tx in malas:
        print(f"  ⚠ {k}: {tx[:110]}")
    print("  regla: docs/estilo_secuencia_yt.md § «La voz no cita fuentes»")


def idioma(carpeta):
    """REGLA (10-nov-2026): ninguna oración de la voz en otro idioma. Corre/lee nucleo/idioma_voz.py."""
    import subprocess
    finales = glob.glob(os.path.join(carpeta, "voz", "final", "*.wav"))
    if not finales:
        return
    j = os.path.join(carpeta, "voz", "idioma.json")
    viejo = not os.path.exists(j) or os.path.getmtime(j) < max(os.path.getmtime(f) for f in finales)
    print("\n== 5. IDIOMA DE LA VOZ (oración por oración) ==")
    if viejo:
        print("  voz/idioma.json falta o es anterior a voz/final: corriendo nucleo/idioma_voz.py …")
        r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "idioma_voz.py"),
                            os.path.basename(carpeta)], capture_output=True, text=True, encoding="utf-8", errors="replace")
        print("  " + "\n  ".join((r.stdout or r.stderr).strip().splitlines()[-15:]))
        if r.returncode == 3:
            print("  ⚠ BLOQUEA LA ENTREGA: reescribe esas frases (FONETICA en español / oración más larga) y regenera solo esas.")
        return
    datos = json.load(open(j, encoding="utf-8"))
    malas = [(k, p) for k, ps in datos.items() for p in ps if p.get("p", 1) < .80]
    if malas:
        for k, p in malas:
            print(f"  ⚠ {k} {p['t0']}-{p['t1']} s p(es)={p['p']:.2f} suena a «{p['otro']}»: {p['texto'][:80]}")
        print("  ⚠ BLOQUEA LA ENTREGA: reescribe esas frases (FONETICA en español / oración más larga) y regenera solo esas.")
    else:
        print(f"  OK {len(datos)} frases, todas las oraciones en español")


def texto_clips(carpeta):
    """REGLA (13-nov-2026, tes_reina_loba): ningún clip de fondo con TEXTO QUEMADO (subtítulos del youtuber en inglés, rótulos de otro
    canal). Corre/lee nucleo/texto_clips.py (OCR local, 1 cuadro por segundo)."""
    import subprocess
    clips = glob.glob(os.path.join(carpeta, "medios", "scene-*.mp4"))
    if not clips:
        return
    j = os.path.join(carpeta, "previews", "texto_clips.json")
    viejo = not os.path.exists(j) or os.path.getmtime(j) < max(os.path.getmtime(f) for f in clips)
    print("\n== 6. TEXTO QUEMADO EN LOS CLIPS (OCR) ==")
    if viejo:
        # 9-dic: texto_clips.py solo relee los clips nuevos o cambiados y escribe su avance («OCR k/n») por stderr, que aquí
        # se deja pasar al log: antes salía todo de golpe al final y el panel parecía pegado (~40 min con 186 clips nuevos).
        print("  previews/texto_clips.json falta o es anterior a los clips: OCR de los clips nuevos o cambiados …", flush=True)
        subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "texto_clips.py"),
                        os.path.basename(carpeta), "-j", "4"], stdout=subprocess.PIPE, text=True, encoding="utf-8",
                       errors="replace")
    datos = json.load(open(j, encoding="utf-8")) if os.path.exists(j) else {}
    if datos:
        for k, hall in sorted(datos.items()):
            print(f"  ⚠ {k}: {len(hall)} s con texto → " + " | ".join(" / ".join(l) for _, l in hall[:2])[:120])
        print("  ⚠ BLOQUEA LA ENTREGA si el texto se ve en el tramo usado (subtítulos, rótulos ajenos): `bajar N --rehacer` u otra "
              "fuente; el HUD del propio juego (menús, misión) sí vale. Mirar el cuadro antes de decidir.")
    else:
        print(f"  OK {len(clips)} clips sin texto quemado")


def main():
    if sys.argv[1:] == ["idioma"]:
        idioma(os.getcwd())
        return
    if sys.argv[1:] == ["sonidos"]:
        sonidos()
        fuentes()
        return
    carpeta = os.getcwd()
    try:   # 9-dic: el log (`> _chequeo.log`) se llena en vivo, no al final
        sys.stdout.reconfigure(line_buffering=True)
    except AttributeError:
        pass
    densidad(carpeta)
    variedad(carpeta)
    narracion(carpeta)
    otro_juego()
    sonidos()
    fuentes()
    idioma(carpeta)
    texto_clips(carpeta)
    try:   # 9-dic-2026 (RGC §R64): Atlas ≤ 30 % (Expediente 141: 10 %), cargado al inicio, nada en el último 30 %
        from atlas3d import cuota
        cuota.informe(carpeta)
    except Exception as e:
        print(f"(no pude revisar la cuota del Atlas: {e})")
    try:   # 4-dic-2026 (RGC §R52): negros, congelados y franjas en los clips, sin tokens (en lugar de revisar-antes-de-render)
        import detectores
        detectores.informe(carpeta)
    except Exception as e:
        print(f"(no pude correr los detectores de negro/congelado/franjas: {e})")
    try:   # REGLA DE ORO 26-nov-2026: ningún comentario se usa dos veces (ni en pantalla ni en la voz)
        import comentarios
        print("\n== Comentarios repetidos ==")
        comentarios.repetidos(os.path.basename(carpeta))
    except Exception as e:
        print(f"(no pude revisar comentarios repetidos: {e})")
    try:   # 9-dic-2026 (RGC §R61-23): en wow_oro_60 no hubo promesas.md y el MASTER salió igual
        import candados_entrega
        if candados_entrega.informe(carpeta, que=("promesas", "atlas")):   # atlas: piso/techo §R64, 13-dic-2026
            print("  ⛔ NO RENDERIZAR el MASTER hasta tener promesas.md + su hoja y el Atlas dentro de su cuota (no se salta con prisa)")
    except Exception as e:
        print(f"(no pude revisar los candados de entrega: {e})")
    print("Lista completa de capas: docs/estilo_secuencia_yt.md § LISTA DE CONTROL")


if __name__ == "__main__":
    main()
