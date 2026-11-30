# -*- coding: utf-8 -*-
"""Mezcla del PILOTO «Aves conscientes · la paloma» (30-nov-2026): voz Marto + música de biblioteca + SFX anclados a palabras.
Nada de API: SFX de la biblioteca y de la muestra (videos/prueba_aves_conscientes/sfx). La música se agacha sola bajo la voz.

uso:  python mezcla.py            → salida/aves_paloma_piloto_MASTER.mp4  (necesita salida/c_piloto_mudo.mp4)
"""
import json
import os
import subprocess

V = os.path.dirname(os.path.abspath(__file__))
SFXB = r"E:\FabricaAnimaciones\sfx_biblioteca"
LOC = os.path.join(V, "..", "prueba_aves_conscientes", "sfx")
MUS = r"E:\FabricaAnimaciones\musica_biblioteca\arana_amarilla__lyria_tramo1.mp3"   # curioso/cálido/juguetón, arpa y flauta
MUDO = os.path.join(V, "salida", "c_piloto_mudo.mp4")
FINAL = os.path.join(V, "salida", "aves_paloma_piloto_MASTER.mp4")

TL = json.load(open(os.path.join(V, "timeline.json"), encoding="utf-8"))
FR, ES = {}, {}
for e in TL["escenas"]:
    ES[e["id"]] = e
    for f in e["frases"]:
        FR[f["key"]] = f
w = lambda k, i: FR[k]["words"][i]["s"]
DUR = round(TL["total"] * 30) / 30


def L(n):   # sfx local de la muestra (mp3) o de la biblioteca (nombre con «__»)
    return os.path.join(SFXB, n + ".mp3") if "__" in n else os.path.join(LOC, n + ".mp3")


rate = lambda r: f"asetrate=48000*{r},aresample=48000"
PAL, ALETEO = os.path.join(SFXB, "got_joffrey__palomas.mp3"), os.path.join(SFXB, "wow_estofado_poniente__aleteo.mp3")

# (archivo, t, dB, filtro)
sfx = [
    # gancho: picotea, se infla al decir «paloma blanca»
    (L("picoteo"), 0.45, -14, ""), (L("picoteo"), 1.1, -15, rate(1.08)), (L("coo_1"), w("gancho_0", 5), -13, ""),
    # «a las 4 de la tarde»: el reloj de la iglesia da las 4
    *[(L("campana"), w("gancho_1", 0) + 0.1 + i * 0.75, -12 - i, "") for i in range(4)],
    # «cobré conciencia»: la pupila se abre + estallido de anillo
    (L("pupila"), w("gancho_1", 8), -8, ""), (L("robotaller_4apps__brillo"), w("gancho_1", 8) + 0.05, -12, ""),
    # pasa el humano del celular
    (L("pasos"), w("gancho_1", 9), -17, ""),
    # el domo del campo visual se abre
    (L("tequisquiapan__whoosh_1"), w("campo_0", 1), -14, ""), (L("brillo"), w("campo_0", 10), -16, ""),
    # el niño en el punto ciego
    (L("nino"), w("campo_1", 10) + 0.4, -16, ""), (L("picoteo"), w("campo_1", 12), -15, ""), (L("picoteo"), w("campo_1", 15), -15, ""),
    (L("tic_ojo"), w("campo_1", 16), -11, ""),
    # franja binocular
    (L("tequisquiapan__whoosh_2"), w("campo_2", 3), -16, ""),
    # «No es desconfianza. Bueno, también» → tic del ojo
    (L("tic_ojo"), w("campo_3", 22), -9, ""),
    # zonas finas: haz lejos (halcón, gato, señor con escoba) y haz cerca (migajas)
    (L("tequisquiapan__whoosh_1"), w("zonas_0", 6), -15, rate(0.9)),
    (L("graznido"), FR["zonas_0"]["words"][12]["e"] + 0.05, -18, rate(1.15)),   # después de «halcones», no encima
    (L("despertar_3am__gato"), FR["zonas_0"]["words"][13]["e"], -16, "atrim=0:1.4,afade=t=out:st=1.0:d=0.4"),
    (L("telarana_rota_short__escoba_short_tel"), w("zonas_0", 15), -14, ""),
    *[(L("picoteo"), w("zonas_1", 16) + d, -13, rate(1 + 0.04 * i)) for i, d in enumerate((0, 0.62, 1.24, 1.86))],
    # ultravioleta: cortinilla y paletas de conos
    (L("agotado_cortisol__foco"), w("uv_0", 9) - 0.2, -14, ""),
    (L("clink"), w("uv_1", 3), -17, ""), (L("clink"), w("uv_1", 7), -17, rate(1.12)),
    (L("robotaller_4apps__brillo"), w("uv_1", 9), -11, ""), (L("brillo"), w("uv_1", 11), -15, ""),
    (L("coo_2"), w("uv_2", 18), -12, ""),
    # cabeceo: patitas; en cámara lenta, patitas lentas; «empujón»
    (L("patitas"), ES["cabeceo"]["t0"] + 0.1, -16, ""),
    (L("patitas"), w("cabeceo_1", 0), -15, rate(0.6)), (L("patitas"), w("cabeceo_1", 0) + 2.6, -15, rate(0.6)),
    (L("tequisquiapan__whoosh_2"), w("cabeceo_1", 19), -14, ""),   # «empujón»
    (L("duo_promo_60__grua"), w("cabeceo_2", 7), -19, "aloop=loop=3:size=48000,afade=t=out:st=3.0:d=0.8"),
    # mito del parpadeo: foco que parpadea, sello «MITO»
    (L("arana_crias__foco_cri"), w("parpadeo_0", 7) - 0.1, -11, ""),
    (L("tequisquiapan__sello_2"), w("parpadeo_0", 9), -7, ""),
    (L("mariquitas_casa__bostezo_mar"), w("parpadeo_1", 15) + 0.5, -18, rate(0.7)),
    # memoria: tic del ojo, el señor corretea → parvada despega
    (L("tic_ojo"), w("memoria_0", 4), -10, ""),
    (L("nervio_vago__pasos"), w("memoria_1", 0) - 0.1, -13, "atrim=0:2.6,afade=t=out:st=2.0:d=0.6"),
    (L("despegue"), w("memoria_1", 0) + 0.1, -10, ""),
    (PAL, w("memoria_1", 0) + 0.15, -9, rate(1.05)), (ALETEO, w("memoria_1", 0) + 0.4, -10, ""), (PAL, w("memoria_1", 0) + 0.9, -12, rate(0.93)),
    (L("pasos"), w("memoria_1", 8) + 0.2, -16, ""),
    (L("coo_1"), w("memoria_1", 17), -11, rate(0.92)),
    # cierre: la plaza a lo lejos; «lo que oigo» → la campana suena un poquito más clara; título
    (L("coo_feliz"), ES["cierre"]["t0"] + 0.6, -15, ""),
    (L("campana"), w("cierre_0", 7) + 0.1, -9, ""),
    (L("campana"), DUR - 3.4, -13, rate(0.94)),
]


