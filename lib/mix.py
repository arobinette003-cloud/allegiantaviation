import sys,json,os,importlib.util,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
ep=sys.argv[1]
spec=importlib.util.spec_from_file_location('sound',ep+'/sound.py');snd=importlib.util.module_from_spec(spec);spec.loader.exec_module(snd);CH=snd.CHORDS
v,_=sf.read(ep+'/vo.wav');v=resample_poly(v,2,1);sr=48000;T=json.load(open(ep+'/timing.json'));A=[x[0] for x in T]
N=int((T[-1][1]+.7)*sr);t=np.arange(N)/sr;m=np.zeros(N);fx=np.zeros(N);R=np.random.default_rng(2)
fq=lambda k:440*2**((k-69)/12);bp=lambda x,a,b:sosfilt(butter(2,[a,b],btype='band',fs=sr,output='sos'),x)
ch=CH;bar=getattr(snd,'BAR',2.2);PAT=getattr(snd,'PAT',[0,3,2,1,0,3,2,1]);KICK=getattr(snd,'KICK',(0,4));DEC=getattr(snd,'DEC',10);OCT=getattr(snd,'OCT',12)
for b in range(int(N/sr/bar)+1):
    c=ch[b%4];a=int(b*bar*sr);l=min(N-a,int((bar+.6)*sr))
    if l<=0: continue
    x=np.arange(l)/sr;e=np.minimum(1,x/.4)*np.clip((bar+.6-x)/.6,0,1)
    for k in c: m[a:a+l]+=.09*e*(np.sin(2*np.pi*fq(k)*x)+.35*np.sin(4.012*np.pi*fq(k)*x))
    for i in range(len(PAT)):
        p=a+int(i*bar/len(PAT)*sr);q=min(N-p,int(.45*sr))
        if q>0 and PAT[i] is not None: y=np.arange(q)/sr;m[p:p+q]+=.12*np.exp(-y*DEC)*np.sin(2*np.pi*fq(c[PAT[i]]+OCT)*y)
        if i in KICK and q>0: y=np.arange(q)/sr;m[p:p+q]+=.22*np.exp(-y*11)*np.sin(2*np.pi*(48*y+3*(1-np.exp(-y*30))))
m=sosfilt(butter(2,3200,fs=sr,output='sos'),m);m/=abs(m).max()
def put(at,x,g):
    p=int(at*sr);x=x[:max(0,N-p)];fx[p:p+len(x)]+=g*x
def thunder(d):
    y=np.arange(int(d*sr))/sr;w=R.normal(size=len(y));r=sosfilt(butter(2,170,fs=sr,output='sos'),w);r/=abs(r).max();k=bp(w,900,6000);k/=abs(k).max()
    return r*np.exp(-y*1.7)*np.minimum(1,y/.01)+.55*k*np.exp(-y*16)
def whoosh():
    y=np.linspace(0,1,int(.5*sr));x=bp(R.normal(size=len(y)),400,2600);return x/abs(x).max()*np.sin(np.pi*y)**2
snd.fx(globals())
v=np.pad(v,(0,max(0,N-len(v))))[:N];sf.write(ep+'/mix.wav',v/abs(v).max()*.8+(.12*m+fx)*np.minimum(1,(N/sr-t)/.6)*.95,sr)
