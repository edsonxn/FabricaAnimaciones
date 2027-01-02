# -*- coding: utf-8 -*-
"""Pista de audio en otro idioma hecha por nosotros (§R90, 31-dic-2026: canales en español → inglés; canales en inglés → español).

    python nucleo/doblaje.py <video> <idioma> preparar   → doblaje_<id>/original.json (clave, texto, segundos que tiene) y guion.py
        escribir a mano doblaje_<id>/textos.json = {"clave": "texto traducido", …} (nombres OFICIALES del juego en ese idioma)
    python nucleo/doblaje.py <video> <idioma> gen        → voz/crudo/<clave>.mp3 (solo las que falten; ElevenLabs, misma voz del canal)
    python nucleo/doblaje.py <video> <idioma> ajustar    → voz/final/<clave>.wav metida en su hueco (acelera ≤ 1.12; si no, NO CABE: acortar)
    python nucleo/doblaje.py <video> <idioma> mezclar    → salida/audio_<id>.m4a (DENTRO de turno.py, después de la mezcla original)

Receta probada en gta_short_3612/doblaje.py y mc_*/doblaje_es. La voz sale de guion.VOZ / VOZ_POR_FRASE del video; otra voz para el
idioma: "VOZ_DOBLAJE": {"en": "<voice_id>"} en el guion. Regrabar una frase: borrar su mp3 y repetir `gen` y `ajustar`."""
import json, os, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR, TOPE, AIRE, COLA = 48000, 1.12, .2, 1.0

GUION = '''# -*- coding: utf-8 -*-
"""Generado por nucleo/doblaje.py: el guion del video con los textos de textos.json. No editar."""
import json as _j, os as _o
_A = _o.path.dirname(_o.path.abspath(__file__)); _P = _o.path.join(_o.path.dirname(_A), "guion.py")
_cwd = _o.getcwd(); _o.chdir(_o.path.dirname(_A)); _g = {{"__name__": "guion_original", "__file__": _P}}
try:
    exec(compile(open(_P, encoding="utf-8").read(), _P, "exec"), _g)
finally:
    _o.chdir(_cwd)
globals().update({{k: v for k, v in _g.items() if not k.startswith("__")}})
VOZ = dict(VOZ, idioma="{l}", voice_id=(_g.get("VOZ_DOBLAJE") or {{}}).get("{l}") or VOZ["voice_id"])
FONETICA = (_g.get("FONETICA_DOBLAJE") or {{}}).get("{l}") or {{}}
_T = _o.path.join(_A, "textos.json"); _T = _j.load(open(_T, encoding="utf-8")) if _o.path.exists(_T) else {{}}
ESCENAS = [dict(_e, frases=[_T.get(f"{{_e['id']}}_{{_i}}", _f) for _i, _f in enumerate(_e["frases"])]) for _e in ESCENAS]
'''


def leer(p):
    return json.load(open(p, encoding="utf-8"))


