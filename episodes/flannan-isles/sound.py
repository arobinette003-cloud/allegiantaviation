DRONE=[(49,1,.4),(73.4,.6,1.9),(51.9,.55,2.8)]
def fx(k):
    put,drum,tap,bell,boom,riser,whoosh,pluck,bp,A,E,N,R,t,sr,np=[k[x] for x in('put','drum','tap','bell','boom','riser','whoosh','pluck','bp','A','E','N','R','t','sr','np')]
    w=bp(R.normal(size=N),180,1400);w/=abs(w).max();g=.35+.65*(.5+.5*np.sin(2*np.pi*.16*t))**2;ins=np.ones(N)
    for a,b,v in((A[7],A[10]-.1,.25),(A[14],A[16],.12),(A[17],E[-1]+2,.2)): ins[int(a*sr):int(b*sr)]=v
    ins=np.convolve(ins,np.ones(4800)/4800,'same');put(0,w*g*ins,.5)          # surf and wind, muffled indoors
    for j in range(22): put(.15+j*.11+j*j*.0012,tap(),.15,(-1)**j*.4)
    put(A[1]-1.4,riser(1.3),.25);put(A[1]-.18,boom(),.9);put(A[1]-.15,bell(147),.4);put(A[1]+1.9,boom(),.6)
    def horn(d=1.3): n=int(d*sr);y=np.arange(n)/sr;return sum(np.sin(2*np.pi*98*h*y)/h for h in(1,2,3,4,5))*np.minimum(1,y/.08)*np.minimum(1,(d-y)/.3)*.4
    put(A[3]+2.3,boom(),.7);put(A[4]+.25,horn(),.4);put(A[4]+1.5,riser(.8),.3);put(A[4]+2.3,boom(),.5)
    for j in range(6): put(A[5]+j*.4,tap(),.4)
    for a in(0,.25,.5): put(A[6]+2.0+a,drum(110,.3),.6)
    a=A[7];
    while a<A[7]+2.3: put(a,tap(),.35);a+=.5
    def box(a,b,g,st):
        F=(293.7,349.2,440,415.3,349.2,0,329.6,277.2);n=0
        while a<b:
            if F[n%8]: put(a,pluck(F[n%8]),g,.3*(-1)**n)
            n+=1;a+=st
    box(A[8],A[10]-.4,.09,.62);box(A[13],A[14]-.3,.09,.62);box(A[16]+2,A[17]+3,.08,.75)
    put(A[10]+1.1,boom(),.8);put(A[11],bell(92,6),.3);put(A[11]+2.2,boom(),.8);put(A[12]+.4,riser(2),.25);put(A[13]+1.2,bell(196,5),.3)
    for j in range(3): put(A[14]+1.95+j*.75,drum(58,.6),.95);put(A[14]+1.97+j*.75,tap(),.4)
    for j in range(5): put(A[14]+.5+j*.3,tap(),.14)
    put(A[15]+1.45,boom(),.9);put(A[15]+1.45,bell(98,6),.4);put(A[16]-.3,riser(1.9),.5);put(A[16]+1.7,boom(),.9);put(E[17]+.15,boom(),.9);put(E[17]+.15,bell(78,4),.5)
