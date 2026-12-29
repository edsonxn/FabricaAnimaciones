M=$(ls salida/*MASTER.mp4); i=0
for r in 26,12 49.5,11.5 78.5,12.5 158,10 220,4 312,12 453,8 507.5,12 532,15.5 618,31 658.5,5 677.5,15.5 714,7.4 831.5,33 894.3,6.5 926,13; do i=$((i+1)); a=${r%,*}; d=${r#*,}
ffmpeg -y -v error -ss $a -t $d -i "$M" -vf "fps=1,scale=384:-1,drawtext=fontfile='C\:/Windows/Fonts/arial.ttf':text='%{eif\:t+$a\:d}':fontsize=22:fontcolor=yellow:box=1:boxcolor=black" previews/master/$(printf %02d $i)_%02d.png; done
ls previews/master/*_*.png | sort | sed "s/^/file '/;s/$/'/;s#previews/master/##" > previews/master/l.txt
ffmpeg -y -v error -f concat -safe 0 -i previews/master/l.txt -vf "tile=8x14" previews/master/t_%d.jpg
