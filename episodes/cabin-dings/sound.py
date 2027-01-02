import numpy as np
# 70s soft-funk vamp, kept low so the real stars, the chimes, ring out
CHORDS=[(41,57,60,64),(46,56,60,65),(43,58,62,65),(48,55,58,64)]
BAR=2.5;PAT=[0,None,None,2,None,3,None,1,None,None,2,None,3,None,2,None];KICK=(0,3,8,11);DEC=15;OCT=12
def fx(k):
    put,whoosh,A,N,R,bp,t,sr,T=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr','T')]
    at=lambda i,w:A[i]+(T[i][1]-A[i])*T[i][2].index(w)/len(T[i][2])
    def ding(f,d=1.8): y=np.arange(int(d*sr))/sr;return (np.sin(2*np.pi*f*y)+.35*np.sin(4*np.pi*f*y)*np.exp(-y*3)+.12*np.sin(2*np.pi*3.01*f*y)*np.exp(-y*8))*np.exp(-y*2.6)*np.minimum(1,y/.006)
    def nz(d,a,b,dec): y=np.arange(int(d*sr))/sr;x=bp(R.normal(size=len(y)),a,b);return x/abs(x).max()*np.exp(-y*dec)*np.minimum(1,y/.01)
    HI,LO=587,466
    w=bp(R.normal(size=N),120,600);put(0,w/abs(w).max(),.05)
    put(.18,ding(HI),.30);put(1.5,ding(HI),.18);put(at(0,'not for you')-.5,nz(.3,800,4000,10),.10)
    for q,pat in enumerate((((0,HI),),((0,HI),(.26,HI)),((0,HI),(.3,LO)))):
        for d,f in pat: put(A[1]+.9+q*.55+d,ding(f*(1,1.12,.89)[q],.9),.11)
    put(at(2,'one ding'),ding(HI),.24);put(at(2,'the seat belt'),ding(HI,1),.10);put(at(2,'someone')+.35,nz(.05,1500,6000,80),.3);put(at(2,'someone')+.4,ding(HI,1.2),.14)
    put(at(3,'ding dong'),ding(HI),.24);put(at(3,'dong'),ding(LO,2.2),.26)
    put(at(4,'double'),ding(HI),.22);put(at(4,'double')+.38,ding(HI),.24)
    put(at(5,'no small'),nz(.25,500,2500,14),.2);put(at(5,'no small')+.12,nz(.25,500,2500,14),.2)
    for q in range(8): put(at(6,'get up')+.2+q*.24,nz(.08,300,1800,45),.09)
    put(A[7]+.5,ding(HI),.28);put(at(7,'snacks'),nz(.35,2500,9000,8),.12);put(at(7,'snacks')+.25,ding(HI,2),.2)
    for i in range(1,8): put(A[i]-.3,whoosh(),.05)
