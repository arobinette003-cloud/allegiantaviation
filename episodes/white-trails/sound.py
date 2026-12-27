import numpy as np
CHORDS=[(48,55,64,67),(45,52,60,64),(41,53,57,64),(43,50,59,62)]
BAR=3.2;PAT=[0,None,2,None,3,None,1,None,3,2,None,None,1,None,2,None];KICK=(0,10);DEC=3.5;OCT=12
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    def tone(f,d,dec): y=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*y)*np.exp(-y*dec)*np.minimum(1,y/.004)
    w=bp(R.normal(size=N),90,700);w/=w.std();k['fx'][:]+=.03*w*np.interp(t,[0,.3,A[1],A[2],A[2]+.6,A[3]-.1,A[3]+.4,A[4],A[7],A[7]+.5,N/sr],[.3,1,.6,.6,1.3,1.2,.6,.15,.15,.7,.3])
    put(A[1]+.45,tone(150,.4,9),.35);put(A[1]+1.25,tone(784,.8,5),.13)
    for q in range(6): put(A[3]+.5+q*.36,tone(1200-150*q,.3,12),.09)
    for q in range(9): put(A[4]+2.1+q*.13,tone(1500+230*((q*5)%7),.5,9),.06)     # crystals
    for q in range(6): put(A[5]+.2+q*.25,tone(900,.05,60),.10)
    for q in range(8): put(A[6]+.4+q*.4,tone(900 if q%2 else 700,.05,60),.10)
    for i in(1,2,3,4,6,7): put(A[i]-.3,whoosh(),.10)