def preparar(v, d, l):
    for s in ("voz/crudo", "voz/final", "audio"):
        os.makedirs(os.path.join(d, s), exist_ok=True)
    open(os.path.join(d, "guion.py"), "w", encoding="utf-8").write(GUION.format(l=l))
    shutil.copy2(os.path.join(v, "timeline.json"), os.path.join(d, "timeline.json"))
    t = leer(os.path.join(v, "timeline.json"))
    F = [f for e in t["escenas"] for f in e["frases"]]
    fin = [(F[i + 1]["t0"] - AIRE if i + 1 < len(F) else t["total"] - COLA) for i in range(len(F))]
    o = [dict(clave=f["key"], texto=f["texto"], dura=round(f["t1"] - f["t0"], 2), hueco=round(h - f["t0"], 2)) for f, h in zip(F, fin)]
    # una cita que suena tras la frase (`post`/pausas) no se pisa: el hueco llega hasta 0,6 s después de la voz original
    for x in o:
        x["hueco"] = round(min(x["hueco"], max(x["dura"] + .6, x["dura"] * 1.08)), 2)
    json.dump(o, open(os.path.join(d, "original.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return o


def textos(d, o):
    p = os.path.join(d, "textos.json")
    if not os.path.exists(p):
        raise SystemExit(f"Falta {p}: traduce original.json ({{clave: texto}})")
    T = leer(p); K = [x["clave"] for x in o]
    faltan, sobran = [k for k in K if not str(T.get(k, "")).strip()], [k for k in T if k not in K]
    if faltan or sobran:
        raise SystemExit(f"textos.json: faltan {faltan} · sobran {sobran}")
    return T


def gen(d, o):
    T = textos(d, o); os.chdir(d); sys.path[:0] = [d, os.path.join(R, "nucleo")]
    import tts_eleven as E

    def una(a):
        i, k = a; p = f"voz/crudo/{k}.mp3"
        if os.path.exists(p):
            return 0
        au, c = E.tts(E.sin_etiquetas(T[k]), seed=1000 + i, voice_id=E.voz_de(k)); open(p, "wb").write(au); return c
    L = [(i, x["clave"]) for i, x in enumerate(o)]
    c = una(next((a for a in L if not os.path.exists(f"voz/crudo/{a[1]}.mp3")), L[0]))   # la 1.ª sola: agrega la voz y fija la cuenta
    with ThreadPoolExecutor(2) as ex:
        c += sum(ex.map(una, L))
    print(f"{len(L)} frases · créditos usados: {c}")


def ajustar(d, o):
    import numpy as np, soundfile as sf
    textos(d, o); mal, ac = [], 0
    for x in o:
        k, h = x["clave"], x["hueco"]
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{d}/voz/crudo/{k}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
        a = np.frombuffer(r.stdout, np.float32); i = np.where(np.abs(a) > 10 ** (-42 / 20) * max(np.abs(a).max(), 1e-6))[0]
        a = a[max(0, i[0] - int(.04 * SR)):min(len(a), i[-1] + int(.08 * SR))]; f = len(a) / SR / h
        if f > TOPE:
            mal.append(f"{k}: {len(a) / SR:.2f} s en {h:.2f} (×{f:.2f})")
        if f > 1:
            ac += 1
            a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"atempo={min(f, TOPE):.4f}",
                              "-f", "f32le", "-"], input=a.tobytes(), capture_output=True, check=True).stdout, np.float32)
        sf.write(f"{d}/voz/final/{k}.wav", a, SR, subtype="FLOAT")
    print(f"{len(o)} frases · aceleradas: {ac} · NO CABEN: {len(mal)}"); [print("  NO CABE", m) for m in mal]
    return 1 if mal else 0


def mezclar(v, d, l):
    for f in ("fx.wav", "fx_voz.wav", "musica.wav", "ambiente.wav"):   # ambiente = citas del juego que la voz manda oír
        if os.path.exists(os.path.join(v, "audio", f)):
            shutil.copy2(os.path.join(v, "audio", f), os.path.join(d, "audio", f))
    env = dict(os.environ, PYTHONPATH=os.path.join(R, "nucleo"), PYTHONIOENCODING="utf-8")
    subprocess.check_call([sys.executable, "-X", "utf8", "-m", "mezcla"], cwd=d, env=env)
    os.makedirs(os.path.join(v, "salida"), exist_ok=True); s = os.path.join(v, "salida", f"audio_{l}.m4a")
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(d, "audio", "final.wav"), "-c:a", "aac", "-b:a", "160k", s])
    print("listo", s)


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[3] not in ("preparar", "gen", "ajustar", "mezclar"):
        raise SystemExit(__doc__)
    v, l, q = os.path.join(R, "videos", sys.argv[1]), sys.argv[2], sys.argv[3]; d = os.path.join(v, "doblaje_" + l)
    o = preparar(v, d, l)                                       # siempre al día con el timeline del video
    if q == "preparar":
        print(f"{len(o)} frases en {d}/original.json")
    sys.exit({"preparar": lambda: 0, "gen": lambda: gen(d, o), "ajustar": lambda: ajustar(d, o), "mezclar": lambda: mezclar(v, d, l)}[q]() or 0)
