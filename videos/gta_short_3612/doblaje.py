# -*- coding: utf-8 -*-
"""Pistas ES / DE / RU del short (31-dic-2026, Edson: «voz en español ruso y alemán para publicar esas voces también»).
python doblaje.py gen [idioma…] → doblaje_<id>/voz/crudo/*.mp3 · ajustar → voz/final/*.wav al hueco del timeline INGLÉS final
· mezclar (dentro de turno.py, después de la mezcla inglesa) → salida/gta_3612_audio_<id>.m4a. Receta: nfl_philly_special/doblaje_es."""
import json, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, soundfile as sf
V = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(V)); SR = 48000; TOPE = 1.12
sys.path.insert(0, os.path.join(R, "nucleo"))
VOZ = {"es": "K3TeN3ZVK8WnOeJ0NYqZ", "de": "bAFkvitDGeDMmqo9gJzO", "ru": "ogi2DyUAKJb7CEdqqvlU"}   # es = la del largo; de/ru = narradores nativos
TX = {
 "es": {
  "g_0": "[serious] Nunca marques treinta y seis, doce en esta puerta de GTA 6. No sin saber de quién es el cuerpo de abajo.",
  "g_1": "Está en las islas Frampton, hasta arriba del mapa. No hay puente. Necesitas una lancha, o un helicóptero.",
  "b_0": "Detrás de la puerta, una escalera baja directo a la oscuridad. Y al fondo, hay un cuerpo.",
  "b_1": "[curious] Ahora busca en un baño este cartel: Alto, no jales la cadena. Te lleva al doctor Merle.",
  "b_2": "Jura que bajo la planta de agua hay una máquina que copia gente. Él se mete. Luego te metes tú. Y despiertas en tu casa, como nuevo.",
  "b_3": "Así que regresa al búnker. Ahora hay tres. Un calvo que nadie ha podido identificar. El doctor Merle. Y tú.",
  "c_0": "Pero Merle está vivo. Está en el baño de un club nocturno, y no tiene idea de quién eres.",
  "c_1": "[serious] Entonces, si tu cuerpo sigue en ese búnker, ¿con quién has estado jugando?"},
 "de": {
  "g_0": "[serious] Gib an dieser Tür in GTA 6 niemals drei, sechs, eins, zwei ein. Nicht, bevor du weißt, wer da unten liegt.",
  "g_1": "Sie ist auf den Frampton Islands, ganz oben auf der Karte. Keine Brücke. Du brauchst ein Boot oder einen Helikopter.",
  "b_0": "Hinter der Tür führt eine Leiter direkt in die Dunkelheit. Und ganz unten liegt eine Leiche.",
  "b_1": "[curious] Such jetzt auf einer Toilette dieses Plakat: Stopp, nicht spülen. Es führt dich zu Doktor Merle.",
  "b_2": "Er schwört: Unter dem Wasserwerk steht eine Maschine, die Menschen kopiert. Er steigt ein. Dann du. Und du wachst zu Hause auf, wie neu.",
  "b_3": "Also zurück in den Bunker. Jetzt sind es drei. Ein Glatzkopf, den niemand identifizieren kann. Doktor Merle. Und du.",
  "c_0": "Aber Merle lebt. Er ist auf der Toilette eines Nachtclubs und hat keine Ahnung, wer du bist.",
  "c_1": "[serious] Wenn deine Leiche also noch in diesem Bunker liegt, als wer spielst du dann die ganze Zeit?"},
 "ru": {
  "g_0": "[serious] Никогда не вводи три, шесть, один, два на этой двери в ГТА шесть. Сначала узнай, чьё тело лежит там внизу.",
  "g_1": "Она на островах Фрэмптон, на самом верху карты. Моста нет. Тебе нужна лодка или вертолёт.",
  "b_0": "За дверью лестница уходит прямо в темноту. А в самом низу лежит тело.",
  "b_1": "[curious] Теперь найди в туалете плакат: «Стоп, не смывай». Он приведёт тебя к доктору Мерлу.",
  "b_2": "Он клянётся: под водной станцией стоит машина, которая копирует людей. Он заходит внутрь. Потом ты. И ты просыпаешься дома, как новенький.",
  "b_3": "Возвращайся в бункер. Теперь их трое. Лысый, которого никто не может опознать. Доктор Мерл. И ты.",
  "c_0": "Но Мерл жив. Он в туалете ночного клуба и понятия не имеет, кто ты такой.",
  "c_1": "[serious] Но если твоё тело всё ещё в том бункере, за кого ты всё это время играл?"}}


