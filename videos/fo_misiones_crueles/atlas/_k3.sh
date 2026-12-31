cd /c/FabricaAnimaciones/videos/fo_misiones_crueles/atlas
ffmpeg -hide_banner -i final/T1.mp4 -vf "blackdetect=d=0.05:pix_th=0.08,freezedetect=n=0.0005:d=0.5" -an -f null - 2>&1 | grep -E "black_|freeze_"
ffmpeg -y -v error -i final/T1.mp4 -vf "fps=1/1.7,scale=480:270,tile=4x5" -frames:v 1 ../previews/_camara/T1_final.jpg
echo FIN
