DRONE=[(43.7,1,.3),(65.4,.5,1.2),(58.3,.45,2.5)]
def fx(k):
    put,drum,tap,bell,boom,riser,whoosh,pluck,bp,A,E,N,R,t,sr,np=[k[x] for x in('put','drum','tap','bell','boom','riser','whoosh','pluck','bp','A','E','N','R','t','sr','np')]
    c=bp(R.normal(size=N),4200,5600);c/=abs(c).max();e=np.interp(t,[0,A[3]-.3,A[3],A[5]-.2,A[5],A[6]-.2,A[6],A[7]-.2,A[7],A[8]-.2,A[8],A[8]+1.7,A[8]+1.9,A[9]-.1,A[9]+.2,A[10]-.2,A[10],A[12]-.2,A[12],A[14],A[15]-.2,A[15]],[0,0,1,1,0,0,.8,.8,0,0,1,1,.06,.06,.25,.25,0,0,.8,.8,.5,0])
    put(0,c*e*(np.sin(2*np.pi*23*t)>.1)*(.6+.4*np.sin(2*np.pi*1.7*t)),.16)                     # crickets, which stop when the roaring does
    f=R.normal(size=N)*(R.random(N)>.9994);f=bp(f,700,5000);f/=abs(f).max();put(0,f*np.interp(t,[A[3]-.1,A[3],E[3],A[4],A[6]-.1,A[6],A[6]+2.5,A[6]+2.6],[0,1,1,0,0,1,1,0]),.35)   # fire crackle
    def roar(at,g=1,d=1.5):
        n=int(d*sr);y=np.arange(n)/sr;q=bp(R.normal(size=n),70,650);f=78-16*y/d;s=sum(np.sin(2*np.pi*np.cumsum(f)/sr*h)/h for h in range(1,8));put(at,(q/abs(q).max()+.45*s)*(.6+.4*np.sin(2*np.pi*27*y))*np.minimum(1,y/.18)*np.exp(-np.maximum(0,y-d*.45)*3.2)*.6,g,.4)
    def box(a,b,g,st):
        F=(261.6,311.1,0,392,370,311.1,0,233.1);n=0
        while a<b:
            if F[n%8]: put(a,pluck(F[n%8]),g,.3*(-1)**n)
            n+=1;a+=st
    for j in range(20): put(.15+j*.11+j*j*.0012,tap(),.15,(-1)**j*.4)
    put(A[1]-1.2,riser(1.1),.25);put(A[1]-.18,boom(),.9);put(A[1]-.15,bell(87.3,6),.45);put(A[1]+1.5,boom(),.6)
    for j in range(9): put(A[2]+.1+j*.37,pluck(880+40*(j%3),.3),.09,(-1)**j*.6);put(A[2]+.1+j*.37,tap(),.3,(-1)**j*.6)
    def hands(a,b,g,bpm=104):
        n=0
        while a<b: put(a,drum(64 if n%4==0 else 92+8*(n%3),.35),g*(1 if n%4==0 else .5));a+=60/bpm*(.5 if n%4==2 else 1);n+=1
    hands(A[4],A[6],.35);hands(A[7],A[8]-.2,.45,120);hands(A[10],A[11]-.1,.5,140)
    put(A[5]+1.5,boom(),.8);put(A[5]+1.5,bell(103.8,5),.3)
    roar(A[8]+.1,1.1);roar(A[8]+.95,.8,1.0)
    for j in range(5): put(A[9]+.1+j*.55,drum(44,.4),.5);put(A[9]+.26+j*.55,drum(40,.35),.35)   # heartbeat
    a=A[10];n=0
    while a<A[10]+3.4: put(a,riser(.16),.35);a+=.3-.0*n;n+=1
    w=np.arange(int(1.3*sr))/sr;put(A[10]+.9,sum(np.sin(2*np.pi*f*w) for f in(587,698,880))*np.minimum(1,w/.05)*np.minimum(1,(1.3-w)/.3)*.12,.8)   # train whistle
    put(A[11],boom(),.6);box(A[11],A[13]-.3,.07,.64)
    for j in range(11): put(A[13]+.2+j*.55,drum(42,.4),.4);put(A[13]+.36+j*.55,drum(38,.35),.28)
    for h in(.55,2.1):
        m=int(.5*sr);y=np.arange(m)/sr;q=R.normal(size=m)*np.exp(-y*16);put(A[14]+h,q/abs(q).max(),.8);put(A[14]+h,boom(),1);put(A[14]+h,drum(50,.9),.9)
    put(A[15]+.9,boom(),.6);put(A[15]+3.9,boom(),.7);put(A[15]+3.9,bell(131,5),.3);box(A[16],E[17]+.5,.07,.72);put(A[16]+3.9,boom(),.9);put(A[16]+3.9,bell(92.5,6),.45)
    put(A[17]+.35,boom(),.8);put(A[17]+5.2,bell(110,5),.3);put(E[17]+.25,boom(),1)
