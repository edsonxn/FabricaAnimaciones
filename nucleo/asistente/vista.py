"""La interfaz de la tele a la medida y los ojos del Profeta (2-dic-2026, pedido de Edson: «que pueda quitar elementos de la
interfaz de la tele cuando yo se lo pida, y que pueda ver la pantalla de la tele para saber de qué le hablo»).
Mezcla (mixin) de la clase Asistente de servidor.py.

Etiquetas de la corteza que se atienden aquí:
  <<OCULTAR: elemento[, elemento]>>     esconde partes de su pantalla (se recuerda aunque se reinicie); «pizarra» la cierra
  <<REAPARECER: elemento[, …] | todo>>  las vuelve a enseñar
  <<MIRAR_TELE: qué busca>>             mira lo que hay en la tele y se lo cuenta a la corteza (con imágenes)
  <<TARJETAS: chicas|grandes>>          tarjetas de hilos minimizadas en la esquina (2-dic, «que no tapen»); se recuerda
Cómo «ve»: (1) su propia pantalla le manda un inventario de lo visible (pizarra con sus textos, video y segundo, tarjetas,
subtítulo…); (2) imágenes reales: captura de la tele por ADB si la depuración ya está conectada; si no, las fotos de la
galería que está enseñando y el cuadro del video en el segundo en que va; (3) si Edson está en otra app, Puente TV dice qué
app está reproduciendo (sesiones multimedia de /estado).
"""
import asyncio
import base64
import io
import json
import os
import shutil
import subprocess
import unicodedata

import acciones

AQUI = os.path.dirname(os.path.abspath(__file__))
NUCLEO = os.path.dirname(AQUI)
INTERFAZ = os.path.join(NUCLEO, "datos", "asistente", "interfaz.json")

# nombre → lo que es (para la corteza). Los selectores viven en pantalla.html (body.sin-<nombre>).
# La tarjeta «¿Lo arranco?» y las alertas NO se pueden esconder: son las que piden el «sí» y avisan de fallas.
ELEMENTOS = {
    "encargos": "las tarjetas de hilos e investigaciones (abajo a la derecha)",
    "reloj": "el reloj y el gasto de voz (arriba a la derecha)",
    "gasto": "solo el gasto de voz de hoy (bajo el reloj)",
    "estado": "el indicador «Te escucho / Pensando» (arriba a la izquierda)",
    "nombre": "el letrero «EL PROFETA» (arriba al centro)",
    "subtitulos": "los subtítulos de lo que dices",
    "oido": "la línea de lo que te entendió (abajo)",
    "polvo": "el polvo flotante del fondo",
    "profeta": "tu figura",
}
TODO = ["encargos", "reloj", "estado", "nombre", "subtitulos", "oido", "polvo"]   # «todo» deja solo al Profeta
SINONIMOS = {
    "tarjetas": "encargos", "hilos": "encargos", "panel": "encargos", "investigaciones": "encargos", "pendientes": "encargos",
    "hora": "reloj", "esquina": "reloj", "dinero": "gasto", "costo": "gasto", "indicador": "estado", "titulo": "nombre",
    "letrero": "nombre", "subtitulo": "subtitulos", "lo que entendio": "oido", "transcripcion": "oido", "fondo": "polvo",
    "particulas": "polvo", "figura": "profeta", "cara": "profeta",
}
APPS = {
    "com.google.android.youtube.tv": "YouTube", "com.google.android.youtube.tvkids": "YouTube Kids",
    "com.netflix.ninja": "Netflix", "com.disney.disneyplus": "Disney+", "com.amazon.amazonvideo.livingroom": "Prime Video",
    "com.hbo.hbonow": "Max", "com.wbd.stream": "Max", "com.spotify.tv.android": "Spotify", "com.plexapp.android": "Plex",
    "com.puente.tv": "Puente TV", "com.puente.obra": "La obra",
}
ESTADOS_MEDIA = {"3": "reproduciendo", "2": "en pausa", "1": "detenido", "6": "cargando", "0": "sin nada"}


def _sin_acentos(t):
    return "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn").strip(" .«»\"'")


def nombres(valor):
    """«el reloj y las tarjetas» → ['reloj', 'encargos']; «todo» → TODO. Lo que no se reconoce va aparte."""
    buenos, raros = [], []
    for x in valor.replace(" y ", ",").replace(";", ",").replace("|", ",").split(","):
        x = _sin_acentos(x)
        for art in ("el ", "la ", "los ", "las ", "lo ", "tu ", "mi "):
            if x.startswith(art) and x not in SINONIMOS:
                x = x[len(art):]
        if not x:
            continue
        if x in ("todo", "todos", "todo lo demas", "lo demas", "interfaz"):
            buenos += TODO
        elif x in ELEMENTOS or x in ("pizarra", "video"):
            buenos.append(x)
        elif x in SINONIMOS:
            buenos.append(SINONIMOS[x])
        elif x.rstrip("s") in ELEMENTOS:
            buenos.append(x.rstrip("s"))
        else:
            raros.append(x)
    return list(dict.fromkeys(buenos)), raros


