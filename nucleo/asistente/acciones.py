"""Acciones del Profeta en la tele (2-dic-2026, pedido de Edson: «que sea un puente a Claude Code, que me muestre imágenes
o videos, el avance de un video con opciones, que sea proactivo»). Mezcla (mixin) de la clase Asistente de servidor.py.

Etiquetas de la corteza que se atienden aquí:
  <<AVANCE: video>>         avance de un video de la Fábrica: estado + galería (hojas, previews, miniatura) + opciones
  <<VER: video o ruta>>     pone el MASTER (o el video que diga) a pantalla completa en la pantalla del Profeta
  <<YOUTUBE: id|url|búsqueda>>  lo abre en la app de YouTube de la tele (al terminar de hablar)
  <<FOTOS: ruta; ruta…>>    enseña imágenes de cualquier proyecto conocido (las rutas las da el investigador)
  <<NO_MOLESTAR: minutos>>  sin avisos por ese rato (0 = quitar); la tele también pasa a «no molestar»
  <<CERRAR_VIDEO>>          quita el video de la pantalla
  <<MOVER_VIDEO: +30 | -60 | a 150>>  adelanta o atrasa el video puesto (segundos con signo) o lo lleva a un segundo
                            exacto («a 150»); sigue reproduciéndose. 2-dic: «adelanta 30 segundos», «regrésale un minuto»
Avisos: POST /api/aviso {titulo, mensaje, nivel, imagen} (lo usa `fab.py avisar` cuando el Profeta está prendido): si su
pantalla está al frente lo dice él; si no, sale el MINI PROFETA en la esquina de la tele, con su voz, pausando lo que veas.
"""
import asyncio
import base64
import datetime as dt
import glob
import json
import os
import re
import secrets
import subprocess
import time

from aiohttp import web

import obras
import voz

AQUI = os.path.dirname(os.path.abspath(__file__))
NUCLEO = os.path.dirname(AQUI)
CACHE_MEDIOS = os.path.join(NUCLEO, "datos", "asistente", "_medios")
os.makedirs(CACHE_MEDIOS, exist_ok=True)
NIVELES = ("info", "importante", "urgente")


def _ffmpeg():
    return r"C:\ffmpeg\bin\ffmpeg.exe" if os.path.exists(r"C:\ffmpeg\bin\ffmpeg.exe") else "ffmpeg"