def main():
    voz = [(os.path.join(V, "voz", "final", k + ".wav"), f["t0"]) for k, f in FR.items()]
    entradas = [MUDO] + [a for a, _ in voz] + [MUS, L("tarde")] + [s[0] for s in sfx]
    for a in entradas:
        assert os.path.exists(a), a
    nv = len(voz)
    filt = []
    for i, (_, t) in enumerate(voz):
        ms = int(t * 1000)
        filt.append(f"[{i + 1}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[v{i}]")
    filt.append("".join(f"[v{i}]" for i in range(nv)) + f"amix=inputs={nv}:normalize=0,apad,atrim=0:{DUR}[voz]")
    filt.append("[voz]asplit=2[vozA][vozSC]")
    im, ia = nv + 1, nv + 2
    # música: entra suave, se agacha bajo la voz y casi calla en «Mentira» y en «lo que oigo»
    mut = (f"volume='if(between(t,{w('parpadeo_0', 9) - 0.1:.2f},{w('parpadeo_0', 9) + 0.9:.2f}),0.25,"
           f"if(between(t,{w('cierre_0', 7) - 0.2:.2f},{w('cierre_0', 7) + 2.2:.2f}),0.35,1))':eval=frame")
    filt.append(f"[{im}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{DUR},{mut},volume=-17dB,"
                f"afade=t=in:d=1.5,afade=t=out:st={DUR - 2.5}:d=2.5[mus0]")
    filt.append("[mus0][vozSC]sidechaincompress=threshold=0.03:ratio=5:attack=25:release=450[mus]")
    filt.append(f"[{ia}:a]aresample=48000,aformat=channel_layouts=stereo,aloop=loop=-1:size=2e9,atrim=0:{DUR},volume=-25dB,"
                f"afade=t=in:d=1,afade=t=out:st={DUR - 1.5}:d=1.5[amb]")
    for j, (_, t, db, ex) in enumerate(sfx):
        ms = int(t * 1000)
        filt.append(f"[{ia + 1 + j}:a]aresample=48000,aformat=channel_layouts=stereo{(',' + ex) if ex else ''},"
                    f"volume={db}dB,adelay={ms}|{ms}[s{j}]")
    filt.append("[vozA][mus][amb]" + "".join(f"[s{j}]" for j in range(len(sfx)))
                + f"amix=inputs={3 + len(sfx)}:normalize=0,atrim=0:{DUR},loudnorm=I=-14:TP=-1.5:LRA=11,"
                  f"aresample=48000,afade=t=out:st={DUR - 0.6}:d=0.6[aout]")
    args = ["ffmpeg", "-y", "-loglevel", "error"] + sum([["-i", a] for a in entradas], [])
    args += ["-filter_complex", ";".join(filt), "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
             "-movflags", "+faststart", "-shortest", FINAL]
    subprocess.run(args, check=True)
    print("ok", FINAL, DUR, f"{len(sfx)} sfx")


if __name__ == "__main__":
    main()
