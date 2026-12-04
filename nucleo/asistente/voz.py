"""La voz del asistente: el Profeta de ElevenLabs (HNSF1CTQmub252yhXROX, biblioteca, PLANO como en Runa Caída).

Una frase → mp3 (caché por texto: los «mmm», saludos y avisos repetidos no se vuelven a cobrar). Usa las cuentas de
`nucleo/tts_eleven.py` empezando por la que tenga saldo, y anota cada frase en `nucleo/datos/asistente/gasto.jsonl`.
Precio (docs/apis.md, elevenlabs.io/pricing/api): eleven_v4_turbo = 0,04 US$ por 1 000 caracteres, igual en todos los planes.
"""
import datetime as dt
import hashlib
import json
import os
import re
import sys
import threading
import time

import requests

AQUI = os.path.dirname(os.path.abspath(__file__))
NUCLEO = os.path.dirname(AQUI)
RAIZ = os.path.dirname(NUCLEO)
if NUCLEO not in sys.path:
    sys.path.insert(0, NUCLEO)
# tts_eleven intenta `import config` (el de un video): aquí no hay video, así que se le da un ImportError limpio
_conf = sys.modules.get("config", "falta")
sys.modules["config"] = None
import tts_eleven  # noqa: E402  (solo para las cuentas)
if _conf == "falta":
    del sys.modules["config"]
else:
    sys.modules["config"] = _conf

VOZ_ID = "HNSF1CTQmub252yhXROX"          # «el Profeta» (God - Deep, Powerful)
MODELO = "eleven_v4_turbo"
USD_POR_MIL = 0.04                         # turbo / flash
MXN_POR_USD = 18.0                         # referencia para mostrar en pesos (2-dic: el usuario lo quiere en MXN)
DATOS = os.path.join(NUCLEO, "datos", "asistente")
CACHE = os.path.join(DATOS, "cache_voz")
GASTO = os.path.join(DATOS, "gasto.jsonl")
URL = "https://api.elevenlabs.io/v1"
# Lo mismo que Runa Caída: el Profeta plano, sin risas ni alegría ni susurros
FUERA = ("whisper", "excit", "laugh", "amused", "chuckl", "cheer", "happy", "mischiev", "giggl", "joy", "shout", "yell", "scream")

os.makedirs(CACHE, exist_ok=True)
_lock = threading.Lock()
_cuentas = None
_i = 0


def _elegir_cuenta():
    """Empieza por la primera cuenta con saldo (la 1 suele estar en 0 y probarla en cada frase sumaría latencia)."""
    global _cuentas, _i
    _cuentas = tts_eleven.cuentas()
    _i = 0
    try:
        for j, (n, s) in enumerate(tts_eleven.saldos()):
            if s and s > 3000:
                _i = j
                break
    except Exception:
        pass
    return _cuentas[_i][0]


def cuenta_activa():
    if _cuentas is None:
        _elegir_cuenta()
    return _cuentas[_i][0]


def limpiar(texto):
    """Texto para OÍRSE: sin markdown, emojis, enlaces ni etiquetas que el Profeta no lleva."""
    t = re.sub(r"https?://\S+", "", texto)
    t = re.sub(r"[*_`#>|]", "", t)
    t = re.sub(r"\[([^\]]+)\]\s*", lambda m: "" if any(x in m.group(1).lower() for x in FUERA) else m.group(0), t)
    t = re.sub(r"[\U0001F000-\U0001FAFF☀-➿️]", "", t)
    return re.sub(r"\s+", " ", t).strip()


def _log(**d):
    d["t"] = dt.datetime.now().isoformat(timespec="seconds")
    with open(GASTO, "a", encoding="utf-8") as f:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")


def decir(texto, origen="charla"):
    """mp3 (bytes) del Profeta diciendo `texto`, o None si no hubo forma (sin saldo en ninguna cuenta / sin red)."""
    global _i
    texto = limpiar(texto)
    if not texto:
        return None
    clave = hashlib.sha1(f"{VOZ_ID}|{MODELO}|{texto}".encode("utf-8")).hexdigest()[:20]
    ruta = os.path.join(CACHE, clave + ".mp3")
    if os.path.exists(ruta):
        _log(chars=len(texto), usd=0, cache=True, origen=origen)
        with open(ruta, "rb") as f:
            return f.read()
    with _lock:
        if _cuentas is None:
            _elegir_cuenta()
        body = dict(text=texto, model_id=MODELO, language_code="es", voice_settings=dict(stability=0.5))
        while True:
            n, k = _cuentas[_i]
            r = None
            for intento in range(3):
                try:
                    r = requests.post(f"{URL}/text-to-speech/{VOZ_ID}?output_format=mp3_44100_128",
                                      headers={"xi-api-key": k}, json=body, timeout=40)
                except requests.RequestException:
                    r = None
                    time.sleep(1)
                    continue
                if r.status_code not in (429, 500, 502, 503):
                    break
                time.sleep(1.5 * (intento + 1))
            if r is not None and r.status_code in (401, 402) and _i + 1 < len(_cuentas):
                _i += 1
                continue
            break
    if r is None or r.status_code != 200:
        _log(chars=len(texto), usd=0, error=(r.status_code if r is not None else "red"), origen=origen)
        return None
    with open(ruta, "wb") as f:
        f.write(r.content)
    _log(chars=len(texto), creditos=int(r.headers.get("character-cost") or 0), cuenta=n,
         usd=round(len(texto) * USD_POR_MIL / 1000, 5), cache=False, origen=origen)
    return r.content


def gasto(desde=None):
    """{'hoy': {...}, 'total': {...}} con caracteres, créditos y dólares (solo lo cobrado, sin la caché)."""
    hoy = dt.date.today().isoformat()
    tot = dict(chars=0, creditos=0, usd=0.0, frases=0, cache=0)
    dia = dict(tot)
    if os.path.exists(GASTO):
        with open(GASTO, encoding="utf-8") as f:
            for ln in f:
                try:
                    d = json.loads(ln)
                except ValueError:
                    continue
                for acc, ok in ((tot, True), (dia, d.get("t", "").startswith(hoy))):
                    if not ok:
                        continue
                    if d.get("cache"):
                        acc["cache"] += 1
                    elif not d.get("error"):
                        acc["chars"] += d.get("chars", 0)
                        acc["creditos"] += d.get("creditos", 0)
                        acc["usd"] += d.get("usd", 0)
                        acc["frases"] += 1
    for acc in (dia, tot):
        acc["mxn"] = round(acc["usd"] * MXN_POR_USD, 4)
    return dict(hoy=dia, total=tot)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) > 1 and sys.argv[1] == "gasto":
        print(json.dumps(gasto(), indent=1))
    else:
        txt = " ".join(sys.argv[1:]) or "Te escucho, mortal."
        t = time.time()
        mp3 = decir(txt, origen="prueba")
        print(f"cuenta {cuenta_activa()} · {len(mp3 or b'')} bytes · {time.time() - t:.2f} s")
