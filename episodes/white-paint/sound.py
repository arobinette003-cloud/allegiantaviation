import numpy as np
# sunny surf-pop bounce, bright major chords
CHORDS=[(52,59,64,68),(57,61,64,69),(59,63,66,71),(57,64,69,73)]
BAR=1.85;PAT=[0,2,3,2,None,2,3,1];KICK=(0,3,4);DEC=13;OCT=12
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    def tone(f,d,dec): y=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*y)*np.exp(-y*dec)*np.minimum(1,y/.004)
    def nz(d,a,b,dec): y=np.arange(int(d*sr))/sr;x=bp(R.normal(size=len(y)),a,b);return x/abs(x).max()*np.exp(-y*dec)*np.minimum(1,y/.03)
    y=np.arange(int(1.0*sr))/sr;put(1.7,np.sin(2*np.pi*(300*y+420*y*y))*np.sin(np.pi*y)**2,.08);put(2.8,tone(1319,.6,7),.10)
    for i in range(12): put(A[1]+.2+i*.17,tone(1200+90*(i%4),.09,38),.05)
    y=np.arange(int(1.5*sr))/sr;put(A[1]+2.9,np.sin(2*np.pi*(140*y+70*y*y))*np.minimum(1,y/.3)*np.clip((1.5-y)/.3,0,1),.10)
    put(A[2]+.75,tone(659,.5,8),.10);put(A[2]+1.9,nz(1.4,900,4000,.9),.07);put(A[2]+3.6,nz(1.1,3000,9000,3),.10)
    for i in range(12): put(A[3]+2.3+i*.24,tone(1800 if i%2 else 1500,.05,70),.09)
    put(A[4]+1.5,tone(523,.5,8),.10);put(A[4]+1.9,tone(784,.5,8),.09)
    put(A[5]+2.2,tone(392,.4,10),.09);put(A[5]+3.75,tone(1175,.5,8),.11)
    for i in range(14): put(A[6]+.5+i*.12,tone(880+40*i,.07,45),.06)
    put(A[6]+3.7,nz(.8,900,4000,2),.08);put(A[6]+4.5,tone(988,.6,7),.09)
    put(A[7]+1.5,tone(988,.4,9),.10);put(A[7]+1.65,tone(1319,.8,5),.10);put(A[7]+.1,nz(2.2,300,1800,1.2),.05)
    for i in range(1,8): put(A[i]-.3,whoosh(),.08)
