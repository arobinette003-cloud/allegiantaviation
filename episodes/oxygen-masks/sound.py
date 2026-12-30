import numpy as np
# light lounge vibe, like an old in-flight film
CHORDS=[(50,57,61,64),(47,54,57,62),(52,55,59,62),(45,55,59,61)]
BAR=2.05;PAT=[None,2,None,3,None,2,1,None,None,3,None,1];KICK=(0,6,9);DEC=7;OCT=12
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    def tone(f,d,dec): y=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*y)*np.exp(-y*dec)*np.minimum(1,y/.004)
    def nz(d,a,b,dec): y=np.arange(int(d*sr))/sr;x=bp(R.normal(size=len(y)),a,b);return x/abs(x).max()*np.exp(-y*dec)*np.minimum(1,y/.01)
    for q in range(3): put(.02+q*.07,nz(.12,300,2500,30),.4);put(.05+q*.07,tone(150,.25,16),.3)
    for f in(740,587): put(.35 if f==740 else .75,tone(f,1.0,4),.08)
    put(A[1]+.95,tone(180,.3,12),.25);
    for q in range(4): put(A[1]+2.0+.12*q,tone(660+110*q,.3,12),.08)
    put(A[2]+.45,nz(.4,600,3000,6),.10);put(A[2]+.95,nz(.05,1500,7000,80),.4);put(A[2]+1.0,nz(2.4,1500,6000,1.2),.06)
    put(A[3]+.5,nz(4,900,4500,.35),.045)
    for q in range(8): put(A[4]+.3+q*.18,tone(400+60*q,.12,25),.06)
    put(A[4]+3.7,tone(784,.6,7),.08);put(A[5]+1.7,nz(2.4,1500,5000,.6),.05)
    for q in range(8): put(A[6]+.2+q*.16,tone(1100,.04,80),.06)
    y=np.arange(int(2.3*sr))/sr;put(A[6]+2.0,np.sin(2*np.pi*(420*y-60*y*y))*np.sin(np.pi*y/2.3),.045)
    put(A[7]+1.75,tone(784,.5,8),.10);put(A[7]+3.0,tone(1047,.7,6),.10)
    for i in range(1,8): put(A[i]-.3,whoosh(),.07)
