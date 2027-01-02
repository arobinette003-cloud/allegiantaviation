import numpy as np
# warm, rising marimba in six; each chord climbs, like the plane
CHORDS=[(48,55,62,64),(50,57,62,65),(52,59,64,67),(53,60,64,69)]
BAR=2.16;PAT=[0,2,1,3,2,None];KICK=(0,);DEC=12;OCT=24
def fx(k):
    put,whoosh,A,N,R,bp,t,sr,T=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr','T')]
    at=lambda i,w:A[i]+(T[i][1]-A[i])*T[i][2].index(w)/len(T[i][2])
    def tone(f,d,dec): y=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*y)*np.exp(-y*dec)*np.minimum(1,y/.004)
    def nz(d,a,b,dec): y=np.arange(int(d*sr))/sr;x=bp(R.normal(size=len(y)),a,b);return x/abs(x).max()*np.exp(-y*dec)*np.minimum(1,y/.03)
    paper=lambda:nz(.22,1500,8000,16)
    w=bp(R.normal(size=N),150,800);w/=w.std();k['fx'][:]+=.03*w*np.interp(t,[0,A[1]-.2,A[1]+.3,A[2]-.2,A[2],A[3],A[7],N/sr],[.8,.8,2.2,2.0,.4,.8,.5,.5])
    y=np.arange(int(1.6*sr))/sr;put(.1,np.sin(2*np.pi*(700*y-140*y*y))*np.exp(-y*1.5)*np.minimum(1,y/.05),.06)
    for i in range(1,8): put(A[i]-.2,paper(),.16)
    put(at(1,'Pushing'),nz(2.2,90,500,.6),.16)
    for q in range(10): put(A[2]+.1+q*.12,tone(392+44*q,.1,35),.06)
    put(at(2,'only'),tone(784,.7,6),.10);put(at(2,'only')+.1,tone(1175,.8,5),.08)
    put(at(3,'less drag'),nz(1.4,500,4000,1.6),.12);put(at(3,'fast'),tone(988,.6,7),.08)
    y=np.arange(int(1.5*sr))/sr;put(at(4,'around'),np.sin(2*np.pi*(900*y-200*y*y))*np.minimum(1,y/.1)*np.clip((1.5-y)/.3,0,1),.05);put(at(4,'around')+1.5,tone(1568,.8,6),.07)
    put(at(4,'and jet'),nz(3,250,1400,.3),.08)
    for d in(.1,1.3): put(A[5]+d,nz(1.4,50,220,2),.25)
    y=np.arange(int(1.4*sr))/sr;put(A[6]+.1,np.sin(2*np.pi*(220*y+110*y*y))*np.minimum(1,y/.2)*np.clip((1.4-y)/.2,0,1),.07)
    put(at(6,'Because'),np.sin(2*np.pi*(440*y-120*y*y))*np.exp(-y*1.5),.08);put(at(6,'wings'),paper(),.16);put(at(6,'engines'),paper(),.16)
    s7=at(7,'step up');d=T[7][1]-s7+.1
    for q,f in enumerate((523,659,784)): put(s7+d*((q+1)*270-190)/715,tone(f,.9,4),.11)
