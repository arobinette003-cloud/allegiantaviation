import numpy as np
CHORDS=[(45,57,60,64),(45,57,62,65),(41,53,60,65),(40,52,59,68)]
BAR=1.8;PAT=[0,None,0,3,None,2,0,None];KICK=(0,3,4,6);DEC=18;OCT=0
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    y=np.arange(int(.35*sr))/sr
    def thud(f,d): return np.sin(2*np.pi*(f*y+2.5*(1-np.exp(-y*45))))*np.exp(-y*d)
    def clank(f): return (np.sin(2*np.pi*f*y)+.6*np.sin(2*np.pi*f*2.76*y)+.35*np.sin(2*np.pi*f*5.4*y))*np.exp(-y*24)
    for q in(.15,.75,1.35,1.95): put(q,clank(260),.14);put(q,thud(85,18),.3)     # tugging
    put(A[1]+.1,thud(60,9),.7)
    put(A[2]+3.0,thud(95,14),.45)
    for q in range(16): put(A[3]+.3+q*.13,clank(500+40*q),.045)
    for q in range(6): put(A[4]+.35+q*.33,thud(75,13),.45)                       # cars landing
    put(A[5]+4.0,thud(55,9),.65);put(A[5]+6.2,thud(170,18),.35)
    for q in(1.1,1.4,1.7): put(A[6]+q,np.sin(2*np.pi*760*y)*np.exp(-y*9)*np.minimum(1,y/.005),.13)
    n=bp(R.normal(size=N),90,500);k['fx'][:]+=.016*n/n.std()                      # cabin rumble
    for i in(2,3,5,7): put(A[i]-.3,whoosh(),.11)