def _adb():
    for r in (shutil.which("adb"), os.path.expandvars(r"%LOCALAPPDATA%\Android\Sdk\platform-tools\adb.exe")):
        if r and os.path.exists(r):
            return r
    return None


def captura_adb(ip=None):
    """PNG de lo que se ve en la tele, solo si ADB ya está conectado a ella (no intenta conectar: el puerto cambia)."""
    adb = _adb()
    if not adb:
        return None
    sin_ventana = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    try:
        r = subprocess.run([adb, "devices"], capture_output=True, text=True, timeout=6, creationflags=sin_ventana)
        disp = [ln.split()[0] for ln in r.stdout.splitlines()[1:] if ln.strip().endswith("device")]
        if ip:
            disp = [d for d in disp if d.startswith(ip)] or disp
        if not disp:
            return None
        r = subprocess.run([adb, "-s", disp[0], "exec-out", "screencap", "-p"], capture_output=True, timeout=12,
                           creationflags=sin_ventana)
        return r.stdout if r.stdout[:8] == b"\x89PNG\r\n\x1a\n" else None
    except (OSError, subprocess.SubprocessError):
        return None


def a_jpg(datos=None, ruta=None, lado=1024):
    """Imagen (bytes o ruta) → bloque de imagen para Claude (jpg ≤ 1024 px, para no gastar de más)."""
    try:
        from PIL import Image
        im = Image.open(io.BytesIO(datos) if datos else ruta).convert("RGB")
        im.thumbnail((lado, lado))
        b = io.BytesIO()
        im.save(b, "JPEG", quality=80)
        return {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg",
                                            "data": base64.b64encode(b.getvalue()).decode("ascii")}}
    except Exception:
        return None


