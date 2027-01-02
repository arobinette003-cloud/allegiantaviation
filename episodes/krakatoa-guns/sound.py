DRONE=[(41.2,1,.1),(61.7,.6,1.4),(82.4,.35,2.7)]
def fx(k):
    put,drum,tap,bell,boom,riser,whoosh,pluck,bp,A,E,N,R,t,sr,np=[k[x] for x in('put','drum','tap','bell','boom','riser','whoosh','pluck','bp','A','E','N','R','t','sr','np')]
    w=bp(R.normal(size=N),160,1300);w/=abs(w).max();e=np.interp(t,[0,A[2]-.3,A[2],A[3],A[3]+.2,E[3],A[4],A[9]-.2,A[9],E[9],A[10],A[14],A[17]-.2,A[17],A[17]+1.5,A[17]+1.8],[0,0,.4,.5,1,1,.5,.5,.12,.12,.4,.4,.5,.05,.05,.5]);put(0,w*e*(.45+.55*(.5+.5*np.sin(2*np.pi*.15*t))**2),.6)      # sea and storm
    h=bp(R.normal(size=N),3000,7000);h/=abs(h).max();put(0,h*np.interp(t,[A[3]-.1,A[3]+.2,E[3],A[5]],[0,1,1,0]),.16)                  # rain
    def gun(at,g=1):                                    # far-off gun: dull thud and long rumble
        n=int(2.2*sr);y=np.arange(n)/sr;q=bp(R.normal(size=n),35,170);put(at,(q/abs(q).max()*np.exp(-y*2.2)+np.sin(2*np.pi*(46*y+5*np.exp(-y*8)))*np.exp(-y*3.5))*np.minimum(1,y/.02)*.8,g,.35)
    for j in range(20): put(.15+j*.11+j*j*.0012,tap(),.15,(-1)**j*.4)
    put(A[1]-1.3,riser(1.2),.25);put(A[1]-.18,boom(),.8);put(A[1]-.15,bell(164.8,6),.35);put(A[1]+3.1,boom(),.6)
    for a in(A[4]+1.1,A[4]+2.3,A[5]+.3,A[5]+1.5,A[5]+2.7,A[6]+2.0,A[6]+2.8,A[8]+2.2,A[8]+3.6,A[17]+2.6,A[17]+3.7): gun(a,1.0)
    for j in range(17): put(A[6]+.5+j*.085,tap(),.3,.2*(-1)**j)
    def box(a,b,g,st):
        F=(329.6,0,392,370,0,493.9,466.2,0);n=0
        while a<b:
            if F[n%8]: put(a,pluck(F[n%8]),g,.3*(-1)**n)
            n+=1;a+=st
    box(A[2],A[3]-.2,.08,.6);box(A[7],A[8],.08,.66);box(A[12],A[13],.07,.6);box(A[16],E[17]+1,.07,.74)
    for j in range(22): put(A[9]+.15+j*.08,tap(),.06,.2)
    put(A[10]+.2,riser(1.1),.4);put(A[10]+1.3,boom(),1.3);put(A[10]+1.3,drum(36,1.2),1.2);put(A[10]+2.6,boom(),.8)
    r=bp(R.normal(size=N),40,300);r/=abs(r).max();put(0,r*np.interp(t,[A[10]+1.2,A[10]+1.5,E[10]+.3,E[10]+.5,A[13]+1.4,A[13]+1.7,E[13],A[14],A[14]+2.6,A[14]+4.6,E[14]+.3,E[14]+.6],[0,1,.9,0,0,.9,.5,0,0,.9,.9,0]),.8)
    put(A[11]+.9,boom(),.5);put(A[12]+1.5,boom(),.6);put(A[13]+1.5,drum(38,1.2),1.1);put(A[14]+.6,bell(82.4,6),.5)
    for j in range(7): put(A[15]+1.51+j*.645,boom(),.55);put(A[15]+1.51+j*.645,pluck(247*(1+.0*j),1.2),.1,(-1)**j*.5)
    put(A[16]+3.0,bell(123.5,6),.45);put(A[17]+.35,boom(),.8);gun(E[17]+.25,1.5);put(E[17]+.25,boom(),.7)
