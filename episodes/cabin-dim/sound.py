import numpy as np
CHORDS=[(49,56,59,64),(45,52,56,61),(47,54,59,63),(44,51,56,59)]
BAR=3.6;PAT=[0,None,1,2,None,3,None,2,1,None,None,3];KICK=(0,8);DEC=6;OCT=24
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    def tone(f,d,dec): y=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*y)*np.exp(-y*dec)*np.minimum(1,y/.004)
    n=bp(R.normal(size=N),120,700);n/=n.std();k['fx'][:]+=.03*n*np.interp(t,[0,A[1]-.2,A[1],A[5]-.2,A[5],A[7],A[7]+3],[1,1,.2,.2,.9,.9,.6])
    def click(): y=np.arange(int(.05*sr))/sr;return bp(R.normal(size=len(y)),1500,7000)*np.exp(-y*120)
    for q in range(6): x=click();put(.42+q*.15,x/abs(x).max(),.16)
    put(.4,tone(660,.9,5),.10);put(.75,tone(523,1.0,5),.10)
    x=click();put(A[2]+1.75,x/abs(x).max(),.35)
    for q in range(12): put(A[3]+.15+q*.2,tone(900+30*q,.05,70),.05)
    put(A[3]+2.5,tone(988,.8,5),.09)
    for q in range(10): put(A[4]+.9+q*.2,tone(1200,.04,80),.07)
    put(A[4]+2.8,tone(1319,.6,6),.09)
    put(A[5]+3.0,tone(784,.6,7),.09);put(A[5]+3.85,tone(988,.6,7),.09)
    for q,f in enumerate((659,831,988)): put(A[7]+1.9+.13*q,tone(f,.8,5),.08)
    for i in(1,2,3,4,5,6,7): put(A[i]-.3,whoosh(),.09)
