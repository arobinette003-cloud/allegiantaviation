import numpy as np
CHORDS=[(53,57,60,64),(50,57,60,65),(55,58,62,65),(48,58,60,64)]
BAR=2.6;PAT=[0,None,2,3,None,2,1,None,3,2,None,1];KICK=(0,6);DEC=16;OCT=24
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    # soft cabin hum, muffled while the ear is blocked
    r=bp(R.normal(size=N),120,500);k['fx'][:]+=.018*r/r.std()*.6
    def pop(f,g):
        y=np.arange(int(.12*sr))/sr;put_=np.sin(2*np.pi*(f*y+f*.05*(1-np.exp(-y*60))))*np.exp(-y*38);return g*put_
    for at in(A[5]+.35,A[5]+.95,A[5]+1.5): put(at,pop(420,1),.18)
    put(A[5]+3.6,pop(240,1),.75);put(A[5]+3.62,pop(700,1),.3)
    for i in(1,2,3,6): put(A[i]-.35,whoosh(),.11)
