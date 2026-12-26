import numpy as np
CHORDS=[(50,57,60,65),(46,53,58,62),(43,50,58,62),(45,52,57,61)]
BAR=2.8;PAT=[0,None,3,None,1,None,None,2,None,3,None,None];KICK=(0,7);DEC=5;OCT=12
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    def tone(f,d,dec): y=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*y)*np.exp(-y*dec)*np.minimum(1,y/.004)
    x=bp(R.normal(size=int(1.8*sr)),700,3000);x/=abs(x).max();y=np.arange(len(x))/sr;put(0,x*(.5+.5*np.sin(y*18))*np.clip((1.8-y)/.2,0,1),.17)   # roller
    put(A[1]+.9,tone(587,.6,7),.15)
    for q,f in((1.9,392),(4.05,523),(5.3,587),(6.25,659),(7.35,784)): put(A[2]+q,tone(f,.45,9),.13)
    n=R.normal(size=N);f=bp(n,120,900);f/=f.std();g=np.interp(t,[A[4]-.2,A[4]+.3,A[5]-.4,A[5]],[0,1,1,0]);k['fx'][:]+=.04*f*g*(.7+.3*np.sin(t*7)*np.sin(t*3.1))   # fire
    put(A[4]+3.4,tone(98,.6,7),.4)
    w=bp(n,80,400);w/=w.std();k['fx'][:]+=.03*w*np.interp(t,[A[5]-.1,A[5]+.4,A[6]-.2,A[6]+.1,A[6]+3.4,A[6]+3.8,A[7]-.2,A[7]],[0,1,1,.1,.1,1,1,0])
    put(A[5]+.05,.8*bp(R.normal(size=int(.6*sr)),500,4000)*np.exp(-np.arange(int(.6*sr))/sr*7),.2)      # splash
    for q in range(20):                                                                                  # audible stand-in for the ultrasonic ping
        p=A[5]+2.45+q
        if p<A[6]-.05 or A[6]+3.45<p<A[7]-.1: put(p,tone(1320,.7,6),.13)
    for i in(1,2,3,4,7): put(A[i]-.3,whoosh(),.10)
