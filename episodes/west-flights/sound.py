import numpy as np
CHORDS=[(53,60,64,67),(52,59,62,67),(50,57,60,65),(48,58,60,64)]
BAR=2.2;PAT=[3,None,2,None,1,2,None,3,None,1,2,None];KICK=(0,5,6);DEC=8;OCT=12
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    def tone(f,d,dec): y=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*y)*np.exp(-y*dec)*np.minimum(1,y/.004)
    n=bp(R.normal(size=N),250,1400);n/=n.std();g=.6+.4*np.sin(t*1.9)*np.sin(t*.7+1)
    k['fx'][:]+=.035*n*g*np.interp(t,[0,A[2]-.2,A[2]+.4,A[4]-.2,A[4],A[5],A[6],A[7]-.2,A[7]+.3],[.2,.2,1.2,1.3,.2,.6,1.3,.8,1.2])
    for q in range(8): put(A[0]+.3+q*.55,tone(1100 if q%2 else 880,.05,70),.09)
    put(A[1]+.9,tone(150,.4,8),.25)
    for q in range(10): put(A[4]+.3+q*.42,tone(120,.08,45),.18)
    for q,f in enumerate((349,440,523)): put(A[7]+1.6+.12*q,tone(f,.6,6),.08)
    for i in range(1,8): put(A[i]-.3,whoosh(),.12)
