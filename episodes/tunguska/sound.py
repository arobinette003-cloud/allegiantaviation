DRONE=[(46.2,1,.2),(69.3,.55,1.1),(92.5,.4,2.4)]
def fx(k):
    put,drum,tap,bell,boom,riser,whoosh,pluck,bp,A,E,N,R,t,sr,np=[k[x] for x in('put','drum','tap','bell','boom','riser','whoosh','pluck','bp','A','E','N','R','t','sr','np')]
    w=bp(R.normal(size=N),300,1800);w/=abs(w).max();g=.4+.6*(.5+.5*np.sin(2*np.pi*.11*t))**2;v=np.full(N,.3);v[int(A[15]*sr):int((A[15]+1.4)*sr)]=.05;v=np.convolve(v,np.ones(4800)/4800,'same');put(0,w*g*v,.6)   # wind in the trees
    f=bp(R.normal(size=N),60,420);f/=abs(f).max();e=np.interp(t,[A[4]+1.3,A[4]+1.9,A[6],A[7]+1.4,A[7]+1.6],[0,.5,1,1,0]);put(0,f*e*(.7+.3*np.sin(2*np.pi*7*t)),.8)   # the fire
    for j in range(20): put(.15+j*.12+j*j*.0012,tap(),.15,(-1)**j*.4)
    put(A[1]-1.5,riser(1.4),.25);put(A[1]-.18,boom(),.9);put(A[1]-.15,bell(130.8),.35);put(A[1]+1.75,boom(),.6)
    def box(a,b,g,st):
        F=(392,466.2,0,587.3,554.4,0,466.2,370);n=0
        while a<b:
            if F[n%8]: put(a,pluck(F[n%8]),g,.3*(-1)**n)
            n+=1;a+=st
    box(A[2],A[4]-.2,.08,.66);box(A[10],A[12]-.3,.08,.7);box(A[16],E[17]+1,.07,.78)
    put(A[4]+.1,riser(1.4),.45);put(A[4]+1.5,boom(),1);put(A[4]+1.5,drum(40,1),.8);put(A[5],boom(),.5)
    put(A[7]+1.5,boom(),1.2);put(A[7]+1.5,drum(38,1),1.1);put(A[7]+1.8,whoosh(),.5);put(A[7]+2.9,drum(50,.8),.8)
    for j in range(22): put(A[8]+.1+j*.19+.05*(j%3),drum(44+9*(j%4),.6),.5*(1 if j%3 else 1.4),.5*(-1)**j)
    for j in range(16): put(A[8]+4.15+j*.035,pluck(2100+j*137,.25),.07,(-1)**j*.5)
    for j in range(19): put(A[11]+.3+j*.115,tap(),.16,(-1)**j*.3)
    put(A[11]+2.5,boom(),.6);put(A[12]+2,whoosh(),.3);put(A[12]+1,boom(),.5);put(A[14]+.15,boom(),.9);put(A[14]+.15,bell(98,6),.35);put(A[15]+.35,boom(),.8)
    put(A[15]+2.6,riser(1.5),.3);put(A[15]+4.1,boom(),1);put(A[15]+4.1,drum(40,1),.8);put(A[17]+2,bell(87,5),.35);put(E[17]+.1,boom(),.9)
