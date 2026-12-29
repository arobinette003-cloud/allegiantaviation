import numpy as np
CHORDS=[(43,55,59,62),(48,55,60,64),(45,57,60,64),(50,54,57,62)]
BAR=1.95;PAT=[0,2,None,3,1,None,2,None,0,3,None,2,1,None,3,None];KICK=(0,4,8,12);DEC=26;OCT=24
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    def tone(f,d,dec): y=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*y)*np.exp(-y*dec)*np.minimum(1,y/.004)
    def nz(d,a,b,dec): y=np.arange(int(d*sr))/sr;x=bp(R.normal(size=len(y)),a,b);return x/abs(x).max()*np.exp(-y*dec)
    n=bp(R.normal(size=N),90,600);n/=n.std();g=.65+.35*np.sin(t*17)*np.sin(t*3.1)
    k['fx'][:]+=.045*n*g*np.interp(t,[0,A[1]-.1,A[1]+.2,A[2]-.2,A[2],A[6],A[6]+.3,A[7]-.1,A[7]+.2],[1.3,1.3,.8,.7,.1,.1,1.2,1.0,.3])
    for q in range(7): put(.15+q*.45,tone(85,.2,18),.3)
    for q in range(7):   # pencil scratches
        for m in range(3): put(A[q+1]+.15+.09*m,nz(.07,2500,8000,35),.07)
    for q in range(9): put(A[2]+3.1+q*.2,nz(.12,300,1200,25),.10)          # creaking rig
    put(A[3]+1.7,tone(880,.5,7),.09);y=np.arange(int(.5*sr))/sr;put(A[4]+.35,np.sin(2*np.pi*(900*y-650*y*y))*np.minimum(1,y/.02)*np.exp(-y*4),.09)
    put(A[4]+1.75,tone(120,.3,14),.35);y=np.arange(int(1.2*sr))/sr;put(A[5]+.4,np.sin(2*np.pi*(260*y-55*y*y))*np.exp(-y*1.5)*np.minimum(1,y/.05),.10)
    put(A[6]+1.95,tone(75,.4,10),.45);put(A[7]+1.72,nz(.05,1800,7000,90),.45);put(A[7]+1.74,tone(1500,.12,40),.12)
    for i in range(1,8): put(A[i]-.3,whoosh(),.08)
