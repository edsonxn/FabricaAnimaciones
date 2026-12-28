# -*- coding: utf-8 -*-
"""Imágenes limpias (sin etiquetas) de cada pieza para las lecciones del curso, dibujadas directo de su escena.
  python nucleo/curso2d/medios_lecciones.py [pieza…]   → D:/CursoFabrica/interfaz/medios/<pieza>_<n>.jpg (1280x720)"""
import base64, io, os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pinta
D = "D:/CursoFabrica/interfaz/medios/"
L = {"acuarela": {"3": 3.4, "5": 15.2, "11": 11, "16": 16.4, "19": 19.4, "24": 24, "29": 31, "31": 32.8},
     "kurz": {"2": 2.4, "6": .5, "12": 11.5, "18": 18, "23": 24.6, "31": 31, "35": 35},
     "pizarra": {"4.6": 4.4, "14": 14, "20": 20.5, "24": 27.5, "35": 35.4, "40": 40.6},
     "cuaderno": {"3": 3.6, "6": 9, "14": 14.2, "20": 20, "24": 24, "30": 30},
     "recortes": {"6": 5.5, "9": 9.5, "14": 14.5, "18": 18, "20": 21.5, "25": 25, "33": 28.6, "36": 36.5},
     "vector": {"2": 1.5, "7": 7.3, "12": 15.2, "23": 23.5, "30": 30, "34": 33.5},
     "cielo": {"3": 3.5, "14": 14.8, "40": 40.5, "48": 48.5, "53": 53.5, "60": 60, "76": 76.6, "92": 96, "104": 105, "111": 111, "129": 129}}
for p in (sys.argv[1:] or L):
    h = pinta.Hoja(pinta.html("curso_cielo2" if p == "cielo" else "curso_" + p))
    for n, t in L[p].items():
        Image.open(io.BytesIO(h.cuadro(t))).convert("RGB").resize((1280, 720), Image.LANCZOS).save(D + f"{p}_{n}.jpg", quality=88)
    if p == "cielo":  # miniatura del video, con la misma niña
        for s, A, B in (("miniatura_demo", "¿Y POR QUÉ", "NO ES VIOLETA?"), ("miniatura_demo_en", "WHY ISN'T THE", "SKY VIOLET?")):
            h.pag.evaluate("""([A,B])=>{const g=window._g;g.setTransform(1,0,0,1,0,0);cielo(g,DIA);g.save();g.beginPath();g.moveTo(1010,0);g.lineTo(1920,0);g.lineTo(1920,1080);g.lineTo(820,1080);g.closePath();g.clip();cielo(g,['#4a1fae','#8a48ea','#dcb8ff']);g.restore();KZ.nube(g,250,640,.7,{b:'#b9d9f7',sem:2});colinas(g,0,300,60);nina(g,{x:1460,y:1330,s:2.5,t:1.2,mira:[-.8,-.6],susto:1,boca:.9,brazo:.9});
              KZ.letrero(g,A,A.length>11?600:560,240,{px:A.length>11?152:190,gr:.13,col:'#fff',borde:'#12245e',u:1});KZ.letrero(g,B,600,460,{px:B.length>12?150:180,gr:.13,col:'#ffd35c',borde:'#3a1286',u:1});window._u=g.canvas.toDataURL('image/jpeg',.95)}""", [A, B])
            Image.open(io.BytesIO(base64.b64decode(h.dato("window._u").split(",", 1)[1]))).convert("RGB").resize((1280, 720), Image.LANCZOS).save(D + s + ".jpg", quality=90)
    h.cierra(); print(p, len(L[p]))
