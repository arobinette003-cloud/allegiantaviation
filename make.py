"""python3 make.py episodes/<slug> voice | stills T1 T2 ... | render"""
import sys,os,json,subprocess
R=os.path.dirname(os.path.abspath(__file__));ep=os.path.abspath(sys.argv[1]);cmd=sys.argv[2];M=R+'/models'
sys.path[:0]=[R+'/lib',ep];slug=os.path.basename(ep);J=json.load(open(ep+'/script.json'))
if cmd=='voice':
    import numpy as np,soundfile as sf
    from kokoro_onnx import Kokoro
    k=Kokoro(M+'/kokoro-v1.0.int8.onnx',M+'/voices-v1.0.bin');sr=24000;pos=int(.35*sr);out=[np.zeros(pos)];tm=[]
    gaps=J.get('gaps',{})
    for n,s in enumerate(J['lines']):
        x,sr=k.create(s,voice=J.get('voice','am_onyx'),speed=J.get('speed',1),lang='en-us');x=np.squeeze(x);i=np.where(abs(x)>.01)[0];x=x[max(0,i[0]-400):i[-1]+1500]
        tm.append([pos/sr,(pos+len(x))/sr,s]);g=np.zeros(int(float(gaps.get(str(n),.5))*sr));out+=[x,g];pos+=len(x)+len(g)
    sf.write(ep+'/vo.wav',np.concatenate(out),sr);json.dump(tm,open(ep+'/timing.json','w'),indent=0)
    for n,t in enumerate(tm): print(n,round(t[0],2),round(t[1],2),t[2])
    sys.exit()
os.environ['TJ']=ep+'/timing.json'
if cmd=='render':
    subprocess.run([sys.executable,R+'/lib/mix.py',ep],check=True)
    n=os.cpu_count() or 2;P=[subprocess.Popen([sys.executable,__file__,ep,'part',str(i),str(n)]) for i in range(n)]
    assert not any([p.wait() for p in P])
    open(ep+'/l.txt','w').write(''.join(f"file part{i}.mp4\n" for i in range(n)));o=f'{R}/videos/{slug}.mp4';os.makedirs(R+'/videos',exist_ok=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i',ep+'/l.txt','-i',ep+'/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',o],check=True);print(o);sys.exit()
import cairocffi as C,creepy as D,scenes as X
def frame(t):
    s=C.ImageSurface(C.FORMAT_ARGB32,D.W,D.H);c=C.Context(s);i=max(k for k in range(len(D.S)) if D.S[k]<=t)
    D.boil(t);c.save();X.scene(c,t,i);c.restore();c.new_path();D.finish(c,t,getattr(X,'VIG',{}).get(i,.62));D.caption(c,t,getattr(X,'NOCAP',()));return s
if cmd=='stills':
    for t in map(float,sys.argv[3:]): frame(t).write_to_png(f'{ep}/still_{t:05.1f}.png')
else:
    i,n=int(sys.argv[3]),int(sys.argv[4]);N=round(D.END*D.F);tmp=f'{ep}/tmp{i}.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{D.W}x{D.H}','-r',str(D.F),'-i','-','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','25','-maxrate','7M','-bufsize','14M','-preset','faster','-threads','1','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
    for f in range(N*i//n,N*(i+1)//n): p.stdin.write(frame(f/D.F).get_data())
    p.stdin.close();sys.exit(p.wait() or os.rename(tmp,f'{ep}/part{i}.mp4'))
