]
_BAN = Image.open(os.path.join(_D, "..", "..", "canales", "arte", "nadie_lee_la_mision", "BANNER_2560x1440.jpg")).convert("RGB")


def _banner(im, t, dur=5.0):
    """banner del canal hermano a pantalla completa, con acercamiento lento hacia su letrero; entra y sale con fundido de .35 s"""
    w = 2560 / (1.0 + .28 * (t / dur) ** .8)
    h = w * 9 / 16
    cx, cy = 1280, 720 + 40 * t / dur
    cua = _BAN.transform((1920, 1080), Image.EXTENT, (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), Image.BICUBIC).convert("RGBA")
    a = max(0.0, min(1.0, t / .35, (dur - t) / .35))
    if a < 1:
        cua.putalpha(int(255 * a))
    im.paste(cua, (0, 0))


_tb = T("Estrenamos canal", k="trailer_0")
TRAILER = [pz(_tb, F1["trailer_0"] - _tb + .35, _banner, "banner Nadie Lee la Misión"),
           sello(T("está en la descripción", k="trailer_2"), "ENLACE EN LA DESCRIPCIÓN", (960, 300), dur=2.4, color=S_ORO, giro=-3)]
# ------------------------------------------------------------------ tomas Atlas (renderizadas)
