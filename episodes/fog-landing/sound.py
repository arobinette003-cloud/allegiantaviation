import numpy as np
# slow, misty suspended chords with a sonar-like pulse
CHORDS=[(45,57,60,71),(41,57,64,67),(48,55,64,71),(43,55,62,69)]
BAR=3.2;PAT=[3,None,None,2,None,3,None,None,1,None];KICK=(0,5);DEC=4;OCT=12
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    def tone(f,d,dec): y=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*y)*np.exp(-y*dec)*np.minimum(1,y/.004)
    def nz(d,a,b,dec): y=np.arange(int(d*sr))/sr;x=bp(R.normal(size=len(y)),a,b);return x/abs(x).max()*np.exp(-y*dec)*np.minimum(1,y/.05)
    y=np.arange(N)/sr;w=bp(R.normal(size=N),120,500);put(0,w/abs(w).max()*(.6+.4*np.sin(2*np.pi*.13*y)),.07)   # cockpit air
    put(0,tone(110,2.4,1.2),.14);put(2.95,tone(740,.9,4),.07)
    put(A[1]+.9,tone(523,1.2,3.5),.11);put(A[1]+1.35,tone(784,1.2,3.5),.11)
    put(A[2]+1.5,tone(1047,.6,7),.09);put(A[2]+3.1,tone(784,.7,6),.09)
    put(A[3]+.5,tone(330,.6,6),.11);put(A[3]+2.9,nz(1.8,150,1400,.8),.16)
    for j,d in enumerate((1.55,2.1,2.6)): put(A[4]+d,tone(880,.14,24),.11)
    put(A[4]+3.1,tone(1175,.3,12),.1);put(A[4]+3.35,tone(1568,.6,7),.1)
    put(A[5]+1.1,tone(440,.6,7),.11);put(A[5]+2.9,tone(660,.6,7),.11)
    for j in range(5): put(A[6]+.2+j*.72,tone(1320,.35,11),.06)
    put(A[6]+4.15,nz(.5,900,5000,9),.16);put(A[6]+4.17,tone(70,.5,9),.3)
    put(A[7]+.7,tone(1047,.7,6),.1);put(A[7]+1.6,tone(784,1.4,3),.1);put(A[7]+1.75,tone(1175,1.4,3),.08)
    for i in range(1,8): put(A[i]-.3,whoosh(),.06)
