import numpy as np
# late-night diner groove: walking minor sevenths, soft electric-piano pulse, buzzing tubes
CHORDS=[(46,58,61,65),(51,58,61,67),(44,56,60,63),(41,57,60,63)]
BAR=2.4;PAT=[None,3,None,1,2,None,None,3,1,None,2,None];KICK=(0,5,6,11);DEC=5;OCT=12
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    def tone(f,d,dec): y=np.arange(int(d*sr))/sr;return (np.sin(2*np.pi*f*y)+.3*np.sin(4*np.pi*f*y))*np.exp(-y*dec)*np.minimum(1,y/.004)
    def buzz(d,up): y=np.linspace(0,1,int(d*sr));x=np.sin(2*np.pi*120*y*d)+.5*np.sin(2*np.pi*360*y*d)+.3*np.sin(2*np.pi*840*y*d);return x*(y if up else 1-y)*np.minimum(1,(1-y)/.05)
    n=bp(R.normal(size=N),120,900);n/=n.std();k['fx'][:]+=.03*n*np.interp(t,[0,A[4]-.2,A[4]+.4,A[4]+2.6,A[5]-.2,A[5]+.2,N/sr],[.25,.25,1.8,1.2,1.0,.2,.2])
    put(.5,buzz(.5,0),.10);put(2.7,buzz(.35,1),.10);put(3.05,tone(1047,.7,6),.09)
    for i in range(8): put(A[1]+.9+i*.27,tone(330*2**(i/7),.18,18),.07)
    put(A[2]+.9,tone(233,.6,6),.12)
    for i in range(5): put(A[3]+1.95+i*.16,tone(700-70*i,.14,20),.08);put(A[3]+4.7+i*.16,tone(820-60*i,.14,20),.08)
    put(A[4]+3.35,buzz(.5,0),.08);put(A[4]+5.2,tone(587,.5,6),.09);put(A[4]+5.35,tone(880,.8,5),.10)
    for i in range(6): put(A[5]+.4+i*.15,tone(260+45*i,.12,22),.08);put(A[5]+3.1+i*.17,tone(300+50*i,.12,22),.08)
    put(A[5]+3.7,tone(1319,.6,8),.08)
    put(A[6]+.7,tone(784,.4,9),.08);put(A[6]+1.3,tone(988,.4,9),.08);put(A[6]+1.95,tone(1175,.9,5),.10)
    for i in range(1,7): put(A[i]-.3,whoosh(),.08)
