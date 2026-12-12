# -*- coding: utf-8 -*-
"""Contestar comentarios de YouTube desde un borrador APROBADO por el usuario (RGC §R18, estilo_secuencia_yt.md § COMENTARIOS 3).

  python nucleo/responder_comentarios.py canales/comentarios/respuestas_<fecha>.json [--canal <alias>] [--seco]

El JSON es una lista de {canal, id, autor, comentario, respuesta, enviado}. Por cada uno sin `enviado`:
comprueba que el hilo siga sin respuesta del canal, publica con comments.insert (parentId = id; 50 unidades)
y espera 25-60 s al azar (filtro de spam). Anota `enviado` (fecha o "omitido: …") en el mismo JSON tras cada envío,
así un corte se retoma donde quedó. Sin enlaces ni «suscríbete»; nunca respuestas idénticas.
"""
import datetime as dt
import json
import random
import sys
import time

try:
    import youtube as yt
except ImportError:
    from nucleo import youtube as yt


def ya_contestado(cid, com_id):
    r = yt.api(cid, "GET", "/comments", params=dict(part="snippet", parentId=com_id, maxResults=100))
    return any(c["snippet"].get("authorChannelId", {}).get("value") == cid for c in r.get("items", []))


def main():
    args = sys.argv[1:]
    ruta = args[0]
    seco = "--seco" in args
    solo = args[args.index("--canal") + 1] if "--canal" in args else None
    lista = json.load(open(ruta, encoding="utf-8"))
    textos = [x["respuesta"] for x in lista]
    assert len(set(textos)) == len(textos), "hay respuestas idénticas"
    assert not any("http" in t or "suscr" in t.lower() for t in textos), "sin enlaces ni «suscríbete»"
    pend = [x for x in lista if not x.get("enviado") and (not solo or x["canal"] == solo)]
    print(f"{len(pend)} por enviar")
    for i, x in enumerate(pend):
        cid = yt.resolver_canal(x["canal"])
        print(f"[{i + 1}/{len(pend)}] {x['canal']} {x['autor']}: {x['respuesta'][:70]}", flush=True)
        if seco:
            continue
        try:
            if ya_contestado(cid, x["id"]):
                x["enviado"] = "omitido: ya tenía respuesta del canal"
            else:
                yt.api(cid, "POST", "/comments", params=dict(part="snippet"),
                       json={"snippet": {"parentId": x["id"], "textOriginal": x["respuesta"]}})
                x["enviado"] = dt.datetime.now().isoformat(timespec="seconds")
        except Exception as e:      # comentario borrado, token caducado…: se anota y se sigue
            x["enviado"] = None
            x["error"] = str(e)[:300]
            print("   ERROR", x["error"], flush=True)
        json.dump(lista, open(ruta, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        if i < len(pend) - 1:
            time.sleep(random.uniform(25, 60))
    ok = sum(1 for x in lista if x.get("enviado") and not str(x["enviado"]).startswith("omitido"))
    print(f"listo: {ok} enviadas, {sum(1 for x in lista if x.get('error') and not x.get('enviado'))} con error")


if __name__ == "__main__":
    main()
