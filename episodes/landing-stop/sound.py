import numpy as np
CHORDS=[(45,57,60,64),(41,53,57,60),(48,55,60,64),(43,55,59,62)]
BAR=1.72;PAT=[0,2,3,2,1,2,3,1];KICK=(0,2,4,6);DEC=11;OCT=12
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    def sq(f,d,dec): y=np.arange(int(d*sr))/sr;return np.tanh(3*np.sin(2*np.pi*f*y))*np.exp(-y*dec)*np.minimum(1,y/.004)
    def tone(f,d,dec): y=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*y)*np.exp(-y*dec)*np.minimum(1,y/.004)
    n=R.normal(size=N);r=bp(n,90,900);r/=r.std();k['fx'][:]+=.035*r*np.interp(t,[0,A[1],A[5]+.6,A[5]+1.5,A[6],A[6]+3.5,A[7],A[7]+.3],[.7,.7,.7,2.0,1.7,1.4,.5,.2])
    y=np.arange(int(.45*sr))/sr;put(A[1]+.15,np.sin(2*np.pi*(900*y+500*y*y))*np.exp(-y*9)*.6+.4*bp(R.normal(size=len(y)),900,3000)*np.exp(-y*9),.2)   # tire chirp
    put(A[1]+.75,tone(110,.4,10),.4)
    for q,f in enumerate((523,659,784)): put(A[1]+2.85+.08*q,sq(f,.18,14),.05)
    for q in range(8): put(A[4]+.3+q*.38,tone(170,.12,30),.28)
    for q in range(3): put(A[7]+1.7+.3*q,sq((523,659,880)[q],.3,9),.055)
    for i in(2,3,4,5,6,7): put(A[i]-.3,whoosh(),.10)
