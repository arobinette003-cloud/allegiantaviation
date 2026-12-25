import numpy as np
CHORDS=[(50,57,61,66),(47,54,62,66),(55,59,62,69),(57,61,64,69)]
BAR=2.4;PAT=[2,None,1,3,None,2,0,None,3,1];KICK=(0,3,5,8);DEC=13;OCT=12
def fx(k):
    put,whoosh,A,N,R,bp,t,sr=[k[x] for x in ('put','whoosh','A','N','R','bp','t','sr')]
    def tone(f,d,dec): y=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*f*y)*np.exp(-y*dec)*np.minimum(1,y/.005)
    j=bp(R.normal(size=N),110,700);k['fx'][:]+=.03*j/j.std()*(t<A[2])*np.clip((A[2]-t)/.5,0,1)
    for q in range(8): put(A[1]+.5+q*.28,tone(1500,.05,70),.10)      # heading ticks
    put(A[1]+5.75,tone(300,.35,9),.25);put(A[1]+6.3,tone(90,.4,12),.45)
    for q,f in enumerate((587,740,880)): put(A[4]+(2.0,2.5,3.1)[q],tone(f,.6,7),.16)
    put(A[3]+1.2,whoosh(),.12);put(A[3]+2.8,whoosh(),.12)
    x=bp(R.normal(size=int(.95*sr)),900,3500);x/=abs(x).max();y=np.arange(len(x))/sr;put(A[6]+3.1,x*(.55+.45*np.sin(y*20)),.16)  # roller
    w=bp(R.normal(size=N),250,800);k['fx'][:]+=.018*w/w.std()*((t>A[6]-.1)&(t<A[7]-.1))
    put(A[7]+1.4,tone(880,1.2,4),.16);put(A[7]+1.5,tone(1175,1.2,4),.12)
    for i in(2,5,6,7): put(A[i]-.3,whoosh(),.10)
