import numpy as np
CHORDS=[(40,55,59,62),(45,55,60,64),(43,50,59,65),(47,54,57,63)]
BAR=2.3;PAT=[0,None,None,1,0,None,3,None,2,None,1,None,0,3,None,None];KICK=(0,6,8,14);DEC=20;OCT=0
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    def tone(f,d,dec): y=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*y)*np.exp(-y*dec)*np.minimum(1,y/.004)
    n=bp(R.normal(size=N),700,5000);n/=n.std()
    k['fx'][:]+=.03*n*np.interp(t,[0,A[1]-.2,A[1]+.1,A[4]+.5,A[4]+1,A[5]-.2,A[5]+.3,A[6]],[1,.9,0,0,1.3,1.2,.3,0])
    for q in range(20): put(A[2]+.5+q*.1,tone(300+18*q,.09,40),.09)
    put(A[3]+1.6,tone(196,.35,9),.2);put(A[3]+1.9,tone(156,.5,7),.2)
    put(A[4]+.45,tone(90,.3,14),.4);put(A[6]+3.9,tone(70,.4,10),.45)
    for q,f in enumerate((392,494,587,784)): put(A[7]+1.6+.1*q,tone(f,.5,7),.08)
    for i in range(1,8): put(A[i]-.3,whoosh(),.11)
