import numpy as np
# sneaky detective jazz: chromatic minor walk, plucked bass feel, brushed hits, and a synthetic pump "bark"
CHORDS=[(38,53,57,60),(37,52,56,61),(36,51,57,60),(43,53,59,62)]
BAR=2.6;PAT=[0,None,1,None,0,2,None,1];KICK=(0,2,4,6);DEC=8;OCT=0
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    def tone(f,d,dec): y=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*y)*np.exp(-y*dec)*np.minimum(1,y/.004)
    def nz(d,a,b,dec): y=np.arange(int(d*sr))/sr;x=bp(R.normal(size=len(y)),a,b);return x/abs(x).max()*np.exp(-y*dec)*np.minimum(1,y/.01)
    def bark(d=.3):   # sawing pump surge: buzzy tone that swoops up then down
        y=np.arange(int(d*sr))/sr;f=190+190*np.sin(np.pi*np.minimum(1,y/d))**.7;ph=2*np.pi*np.cumsum(f)/sr
        s=sum(np.sin(n*ph)/n for n in range(1,12));s=bp(s+.5*R.normal(size=len(y)),260,1900);return s/abs(s).max()*np.sin(np.pi*y/d)**.6
    for x in (.25,.95,1.65,2.9,3.6): put(x,bark(),.20)
    thud=lambda:tone(85,.35,11)
    put(A[1]+.6,thud(),.4);put(A[1]+.6,nz(.15,500,3000,22),.16);put(A[1]+2.3,tone(294,.9,4),.12);put(A[1]+2.3,tone(415,.9,4),.10)
    y=np.arange(int(1.9*sr))/sr;w=bp(R.normal(size=len(y)),500,1800);put(A[1]+2.9,w/abs(w).max()*np.sin(np.pi*y/1.9),.07)
    w=bp(R.normal(size=int(2.4*sr)),300,1200);put(A[2],w/abs(w).max()*np.hanning(len(w)),.10)
    for d in(2.65,3.75,4.35): put(A[2]+d,nz(.12,700,4000,26),.16);put(A[2]+d,tone(140,.2,18),.2)
    put(A[3]+1.95,tone(440,.6,6),.11);put(A[3]+2.65,tone(587,.6,6),.11)
    y=np.arange(int(1.5*sr))/sr;put(A[4]+2.3,np.sin(2*np.pi*(260*y-70*y*y))*np.exp(-y*1.4)*np.minimum(1,y/.05),.10);put(A[4]+4.7,tone(208,.5,6),.15)
    put(A[5]+.55,bark(.45),.17)
    for a in np.arange(1.1,3.5,.16): put(A[5]+a,tone(300+110*(a-1.1),.07,35),.05)
    put(A[6],bark(.8),.09);put(A[6]+2.15,bark(.6),.09)
    for a in(3.47,3.97,4.42): put(A[6]+a,bark(.26),.15)
    put(A[7]+.15,nz(.12,700,4000,26),.14);put(A[7]+.8,thud(),.4);put(A[7]+1.7,tone(587,.8,5),.1);put(A[7]+1.85,tone(740,.8,5),.1);put(A[7]+2.0,tone(880,1.0,4),.1)
    for i in range(1,8): put(A[i]-.3,whoosh(),.06)
