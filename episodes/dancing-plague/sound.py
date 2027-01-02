DRONE=[(55,1,0),(82.4,.6,1.3),(58.3,.5,2.1)]
def fx(k):
    put,drum,tap,bell,boom,riser,whoosh,pluck,A,E,np=[k[x] for x in('put','drum','tap','bell','boom','riser','whoosh','pluck','A','E','np')]
    for j in range(22): put(.15+j*.11+j*j*.0016,tap(),.16,(-1)**j*.4)
    put(A[1]-1.5,riser(1.4),.25);put(A[1]-.18,boom(),.9);put(A[1]-.15,bell(165),.4);put(A[1]+1.15,boom(),.6)
    # a music box that never resolves
    def box(a,b,g,st=.545):
        N=(440,523.3,493.9,659.3,440,415.3,523.3,0);n=0;t=a
        while t<b: 
            f=N[n%8]
            if f: put(t,pluck(f),g*(.8 if n%2 else 1),.3*(-1)**n)
            n+=1;t+=st
    box(A[2],A[3]-.3,.09);box(A[5],A[8]-.3,.08);box(A[12]-.2,A[12]+2,.05,.7);box(A[14]+1.4,A[16],.06,.8)
    def feet(a,b,g,n,sd):
        r=np.random.default_rng(sd);t=a
        while t<b:
            for _ in range(n): put(t+abs(r.normal(0,.035)),tap(),g*r.uniform(.5,1),r.uniform(-.8,.8))
            t+=60/132
    feet(A[2]+1.35,A[3],.3,1,1);feet(A[3],A[4]-.2,.2,1,2);feet(A[4],A[5],.26,1,3);feet(A[5],A[6],.26,1,4);feet(A[6]+.5,A[7],.13,7,5);feet(A[8],A[9],.1,6,6);feet(A[10]-.1,A[11],.11,9,7);feet(A[11],A[12]-.4,.09,7,8);feet(A[15],A[15]+3.6,.09,9,9)
    def drums(a,b,g):
        t=a;n=0
        while t<b: put(t,drum(62 if n%4==0 else 84),g*(1 if n%4==0 else .55));t+=60/132;n+=1
    drums(A[8]+1.5,A[9]-.1,.4);drums(A[9]-.1,A[10],.75);drums(A[10],A[12]-.5,.3);drums(A[15],A[15]+3.6,.35)
    put(A[4]-.1,bell(110,6),.35);put(A[7]+2,boom(),.4);put(A[11]+.85,drum(42,.8),.9);put(A[11]+.9,boom(),.5)
    for a,b,g in((A[12]+1.2,A[13]+1.4,.55),(A[13]+1.5,E[13],.3),(A[17]-.3,E[17]+.45,.65)):
        t=a
        while t<b: put(t,tap(),g);t+=1/2.2
    put(A[13]+1.5,bell(147,5),.35);put(A[13]+1.5,riser(1.9),.16);put(A[14]+1.3,boom(),.9);put(A[14]+1.3,bell(98,6),.4)
    put(A[15]+3.6,bell(123,6),.35);put(A[16],whoosh(),.12);put(A[16]+1.6,bell(165,5),.25);put(E[17]+.5,boom(),.7)
