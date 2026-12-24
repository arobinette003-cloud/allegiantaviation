import numpy as np
CHORDS=[(45,52,59,60),(41,48,57,64),(48,55,59,64),(43,50,57,59)]
BAR=3.2;PAT=[0,None,None,2,None,3,None,1];KICK=(0,);DEC=4;OCT=24
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    def tone(f,d,dec): y=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*y)*np.exp(-y*dec)*np.minimum(1,y/.006)
    j=bp(R.normal(size=N),90,420);j/=j.std()   # distant jet, night air
    k['fx'][:]+=.03*j*(np.clip(t/1.5,0,1)*(t<A[1])*np.clip((A[1]-t)/.5,0,1)+np.clip((t-A[5])/2,0,1)*np.clip((A[6]-t)/.5,0,1))
    put(A[1]+1.35,tone(330,.9,5),.2);put(A[1]+2.5,tone(440,.9,5),.2);put(A[1]+3.6,tone(587,1.1,4),.2)
    for i in(2,3,4,5): put(A[i]+.1,tone((330,440,587,660)[i-2],.7,6),.16)
    for d in(0,.0): put(A[6]+.5,tone(98,2.2,1.4)+.6*tone(147,2.2,1.5)+.3*tone(196,2.2,1.6),.13)  # ship's horn
    w=bp(R.normal(size=N),200,900);k['fx'][:]+=.03*w/w.std()*(.6+.4*np.sin(t*1.6))*((t>A[6]-.1)&(t<A[7]-.1))
    for i in(1,6,7): put(A[i]-.3,whoosh(),.10)
