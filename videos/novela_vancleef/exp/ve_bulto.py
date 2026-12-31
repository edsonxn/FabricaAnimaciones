import sys; sys.path[:0]=['.']
import traza; from PIL import Image
S=Image.new("RGB",(1440,810))
for i,(g,o,q,f) in enumerate((("bulto",(-2.45,2.25,2.4),(-4.7,1.6,4.4),34),("bulto_ojos",(-3.85,1.85,4.94),(-4.85,1.74,4.99),28),("bulto_ojos",(-2.45,2.25,2.4),(-4.7,1.6,4.4),34),("bulto",(-3.2,1.7,3.0),(-4.9,1.5,3.7),34))):
    S.paste(traza.foto([("set/camarote.glb",0,0,0,0,1,None),(f"set/{g}.glb",-4.95,1.46,4.45,0,1,None)],o,q,f,720,405,amb=.9),((i%2)*720,(i//2)*405))
S.save("previews/_bulto.jpg")