def dirs(l):
    d = os.path.join(V, f"doblaje_{l}")
    for s in ("voz/crudo", "voz/final", "audio"): os.makedirs(os.path.join(d, s), exist_ok=True)
    return d


def guiones(l):
    d = dirs(l); g = open(os.path.join(V, "guion.py"), encoding="utf8").read()
    g = re.sub(r'voice_id="[^"]+"', f'voice_id="{VOZ[l]}"', g).replace('idioma="en"', f'idioma="{l}"')
    n = iter(TX[l].items()); a, b = g.split("ESCENAS = [", 1)
    esc = {}
    for k, t in n: esc.setdefault(k.split("_")[0], []).append(t)
    open(os.path.join(d, "guion.py"), "w", encoding="utf8").write(a + "ESCENAS = " + repr([dict(id=i, frases=f) for i, f in esc.items()]) + "\n")
    t = json.load(open(os.path.join(V, "timeline.json"), encoding="utf8"))
    json.dump(t, open(os.path.join(d, "timeline.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
    return d, [f for e in t["escenas"] for f in e["frases"]], t["total"]


def leer(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    x = np.frombuffer(r.stdout, np.float32).copy(); i = np.where(np.abs(x) > 10 ** (-42 / 20) * max(np.abs(x).max(), 1e-6))[0]
    return x[max(0, i[0] - int(.04 * SR)):min(len(x), i[-1] + int(.08 * SR))]


def gen(ls):
    import guion; guion.VOZ  # noqa: B018  (tts_eleven toma VOZ de config)
    import tts_eleven as T
    def una(a):
        l, k, t, s = a; p = os.path.join(dirs(l), "voz/crudo", k + ".mp3")
        if os.path.exists(p): return 0
        T.config.VOZ.update(voice_id=VOZ[l], idioma=l)
        au, c = T.tts(T.sin_etiquetas(t), seed=s, voice_id=VOZ[l]); open(p, "wb").write(au); return c
    T._activa = len(T.cuentas()) - 1                        # la cuenta 4 es la que tiene saldo
    for l in ls:                                            # un idioma a la vez: VOZ["idioma"] es global
        una((l, "g_0", TX[l]["g_0"], 1000))                 # la 1.a sola: ElevenLabs agrega la voz al usarla y truena con 3 a la vez
        with ThreadPoolExecutor(3) as ex: print(l, "créditos", sum(ex.map(una, [(l, k, t, 1000 + i) for i, (k, t) in enumerate(TX[l].items())])), flush=True)


def ajustar(ls):
    for l in ls:
        d, F, tot = guiones(l)
        for i, f in enumerate(F):
            h = (F[i + 1]["t0"] - .2 if i + 1 < len(F) else tot - 1.2) - f["t0"]
            x = leer(os.path.join(d, "voz/crudo", f["key"] + ".mp3")); du = len(x) / SR; v = max(1., du / h)
            print(l, f["key"], f"{du:.2f} en {h:.2f}", "" if v == 1 else f"x{v:.3f}", "<<< NO CABE" if v > TOPE else "", flush=True)
            if v > 1:
                p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"atempo={min(v, TOPE):.4f}", "-f", "f32le", "-"],
                                   input=x.tobytes(), capture_output=True, check=True); x = np.frombuffer(p.stdout, np.float32)
            sf.write(os.path.join(d, "voz/final", f["key"] + ".wav"), x, SR, subtype="FLOAT")


def mezclar(ls):
    env = dict(os.environ, PYTHONPATH=os.path.join(R, "nucleo"), PYTHONIOENCODING="utf-8"); os.makedirs(os.path.join(V, "salida"), exist_ok=True)
    for l in ls:
        d = dirs(l)
        for f in ("fx.wav", "musica.wav"): shutil.copy2(os.path.join(V, "audio", f), os.path.join(d, "audio", f))
        subprocess.check_call([sys.executable, "-X", "utf8", "-m", "mezcla"], cwd=d, env=env)
        subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(d, "audio", "final.wav"), "-c:a", "aac", "-b:a", "160k", os.path.join(V, "salida", f"gta_3612_audio_{l}.m4a")])
        print("listo", l, flush=True)


if __name__ == "__main__":
    q = sys.argv[1:]; {"gen": gen, "ajustar": ajustar, "mezclar": mezclar}[q[0]](q[1:] or list(TX))
