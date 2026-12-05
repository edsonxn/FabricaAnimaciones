"""El Profeta en el TELÉFONO (4-dic-2026, pedido de Edson: «una app para mi POCO X7 Pro para hablar en tiempo real con Claude
desde cualquier lado; que conteste Haiku o Sonnet, que encargue lo pesado a un modelo más pensante, que abra sesiones y me dé
informes, y que si tiene que investigar me lo diga y yo pueda seguir hablando con él»).

Es el MISMO Profeta (misma corteza haiku, mismo investigador sonnet, mismos hilos = sesiones de Claude Code): la app del
teléfono (nucleo/asistente/movil) es otro cliente de su WebSocket, con su propio oído y su propia bocina.

  teléfono ──(en casa)── ws://<ip de la PC>:8796/tel/ws ─┐
          └─(fuera)──── wss://<túnel>/profeta/tel/ws ──── la puerta del panel remoto (panel_remoto.py) ─┘─→ este servidor

Protocolo (además de los mensajes que ya reciben las pantallas: estado, audio, dice, oido, callar, pizarra…):
  teléfono → PC  texto  {"t":"hola","rol":"telefono"} · {"t":"texto","texto":…} · {"t":"accion","accion":"callar"} ·
                        {"t":"fin_audio"} (se vació su fila de voz)
                 binario 1 byte de banderas (bit 0 = la dijo MIENTRAS el Profeta hablaba) + PCM 16 bits mono 16 kHz de UNA
                        frase (el teléfono corta las frases con su propio detector de voz y cancelación de eco)
  PC → teléfono  {"t":"eco"} = lo que oyó mientras hablaba era su propia voz (sube otra vez el volumen)

Llave: nucleo/datos/asistente/telefono.json (fuera de git). Se la da al teléfono /tel/parear SOLO a una petición directa de la
red de la casa (nunca por la puerta ni por el túnel). Abre solo /tel/ws y /m/ (imágenes de las pizarras).
"""
import asyncio
import ipaddress
import json
import os
import secrets
import socket
import threading
import time

import numpy as np
from aiohttp import WSMsgType, web

AQUI = os.path.dirname(os.path.abspath(__file__))
NUCLEO = os.path.dirname(AQUI)
RAIZ = os.path.dirname(NUCLEO)
ARCH = os.path.join(NUCLEO, "datos", "asistente", "telefono.json")
REMOTO = os.path.join(RAIZ, "panel_remoto.json")
SR = 16000
MAX_FRASE = SR * 2 * 30                      # 30 s de PCM como máximo por frase
_LLAVE = {"v": None}


def clave():
    """La llave del teléfono (se crea la primera vez). Distinta de la del panel: solo abre al Profeta."""
    if _LLAVE["v"]:
        return _LLAVE["v"]
    try:
        with open(ARCH, encoding="utf-8") as f:
            d = json.load(f)
    except (OSError, ValueError):
        d = {}
    if not d.get("clave"):
        d["clave"] = secrets.token_urlsafe(32)
        d["creada"] = time.strftime("%Y-%m-%d %H:%M")
        os.makedirs(os.path.dirname(ARCH), exist_ok=True)
        with open(ARCH + ".tmp", "w", encoding="utf-8") as f:
            json.dump(d, f)
        os.replace(ARCH + ".tmp", ARCH)
    _LLAVE["v"] = d["clave"]
    return d["clave"]


def _lan_directo(request):
    """¿La petición llegó DIRECTO desde la red de la casa? (no por la puerta/túnel: esas traen X-Forwarded-* o vienen de 127.0.0.1)"""
    if request.headers.get("X-Forwarded-For") or request.headers.get("X-Forwarded-Proto"):
        return False
    try:
        a = ipaddress.ip_address((request.remote or "").split("%")[0])
    except ValueError:
        return False
    return a.is_private and not a.is_loopback


def autorizado(request):
    k = request.headers.get("X-Profeta-Clave") or request.query.get("k", "")
    return bool(k) and secrets.compare_digest(k.encode(), clave().encode())


def _remoto():
    """Solo las direcciones públicas (túnel de hoy y la dirección fija); la clave del panel NUNCA sale de aquí."""
    try:
        with open(REMOTO, encoding="utf-8") as f:
            c = json.load(f)
    except (OSError, ValueError):
        return None, None
    return c.get("url"), (c.get("dominio") or {}).get("url")


