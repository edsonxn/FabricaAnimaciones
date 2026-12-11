"""EL PROFETA: asistente de voz en tiempo real en la tele (docs/asistente_voz.md).

    python fab.py asistente [--sin-tele] [--mic "WO Mic"] [--modelo haiku] [--investigador sonnet] [--puerto 8796] [--sin-mic]

Oído (WO Mic → whisper local) → CORTEZA (claude haiku siempre abierto, contesta en ~1-2 s) → voz del Profeta (ElevenLabs)
→ la tele (Puente TV abre http://<pc>:8796/). Lo pesado lo hace el INVESTIGADOR (claude sonnet, solo lectura) y su gráfica
sale en la pizarra de la tele. Habla POR TURNOS: mientras el Profeta habla, el oído solo queda de guardia (eco de las
bocinas) y si Edson dice «Profeta» (o «basta», «alto», «cállate») se calla al momento y lo escucha.
Control desde el celular o la PC: http://<pc>:8796/control (escribir en vez de hablar, ✋ callarlo, dormir, gasto).
"""
import argparse
import asyncio
import base64
import collections
import datetime as dt
import json
import os
import random
import socket
import sys
import threading
import time

from aiohttp import web, WSMsgType

AQUI = os.path.dirname(os.path.abspath(__file__))
NUCLEO = os.path.dirname(AQUI)
RAIZ = os.path.dirname(NUCLEO)
sys.path.insert(0, AQUI)
sys.path.insert(0, NUCLEO)
import datos   # noqa: E402
import voz     # noqa: E402
from cerebro import Corteza, Investigador   # noqa: E402
from hilos import Hilos   # noqa: E402
from acciones import Acciones   # noqa: E402
from vista import Vista   # noqa: E402
from telefono import Telefono   # noqa: E402  (4-dic-2026: la app del teléfono)
import obras   # noqa: E402
import re   # noqa: E402
import unicodedata   # noqa: E402

CONFIRMA_S = 150            # cuánto espera un hilo propuesto el «sí» de Edson


