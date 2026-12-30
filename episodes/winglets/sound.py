import numpy as np
# airy synth pulse in 7, lifts at the winglet reveal
CHORDS=[(54,61,66,69),(50,57,64,66),(57,61,64,68),(52,59,64,68)]
BAR=2.5;PAT=[0,2,None,3,2,None,1,3,None,2,3,None,1,None];KICK=(0,4,8,11);DEC=9;OCT=12
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    def tone(f,d,dec): y=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*y)*np.exp(-y*dec)*np.minimum(1,y/.004)
    def nz(d,a,b,dec): y=np.arange(int(d*sr))/sr;x=bp(R.normal(size=len(y)),a,b);return x/abs(x).max()*np.exp(-y*dec)*np.minimum(1,y/.03)
    n=bp(R.normal(size=N),200,1100);n/=n.std();k['fx'][:]+=.035*n*np.interp(t,[0,A[1]-.2,A[1],A[2]-.1,A[2]+1.5,A[4],A[4]+.4,A[5],A[5]+.3,N/sr],[1,1,.2,.2,1.3,1.1,.6,.5,.2,.2])*(.75+.25*np.sin(t*6))
    put(.7,tone(880,.9,5),.09);put(A[1]+.6,tone(196,.4,9),.16);put(A[1]+1.9,tone(784,.5,8),.08)
    for q in range(3): put(A[2]+1.6+q*.55,nz(.6,500,2200,2),.10)
    y=np.arange(int(1.4*sr))/sr;put(A[3]+1.9,np.sin(2*np.pi*(520*y-120*y*y))*np.exp(-y*1.2)*np.minimum(1,y/.05),.07)
    put(A[4]+1.5,tone(988,.9,5),.10);put(A[4]+1.6,tone(1319,.9,5),.07)
    put(A[5]+3.0,tone(1175,.7,6),.09)
    for q in range(11): put(A[6]+1.6+.19*q,tone(520+45*q,.15,22),.08);put(A[6]+1.45+.19*q,nz(.18,200,900,14),.09)
    put(A[7]+.35,tone(220,.35,9),.16);put(A[7]+2.0,tone(988,.5,7),.09);put(A[7]+2.13,tone(1319,.8,5),.09)
    for i in range(1,8): put(A[i]-.3,whoosh(),.09)
