"""python3 make.py episodes/<slug> voice | stills T1 T2 ... | render"""
import sys,os,json,subprocess
R=os.path.dirname(os.path.abspath(__file__));ep=os.path.abspath(sys.argv[1]);cmd=sys.argv[2];M=R+'/models'
sys.path[:0]=[R+'/lib',ep];slug=os.path.basename(ep)
if cmd=='voice':
    import numpy as np,soundfile as sf
    from kokoro_onnx import Kokoro
    k=Kokoro(M+'/kokoro-v1.0.int8.onnx',M+'/voices-v1.0.bin');out=[];tm=[];pos=0
    for s in json.load(open(ep+'/script.json'))['lines']:
        x,sr=k.create(s,voice='am_michael',speed=1.08,lang='en-us');x=np.squeeze(x);i=np.where(abs(x)>.01)[0];x=x[max(0,i[0]-400):i[-1]+1500]
        tm.append([pos/sr,(pos+len(x))/sr,s]);g=np.zeros(int(.28*sr));out+=[x,g];pos+=len(x)+len(g)
    sf.write(ep+'/vo.wav',np.concatenate(out),sr);json.dump(tm,open(ep+'/timing.json','w'),indent=0);print(tm);sys.exit()
os.environ['TJ']=ep+'/timing.json'
if cmd=='render':
    subprocess.run([sys.executable,R+'/lib/mix.py',ep],check=True)
    P=[subprocess.Popen([sys.executable,__file__,ep,'part',str(i)]) for i in(0,1)]
    assert not any([p.wait() for p in P])
    open(ep+'/l.txt','w').write("file part0.mp4\nfile part1.mp4\n");o=f'{R}/videos/{slug}.mp4';os.makedirs(R+'/videos',exist_ok=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i',ep+'/l.txt','-i',ep+'/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',o],check=True);print(o);sys.exit()
import cairocffi as C,draw as D,scenes as X
def frame(t):
    s=C.ImageSurface(C.FORMAT_ARGB32,D.W,D.H);c=C.Context(s);i=max(k for k in range(len(D.S)) if D.S[k]<=t);X.scene(c,t,i);d=(t-D.S[i])/.2
    if i and d<1 and X.GROUP[i]!=X.GROUP[i-1]: c.push_group();X.scene(c,D.S[i]-1e-3,i-1);c.pop_group_to_source();c.paint_with_alpha(1-d)
    c.new_path();D.caption(c,t);return s
if cmd=='stills':
    for t in map(float,sys.argv[3:]): frame(t).write_to_png(f'{ep}/still_{t:05.1f}.png')
else:
    i=int(sys.argv[3]);N=round(D.END*D.F);tmp=f'{ep}/tmp{i}.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{D.W}x{D.H}','-r',str(D.F),'-i','-','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','18','-preset','veryfast','-threads','1','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
    for f in range(N*i//2,N*(i+1)//2): p.stdin.write(frame(f/D.F).get_data())
    p.stdin.close();sys.exit(p.wait() or os.rename(tmp,f'{ep}/part{i}.mp4'))