class Telefono:
    """Mezcla para Asistente (servidor.py): el teléfono como cliente con oído y bocina propios."""

    def _init_telefono(self):
        self.telefonos = set()
        self.tel_tv = None                   # la pantalla que sonaba antes de que el teléfono tomara la voz
        self.tel_tv_visible = False
        self._tel_modelo = None
        self._tel_lock = threading.Lock()
        self._tel_ultimas = []                 # (instante, origen, palabras) para no atender dos veces la misma frase
        clave()

    def es_tel(self, ws):
        return ws is not None and ws in self.telefonos

    # ------------------------------------------------------------------ quién suena
    def tel_tomar(self, ws):
        """Le hablaron por el teléfono: la voz sale por ahí hasta que le vuelvan a hablar en la sala."""
        if self.reproductor is ws:
            return
        if not self.es_tel(self.reproductor):
            self.tel_tv, self.tel_tv_visible = self.reproductor, self.pantalla_visible
        self.reproductor = ws
        self.pantalla_visible = True                 # los avisos de hilos se dicen en voz (por el teléfono)
        self.trayendo_hasta = 0

    def tel_soltar(self):
        """Le hablaron en la sala (micrófono de la PC): la voz vuelve a la tele."""
        if not self.es_tel(self.reproductor):
            return
        tv = self.tel_tv if self.tel_tv in self.clientes else next(
            (w for w, r in self.clientes.items() if r == "pantalla"), None)
        self.reproductor = tv
        self.pantalla_visible = self.tel_tv_visible if tv is not None else False

    def tel_duplicado(self, texto, origen):
        """En casa con Mic WiFi prendido la misma frase llega por la sala Y por la app: se atiende la primera."""
        ahora = time.time()
        pal = set(self._corto(texto).split())
        self._tel_ultimas = [u for u in self._tel_ultimas if ahora - u[0] < 8]
        for t, o, p in self._tel_ultimas:
            if o != origen and pal and p and len(pal & p) / max(len(pal), len(p)) >= 0.7:
                print(f"[teléfono] repetida por {origen} (ya llegó por {o}): «{texto}»", flush=True)
                return True
        self._tel_ultimas.append((ahora, origen, pal))
        return False

    def tel_despierto(self, ws):
        """Fuera de casa no contesta a cualquier voz: solo si ya platicaban por el teléfono (o lo llama «Profeta» / toca el botón)."""
        return self.reproductor is ws and self.despierto()

    # ------------------------------------------------------------------ oído del teléfono
    def _modelo(self):
        if self.oido and self.oido.modelo is not None:
            return self.oido.modelo
        if self._tel_modelo is None:                 # el Profeta arrancó sin micrófono: carga su propio whisper
            from oido import Oido
            o = Oido(lambda *a: None, al_estado=self._aviso)
            o.cargar_modelo()
            self._tel_modelo = o.modelo
            self._aviso(f"whisper del teléfono: {o.donde}")
        return self._tel_modelo

    def _modelo_cpu(self):
        """Respaldo cuando la GPU está saturada por renders (whisper en GPU tardó 130 s el 4-dic con la GPU al 98 %)."""
        if getattr(self, "_tel_cpu", None) is None:
            from faster_whisper import WhisperModel
            try:
                self._tel_cpu = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=6, local_files_only=True)
            except Exception:
                self._tel_cpu = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=6)
        return self._tel_cpu

    def _transcribir(self, pcm):
        from oido import ALUCINA, VOCAB
        audio = np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768
        cpu = time.time() < getattr(self, "_tel_lento_hasta", 0)
        with self._tel_lock:
            t0 = time.time()
            segs, _ = (self._modelo_cpu() if cpu else self._modelo()).transcribe(
                audio, language="es", beam_size=2, vad_filter=False, condition_on_previous_text=False,
                initial_prompt=VOCAB, without_timestamps=True)
            segs = list(segs)
            if not cpu and time.time() - t0 > 5:
                self._tel_lento_hasta = time.time() + 600
                self._aviso(f"whisper tardó {time.time() - t0:.0f} s (GPU ocupada): el teléfono usa whisper small en la CPU 10 min")
        buenos = [s for s in segs if not (s.no_speech_prob > 0.6 and s.avg_logprob < -0.8)]
        texto = " ".join(s.text.strip() for s in buenos).strip()
        if not texto or ALUCINA.search(texto) or texto.strip(" .,") in VOCAB:
            return ""
        return texto

    async def tel_voz(self, ws, pcm, durante):
        t0 = time.time()
        try:
            texto = await self.loop.run_in_executor(None, self._transcribir, pcm)
        except Exception as e:                       # noqa: BLE001
            self._aviso(f"whisper del teléfono falló: {e}")
            await self.enviar({"t": "eco"}, solo=ws)
            return
        t_wh = time.time() - t0
        if not texto:
            if durante:
                await self.enviar({"t": "eco"}, solo=ws)
            return
        if not durante and not self.tel_despierto(ws) and "profeta" not in texto.lower():
            print(f"[teléfono] dormido, no me llamaron: «{texto}»", flush=True)
            await self.enviar({"t": "oido", "texto": texto, "ignorado": True}, solo=ws)
            return
        if durante:                                  # lo dijo mientras el Profeta hablaba
            if self._es_eco(self._corto(texto)):
                await self.enviar({"t": "eco"}, solo=ws)
                return
            if self.hablando or self.sintetizando:
                self.interrumpido = " ".join(self.dicho)[-300:]
                self._aviso(f"✋ cortado desde el teléfono: «{texto}»")
                await self.callar()
        self.tel_tomar(ws)
        print(f"[teléfono] «{texto}» ({len(pcm) / SR / 2:.1f} s de voz, whisper {t_wh:.2f} s)", flush=True)
        await self.oyo(texto, "telefono", time.time(), t_wh)

    # ------------------------------------------------------------------ web
    async def tel_hola(self, request):
        """Para que el teléfono encuentre la PC en la red de la casa (sin secretos)."""
        return web.json_response({"app": "profeta", "pc": socket.gethostname()})

    async def tel_parear(self, request):
        if not _lan_directo(request):
            return web.json_response({"error": "solo desde el wifi de la casa"}, status=403)
        tunel, fija = _remoto()
        self._aviso(f"📱 teléfono emparejado desde {request.remote}")
        return web.json_response({"clave": clave(), "tunel": tunel, "dominio": fija, "puerto": self.args.puerto})

    async def tel_ws(self, request):
        if not autorizado(request):
            return web.json_response({"error": "sin llave"}, status=401)
        ws = web.WebSocketResponse(heartbeat=20, max_msg_size=MAX_FRASE + 16)
        await ws.prepare(request)
        self.clientes[ws] = "telefono"
        self.telefonos.add(ws)
        via = "fuera de casa" if request.headers.get("X-Forwarded-For") else "en casa"
        self._aviso(f"📱 teléfono conectado ({via})")
        try:
            await self.enviar(self.info(), solo=ws)
            async for m in ws:
                if m.type == WSMsgType.BINARY:
                    if len(m.data) > 1:
                        asyncio.ensure_future(self.tel_voz(ws, m.data[1:], bool(m.data[0] & 1)))
                    continue
                if m.type != WSMsgType.TEXT:
                    continue
                try:
                    d = json.loads(m.data)
                except ValueError:
                    continue
                t = d.get("t")
                if t == "hola":
                    await self.enviar(self.info(), solo=ws)
                elif t == "texto" and d.get("texto", "").strip():
                    self.tel_tomar(ws)
                    await self.oyo(d["texto"].strip(), "telefono", escrito=True)   # escrito → contesta en texto (4-dic)
                elif t == "fin_audio" and ws is self.reproductor:
                    await self.fin_audio()
                elif t == "accion" and d.get("accion") == "hablar":     # botón «hablar»: escucha sin decir «Profeta»
                    self.tel_tomar(ws)
                    self.salir_espera("botón del teléfono")
                    self.despierto_hasta = time.time() + 150
                    self.poner_estado("escuchando")
                elif t == "accion" and d.get("accion") in ("callar", "despertar", "dormir", "confirmar", "cancelar",
                                                           "hilo_detener", "cerrar_pizarra"):
                    if d["accion"] == "callar":
                        self.interrumpido = " ".join(self.dicho)[-300:] if self.hablando else None
                    await self.accion(d["accion"], d)
        finally:
            self.clientes.pop(ws, None)
            sonaba = ws is self.reproductor
            if sonaba:
                self.tel_soltar()                    # la voz vuelve a la tele (o a las bocinas de la PC si no hay)
            self.telefonos.discard(ws)
            self._aviso("📱 teléfono desconectado")
            if sonaba and self.hablando:
                await self.fin_audio()
        return ws

    def rutas_telefono(self, app):
        app.router.add_get("/tel/hola", self.tel_hola)
        app.router.add_get("/tel/parear", self.tel_parear)
        app.router.add_get("/tel/ws", self.tel_ws)
