import numpy as np
CHORDS=[(48,55,64,67),(53,57,60,69),(50,57,65,69),(55,59,62,65)]
BAR=2.0;PAT=[0,None,2,None,None,3,2,None];KICK=(0,2,4,6);DEC=22;OCT=12
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    def suck(d):
        y=np.arange(int(d*sr))/sr;n=R.normal(size=len(y));u=y/d
        x=bp(n,250,900)*(1-u)+1.3*bp(n,900,3800)*u;x/=abs(x).max();return x*np.minimum(1,y/.06)*np.clip((1-u)/.18,0,1)
    def thud(f,d): y=np.arange(int(.3*sr))/sr;return np.sin(2*np.pi*(f*y+2*(1-np.exp(-y*40))))*np.exp(-y*d)
    put(.15,suck(1.5),.32);put(1.65,thud(75,16),.4)
    put(A[1]+1.5,thud(110,14),.5)                      # stamp
    put(A[3]+1.35,thud(180,24),.35);put(A[3]+2.3,suck(1.6),.34);put(A[3]+3.95,thud(70,14),.45)
    put(A[4]+.2,.6*bp(R.normal(size=int(1.2*sr)),2500,7000)*np.hanning(int(1.2*sr)),.12)
    put(A[6]+1.7,thud(140,22),.4);put(A[7]+1.6,thud(220,20),.3);put(A[7]+2.3,thud(110,14),.45)
    for i in(2,5,6,7): put(A[i]-.3,whoosh(),.10)
