"""python hoja_ad.py → previews/antes_despues_escenarios.jpg (plaza, alcaldía, cementerio, final)."""
from PIL import Image, ImageDraw, ImageFont
P = [("Plaza, bajando de la alcaldía · 0:44", "aj8/a3d_viejo_plaza_44.80", "aj14/a3d_plaza_44.80"), ("Plaza, Bram · 1:20", "aj8/a3d_viejo_plaza_80.70", "aj14/a3d_plaza_80.70"),
     ("Alcaldía de día · 17:44", "aj8/a3d_viejo_alcaldia3_1064.00", "aj14/a3d_alcaldia3_1064.00"), ("El salón detrás de Nela · 17:50", "aj8/a3d_viejo_alcaldia3_1070.22", "aj14/a3d_alcaldia3_1070.22"),
     ("Cementerio · 6:26", "aj8/a3d_viejo_cementerio_386.53", "aj6/a3d_cementerio_386.53"), ("Final (la cámara también cambió) · 21:29", "aj10/a3d_viejo_final_1289.21", "aj13/a3d_final_1289.21")]
W, H, T = 1200, 675, 64; f = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 36); S = Image.new("RGB", (2 * W + 20, len(P) * (H + T) + 70), (18, 18, 22)); d = ImageDraw.Draw(S)
d.text((20, 12), "ANTES", font=f, fill=(255, 200, 120)); d.text((W + 40, 12), "DESPUÉS", font=f, fill=(140, 230, 160))
for i, (t, a, b) in enumerate(P):
    y = 70 + i * (H + T); d.text((20, y + 8), t, font=f, fill="white")
    for x, q in ((0, a), (W + 20, b)): S.paste(Image.open(f"previews/{q}.jpg").convert("RGB").resize((W, H), Image.LANCZOS), (x, y + T))
S.save("previews/antes_despues_escenarios.jpg", quality=88); print(S.size)
