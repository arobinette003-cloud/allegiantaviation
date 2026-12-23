import numpy as np
CHORDS=[(50, 57, 62, 65), (46, 58, 62, 65), (53, 57, 60, 65), (48, 55, 60, 64)]
def fx(k):
    put,thunder,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','thunder','whoosh','A','N','R','bp','t','sr')]
    put(0,thunder(3),.55);put(A[4]+.7,thunder(1.8),.25);put(A[5]+1.6,thunder(2.2),.55);put(A[6]+.8,thunder(1),.2)
    r=bp(R.normal(size=N),1200,7000);k['fx'][:]+=.02*r/r.std()*.5*(t<A[6])
    for i in(5,6,7): put(A[i]-.35,whoosh(),.12)
