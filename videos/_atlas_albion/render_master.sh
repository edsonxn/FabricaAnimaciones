set -e
cd /c/FabricaAnimaciones
python nucleo/atlas3d/render.py videos/_atlas_albion/atlas/tomas/albion_robo.json videos/_atlas_albion/previews/_toma.mp4
cd videos/_atlas_albion; mkdir -p salida; export PYTHONIOENCODING=utf-8
python -X utf8 letras.py previews/_toma.mp4 previews/_letras.mp4
python -X utf8 audio.py mezcla previews/_letras.mp4 salida/albion_prueba_30s_MASTER.mp4
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate -of csv=p=0 salida/albion_prueba_30s_MASTER.mp4
ffmpeg -hide_banner -i salida/albion_prueba_30s_MASTER.mp4 -af loudnorm=print_format=summary -vf blackdetect=d=.2:pix_th=.05 -f null - 2>&1 | grep -i "Input Int\|Input True\|black_start" || true
ffmpeg -v error -y -i salida/albion_prueba_30s_MASTER.mp4 -vf "fps=1/2,scale=640:-1,tile=4x4" -frames:v 1 previews/_master.jpg
python -X utf8 -c "import whisper; r=whisper.load_model('small').transcribe('salida/albion_prueba_30s_MASTER.mp4',language='en'); print('OIDO:',r['text'])"
