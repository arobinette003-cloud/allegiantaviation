import numpy as np
CHORDS=[(46,53,58,61),(44,51,56,60),(42,54,58,61),(41,53,57,63)]
BAR=2.1;PAT=[0,1,None,2,3,None,2,1,None,0,3,None];KICK=(0,3,6,9);DEC=9;OCT=12
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    def tone(f,d,dec): y=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*y)*np.exp(-y*dec)*np.minimum(1,y/.005)
    # turbine: spins up in scene 3, stays under the ramp scenes
    f=np.interp(t,[0,A[2]+.5,A[2]+2.8,N/sr],[.55,.2,1,1]);g=np.interp(t,[0,1.5,A[1],A[2]+.4,A[2]+2.8,A[3]+1,A[5],A[5]+.4],[.9,.6,.25,.1,.8,1,.7,.12])
    ph=np.cumsum(f)/sr*2*np.pi;x=bp(R.normal(size=N),200,1400);x/=x.std();k['fx'][:]+=.022*g*(np.sin(ph*620)+.4*np.sin(ph*935))+.022*g*x
    put(A[1]+1.4,tone(520,.6,7),.16);put(A[1]+1.52,tone(780,.7,6),.14)
    put(A[4]+2.0,tone(660,.4,9),.16);put(A[4]+3.3,tone(110,.5,8),.45)
    put(A[5]+3.4,tone(880,.35,12),.13);put(A[6]+3.0,tone(75,.5,9),.55)
    for q in range(4): put(A[7]+.05+.12*q,tone(440+110*q,.3,14),.12)
    for i in(2,3,5,6,7): put(A[i]-.3,whoosh(),.10)
