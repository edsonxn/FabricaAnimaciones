"""31-dic: el jugador del clip abre su mapa a pantalla completa y salen franjas negras. mide [a b] = instantes con franja en los clips; arregla = rehace scene-053."""
import subprocess,sys,numpy as np,glob,shutil,os
def mide(p,extra=""):
    r=subprocess.run(f'ffmpeg -v error {extra} -i "{p}" -vf fps=10,scale=64:36 -f rawvideo -pix_fmt gray -',shell=True,capture_output=True).stdout
    a=np.frombuffer(r,np.uint8).reshape(-1,36,64); m=np.maximum(a[:,3:33,:3].mean((1,2)),a[:,3:33,-3:].mean((1,2))); c=a[:,3:33,12:50].mean((1,2))
    return [round(i/10,1) for i in range(len(m)) if m[i]<5 and c[i]>30]
if sys.argv[1]=="mide":
    for p in sys.argv[2:]:
        x=mide(p)
        if x: print(p,x)
if sys.argv[1]=="arregla":
    S="bodega/_crudo/KY6uK4GaF8c@0-95.mp4"; F="scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,fps=30,setsar=1"
    if not os.path.exists("bodega/_scene-053_con_mapa.mp4"): shutil.copy("medios/scene-053.mp4","bodega/_scene-053_con_mapa.mp4")
    subprocess.run(["ffmpeg","-v","error","-y","-ss","38.13","-t","2.6","-i",S,"-ss","62.6","-t","3.0","-i",S,"-filter_complex",f"[0:v]{F}[a];[1:v]{F}[b];[a][b]concat=n=2:v=1[v]","-map","[v]","-frames:v","162","-an","-c:v","libx264","-crf","16","-preset","medium","-pix_fmt","yuv420p","medios/scene-053.mp4"],check=True)
    print(mide("medios/scene-053.mp4"))