class Vista:
    def _init_vista(self):
        self.inventarios = {}               # id de petición → future con el inventario de la pantalla
        self._n_inv = 0
        try:
            with open(INTERFAZ, encoding="utf-8") as f:
                guardado = json.load(f)
            self.ocultos = [x for x in guardado.get("ocultos", []) if x in ELEMENTOS]
            self.tarjetas_chicas = bool(guardado.get("tarjetas_chicas"))
        except (OSError, ValueError):
            self.ocultos = []
            self.tarjetas_chicas = False

    def _guardar_ocultos(self):
        os.makedirs(os.path.dirname(INTERFAZ), exist_ok=True)
        with open(INTERFAZ, "w", encoding="utf-8") as f:
            json.dump({"ocultos": self.ocultos, "tarjetas_chicas": self.tarjetas_chicas}, f, ensure_ascii=False)

    async def mandar_ocultos(self, solo=None):
        await self.enviar({"t": "ocultos", "v": self.ocultos, "chicas": self.tarjetas_chicas},
                          rol=None if solo else "pantalla", solo=solo)

    # ------------------------------------------------------------------ esconder / reaparecer
    async def etiqueta_vista(self, tipo, valor):
        valor = valor.strip()
        if tipo == "MIRAR_TELE":
            asyncio.ensure_future(self.mirar_tele(valor))
            return
        if tipo == "TARJETAS":
            v = _sin_acentos(valor)
            self.tarjetas_chicas = not any(p in v for p in ("grande", "normal", "complet", "agrand", "maxim"))
            self._guardar_ocultos()
            await self.mandar_ocultos()
            self._aviso(f"interfaz: tarjetas {'chicas' if self.tarjetas_chicas else 'grandes'}")
            return
        if tipo == "REAPARECER" and (not valor or _sin_acentos(valor) in ("todo", "todos")):
            quiere, raros = [], []
            self.ocultos = []
        else:
            quiere, raros = nombres(valor)
            if tipo == "OCULTAR":
                if "pizarra" in quiere:
                    await self.enviar({"t": "pizarra_cerrar"})
                if "video" in quiere:
                    self.video_puesto = None
                    await self.enviar({"t": "video_cerrar"})
                self.ocultos = list(dict.fromkeys(self.ocultos + [x for x in quiere if x in ELEMENTOS]))
            else:
                self.ocultos = [x for x in self.ocultos if x not in quiere]
        self._guardar_ocultos()
        await self.mandar_ocultos()
        self._aviso(f"interfaz: escondidos = {', '.join(self.ocultos) or 'nada'}")
        if raros:
            self.pendientes.append(dict(tipo="sistema", texto=(
                f"[SISTEMA] No sé qué parte de tu pantalla es «{', '.join(raros)}». Las que puedes esconder: "
                f"{', '.join(ELEMENTOS)}, además de la pizarra y el video. Pregúntale a Edson cuál, en una frase.")))

    def contexto_vista(self):
        t = ("escondiste de tu pantalla: " + ", ".join(self.ocultos)) if self.ocultos else ""
        if self.tarjetas_chicas:
            t += ("; " if t else "") + "tarjetas de hilos minimizadas en la esquina (<<TARJETAS: grandes>> para agrandarlas)"
        return t

    # ------------------------------------------------------------------ mirar la tele
    async def inventario(self, espera=2.5):
        """Le pide a su pantalla en la tele la lista de lo que se ve; None si no contesta."""
        if self.reproductor is None:
            return None
        self._n_inv += 1
        n = self._n_inv
        fut = self.loop.create_future()
        self.inventarios[n] = fut
        await self.enviar({"t": "inventario?", "id": n}, solo=self.reproductor)
        try:
            return await asyncio.wait_for(fut, espera)
        except asyncio.TimeoutError:
            return None
        finally:
            self.inventarios.pop(n, None)

    def llego_inventario(self, d):
        fut = self.inventarios.get(d.get("id"))
        if fut and not fut.done():
            fut.set_result(d.get("v") or {})

    def _estado_tele(self):
        try:
            import tele
            t = tele.tele(obligatoria=False)
            if not t:
                return None, None
            return t[0], tele._estado_en(t[0])
        except (Exception, SystemExit):
            return None, None

    async def mirar_tele(self, que=""):
        ip, st = await self.loop.run_in_executor(None, self._estado_tele)
        png = await self.loop.run_in_executor(None, captura_adb, ip)
        inv = await self.inventario() if self.pantalla_visible else None
        lineas, imagenes = [], []
        if png:
            b = await self.loop.run_in_executor(None, lambda: a_jpg(datos=png))
            if b:
                imagenes.append(b)
                lineas.append("Imagen 1: captura REAL de la tele en este momento.")
        if st:
            ses = []
            for s in (st.get("diag") or {}).get("sesiones") or []:
                pkg, _, est = str(s).partition(":")
                ses.append(f"{APPS.get(pkg, pkg)} ({ESTADOS_MEDIA.get(est, est or '?')})")
            if ses:
                lineas.append("Apps con audio o video en la tele: " + ", ".join(ses) + ".")
            if not st.get("pantalla", True):
                lineas.append("La pantalla de la tele está APAGADA o en reposo.")
        if inv:
            lineas.append("TU pantalla está al frente en la tele. Lo que se ve en ella:")
            lineas += [f"- {x}" for x in inv.get("lineas", [])][:40]
            for url in (inv.get("imagenes") or [])[:4]:          # fotos de la galería que estás enseñando
                tk = url.split("/m/", 1)[-1].split("/", 1)[0] if "/m/" in url else ""
                ruta = self.medios.get(tk)
                if ruta and len(imagenes) < 5:
                    b = await self.loop.run_in_executor(None, lambda r=ruta: a_jpg(ruta=r, lado=768))
                    if b:
                        imagenes.append(b)
                        lineas.append(f"Imagen {len(imagenes)}: foto de la galería «{os.path.basename(ruta)}».")
            seg = inv.get("video_seg")
            if self.video_puesto and seg is not None and not png:
                c = await self.loop.run_in_executor(None, lambda: acciones.cuadro(self.video_puesto, max(0, int(seg))))
                b = await self.loop.run_in_executor(None, lambda: a_jpg(ruta=c)) if c else None
                if b:
                    imagenes.append(b)
                    lineas.append(f"Imagen {len(imagenes)}: el cuadro del video que está sonando, en el segundo {int(seg)}.")
        elif self.reproductor is None:
            lineas.append("Tu pantalla no está abierta en la tele.")
        else:
            lineas.append("Edson está en OTRA app de la tele (tu pantalla está tapada).")
        if not png:
            lineas.append("No tienes captura real de la tele (la depuración ADB no está conectada): solo sabes lo de "
                          "arriba. Si Edson habla de algo de otra app que no puedes ver, pídele que te lo diga.")
        self._aviso(f"miré la tele: {'captura ADB' if png else 'sin captura'}, {len(imagenes)} imágenes, "
                    f"{'con' if inv else 'sin'} inventario")
        texto = (f"[LO QUE SE VE EN LA TELE]{' (buscabas: ' + que + ')' if que else ''}\n" + "\n".join(lineas) +
                 "\nContesta a lo que Edson preguntó usando esto, en 1 a 3 frases. No describas todo, solo lo que importa.")
        self.pendientes.append(dict(tipo="resultado", texto=texto, imagenes=imagenes))
