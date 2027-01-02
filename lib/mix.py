"""voice + creepy bed + episode effects -> mix.wav"""
import sys,os,json,importlib.util,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
ep=sys.argv[1];sr=48000;T=json.load(open(ep+'/timing.json'));A=[x[0] for x in T];E=[x[1] for x in T];N=int((E[-1]+1.7)*sr);R=np.random.default_rng(2)
v,s0=sf.read(ep+'/vo.wav');v=resample_poly(v,sr,s0);vo=np.zeros(N);vo[:min(N,len(v))]=v[:N];bed=np.zeros((N,2));t=np.arange(N)/sr
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def put(at,x,g=1,pan=0):
    i=max(0,int(at*sr));x=x[:N-i]
    if len(x): bed[i:i+len(x),0]+=x*g*(1-max(0,pan));bed[i:i+len(x),1]+=x*g*(1+min(0,pan))
def env(n,a,d): y=np.arange(n)/sr;return np.minimum(1,y/a)*np.exp(-y*d)
def drum(f=70,d=.45): n=int(d*sr);y=np.arange(n)/sr;q=R.normal(size=n);return np.sin(2*np.pi*(f*y+f*.05*(1-np.exp(-y*30))*6))*np.exp(-y*9)+.35*bp(q,200,1800)*np.exp(-y*40)
def tap(): n=int(.09*sr);q=bp(R.normal(size=n),900,3600);return q/abs(q).max()*env(n,.001,70)+.5*np.sin(2*np.pi*190*np.arange(n)/sr)*env(n,.001,55)
def bell(f=220,d=5): n=int(d*sr);y=np.arange(n)/sr;return sum(a*np.sin(2*np.pi*f*m*y)*np.exp(-y*k) for m,a,k in((.5,.5,.5),(1,1,.7),(1.19,.6,1),(1.56,.4,1.4),(2,.5,1.6),(2.66,.3,2.4)))*np.minimum(1,y/.003)/2.5
def boom(): n=int(2.4*sr);y=np.arange(n)/sr;return np.sin(2*np.pi*(34*y+9*(1-np.exp(-y*9))))*np.exp(-y*1.7)
def riser(d=1.4): n=int(d*sr);y=np.linspace(0,1,n);q=bp(R.normal(size=n),500,4000);return q/abs(q).max()*y**3
def whoosh(): n=int(.5*sr);q=bp(R.normal(size=n),250,2200);return q/abs(q).max()*np.sin(np.linspace(0,np.pi,n))**2
def pluck(f,d=2.2): n=int(d*sr);y=np.arange(n)/sr;return (np.sin(2*np.pi*f*y)+.35*np.sin(2*np.pi*f*2.01*y)*np.exp(-y*3)+.15*np.sin(2*np.pi*f*4.1*y)*np.exp(-y*9))*np.exp(-y*2)*np.minimum(1,y/.002)
k=dict(put=put,drum=drum,tap=tap,bell=bell,boom=boom,riser=riser,whoosh=whoosh,pluck=pluck,bp=bp,A=A,E=E,N=N,R=R,t=t,sr=sr,np=np,bed=bed)
sp=importlib.util.spec_from_file_location('snd',ep+'/sound.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
# drone: detuned low strings, slowly beating
for f,g,p in m.DRONE:
    for d,pan in((-.35,-.5),(.35,.5)):
        x=sum(np.sin(2*np.pi*(f*h+d)*t+p*h)/h**1.6 for h in(1,2,3,4,5));put(0,x*(.6+.4*np.sin(2*np.pi*t/(9+p)+p)),g*.07,pan)
w=bp(R.normal(size=N),150,500);put(0,w/abs(w).max()*(.5+.5*np.sin(2*np.pi*.07*t)),.06)
m.fx(k)
ir=R.normal(size=(int(1.9*sr),2))*np.exp(-np.arange(int(1.9*sr))/sr*3.2)[:,None];ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(bed[:,i],ir[:,i])[:N] for i in(0,1)],1);bed=bed*.8+wet*.45
vw=np.stack([fftconvolve(vo,ir[:,i])[:N] for i in(0,1)],1)
e=np.convolve(abs(vo)[::48],np.ones(250)/250,'same');duck=1-.45*np.minimum(1,np.interp(np.arange(N),np.arange(len(e))*48,e)*18)
o=bed*duck[:,None]+vo[:,None]*1.15+vw*.05;f=int(.5*sr);o[-f:]*=np.linspace(1,0,f)[:,None];o/=max(1,abs(o).max()/.97);sf.write(ep+'/mix.wav',o,sr)
