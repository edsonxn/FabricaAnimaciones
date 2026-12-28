import cv2, subprocess, os
from multiprocessing import Pool
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from grade import grade, LOOKS, W, H
def f(a): return grade(a[1], LOOKS['FINAL'], a[0]).tobytes()
def cuadros():
    c = cv2.VideoCapture('limpio.mkv'); i = 0
    while True:
        ok, im = c.read()
        if not ok: return
        yield i, im; i += 1
if __name__ == '__main__':
    p = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-i','original.mp4','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','copy','-movflags','+faststart','salida/cerro_color_MASTER.mp4'], stdin=subprocess.PIPE)
    n = 0
    with Pool(6) as q:
        for b in q.imap(f, cuadros(), 2): p.stdin.write(b); n += 1
    p.stdin.close(); print('cuadros', n, 'rc', p.wait())
