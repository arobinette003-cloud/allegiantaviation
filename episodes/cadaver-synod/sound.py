DRONE=[(55,1,.5),(65.4,.5,1.6),(110,.3,2.2)]
def fx(k):
    put,drum,tap,bell,boom,riser,whoosh,pluck,bp,A,E,N,R,t,sr,np=[k[x] for x in('put','drum','tap','bell','boom','riser','whoosh','pluck','bp','A','E','N','R','t','sr','np')]
    def choir(f,d,g,at):                               # wordless low voices
        n=int(d*sr);y=np.arange(n)/sr;x=0
        for q in(-.4,0,.5): ph=2*np.pi*((f+q)*y+.004*f*np.sin(2*np.pi*4.6*y+q)/4.6);x=x+sum(a*np.sin(h*ph) for h,a in((1,1),(2,.55),(3,.5),(4,.22),(5,.1)))
        put(at,x/6*np.minimum(1,y/.8)*np.minimum(1,(d-y)/.9),g)
    P=(110,130.8,123.5,98,110,146.8,130.8,103.8);a=A[2];n=0
    while a<A[12]-2: choir(P[n%8],3.1,.17,a);choir(P[n%8]*1.5,3.1,.07,a);a+=2.6;n+=1
    for j,f in enumerate((130.8,164.8,146.8,196)): choir(f,3,.13,A[15]-.4+j*1.9)
    for j in range(20): put(.15+j*.11+j*j*.0012,tap(),.15,(-1)**j*.4)
    put(A[1]-1.3,riser(1.2),.25);put(A[1]-.18,boom(),.9);put(A[1]-.15,bell(98,6),.5);put(A[1]+.95,boom(),.6)
    for x in(A[2]-.1,A[6]+1.3,A[16]+.35): put(x,bell(82.4,6),.45)
    for j in range(4): put(A[3]+.15+j*.43,drum(60,.35),.35)
    put(A[4]+1.5,boom(),.8);put(A[6]+1.3,drum(48,.8),.9)
    def dig(at): put(at,riser(.25),.25);put(at+.27,drum(70,.3),.5)
    for j in range(3): dig(A[5]+.3+j*1.1)
    put(A[8]-.1,riser(1.5),.25);put(A[8]+1.5,boom(),.8);put(A[10]+1.0,boom(),1.1);put(A[10]+1.0,bell(73.4,6),.6);put(A[10]+1.02,drum(45,1),1)
    for j in range(14): put(A[9]+2.1+j*.15,riser(.1),.07,.3*(-1)**j)
    put(A[11]+.5,whoosh(),.5);put(A[11]+2.9,boom(),.9);put(A[11]+2.9,bell(147,4),.3)
    dig(A[12]+.1);dig(A[12]+1.2);dig(A[12]+1.7);put(A[12]+2.85,whoosh(),1);put(A[12]+2.85,drum(55,.7),.9)
    w=bp(R.normal(size=N),200,1100);w/=abs(w).max();e=np.interp(t,[A[12]+2,A[12]+2.5,E[12]+.3,E[12]+.5,A[14]-.3,A[14]+.2,E[14],A[15]],[0,.5,.5,0,0,.5,.5,0]);put(0,w*e*(.6+.4*np.sin(2*np.pi*.3*t)),.5)
    for j in range(9): put(A[13]+j*.19,drum(75+j%3*9,.3),.4,(-1)**j*.5)
    put(A[13]+1.7,drum(90,.5),.8);put(A[13]+1.72,bell(311,2),.3);put(A[13]+3.25,boom(),1)
    put(A[17]+1.3,drum(60,.5),.9);put(A[17]+2.7,boom(),.6);put(E[17]+.15,whoosh(),.4);put(E[17]+.2,bell(65.4,5),.5);put(E[17]+.2,boom(),.9)
