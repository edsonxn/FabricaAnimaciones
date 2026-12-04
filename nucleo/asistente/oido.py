"""El oído del asistente: micrófono (WO Mic del celular por defecto) → cortes por voz (webrtcvad) → faster-whisper local.

Habla POR TURNOS: mientras el Profeta habla, el oído está sordo (`sordo = True`) para que no se escuche a sí mismo por las
bocinas de la tele. Pero queda de GUARDIA (2-dic): solo deja pasar frases cortas que suenen bastante más fuerte que el eco de
la tele (Edson habla pegado al celular) para que «Profeta» lo calle; el servidor decide si era la palabra de corte. Todo local y sin costo: whisper large-v3-turbo en la GPU (≈ 1,6 GB) o, si no se puede, small en la CPU.
"""
import collections
import queue
import re
import threading
import time

import numpy as np

SR = 16000
MARCO = 480                      # 30 ms
FIN_SILENCIO = 0.75              # s de silencio que cierran una frase
MAX_FRASE = 25.0
PREVIO = 10                      # marcos (300 ms) que se guardan antes de que arranque la voz
# Guardia (mientras el Profeta habla): frases cortas, cierre rápido y umbral sobre el eco medido de la tele
GUARDIA_FIN = 0.35               # s de silencio que cierran la frase de guardia
GUARDIA_MAX = 3.0                # s: «Profeta, basta» cabe de sobra
GUARDIA_ECO = 2.5                # la voz de Edson debe sonar ≥ 2,5× el eco típico de la tele
GUARDIA_MIN = 0.008              # umbral mínimo de nivel en guardia
# 2-dic (Edson: «cuando digo Profeta mientras habla, que se calle para yo hablar»): en guardia no se espera a que termine
# la frase: cada ~0,45 s de voz se transcribe lo que va (PARCIAL); si ya dijo «Profeta», el servidor lo calla al momento y
# la misma frase SIGUE grabándose como frase normal (no se pierde lo que dice después de «Profeta»).
PARCIAL_DESDE = 0.5
PARCIAL_CADA = 0.45
VOCAB = ("Profeta, Edson, Fábrica de Animaciones, Crónicas de Warcraft, Crónicas de Tamriel, Runa Caída, Expediente 141, "
         "Radio Yermo, Mil por Minuto, Cronopapel, Kuriox, Edsonxn, Click N Business, CNB, Overgear, Skyrim, Elden Ring, "
         "Fallout, Juchipila, render, MASTER, miniatura, métricas, suscriptores.")
# Frases que whisper inventa con ruido o silencio
ALUCINA = re.compile(r"(subt[ií]tulos|amara\.org|gracias por ver|suscr[ií]bete al canal|¡?gracias\.?!?$|^\W*$|^(mm+|eh+|ah+)\W*$)",
                     re.I)


def _dispositivo(nombre):
    import sounddevice as sd
    if not nombre:
        return None
    devs = sd.query_devices()
    cands = [(i, d) for i, d in enumerate(devs) if d["max_input_channels"] > 0 and nombre.lower() in d["name"].lower()]
    for i, d in cands:                                  # MME convierte a 16 kHz solo
        if sd.query_hostapis(d["hostapi"])["name"] == "MME":
            return i
    return cands[0][0] if cands else None


