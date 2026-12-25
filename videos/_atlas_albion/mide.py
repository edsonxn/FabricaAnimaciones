# nivel por segundo de la mezcla contra la voz sola
import subprocess,sys,numpy as np
def r(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,stdin=subprocess.DEVNULL).stdout,np.float32)
m=r(sys.argv[1]); v=r('voz/voz.wav'); f=r(sys.argv[2]) if len(sys.argv)>2 else None
db=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-6) if len(y) else -99
print(len(m)/16000,'| s:mezcla/voz'+('/fondo' if f is not None else '')); print(' '.join(f'{i}:{db(m[i*16000:(i+1)*16000]):.0f}/{db(v[i*16000:(i+1)*16000]):.0f}'+(f'/{db(f[i*16000:(i+1)*16000]):.0f}' if f is not None else '') for i in range(32)))