def cuadro(video, seg=8):
    """Un cuadro del video (jpg 960 px) para enseñarlo en la galería o en el aviso."""
    dst = os.path.join(CACHE_MEDIOS, f"{abs(hash((video, os.path.getmtime(video)))) % 10**10}.jpg")
    if not os.path.exists(dst):
        subprocess.run([_ffmpeg(), "-y", "-loglevel", "error", "-ss", str(seg), "-i", video, "-frames:v", "1",
                        "-vf", "scale=960:-2", dst], capture_output=True, timeout=60,
                       creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    return dst if os.path.exists(dst) else None


class Acciones:
    # ------------------------------------------------------------------ estado propio
    def _init_acciones(self):
        self.medios = {}                    # token -> ruta (solo lo que el Profeta decidió enseñar)
        self.no_molestar_hasta = 0
        self.abrir_al_terminar = None       # url de YouTube por abrir cuando termine de hablar
        self.masters = None                 # {ruta: mtime} para avisar de renders nuevos
        self.video_puesto = None

    # ------------------------------------------------------------------ medios servidos a la tele
    def medio(self, ruta):
        """Ruta local → URL que la tele puede pedir (/m/<token>/<nombre>). None si no está permitida."""
        if not ruta or not obras.permitido(ruta):
            return None
        for tk, r in self.medios.items():
            if r == ruta:
                break
        else:
            tk = secrets.token_urlsafe(9)
            self.medios[tk] = ruta
            if len(self.medios) > 400:
                self.medios.pop(next(iter(self.medios)))
        return f"/m/{tk}/{os.path.basename(ruta)}"

    async def servir_medio(self, request):
        ruta = self.medios.get(request.match_info["tk"])
        if not ruta or not os.path.isfile(ruta):
            raise web.HTTPNotFound()
        return web.FileResponse(ruta, headers={"Cache-Control": "max-age=3600"})

    def _galeria(self, titulo, fotos, sub="", opciones=None, nota="", grande=True):
        ims = []
        for f in fotos:
            ruta, texto = (f if isinstance(f, (list, tuple)) else (f, ""))
            es_video = ruta.lower().endswith(obras.VID)
            if es_video:
                c = cuadro(ruta)
                url = self.medio(c) if c else None
            else:
                url = self.medio(ruta)
            if url:
                ims.append(dict(url=url, texto=texto or os.path.splitext(os.path.basename(ruta))[0].replace("_", " "),
                                video=es_video))
        return dict(tipo="galeria", titulo=titulo, subtitulo=sub, imagenes=ims[:6], opciones=opciones or [], nota=nota,
                    grande=grande and len(ims) > 1, segundos=240)

    # ------------------------------------------------------------------ etiquetas nuevas
    async def etiqueta_accion(self, tipo, valor):
        valor = valor.strip()
        if tipo == "AVANCE":
            await self.avance(valor)
        elif tipo == "VER":
            await self.ver(valor)
        elif tipo == "YOUTUBE":
            await self.youtube(valor)
        elif tipo == "FOTOS":
            rutas = [x.strip().strip('"') for x in re.split(r"[;\n]", valor) if x.strip()]
            p = self._galeria("", rutas)
            if p["imagenes"]:
                await self.enviar({"t": "pizarra", "p": p})
            else:
                self.pendientes.append(dict(tipo="sistema", texto="[SISTEMA] No pude enseñar esas imágenes (no existen o no "
                                                                   "están en un proyecto conocido). Díselo en una frase."))
        elif tipo == "NO_MOLESTAR":
            await self.no_molestar(valor)
        elif tipo == "CERRAR_VIDEO":
            self.video_puesto = None
            await self.enviar({"t": "video_cerrar"})
        elif tipo == "MOVER_VIDEO":
            await self.mover_video(valor)

    async def avance(self, nombre):
        cands = await self.loop.run_in_executor(None, obras.buscar, nombre)
        if not cands:
            self.pendientes.append(dict(tipo="resultado", texto=f"[AVANCE] No encontré ningún video que se llame «{nombre}». "
                                                                 "Pídele a Edson otro nombre, en una frase."))
            return
        if len(cands) > 1 and cands[0][2] - cands[1][2] < 0.25:
            ops = "; ".join(f"{a} = «{t}»" for a, t, _ in cands[:3])
            self.pendientes.append(dict(tipo="resultado", texto=f"[AVANCE] «{nombre}» puede ser varios: {ops}. Pregúntale "
                                                                 "cuál, diciendo los títulos en corto."))
            return
        v = cands[0][0]
        a = await self.loop.run_in_executor(None, obras.avance, v)
        m = a["medios"]
        fotos = []
        if m["miniatura"]:
            fotos.append((m["miniatura"], "miniatura"))
        if m["master"]:
            fotos.append((m["master"], "MASTER"))
        elif m["ligero"]:
            fotos.append((m["ligero"], "avance"))
        fotos += [(f, "") for f in m["fotos"]]
        ops = []
        if m["master"] or m["ligero"]:
            ops.append("ponlo")
        ops += ["continúalo", "enséñame más fotos"] if not m["master"] else ["cómo le fue" if a["yt"] else "súbelo"]
        yt = a["yt"]
        sub = (f"YouTube {yt['id']} · {yt['visibilidad'] or ''}" + (f" · programado {yt['programado'][:10]}" if yt.get("programado") else "")) if yt else ""
        p = await self.loop.run_in_executor(None, lambda: self._galeria(a["titulo"], fotos[:6], sub, ops[:3]))
        await self.enviar({"t": "pizarra", "p": p})
        self.ultimo_video = v
        self.pendientes.append(dict(tipo="resultado", texto=(
            f"[AVANCE DEL VIDEO {v}] Ya está en la tele una galería con {len(p['imagenes'])} imágenes "
            f"(miniatura, cuadro del MASTER si existe y las hojas de revisión más recientes).\n{a['estado']}\n"
            f"MASTER: {'sí' if m['master'] else 'no'} · YouTube: {json.dumps(yt, ensure_ascii=False) if yt else 'no subido'}\n"
            "Cuéntale a Edson en 2 a 4 frases en qué etapa va y qué sigue, y ofrécele 2 o 3 opciones concretas "
            f"(las de la pantalla son: {', '.join(ops[:3])}). Si dice «ponlo», usa <<VER: {v}>>; si dice «continúalo», "
            f"propón el hilo «continúa el video {v}».")))

    async def ver(self, valor):
        ruta = None
        if os.path.isfile(valor.strip('"')):
            ruta = valor.strip('"')
        else:
            v = valor
            cands = await self.loop.run_in_executor(None, obras.buscar, valor)
            if cands:
                v = cands[0][0]
            m = await self.loop.run_in_executor(None, obras.medios_video, v) if cands else {}
            ruta = m.get("master") or m.get("ligero")
            if not ruta:
                a = await self.loop.run_in_executor(None, obras.avance, v) if cands else None
                if a and a.get("yt"):
                    return await self.youtube(a["yt"]["id"])
        url = self.medio(ruta) if ruta else None
        if not url:
            self.pendientes.append(dict(tipo="sistema", texto=f"[SISTEMA] No hay video que poner para «{valor}» (sin MASTER "
                                                               "ni avance). Díselo en una frase."))
            return
        if self.reproductor is None or not self.pantalla_visible:
            await self.traer_pantalla()
        self.video_puesto = ruta
        self.despierto_hasta = 0                 # mientras ve el video el oído espera «Profeta» (el audio del video no lo despierta)
        self._aviso(f"pongo en la tele: {ruta}")
        await asyncio.sleep(1.2)                 # que termine su frase («ahí va»)
        while self.hablando:
            await asyncio.sleep(0.2)
        await self.enviar({"t": "video", "url": url, "titulo": os.path.basename(os.path.dirname(os.path.dirname(ruta)))})

    async def mover_video(self, valor):
        """«+30», «-60», «-1:00», «a 150», «a 2:30» → manda a la pantalla cuánto mover el video del cine."""
        m = re.match(r"^\s*(a|al|en)?\s*([+-]?)\s*(\d+(?::\d{1,2})?)", valor.lower())
        if not m:
            self.pendientes.append(dict(tipo="sistema", texto=f"[SISTEMA] No entendí cuánto mover el video («{valor}»). "
                                                               "Pregúntale a Edson cuánto, en una frase."))
            return
        partes = [int(x) for x in m.group(3).split(":")]
        seg = partes[0] * 60 + partes[1] if len(partes) == 2 else partes[0]
        if not self.video_puesto:
            self.pendientes.append(dict(tipo="sistema", texto="[SISTEMA] No hay ningún video tuyo puesto en la tele: solo "
                                                               "puedo mover los que pongo con <<VER>> (en la app de YouTube "
                                                               "todavía no). Díselo en una frase."))
            return
        msg = {"t": "video_mover"}
        if m.group(1):
            msg["a"] = seg
        else:
            msg["delta"] = -seg if m.group(2) == "-" else seg
        self._aviso(f"muevo el video: {msg}")
        await asyncio.sleep(0.6)                 # que termine su frase («va») antes de que vuelva a sonar el video
        while self.hablando:
            await asyncio.sleep(0.2)
        await self.enviar(msg)

    async def youtube(self, q):
        url, titulo = await self.loop.run_in_executor(None, obras.youtube, q)
        if not url:
            self.pendientes.append(dict(tipo="sistema", texto=f"[SISTEMA] No encontré «{q}» en YouTube. Díselo en una frase."))
            return
        self._aviso(f"YouTube: {url} ({titulo or q})")
        self.abrir_al_terminar = url
        if not self.hablando and not self.corteza.ocupado:
            await self._abrir_pendiente()

    async def _abrir_pendiente(self):
        url, self.abrir_al_terminar = self.abrir_al_terminar, None
        if not url:
            return
        self.despierto_hasta = 0
        self.poner_estado(self.reposo())             # «dormido», o «espera» si Edson dijo «ok»
        try:
            import tele
            r = await self.loop.run_in_executor(None, tele._post_json, "/abrir", {"url": url})
            self._aviso(f"abierto en la tele con {r.get('paquete') or 'el navegador'}")
            self.pantalla_visible = False
        except (Exception, SystemExit) as e:
            self._aviso(f"no pude abrir YouTube en la tele: {e}")
            self.pendientes.append(dict(tipo="sistema", texto="[SISTEMA] La tele no pudo abrir YouTube (quizá falta actualizar "
                                                               "Puente TV). Díselo en una frase."))

    async def no_molestar(self, valor):
        n = re.findall(r"\d+(?:[.,]\d+)?", valor)
        mins = int(float(n[0].replace(",", "."))) if n else 60
        if re.search(r"hora", valor, re.I) and mins < 24:
            mins *= 60
        self.no_molestar_hasta = time.time() + mins * 60 if mins > 0 else 0
        try:
            import tele
            cuerpo = {"modo": "silencio", "minutos": mins} if mins > 0 else {"modo": "normal"}
            await self.loop.run_in_executor(None, tele._post_json, "/modo", cuerpo)
        except (Exception, SystemExit) as e:
            self._aviso(f"no pude poner «no molestar» en la tele: {e}")
        hasta = dt.datetime.fromtimestamp(self.no_molestar_hasta).strftime("%H:%M") if mins > 0 else "-"
        self._aviso(f"no molestar: {mins} min (hasta {hasta})" if mins > 0 else "no molestar: quitado")

    # ------------------------------------------------------------------ avisos (de cualquier sesión de Claude)
    async def api_aviso(self, request):
        try:
            d = json.loads((await request.read()).decode("utf-8", "replace") or "{}")
        except ValueError:
            return web.json_response({"ok": False, "error": "json"}, status=400)
        entrega = await self.avisar(d.get("titulo", ""), d.get("mensaje", "") or d.get("texto", ""),
                                    d.get("nivel", "importante"), d.get("imagen"), d.get("origen", "claude"))
        return web.json_response({"ok": True, "entrega": entrega})

    async def avisar(self, titulo, mensaje, nivel="importante", imagen=None, origen="claude"):
        """Un aviso para Edson. Respeta «no molestar» (salvo urgentes). Devuelve cómo se entregó."""
        nivel = nivel if nivel in NIVELES else "importante"
        texto = ". ".join(x.strip().rstrip(".") for x in (titulo, mensaje) if x and x.strip()) + "."
        _hist = dict(t=dt.datetime.now().isoformat(timespec="seconds"), titulo=titulo, mensaje=mensaje, nivel=nivel, origen=origen)
        self.bandeja = (getattr(self, "bandeja", []) + [_hist])[-30:]
        try:                                  # 9-dic-2026: con el carrusel en pantalla no sale; queda en su cinta
            import carrusel
            if carrusel.activo():
                carrusel.guardar_aviso(titulo, mensaje, nivel, origen)
                self._aviso(f"aviso guardado (carrusel en pantalla): {texto[:90]}")
                return "carrusel"
        except Exception:
            pass
        if time.time() < self.no_molestar_hasta and nivel != "urgente":
            self._aviso(f"aviso guardado (no molestar): {texto[:90]}")
            return "guardado"
        if self.reproductor is not None and self.pantalla_visible:
            # está viendo al Profeta: lo dice él, con la imagen en la pizarra si trae
            if imagen and obras.permitido(imagen):
                await self.enviar({"t": "pizarra", "p": self._galeria(titulo or "Aviso", [imagen], grande=False)})
            self.cola_voz.put_nowait((self.turno_actual, texto, "aviso"))
            self.despierto_hasta = time.time() + 150
            return "profeta"
        try:
            import tele
            mp3 = await self.loop.run_in_executor(None, voz.decir, texto, "aviso")
            cuerpo = dict(titulo=titulo, mensaje=mensaje, estilo="profeta", pausar=True, nivel=nivel, origen="profeta")
            if mp3:
                cuerpo["audio_b64"] = base64.b64encode(mp3).decode("ascii")
            else:
                cuerpo["voz_tv"] = True
            if imagen and os.path.isfile(imagen) and obras.permitido(imagen):
                with open(imagen, "rb") as f:
                    b = f.read()
                if len(b) < 3_000_000:
                    cuerpo["imagen_b64"] = base64.b64encode(b).decode("ascii")
            r = await self.loop.run_in_executor(None, tele._post_json, "/aviso", cuerpo)
            self._aviso(f"mini Profeta en la tele ({r.get('entrega', '?')}): {texto[:80]}")
            return "tele:" + str(r.get("entrega", "completo"))
        except (Exception, SystemExit) as e:
            self._aviso(f"el aviso no llegó a la tele ({e}); lo digo por la PC")
            self.cola_voz.put_nowait((self.turno_actual, texto, "aviso"))
            return "pc"

    # ------------------------------------------------------------------ proactivo: renders nuevos
    async def vigilar_renders(self):
        while True:
            try:
                ahora = await self.loop.run_in_executor(None, self._masters)
                if self.masters is not None:
                    for ruta, (mt, tam) in ahora.items():
                        antes = self.masters.get(ruta)
                        if (antes is None or antes[0] != mt) and time.time() - mt > 60:   # que ffmpeg ya lo haya cerrado
                            await self.render_listo(ruta)
                        elif antes is not None and antes[0] != mt:
                            ahora[ruta] = antes                                           # aún se escribe: otra vuelta
                self.masters = ahora
            except Exception as e:
                self._aviso(f"vigía de renders: {e}")
            await asyncio.sleep(90)

    def _masters(self):
        out = {}
        for p in glob.glob(os.path.join(obras.VIDEOS, "*", "salida", "*_MASTER.mp4")):
            try:
                st = os.stat(p)
                out[p] = (st.st_mtime, st.st_size)
            except OSError:
                pass
        return out

    async def render_listo(self, ruta):
        v = os.path.basename(os.path.dirname(os.path.dirname(ruta)))
        titulo = await self.loop.run_in_executor(None, obras._titulo, v)
        img = await self.loop.run_in_executor(None, cuadro, ruta, 20)
        self._aviso(f"render nuevo: {ruta}")
        if self.reproductor is not None and self.pantalla_visible:
            p = await self.loop.run_in_executor(None, lambda: self._galeria(titulo, [(ruta, "MASTER")], "render terminado",
                                                                            ["ponlo", "luego"], grande=False))
            await self.enviar({"t": "pizarra", "p": p})
            self.ultimo_video = v
            self.pendientes.append(dict(tipo="resultado", texto=(
                f"[RENDER TERMINADO] Se acaba de terminar el MASTER de {v} («{titulo}»). Ya está su cuadro en la tele. "
                f"Díselo a Edson en una o dos frases y pregúntale si lo pone (<<VER: {v}>>).")))
        else:
            await self.avisar("Render terminado", f"Ya está el MASTER de «{titulo}». Dime «Profeta, ponlo» para verlo.",
                              "importante", img, "render")
            self.ultimo_video = v