class Oido:
    def __init__(self, al_oir, dispositivo="WO Mic", modelo="large-v3-turbo", al_nivel=None, al_estado=None):
        self.al_oir = al_oir            # al_oir(texto, segundos_de_voz, t_fin_de_voz, t_whisper, guardia)
        self.al_nivel = al_nivel or (lambda nivel, hablando: None)
        self.al_estado = al_estado or (lambda texto: None)
        self.nombre_disp = dispositivo
        self.nombre_modelo = modelo
        self.sordo = False
        self.guardia = True             # si está sordo, ¿sigue oyendo la palabra de corte?
        self.encendido = True
        self.modelo = None
        self.donde = ""
        self.disp = None
        self._cola = queue.Queue()
        self._frases = queue.Queue()
        self._ultimo_nivel = 0
        self.ultimo_sonido = time.time()
        self._parcial_ocupado = False

    # ------------------------------------------------------------------ arranque
    def cargar_modelo(self):
        from faster_whisper import WhisperModel
        try:
            import torch
            libre = torch.cuda.mem_get_info()[0] / 2**30 if torch.cuda.is_available() else 0
        except Exception:
            libre = 0
        def modelo(nombre, **kw):
            # 2-dic: sin local_files_only se quedaba colgado consultando huggingface aunque el modelo ya estaba en disco
            try:
                return WhisperModel(nombre, local_files_only=True, **kw)
            except Exception:
                return WhisperModel(nombre, **kw)       # aún no descargado: lo baja
        if libre > 2.2:
            try:
                self.modelo = modelo(self.nombre_modelo, device="cuda", compute_type="float16")
                self.donde = f"{self.nombre_modelo} en la GPU"
                return
            except Exception as e:                       # GPU ocupada por un render, CUDA rara…
                self.al_estado(f"whisper en GPU falló ({e}); uso la CPU")
        self.modelo = modelo("small", device="cpu", compute_type="int8", cpu_threads=6)
        self.donde = "small en la CPU (la GPU no tenía espacio)"

    def arrancar(self):
        import sounddevice as sd
        import webrtcvad
        self.vad = webrtcvad.Vad(2)
        if self.modelo is None:
            self.cargar_modelo()
        self.disp = _dispositivo(self.nombre_disp)
        nombre = sd.query_devices(self.disp)["name"] if self.disp is not None else "micrófono por defecto"
        self.nombre_real = nombre
        self.stream = sd.InputStream(samplerate=SR, channels=1, dtype="int16", blocksize=MARCO, device=self.disp,
                                     callback=lambda d, n, t, s: self._cola.put(bytes(d)))
        self.stream.start()
        threading.Thread(target=self._cortar, daemon=True).start()
        threading.Thread(target=self._transcribir, daemon=True).start()
        return nombre

    # ------------------------------------------------------------------ cortes por voz
    def _cortar(self):
        previo = collections.deque(maxlen=PREVIO)
        ventana = collections.deque(maxlen=6)
        voz, en_voz, silencio, t0 = [], False, 0, 0
        ult_parcial = 0.0
        eco = collections.deque(maxlen=100)            # niveles de los últimos 3 s mientras habla el Profeta
        modo_antes = "normal"
        while True:
            marco = self._cola.get()
            x = np.frombuffer(marco, dtype=np.int16)
            nivel = float(np.sqrt(np.mean((x.astype(np.float32) / 32768) ** 2))) if len(x) else 0.0
            if nivel > 0.0005:
                self.ultimo_sonido = time.time()
            if not self.encendido or (self.sordo and not self.guardia):
                modo = "sordo"
            else:
                modo = "guardia" if self.sordo else "normal"
            if modo != modo_antes:
                if modo_antes == "guardia" and modo == "normal" and en_voz:
                    pass                               # lo callaron a media frase: la frase sigue como normal, entera
                else:                                  # al cambiar de modo no se arrastra media frase
                    previo.clear(); ventana.clear(); voz, en_voz, silencio = [], False, 0
                if modo == "guardia":
                    eco.clear()
                modo_antes = modo
            if modo == "sordo":
                self._nivel(0.0, False)
                continue
            if modo == "guardia":
                if not en_voz:
                    eco.append(nivel)
                tipico = sorted(eco)[len(eco) * 6 // 10] if len(eco) >= 10 else 0.0
                umbral = max(GUARDIA_MIN, tipico * GUARDIA_ECO)
                fin_s, max_s = GUARDIA_FIN, GUARDIA_MAX
            else:
                umbral, fin_s, max_s = 0.004, FIN_SILENCIO, MAX_FRASE
            try:
                es_voz = self.vad.is_speech(marco, SR) and nivel > umbral
            except Exception:
                es_voz = False
            if modo == "normal":
                self._nivel(nivel, en_voz)
            if not en_voz:
                previo.append(marco)
                ventana.append(es_voz)
                if sum(ventana) >= 4:
                    en_voz, voz, silencio, t0 = True, list(previo), 0, time.time()
                    ult_parcial = 0.0
                continue
            voz.append(marco)
            silencio = 0 if es_voz else silencio + 1
            dur = len(voz) * MARCO / SR
            if (modo == "guardia" and dur >= PARCIAL_DESDE and dur - ult_parcial >= PARCIAL_CADA
                    and not self._parcial_ocupado):
                ult_parcial = dur
                self._parcial_ocupado = True
                self._frases.put((b"".join(voz), dur, time.time(), "parcial"))
            if silencio * MARCO / SR >= fin_s or dur >= max_s:
                util = dur - silencio * MARCO / SR
                if util >= (0.3 if modo == "guardia" else 0.45):
                    self._frases.put((b"".join(voz), util, time.time(), modo == "guardia"))
                previo.clear(); ventana.clear(); voz, en_voz, silencio = [], False, 0

    def _nivel(self, nivel, hablando):
        ahora = time.time()
        if ahora - self._ultimo_nivel > 0.12:
            self._ultimo_nivel = ahora
            self.al_nivel(min(1.0, nivel * 12), hablando)

    # ------------------------------------------------------------------ whisper
    def _transcribir(self):
        while True:
            pcm, dur, t_fin, guardia = self._frases.get()
            parcial = guardia == "parcial"
            if parcial and not self.sordo:             # ya lo callaron: la frase sigue como normal
                self._parcial_ocupado = False
                continue
            if self.sordo and not guardia:
                continue
            audio = np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768
            t = time.time()
            try:
                # en guardia sin VOCAB: con él, whisper inventa «Profeta» sobre el eco
                segs, info = self.modelo.transcribe(audio, language="es", beam_size=2, vad_filter=False,
                                                    condition_on_previous_text=False,
                                                    initial_prompt=None if guardia else VOCAB,
                                                    without_timestamps=True)
                segs = list(segs)
            except Exception as e:
                self.al_estado(f"whisper falló: {e}")
                self._parcial_ocupado = False
                continue
            if parcial:
                self._parcial_ocupado = False
            buenos = [s for s in segs if not (s.no_speech_prob > 0.6 and s.avg_logprob < -0.8)]
            texto = " ".join(s.text.strip() for s in buenos).strip()
            if not texto or ALUCINA.search(texto) or (not guardia and texto.strip(" .,") in VOCAB):
                continue
            self.al_oir(texto, dur, t_fin, time.time() - t, guardia)

    def prueba(self, segundos=3):
        """Nivel medio del micrófono durante `segundos` (para saber si WO Mic está conectado)."""
        import sounddevice as sd
        x = sd.rec(int(SR * segundos), samplerate=SR, channels=1, dtype="float32", device=_dispositivo(self.nombre_disp))
        sd.wait()
        return float(np.sqrt((x ** 2).mean()))