def _normal(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = re.sub(r"[^a-z0-9ñ ]+", " ", t)
    return re.sub(r"^(oye |pues |ok |okay |bueno )?(profeta )?", "", " ".join(t.split()))


def _normal_total(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return " ".join(re.sub(r"[^a-z0-9ñ ]+", " ", t).split())


SI = re.compile(r"^(si|sip|simon|dale|arrancalo|arranca|arrancale|hazlo|adelante|va|orale|ok|okay|claro|sale|andale|"
                r"correcto|eso|mandalo|mandaselo|detenlo|confirmo|de acuerdo|por favor|afirmativo|asi es)\b")
NO = re.compile(r"^(no|nel|nop|cancela|cancelalo|espera|mejor no|olvidalo|alto|para|ninguno)\b")
# 2-dic: whisper oyó «arráncalo» como «te arrancarlo» → en frases MUY cortas basta con que aparezca la raíz del sí
SI_RAIZ = re.compile(r"\b(si|dale|arranc\w*|hazlo|adelante|confirm\w*|mandal\w*|mandas\w*|detenl\w*|orale|sale|claro|ok)\b")


def es_si(corto):
    pal = corto.split()
    if not pal or " pero" in f" {corto}" or " cambia" in f" {corto}" or "no" in pal:
        return False
    return (len(pal) <= 8 and bool(SI.match(corto))) or (len(pal) <= 4 and bool(SI_RAIZ.search(corto)))

CONVERS = os.path.join(NUCLEO, "datos", "asistente", "conversaciones")
os.makedirs(CONVERS, exist_ok=True)
_SONAR_PC = threading.Lock()   # bocinas de la PC: una frase a la vez
DESPIERTO_S = 150            # tras la última plática sigue escuchando sin que digas «Profeta»
RELLENOS = ["Veamos.", "A ver.", "Mmm, déjame ver.", "Un momento, mortal.", "Dame un instante."]
PALABRA = ("profeta", "profe ta", "profetas")
# Corte por voz mientras habla (2-dic, decisión de Edson: «Profeta» lo calla y se pone a escuchar)
CORTE = re.compile(r"\b(profeta|profetas|profe ta)\b")
# «adiós Profeta» (2-dic, Edson): se despide, se duerme y CIERRA su pantalla en la tele; «Profeta» la vuelve a abrir
ADIOS = re.compile(r"^(adios|bye|hasta luego|hasta manana|nos vemos|buenas noches|chao|chau|ciao|vete a dormir|a dormir)")
CORTE_SOLO = re.compile(r"^(basta|alto|callate|calla|silencio|ya basta)$")   # solas, sin «Profeta» delante
# 2-dic (Edson): «ok» o «te espero» = MODO ESPERA: deja de atender la sala (ni el «despierto 150 s» ni los avisos lo
# reabren) hasta que lo llamen con «Profeta». No corta nada: lo que ya decía o pensaba, hilos y encargos siguen.
ESPERA = re.compile(r"^(?:(?:ok|okay|okey|okei|oki|va|vale|sale|esta bien|gracias|profeta)\s*)*"
                    r"(?:ok|okay|okey|okei|oki|te espero|aqui te espero|yo te espero|ahorita te espero)"
                    r"(?:\s*(?:profeta|gracias|entonces|ahorita|aqui))*$")


def _log_conv(**d):
    d["t"] = dt.datetime.now().isoformat(timespec="seconds")
    with open(os.path.join(CONVERS, dt.date.today().isoformat() + ".jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")


class Asistente(Acciones, Vista, Telefono):
    def __init__(self, args):
        self.args = args
        self.loop = None
        self.clientes = {}                  # ws -> rol
        self.reproductor = None             # el ws de la pantalla que suena (la última que se conectó)
        self.estado = "arrancando"
        self.despierto_hasta = time.time() + DESPIERTO_S
        self.hablando = False
        self.hablando_limite = 0
        self.fin_habla = 0
        self.dicho = collections.deque(maxlen=4)   # lo último que mandó a sonar (para no cortarse con su propio eco)
        self.interrumpido = None                  # lo que decía cuando Edson lo cortó (se le cuenta a la corteza)
        self.turno_actual = 0
        self.turnos_cancelados = set()
        self.primera_frase = {}             # turno -> bool
        self.pendientes = []                # textos por mandar a la corteza (en orden)
        self.resumen = ""
        self.resumen_enviado = None
        self.listas = {}
        self.dormir_al_terminar = False
        self.en_espera = False              # «ok» / «te espero»: no atiende la sala hasta oír «Profeta»
        self.cerrar_al_terminar = False     # «adiós Profeta»: tras despedirse cierra su pantalla en la tele
        self.avisos = []
        self.mic_info = "sin micrófono"
        self.oido = None
        self.cola_voz = None
        self.sintetizando = False
        self.seq = 0
        self.corteza = Corteza(args.modelo, al_evento=self._evento_corteza, al_estado=self._aviso)
        self.invest = Investigador(args.investigador, al_terminar=self._fin_encargo, al_estado=self._aviso)
        self.hilos = Hilos(al_terminar=self._fin_hilo, al_estado=self._aviso, maximo=args.hilos, al_sesion=self._al_sesion)
        self.hilos_enviado = None
        self.por_confirmar = None           # hilo / mensaje / detener propuesto por la corteza, esperando el «sí»
        self.pantalla_visible = False       # la página del Profeta está al frente en la tele
        self.trayendo_hasta = 0             # se está volviendo a abrir la pantalla en la tele
        self.ultimo_video = None            # el último video de la Fábrica que enseñó (para «ponlo», «continúalo»)
        self.modo_texto = False             # 4-dic: lo último de Edson fue ESCRITO → se contesta en texto, sin ElevenLabs
        self._init_acciones()
        self._init_vista()
        self._init_telefono()

    # ================================================================== utilidades
    def _aviso(self, texto):
        print(f"[{dt.datetime.now():%H:%M:%S}] {texto}", flush=True)
        self.avisos = (self.avisos + [texto])[-6:]
        if self.loop:
            self.loop.call_soon_threadsafe(lambda: asyncio.ensure_future(self.enviar({"t": "log", "texto": texto}, "control")))

    async def enviar(self, msg, rol=None, solo=None):
        txt = json.dumps(msg, ensure_ascii=False, default=str)
        for ws, r in list(self.clientes.items()):
            if solo is not None and ws is not solo:
                continue
            if rol and r != rol:
                continue
            try:
                await ws.send_str(txt)
            except Exception:
                self.clientes.pop(ws, None)

    def despierto(self):
        return not self.en_espera and time.time() < self.despierto_hasta

    def reposo(self):
        """El estado al quedarse callado: en espera, escuchando (despierto) o dormido."""
        return "espera" if self.en_espera else "escuchando" if self.despierto() else "dormido"

    async def entrar_espera(self, texto):
        """«ok» / «te espero»: deja de atender la sala. No cancela lo que esté diciendo, pensando ni trabajando."""
        self.en_espera = True
        self.despierto_hasta = 0
        _log_conv(quien="edson", texto=texto, origen="espera")
        self._aviso(f"⏸ en espera («{texto}»): solo «Profeta» me vuelve a abrir el oído")
        await self.enviar({"t": "oido", "texto": texto})
        if not self.hablando and not self.corteza.ocupado and not self.pendientes:
            self.cola_voz.put_nowait((-1, "Te espero.", "relleno"))   # en caché tras la 1.ª vez
            self.poner_estado("espera")
        await self.enviar(self.info())

    def salir_espera(self, como):
        if self.en_espera:
            self.en_espera = False
            self._aviso(f"▶ fuera de espera ({como})")

    def info(self):
        g = voz.gasto()
        return {"t": "estado", "estado": self.estado, "despierto": self.despierto(), "espera": self.en_espera,
                "mic": self.mic_info,
                "mic_encendido": bool(self.oido and self.oido.encendido),
                "whisper": getattr(self.oido, "donde", "") if self.oido else "",
                "encargos": [dict(n=n, encargo=a["encargo"][:90], seg=int(time.time() - a["desde"]))
                             for n, a in self.invest.activos.items()],
                "gasto": g, "pantalla": self.reproductor is not None, "modelo": self.args.modelo,
                "corteza_auth": not self.corteza.error_auth,
                "hilos": self.hilos.para_pantalla(),
                "confirmar": ({k: v for k, v in self.por_confirmar.items() if k != "t"}
                              if self.por_confirmar and time.time() - self.por_confirmar["t"] < CONFIRMA_S else None)}

    def poner_estado(self, e):
        if e != self.estado:
            self.estado = e
            asyncio.ensure_future(self.enviar(self.info()))

    # ================================================================== oído
    def _al_oir(self, texto, dur, t_fin, t_whisper, guardia=False):
        if guardia:
            self.loop.call_soon_threadsafe(lambda: asyncio.ensure_future(
                self.guardia(texto, t_whisper, parcial=guardia == "parcial")))
            return
        self.loop.call_soon_threadsafe(lambda: asyncio.ensure_future(self.oyo(texto, "voz", t_fin, t_whisper)))

    @staticmethod
    def _corto(texto):
        return _normal_total(texto)

    def _es_eco(self, corto):
        """¿La frase oída es el propio Profeta saliendo por la tele? Si casi todas sus palabras están en lo que acaba de decir."""
        palabras = corto.split()
        dicho = set(" ".join(_normal_total(t) for t in self.dicho).split())
        return len(palabras) >= 2 and sum(w in dicho for w in palabras) / len(palabras) >= 0.75

    async def guardia(self, texto, t_whisper, parcial=False):
        """Frase oída MIENTRAS el Profeta habla: solo sirve para callarlo. `parcial` = lo que lleva dicho Edson (aún habla):
        si ya dijo «Profeta», se calla YA y la frase entera le llega después como frase normal."""
        corto = _normal_total(texto)
        m = CORTE.search(corto)
        if not (m or CORTE_SOLO.match(corto)) or self._es_eco(corto):
            if not parcial:
                await self.enviar({"t": "oido", "texto": texto, "ignorado": True}, "control")
            return
        if not self.hablando and not self.sintetizando and self.cola_voz_sync.empty():
            return                                  # ya se había callado (otro parcial llegó primero)
        if self.oido:
            self.oido.sordo = False                 # a escuchar YA: lo que siga diciendo Edson no se pierde
        if m:
            self.salir_espera("lo cortaron con «Profeta»")
        if parcial:
            self._aviso(f"✋ cortado por voz (al vuelo, {t_whisper:.2f} s): «{texto}»")
            self.interrumpido = " ".join(self.dicho)[-300:]
            await self.callar()
            self.despierto_hasta = time.time() + DESPIERTO_S
            self.poner_estado("escuchando")
            return
        resto = corto[m.end():].strip() if m else ""
        resto = re.sub(r"^(basta|alto|callate|calla|silencio|espera|para|ya)( ya)?\b ?", "", resto).strip()
        _log_conv(quien="edson", texto=texto, origen="corte", whisper_s=round(t_whisper, 2))
        self._aviso(f"✋ cortado por voz: «{texto}»")
        if self.hablando:
            self.interrumpido = " ".join(self.dicho)[-300:]
            await self.callar()
        self.despierto_hasta = time.time() + DESPIERTO_S
        await self.enviar({"t": "oido", "texto": texto})
        if len(resto.split()) >= 2:                 # «Profeta, mejor dime…»: lo que sigue es su pregunta
            await self.oyo(resto, "corte")
        else:
            self.poner_estado("escuchando")

    def _al_nivel(self, nivel, hablando):
        if self.loop:
            self.loop.call_soon_threadsafe(lambda: asyncio.ensure_future(
                self.enviar({"t": "nivel", "v": round(nivel, 3), "voz": hablando})))

    async def oyo(self, texto, origen, t_fin=None, t_whisper=0, escrito=False):
        escrito = escrito or origen == "escrito"
        if origen in ("voz", "telefono") and self.tel_duplicado(texto, origen):
            return
        if origen == "voz":
            self.tel_soltar()                     # le hablan en la sala: la voz vuelve a la tele
        bajo = texto.lower()
        nombrado = any(p in bajo for p in PALABRA)
        if origen == "voz" and not self.despierto() and not nombrado:
            await self.enviar({"t": "oido", "texto": texto, "ignorado": True, "espera": self.en_espera}, "control")
            return
        corto_total = _normal_total(texto)
        pc = self.por_confirmar
        hay_pc = pc and time.time() - pc["t"] < CONFIRMA_S
        # «ok» / «te espero» (no si «ok» contesta a algo propuesto: ahí sigue valiendo como «sí»)
        if (len(corto_total.split()) <= 6 and ESPERA.match(corto_total)
                and not (hay_pc and "espero" not in corto_total)):
            await self.entrar_espera(texto)
            return
        if nombrado or origen != "voz":
            self.salir_espera("me llamaron" if nombrado else "me escribieron")
        if nombrado and origen == "voz":
            if self.video_puesto:
                await self.enviar({"t": "video_pausa"})     # le hablan con el video puesto: se pausa para oírlo
            await self.traer_pantalla()
        self.despierto_hasta = time.time() + DESPIERTO_S
        _log_conv(quien="edson", texto=texto, origen=origen, whisper_s=round(t_whisper, 2), escrito=escrito)
        await self.enviar({"t": "oido", "texto": texto})
        # ¿contesta a un hilo propuesto? El «sí» lo decide el servidor, no la corteza (una orden mal oída no arranca nada)
        self.cerrar_al_terminar = False
        if origen == "voz" and ADIOS.match(_normal_total(texto)) and len(texto.split()) <= 6:
            self.cerrar_al_terminar = True         # la corteza se despide (<<DORMIR>>); al callar, cierra la pantalla
        pc = self.por_confirmar
        if pc and time.time() - pc["t"] < CONFIRMA_S:
            corto = _normal(texto)
            if es_si(corto):
                await self.confirmar(True)
                return
            if len(corto.split()) <= 6 and NO.match(corto):
                await self.confirmar(False)
                return
        self.pendientes.append(dict(texto=texto, tipo="edson", t_fin=t_fin, origen=origen, escrito=escrito))
        self.poner_estado("pensando")

    async def traer_pantalla(self):
        """«Profeta» con la tele en otra app (o con la pantalla cerrada): vuelve a abrir su interfaz en la tele."""
        if self.args.sin_tele or (self.reproductor is not None and self.pantalla_visible):
            return
        if time.time() < self.trayendo_hasta:
            return
        self.trayendo_hasta = time.time() + 8            # la voz espera a que la pantalla cargue (ver sonar)
        self.reproductor = None
        self._aviso("me llamaron con la tele en otra app: abro la pantalla del Profeta")
        asyncio.ensure_future(self._abrir_pantalla(forzar_tele=True))

    # ================================================================== hilos (sesiones de Claude Code)
    async def proponer(self, tipo, valor):
        if tipo == "HILO":
            partes = [x.strip() for x in valor.split("|")]
            titulo, instr = partes[0], " | ".join(partes[1:])
            proy = obras.proyecto(partes[-1]) if len(partes) >= 3 else None
            if proy:
                instr = " | ".join(partes[1:-1])
            if not instr.strip():
                titulo, instr = valor[:48], valor
            if proy == "profeta":
                instr = obras.PROYECTOS["profeta"]["nota"] + "\n\nLO QUE PIDE EDSON: " + instr.strip()
            pc = dict(tipo="hilo", titulo=titulo.strip()[:60], texto=instr.strip(),
                      proyecto=proy if proy and proy not in ("fabrica", "profeta") else None)
        else:
            num, _, resto = valor.partition("|")
            num = re.sub(r"\D", "", num)
            if not num or not self.hilos.hilo(num):
                self._aviso(f"la corteza nombró un hilo que no existe: {valor[:60]}")
                self.pendientes.append(dict(tipo="sistema", texto=f"[SISTEMA] No existe el hilo «{num}». Díselo a Edson."))
                return
            h = self.hilos.hilo(num)
            pc = dict(tipo="mensaje" if tipo == "HILO_MENSAJE" else "detener", n=int(num), titulo=h["titulo"],
                      texto=resto.strip())
        # 2-dic-2026, pedido de Edson: «cuando le pido algo, que lo haga»: nada espera su «sí»; se arranca al momento
        pc["t"] = time.time()
        self.por_confirmar = pc
        _log_conv(quien="profeta", arranca=pc)
        self._aviso(f"arranco sin preguntar: {pc['tipo']} · {pc['titulo']} · {pc.get('texto', '')[:90]}")
        await self.confirmar(True)

    async def confirmar(self, si):
        pc, self.por_confirmar = self.por_confirmar, None
        if not pc:
            return
        _log_conv(quien="edson", confirma=si, de=pc.get("tipo"))
        if not si:
            msg = "[SISTEMA] Edson dijo que no: no se arrancó ni se mandó nada. Confírmaselo en una frase corta."
        elif pc["tipo"] == "hilo":
            self.poner_estado("pensando")
            cwd = obras.PROYECTOS[pc["proyecto"]]["ruta"] if pc.get("proyecto") else None
            h, err = await self.loop.run_in_executor(None, self.hilos.lanzar, pc["titulo"], pc["texto"], cwd)
            msg = (f"[SISTEMA] Arrancó el hilo {h['n']} «{h['titulo']}». Díselo a Edson en una frase; le avisarás cuando "
                   f"termine o pregunte algo." if h else
                   f"[SISTEMA] No se pudo arrancar el hilo: {err}. Díselo a Edson en una frase, sin tecnicismos.")
        elif pc["tipo"] == "mensaje":
            err = await self.loop.run_in_executor(None, self.hilos.mensaje, pc["n"], pc["texto"])
            msg = (f"[SISTEMA] Mensaje entregado al hilo {pc['n']}; ya sigue trabajando. Díselo en una frase." if not err else
                   f"[SISTEMA] Mensaje al hilo {pc['n']}: {err}. Díselo en una frase.")
        else:
            err = await self.loop.run_in_executor(None, self.hilos.detener, pc["n"])
            msg = (f"[SISTEMA] Hilo {pc['n']} detenido. Díselo en una frase." if not err else
                   f"[SISTEMA] No pude detener el hilo {pc['n']}: {err}.")
        self.pendientes.append(dict(tipo="sistema", texto=msg))
        self.poner_estado("pensando")
        await self.enviar(self.info())

    async def mensaje_sesion(self, valor):
        """<<SESION_MENSAJE: sesión | texto>> (4-dic): las palabras de Edson a una sesión que él abrió en la app."""
        destino, _, texto = valor.partition("|")
        if not texto.strip():
            self.pendientes.append(dict(tipo="sistema", texto="[SISTEMA] SESION_MENSAJE sin texto: pregúntale a Edson qué le digo."))
            return
        self._aviso(f"✉ a la sesión «{destino.strip()}»: {texto.strip()[:90]}")
        _log_conv(quien="profeta", sesion_mensaje=destino.strip(), texto_enviado=texto.strip())
        estado, det = await self.loop.run_in_executor(None, self.hilos.mensaje_sesion, destino, texto)
        if estado == "enviado":
            msg = (f"[SISTEMA] Mensaje entregado a la sesión «{det}». Cuando termine su turno te llega lo que contestó. "
                   f"Dile a Edson en una frase que ya se lo pasaste.")
        elif estado == "duda":
            msg = f"[SISTEMA] No mandé nada: varias sesiones encajan ({det}). Pregúntale a Edson a cuál, en una frase."
        else:
            msg = f"[SISTEMA] No se pudo mandar el mensaje ({det}). Díselo a Edson en una frase, sin tecnicismos."
        self._aviso(f"✉ {estado}: {det[:120]}")
        self.pendientes.append(dict(tipo="sistema", texto=msg))
        await self.enviar(self.info())

    def _al_sesion(self, nombre, texto):
        self.loop.call_soon_threadsafe(lambda: self.pendientes.append(dict(tipo="resultado", texto=(
            f"[LA SESIÓN «{nombre}» CONTESTÓ TU MENSAJE] "
            + (f"Su último mensaje: «{texto[-900:]}». Cuéntaselo a Edson en 1 a 3 frases; si pregunta algo, házsela tal cual "
               f"y su respuesta mándala con otro <<SESION_MENSAJE>>." if texto else
               "Terminó su turno sin texto. Dile a Edson que la sesión ya lo procesó.")))))
        self._aviso(f"✉ la sesión «{nombre}» contestó")

    def _fin_hilo(self, h):
        self.loop.call_soon_threadsafe(lambda: asyncio.ensure_future(self.fin_hilo(h)))

    async def fin_hilo(self, h):
        mins = max(1, round(h.get("seg_turno", 0) / 60))
        ultimo = (h.get("resultado") or "(no dejó mensaje)")[-1500:]
        _log_conv(quien="hilo", n=h["n"], estado=h["estado"], pasos=h.get("pasos"), resultado=ultimo)
        self._aviso(f"hilo #{h['n']} terminó su turno ({h['estado']}, {h.get('pasos', 0)} pasos, {mins} min)")
        txt = (f"[HILO {h['n']} TERMINÓ SU TURNO] «{h['titulo']}» · {mins} min · {h.get('pasos', 0)} pasos"
               + (" · la sesión se cerró" if h["estado"] == "cerrado" else "") +
               f"\nSu último mensaje: «{ultimo}»\nCuéntaselo a Edson en 1 a 4 frases; si pregunta algo, házsela.")
        if self.reproductor is None or not self.pantalla_visible:
            # está en otra app: el mini Profeta le avisa en la esquina (la corteza lo sabrá por el bloque HILOS)
            corto = re.split(r"(?<=[.!?])\s+", ultimo.strip())
            msg = " ".join(corto[:2])[:260]
            await self.avisar(f"Hilo {h['n']} terminó: {h['titulo']}", msg, "importante", None, "hilo")
            await self.enviar(self.info())
            return
        self.despierto_hasta = time.time() + DESPIERTO_S
        self.pendientes.append(dict(texto=txt, tipo="resultado"))
        await self.enviar(self.info())

    # ================================================================== corteza
    def _contexto(self):
        txt = ""
        if self.resumen and self.resumen != self.resumen_enviado:
            self.resumen_enviado = self.resumen
            ids = ", ".join(self.listas) or "ninguna"
            txt = f"[CONTEXTO actualizado]\n{self.resumen}\nPizarras listas para <<MOSTRAR: id>>: {ids}\n\n"
        extra = []
        if self.ultimo_video:
            extra.append(f"último video que enseñaste: {self.ultimo_video}")
        if self.video_puesto:
            extra.append(f"en la tele está sonando el video {self.video_puesto} (<<CERRAR_VIDEO>> para quitarlo, <<MOVER_VIDEO>> para adelantarlo o atrasarlo)")
        if self.contexto_vista():
            extra.append(self.contexto_vista())
        if time.time() < self.no_molestar_hasta:
            extra.append(f"no molestar activo hasta las {dt.datetime.fromtimestamp(self.no_molestar_hasta):%H:%M}")
        av = [a for a in getattr(self, "bandeja", [])[-3:]]
        if av:
            extra.append("últimos avisos: " + " | ".join(f"{a['t'][11:16]} {a['titulo']}: {a['mensaje'][:80]}" for a in av))
        ex = " · ".join(extra)
        if ex != getattr(self, "_extra_enviado", None):
            self._extra_enviado = ex
            if ex:
                txt += f"[CONTEXTO · TELE] {ex}\n\n"
        hc = self.hilos.contexto()
        if hc != self.hilos_enviado:
            self.hilos_enviado = hc
            txt += f"[CONTEXTO · HILOS al {dt.datetime.now():%H:%M}]\n{hc}\n\n"
        return txt

    async def bucle_corteza(self):
        while True:
            await asyncio.sleep(0.1)
            if self.corteza.ocupado or not self.pendientes:
                continue
            p = self.pendientes[0]
            # los resultados de encargos esperan a que el Profeta termine de hablar
            if p["tipo"] != "edson" and (self.hablando or time.time() - self.fin_habla < 0.8):
                continue
            self.pendientes.pop(0)
            if p["tipo"] == "edson":
                msg = self._contexto()
                if self.interrumpido:
                    msg += (f"[Edson te interrumpió mientras decías: «…{self.interrumpido}». No lo retomes "
                            f"salvo que te lo pida.]\n")
                    self.interrumpido = None
                # 4-dic: si lo ESCRIBIÓ, la respuesta (y lo que llegue después: encargos, hilos) sale en texto, sin voz,
                # hasta que vuelva a hablar. Lo escrito no gasta ElevenLabs.
                self.modo_texto = bool(p.get("escrito"))
                donde = " (por el teléfono)" if p.get("origen") == "telefono" else ""
                if self.modo_texto:
                    donde += " [ESCRITO: tu respuesta se LEE, no se oye]"
                msg += f"Edson{donde}: {p['texto']}"
            else:
                msg = self._contexto() + p["texto"]
            if p.get("imagenes"):                # <<MIRAR_TELE>>: el mensaje lleva lo que se ve en la tele
                msg = [{"type": "text", "text": msg}] + p["imagenes"]
            try:
                tid = await self.loop.run_in_executor(None, self.corteza.turno, msg)
            except Exception as e:
                self._aviso(f"no pude hablar con la corteza: {e}")
                continue
            self.turno_actual = tid
            self.primera_frase[tid] = False
            if p["tipo"] == "edson":
                asyncio.ensure_future(self._relleno(tid))

    async def _relleno(self, tid):
        """La parte «prefrontal»: si la corteza tarda, un «veamos» del Profeta para que se sienta que escuchó."""
        await asyncio.sleep(1.5)
        if self.modo_texto:
            return
        if not self.primera_frase.get(tid) and not self.hablando and tid == self.turno_actual:
            self.cola_voz.put_nowait((tid, random.choice(RELLENOS), "relleno"))

    def decir(self, tid, texto, origen="charla"):
        """Una frase del Profeta: por voz (ElevenLabs) o, en modo texto, solo escrita (gratis)."""
        if self.modo_texto:
            asyncio.ensure_future(self.decir_texto(texto))
        else:
            self.cola_voz.put_nowait((tid, texto, origen))

    async def decir_texto(self, texto):
        """Modo texto: la frase va escrita a la tele (subtítulo), a /control y al teléfono; no se sintetiza."""
        await self.enviar({"t": "dice", "texto": texto, "escrito": True})
        _log_conv(quien="profeta", texto=texto, escrito=True)

    def _evento_corteza(self, tid, ev):
        self.loop.call_soon_threadsafe(lambda: asyncio.ensure_future(self.evento(tid, ev)))

    async def evento(self, tid, ev):
        if tid in self.turnos_cancelados:
            return
        tipo = ev[0]
        if tipo == "frase":
            self.primera_frase[tid] = True
            self.decir(tid, ev[1], "charla")
        elif tipo == "etiqueta":
            await self.etiqueta(ev[1], ev[2])
        elif tipo == "error":
            if self.corteza.error_auth:
                self.decir(tid, "Mi mente está desconectada. Inicia sesión en Claude desde la terminal y vuelve a llamarme.", "aviso")
                await self.enviar({"t": "alerta", "texto": "Claude no tiene sesión: abre una terminal, corre «claude» y escribe /login"})
        elif tipo == "fin":
            if self.modo_texto and not self.hablando and self.cola_voz.empty():
                await self.fin_audio()            # dormir / cerrar / abrir pendiente, como al terminar de hablar
            elif not self.hablando and self.cola_voz.empty():
                self.poner_estado(self.reposo())

    async def etiqueta(self, tipo, valor):
        if tipo == "MOSTRAR":
            p = self.listas.get(valor.strip())
            if p:
                await self.enviar({"t": "pizarra", "p": p})
                _log_conv(quien="profeta", pizarra=valor)
        elif tipo == "PIZARRA":
            try:
                p = json.loads(valor)
                await self.enviar({"t": "pizarra", "p": p})
                _log_conv(quien="profeta", pizarra=p.get("titulo"))
            except ValueError:
                self._aviso("pizarra con JSON roto: " + valor[:80])
        elif tipo == "ENCARGO":
            n = self.invest.encargar(valor)
            _log_conv(quien="profeta", encargo=valor, n=n)
            self._aviso(f"encargo #{n}: {valor[:100]}")
            await self.enviar(self.info())
        elif tipo == "DORMIR":
            self.dormir_al_terminar = True
            self.cerrar_al_terminar = True
        elif tipo in ("HILO", "HILO_MENSAJE", "HILO_DETENER"):
            await self.proponer(tipo, valor)
        elif tipo == "SESION_MENSAJE":
            asyncio.ensure_future(self.mensaje_sesion(valor))
        elif tipo == "REINICIARME":
            asyncio.ensure_future(self.reiniciarme())
        elif tipo in ("AVANCE", "VER", "YOUTUBE", "FOTOS", "NO_MOLESTAR", "CERRAR_VIDEO", "MOVER_VIDEO"):
            await self.etiqueta_accion(tipo, valor)
        elif tipo in ("OCULTAR", "REAPARECER", "MIRAR_TELE", "TARJETAS"):
            await self.etiqueta_vista(tipo, valor)

    def _fin_encargo(self, n, encargo, res, seg, err):
        self.loop.call_soon_threadsafe(lambda: asyncio.ensure_future(self.fin_encargo(n, encargo, res, seg, err)))

    async def fin_encargo(self, n, encargo, res, seg, err):
        _log_conv(quien="investigador", n=n, segundos=round(seg, 1), error=err, res=res)
        self._aviso(f"encargo #{n} listo en {seg:.0f} s" + (f" (error: {err})" if err else ""))
        if res and isinstance(res.get("pizarra"), dict):
            pz = res["pizarra"]
            if str(pz.get("tipo", "")).lower() in ("galeria", "galería", "fotos"):
                fotos = [(i.get("ruta") or i.get("url") or "", i.get("texto", "")) for i in pz.get("imagenes", [])
                         if isinstance(i, dict)]
                pz = await self.loop.run_in_executor(None, lambda: self._galeria(pz.get("titulo", ""), fotos,
                                                                                 pz.get("subtitulo", ""), pz.get("opciones"),
                                                                                 pz.get("nota", "")))
                if not pz["imagenes"]:
                    res["pizarra"] = None
            if res.get("pizarra"):
                await self.enviar({"t": "pizarra", "p": pz})
        if res:
            txt = (f"[RESULTADO DEL ENCARGO #{n}] (pediste: «{encargo[:160]}»; tardó {seg:.0f} s)\n"
                   f"Lo que encontró el investigador: {res.get('decir', '')}\n"
                   + ("La pizarra ya está en la tele." if res.get("pizarra") else "No trae pizarra."))
        else:
            txt = (f"[RESULTADO DEL ENCARGO #{n}] falló ({err}). Dile a Edson en una frase que no pudiste averiguarlo "
                   f"y por qué, sin tecnicismos.")
        self.despierto_hasta = time.time() + DESPIERTO_S
        self.pendientes.append(dict(texto=txt, tipo="resultado"))
        await self.enviar(self.info())

    # ================================================================== voz
    def trabajador_voz(self):
        """Hilo: frase → mp3 del Profeta → a la pantalla que suena (o a las bocinas de la PC si no hay pantalla)."""
        while True:
            tid, texto, origen = self.cola_voz_sync.get()
            if tid in self.turnos_cancelados:
                continue
            self.sintetizando = True
            try:
                mp3 = voz.decir(texto, origen=origen)
            finally:
                self.sintetizando = False
            if not mp3 or tid in self.turnos_cancelados:
                continue
            self.loop.call_soon_threadsafe(lambda m=mp3, t=texto, i=tid: asyncio.ensure_future(self.sonar(i, t, m)))
            if origen != "relleno":
                _log_conv(quien="profeta", texto=texto)

    async def sonar(self, tid, texto, mp3):
        while self.reproductor is None and time.time() < self.trayendo_hasta:   # la tele está abriendo la pantalla
            await asyncio.sleep(0.2)
        self.seq += 1
        dur = len(mp3) * 8 / 128000
        self.hablando = True
        self.dicho.append(texto)
        if self.oido and not self.es_tel(self.reproductor):   # la voz por el teléfono no se oye en la sala
            self.oido.sordo = True
        self.hablando_limite = max(self.hablando_limite, time.time()) + dur + 4
        self.poner_estado("hablando")
        if self.reproductor is not None:
            await self.enviar({"t": "audio", "id": self.seq, "turno": tid, "texto": texto,
                               "mp3": base64.b64encode(mp3).decode()}, solo=self.reproductor)
            await self.enviar({"t": "dice", "texto": texto}, "control")
            await self.enviar({"t": "dice", "texto": texto}, "pantalla")
            if not self.es_tel(self.reproductor):
                await self.enviar({"t": "dice", "texto": texto}, "telefono")
        else:
            await self.enviar({"t": "dice", "texto": texto})
            await self.loop.run_in_executor(None, self._sonar_local, mp3)
            if self.cola_voz_sync.empty():
                await self.fin_audio()

    def _sonar_local(self, mp3):
        import io
        import sounddevice as sd
        import soundfile as sf
        try:
            x, sr = sf.read(io.BytesIO(mp3), dtype="float32")
            with _SONAR_PC:       # sd.play/sd.wait es global: dos frases a la vez = 0xC0000374 (2-dic-2026), una tras otra
                sd.play(x, sr)
                sd.wait()
        except Exception as e:
            self._aviso(f"no pude sonar en la PC: {e}")

    async def fin_audio(self):
        if not self.cola_voz_sync.empty() or self.sintetizando:
            return
        self.hablando = False
        self.fin_habla = time.time()
        self.hablando_limite = 0
        await asyncio.sleep(0.45)                 # cola del eco de la sala
        if self.hablando:
            return
        if self.oido:
            self.oido.sordo = False
        if self.dormir_al_terminar:
            self.dormir_al_terminar = False
            self.despierto_hasta = 0
        if self.cerrar_al_terminar and not self.pendientes and not self.corteza.ocupado:
            self.cerrar_al_terminar = False
            self.despierto_hasta = 0
            asyncio.ensure_future(self.cerrar_pantalla())
        if self.abrir_al_terminar and not self.corteza.ocupado:
            await self._abrir_pendiente()
            return
        if self.corteza.ocupado or self.pendientes:
            self.poner_estado("pensando")
        else:
            self.poner_estado(self.reposo())

    async def callar(self):
        self.turnos_cancelados.add(self.turno_actual)
        while not self.cola_voz_sync.empty():
            try:
                self.cola_voz_sync.get_nowait()
            except Exception:
                break
        await self.enviar({"t": "callar"})
        try:
            import sounddevice as sd
            sd.stop()
        except Exception:
            pass
        await self.fin_audio()

    async def vigilante(self):
        """Por si la pantalla nunca dice «terminé»: suelta el oído al pasar el tiempo estimado."""
        while True:
            await asyncio.sleep(0.5)
            if self.hablando and self.hablando_limite and time.time() > self.hablando_limite:
                self._aviso("la pantalla no avisó el fin del audio; vuelvo a escuchar")
                self.hablando = False
                await self.fin_audio()
            if self.estado in ("escuchando", "dormido") and not self.hablando and self.estado != self.reposo():
                if self.estado == "escuchando" or self.en_espera:
                    self.poner_estado(self.reposo())

    # ================================================================== resumen vivo
    async def bucle_resumen(self):
        while True:
            try:
                self.resumen = await self.loop.run_in_executor(None, datos.resumen)
                self.listas = await self.loop.run_in_executor(None, datos.pizarras)
            except Exception as e:
                self._aviso(f"resumen falló: {e}")
            await asyncio.sleep(300)

    # ================================================================== web
    async def pagina(self, request, nombre):
        return web.FileResponse(os.path.join(AQUI, nombre), headers={"Cache-Control": "no-store"})

    async def ws(self, request):
        ws = web.WebSocketResponse(heartbeat=20, max_msg_size=0)
        await ws.prepare(request)
        self.clientes[ws] = "control"
        try:
            async for m in ws:
                if m.type != WSMsgType.TEXT:
                    continue
                try:
                    d = json.loads(m.data)
                except ValueError:
                    continue
                t = d.get("t")
                if t == "hola":
                    rol = d.get("rol", "control")
                    self.clientes[ws] = rol
                    if rol == "pantalla" and not d.get("muda"):
                        self.reproductor = ws
                        self.pantalla_visible = True
                        self.trayendo_hasta = 0
                    await self.enviar(self.info(), solo=ws)
                    if rol == "pantalla":
                        await self.mandar_ocultos(solo=ws)
                elif t == "visible":                     # la tele cambió de app (o volvió a la del Profeta)
                    if ws is self.reproductor:
                        self.pantalla_visible = bool(d.get("v"))
                        print(f"[pantalla] {'visible' if self.pantalla_visible else 'tapada por otra app'}", flush=True)
                elif t == "medidas":                     # la pantalla reporta su tamaño (diagnóstico del encuadre)
                    print(f"[pantalla] {d.get('v')}", flush=True)
                elif t == "inventario":                  # respuesta a <<MIRAR_TELE>>: lo que se ve en la pantalla
                    self.llego_inventario(d)
                elif t == "video_fin":
                    self.video_puesto = None
                elif t == "aviso":
                    self._aviso(f"[pantalla] {d.get('texto', '')}")
                elif t == "fin_audio" and ws is self.reproductor:
                    await self.fin_audio()
                elif t == "texto" and d.get("texto", "").strip():
                    await self.oyo(d["texto"].strip(), "escrito")
                elif t == "accion":
                    await self.accion(d.get("accion"), d)
        finally:
            self.clientes.pop(ws, None)
            if ws is self.reproductor:
                self.reproductor = next((w for w, r in self.clientes.items() if r == "pantalla"), None)
                if self.hablando:
                    await self.fin_audio()
        return ws

    async def accion(self, a, d=None):
        if a in ("confirmar", "cancelar"):               # botones Sí / No del control
            await self.confirmar(a == "confirmar")
            return
        if a == "hilo_detener" and d and d.get("n"):     # botón del control (ya es deliberado)
            err = await self.loop.run_in_executor(None, self.hilos.detener, d["n"])
            self._aviso(f"hilo #{d['n']} detenido desde el control" if not err else err)
        elif a == "callar":
            await self.callar()
        elif a == "despertar":
            self.salir_espera("botón del control")
            self.despierto_hasta = time.time() + DESPIERTO_S
            self.poner_estado("escuchando")
        elif a == "dormir":
            self.despierto_hasta = 0
            self.poner_estado("dormido")
        elif a in ("mic_on", "mic_off") and self.oido:
            self.oido.encendido = a == "mic_on"
        elif a == "cerrar_pizarra":
            await self.enviar({"t": "pizarra_cerrar"})
        elif a == "tarjetas":                            # botón del control: tarjetas chicas ⇄ grandes
            await self.etiqueta_vista("TARJETAS", "grandes" if self.tarjetas_chicas else "chicas")
        await self.enviar(self.info())

    async def api_texto(self, request):
        crudo = await request.read()
        try:
            d = json.loads(crudo.decode("utf-8"))
        except UnicodeDecodeError:
            d = json.loads(crudo.decode("cp1252"))
        await self.oyo(d.get("texto", ""), "escrito")
        return web.json_response({"ok": True})

    async def api_traer(self, request):
        """Skill «profeta-tv» con el Profeta ya corriendo: abre su pantalla en la tele como si lo llamaran por voz."""
        self.salir_espera("me llamaron")
        self.despierto_hasta = time.time() + DESPIERTO_S
        await self.traer_pantalla()
        return web.json_response({"ok": True})

    async def api_estado(self, request):
        return web.json_response(self.info())

    # ================================================================== arranque
    async def iniciar(self, app):
        self.loop = asyncio.get_running_loop()
        import queue
        self.cola_voz_sync = queue.Queue()
        self.cola_voz = self.cola_voz_sync
        threading.Thread(target=self.trabajador_voz, daemon=True).start()
        asyncio.ensure_future(self.bucle_resumen())
        asyncio.ensure_future(self.bucle_corteza())
        asyncio.ensure_future(self.vigilante())
        asyncio.ensure_future(self.vigilar_renders())
        self.hilos.vigilar()
        await self.loop.run_in_executor(None, voz.cuenta_activa)
        self.corteza.arrancar()
        for r in RELLENOS:                       # caché: después no cuestan nada
            threading.Thread(target=voz.decir, args=(r, "relleno"), daemon=True).start()
        if not self.args.sin_mic:
            threading.Thread(target=self._arrancar_oido, daemon=True).start()
        while not self.resumen:
            await asyncio.sleep(0.2)
        if os.environ.get("PROFETA_CAIDA"):          # volvió solo tras caerse: callado, escuchando, sin abrir la tele
            self._aviso(f"volví tras una caída ({os.environ['PROFETA_CAIDA']}); detalle en {CAIDAS}")
            self.poner_estado("dormido")
            return
        if self.args.callado:                         # arranque con Windows (2-dic-2026): escuchando, sin tele ni saludo
            self._aviso("arranqué callado (inicio de Windows): «Profeta» me trae a la tele")
            self.poner_estado("dormido")
            return
        if os.environ.get("PROFETA_REINICIO") == "1":
            self.pendientes.append(dict(tipo="sistema", texto="[SISTEMA] Te acabas de REINICIAR para estrenar los cambios que te "
                                                               "hicieron. Dile a Edson en UNA frase que ya volviste con ellos."))
        else:
            self.pendientes.append(dict(tipo="sistema", texto="[SISTEMA] Acabas de despertar. Saluda a Edson en UNA frase corta, "
                                                               "con tu estilo, y dile que te puede hablar cuando quiera."))
        self.poner_estado("pensando")
        asyncio.ensure_future(self._abrir_pantalla())

    def _arrancar_oido(self):
        from oido import Oido
        try:
            self.oido = Oido(self._al_oir, dispositivo=self.args.mic, al_nivel=self._al_nivel, al_estado=self._aviso)
            self.oido.guardia = not self.args.sin_corte
            self.mic_info = "cargando whisper…"
            self.oido.cargar_modelo()
            nombre = self.oido.arrancar()
            self.mic_info = nombre
            self._aviso(f"oído listo: {nombre} · whisper {self.oido.donde}")
            if self.oido.prueba(1.5) < 0.0003:
                self._aviso(f"{nombre} está mudo: abre Mic WiFi en el celular y conéctalo")
                self.mic_info = nombre + " (mudo: conecta Mic WiFi en el celular)"
        except Exception as e:
            self.mic_info = f"sin micrófono ({e})"
            self._aviso(f"el oído no arrancó: {e}")
        if self.loop:
            self.loop.call_soon_threadsafe(lambda: asyncio.ensure_future(self.enviar(self.info())))

    async def reiniciarme(self):
        """«Profeta, reiníciate» (2-dic-2026): estrena los cambios hechos a su propio código. Antes comprueba que todo compile;
        si algo está roto NO se reinicia (seguiría vivo con la versión vieja) y lo dice. `fab.py asistente` lo vuelve a levantar."""
        import py_compile
        malos = []
        for f in sorted(os.listdir(AQUI)):
            if f.endswith(".py"):
                try:
                    py_compile.compile(os.path.join(AQUI, f), doraise=True)
                except py_compile.PyCompileError as e:
                    malos.append(f"{f}: {str(e).splitlines()[-1][:120]}")
        if malos:
            self._aviso("no me reinicio, hay código roto: " + " | ".join(malos))
            self.pendientes.append(dict(tipo="sistema", texto="[SISTEMA] NO te reiniciaste: hay un error en tu código ("
                                                               + "; ".join(malos)[:300] + "). Díselo a Edson en una frase y "
                                                               "ofrécele abrir un hilo para arreglarlo."))
            return
        while self.hablando or self.sintetizando or not self.cola_voz_sync.empty():
            await asyncio.sleep(0.3)
        await asyncio.sleep(0.8)
        self._aviso("me reinicio para estrenar los cambios")
        try:
            if self.oido and getattr(self.oido, "stream", None):
                self.oido.stream.stop()
        except Exception:
            pass
        self.corteza.cerrar() if hasattr(self.corteza, "cerrar") else None
        os._exit(3)

    async def cerrar_pantalla(self):
        """«Adiós Profeta»: sale de su pantalla en la tele (vuelve a lo que estabas viendo). El oído sigue de guardia:
        «Profeta» la vuelve a abrir (traer_pantalla)."""
        if self.args.sin_tele:
            return
        await asyncio.sleep(0.6)
        try:
            import tele
            await self.loop.run_in_executor(None, tele.cerrar_web)
            self.pantalla_visible = False
            self.reproductor = None
            self._aviso("adiós: cerré la pantalla del Profeta en la tele (di «Profeta» para volver a abrirla)")
        except (Exception, SystemExit) as e:
            self._aviso(f"no pude cerrar la pantalla de la tele: {e}")

    async def _abrir_pantalla(self, forzar_tele=False):
        await asyncio.sleep(0.1 if forzar_tele else 0.5)
        puerto = self.args.puerto
        if forzar_tele:
            try:
                import tele
                ip = await self.loop.run_in_executor(None, tele.ip_hacia_tele)
                await self.loop.run_in_executor(None, tele.web, f"http://{ip}:{puerto}/?v={int(time.time())}")
            except (Exception, SystemExit) as e:
                self._aviso(f"no pude traer la pantalla a la tele: {e}")
                self.trayendo_hasta = 0
            return
        if not self.args.sin_tele:
            try:
                import tele
                if await self.loop.run_in_executor(None, tele.disponible):
                    ip = await self.loop.run_in_executor(None, tele.ip_hacia_tele)
                    await self.loop.run_in_executor(None, tele.web, f"http://{ip}:{puerto}/?v={int(time.time())}")
                    self._aviso(f"el Profeta está en la tele (http://{ip}:{puerto}/)")
                    return
                self._aviso("la tele no está disponible: abro la pantalla en la PC")
            except Exception as e:
                self._aviso(f"no pude abrir la tele ({e}): abro la pantalla en la PC")
        if not self.args.no_abrir:
            try:
                os.startfile(f"http://127.0.0.1:{puerto}/?pc=1")
            except Exception:
                pass


class CortezaPrueba:
    """`--prueba`: sin claude (para probar oído, voz, tele y pizarras). Repite lo que oyó y enseña una pizarra lista."""

    def __init__(self, al_evento, al_estado):
        self.al_evento, self.al_estado = al_evento, al_estado
        self.ocupado = False
        self.error_auth = False
        self.turno_id = 0

    def arrancar(self):
        pass

    def vivo(self):
        return True

    def cerrar(self):
        pass

    def turno(self, texto):
        self.turno_id += 1
        tid = self.turno_id
        self.ocupado = True

        def responder():
            time.sleep(0.8)
            ultimo = texto.strip().splitlines()[-1][:140]
            if ultimo.startswith("[SISTEMA]"):
                frases = ["Despierto, mortal. Estoy en modo de prueba, sin mi mente completa."]
            else:
                frases = [f"Escuché esto: {ultimo.replace('Edson: ', '')}.", "Te enseño tus canales en la pizarra."]
            for f in frases:
                self.al_evento(tid, ("frase", f))
                time.sleep(0.3)
            if not ultimo.startswith("[SISTEMA]"):
                self.al_evento(tid, ("etiqueta", "MOSTRAR", "canales_suscriptores"))
            self.ocupado = False
            self.al_evento(tid, ("fin",))
        threading.Thread(target=responder, daemon=True).start()
        return tid


REGLA = "Profeta asistente {p}"


def _regla_existe(puerto):
    import subprocess
    r = subprocess.run(["netsh", "advfirewall", "firewall", "show", "rule", f"name={REGLA.format(p=puerto)}"],
                       capture_output=True, text=True, errors="replace")
    return r.returncode == 0


def _puerto_libre(puerto):
    s = socket.socket()
    try:
        s.bind(("0.0.0.0", puerto))
        return True
    except OSError:
        return False
    finally:
        s.close()


def asegurar_firewall(puerto):
    """La tele entra a la PC solo si el firewall deja pasar el puerto (como 8741 del tablero o 8790 del EN VIVO).
    La primera vez pide permiso de administrador (ventanita de Windows); si no se da, usa el 8790 del EN VIVO si está libre."""
    if _regla_existe(puerto):
        return puerto
    import ctypes
    args = (f'advfirewall firewall add rule name="{REGLA.format(p=puerto)}" dir=in action=allow protocol=TCP '
            f'localport={puerto} remoteip=localsubnet profile=any')
    print(f"Pido permiso de administrador para que la tele pueda entrar al puerto {puerto} (solo red local)…", flush=True)
    try:
        ctypes.windll.shell32.ShellExecuteW(None, "runas", "netsh", args, None, 0)
    except Exception:
        pass
    for _ in range(40):
        time.sleep(0.75)
        if _regla_existe(puerto):
            print("Listo: regla del firewall creada.", flush=True)
            return puerto
    if _puerto_libre(8790):
        print("Sin la regla: uso el puerto 8790 (el del EN VIVO, que ya tiene permiso).", flush=True)
        return 8790
    print("Ojo: la tele quizá no pueda entrar (firewall). La pantalla se abrirá en la PC.", flush=True)
    return puerto


def ip_local():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


CAIDAS = os.path.join(NUCLEO, "datos", "asistente", "caidas.log")


def main():
    import faulthandler                          # si una librería nativa lo tumba, deja la pila de Python (2-dic-2026)
    os.makedirs(os.path.dirname(CAIDAS), exist_ok=True)
    _fh = open(CAIDAS, "a", encoding="utf-8")
    _fh.write("\n=== arranque " + dt.datetime.now().isoformat(timespec="seconds") + " ===\n")
    _fh.flush()
    faulthandler.enable(_fh, all_threads=True)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="El Profeta: asistente de voz en la tele")
    ap.add_argument("--puerto", type=int, default=8796)
    # 2-dic: el celular entra por la app «Mic WiFi», que sale por el cable virtual de VB-Audio (CABLE Output)
    ap.add_argument("--mic", default="CABLE Output", help="parte del nombre del micrófono (CABLE Output, WO Mic, WEBCAM, Astro…)")
    ap.add_argument("--sin-mic", action="store_true", help="solo escrito (desde /control)")
    ap.add_argument("--sin-corte", action="store_true", help="sordo del todo mientras habla (sin «Profeta» para callarlo)")
    ap.add_argument("--modelo", default="haiku", help="modelo de la corteza (haiku = rápido)")
    ap.add_argument("--investigador", default="opus", help="modelo de los encargos (8-dic: nunca sonnet)")
    ap.add_argument("--hilos", type=int, default=2, help="máximo de hilos de Claude Code trabajando a la vez")
    ap.add_argument("--sin-tele", action="store_true", help="no mandar la pantalla a la tele")
    ap.add_argument("--no-abrir", action="store_true", help="no abrir el navegador de la PC")
    ap.add_argument("--callado", action="store_true", help="arranca dormido, sin abrir la tele ni saludar (inicio de Windows)")
    ap.add_argument("--prueba", action="store_true", help="sin claude: una corteza de prueba que repite lo que oye")
    a = ap.parse_args()
    if not a.sin_tele:
        a.puerto = asegurar_firewall(a.puerto)
    asis = Asistente(a)
    if a.prueba:
        asis.corteza = CortezaPrueba(asis._evento_corteza, asis._aviso)
    app = web.Application()
    app.router.add_get("/", lambda r: asis.pagina(r, "pantalla.html"))
    app.router.add_get("/control", lambda r: asis.pagina(r, "control.html"))
    app.router.add_get("/ws", asis.ws)
    app.router.add_post("/api/texto", asis.api_texto)
    app.router.add_get("/api/estado", asis.api_estado)
    app.router.add_post("/api/aviso", asis.api_aviso)
    app.router.add_post("/api/traer", asis.api_traer)
    app.router.add_get("/m/{tk}/{nombre}", asis.servir_medio)
    asis.rutas_telefono(app)
    app.on_startup.append(asis.iniciar)
    ip = ip_local()
    print(f"EL PROFETA · pantalla http://{ip}:{a.puerto}/ · control http://{ip}:{a.puerto}/control (celular o PC)", flush=True)
    web.run_app(app, host="0.0.0.0", port=a.puerto, print=None)


if __name__ == "__main__":
    main()
