for _n_, _f in list(globals().items()):
    if _n_.startswith("at_") and callable(_f): TOMAS[_n_] = _f

NUBES = lambda op=.4: (lambda a, b: [dict(tipo="nubes_mapa", dy=9, op=op, velocidad=.5)])


def parejas_repetidas():
    usos = {}
    for n in LISTA:
        for c in json.load(open(os.path.join(AQUI, "tomas", n + ".json"), encoding="utf-8"))["capas"]:
            if c.get("tipo") == "letrero": usos.setdefault((c["estilo"], c["entrada"]), set()).add(n)
    for p, q in usos.items():
        if len(q) > 1: print("  LETRERO REPETIDO", p, sorted(q))


LARGOS = {"piedra_sube", "flauta", "ventisca", "marea", "cuerda", "cuero", "remo", "chapuzon", "latido", "aviso", "tension", "fuego_carga", "rayo_carga", "fallo"}   # estos EMPIEZAN en t; los demás ponen su golpe en t


def esc_sfx(n):
    """salida/<n>_sfx.json: [{t (s LOCAL en que se dispara el archivo), sonido (ruta), volumen}]; lo que cae dentro de un clip real se quita"""
    f = os.path.join(AQUI, "sfx", "picos.json"); P = json.load(open(f)) if os.path.exists(f) else {}; g0, g1 = LISTA[n]; L = []
    for t, s, v in sorted(SFX.get(n, []), key=lambda q: float(q[0])):
        if any(float(a) - .1 < float(t) < float(b) - .1 for a, b, _ in VENTANAS.get(n, [])): continue
        x = float(t) - g0 - (0 if s in LARGOS else P.get(s, 0))
        L.append(dict(t=round(max(0, x), 3), sonido=f"videos/tes_desaparecidos/atlas/sfx/listo/{s}.wav", volumen=v))
    os.makedirs(os.path.join(AQUI, "salida"), exist_ok=True)
    json.dump(L, open(os.path.join(AQUI, "salida", n + "_sfx.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def main():
    ped = sys.argv[1:] or list(TOMAS)
    pl = os.path.join(AQUI, "tomas", "_lista.json"); pv = os.path.join(AQUI, "tomas", "_ventanas.json")
    vl = json.load(open(pl, encoding="utf-8")) if os.path.exists(pl) else {}
    vv = json.load(open(pv, encoding="utf-8")) if os.path.exists(pv) else {}
    for n in ped:
        TOMAS[n]()
        print(f"  {n:10s} {LISTA[n][0]:7.2f}-{LISTA[n][1]:7.2f}  {LISTA[n][1] - LISTA[n][0]:5.2f} s  clips {[[round(float(a), 2), round(float(b), 2)] for a, b, _ in VENTANAS.get(n, [])]}")
    vl.update(LISTA); vl = {k: v for k, v in sorted(vl.items(), key=lambda q: q[1][0]) if k in TOMAS}
    vv.update({n: [[round(float(a), 3), round(float(b), 3), k] for a, b, k in VENTANAS.get(n, [])] for n in ped}); vv = {k: v for k, v in vv.items() if k in TOMAS and v}
    json.dump(vl, open(pl, "w", encoding="utf-8"), indent=1); json.dump(vv, open(pv, "w", encoding="utf-8"), indent=1)
    json.dump([dict(id=k, de=v[0], a=v[1], mp4=f"videos/tes_desaparecidos/atlas/salida/{k}.mp4") for k, v in vl.items()], open(os.path.join(AQUI, "_lista.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    import sfx_auto; [sfx_auto.pista(n) for n in ped]      # sonidos originales sacados de las capas
    LISTA.update(vl); parejas_repetidas()
    t = sum(b - a for a, b in vl.values()); q = sum(b - a for l in vv.values() for a, b, _ in l); T = TL.get("total") or max(E(k) for k in FRASES)
    ini = sum(max(0, min(b, .35 * T) - a) for a, b in vl.values())
    print(f"  tomas {t:.1f} s − clips {q:.1f} = {t - q:.1f} s a la vista = {100 * (t - q) / T:.1f} % de {T:.0f} s · en el primer 35 %: {100 * ini / t:.0f} % · fin {max(b for _, b in vl.values()) / T * 100:.0f} %")


if __name__ == "__main__":
    main()
