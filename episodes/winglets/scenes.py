from kit import *
# ================= WINGLETS: a real 3D low-poly model with a moving camera, coloured smoke for the air, dusk gradients.
NAVY,CORAL,LILAC,PEACH,CY,ROSE,WHT,GOLD='1d1b3a','ff6f61','b79cf0','ffd1a6','7fe3f0','ff3f6e','ffffff','ffc94d'
V=np.array;UP=V([0,0,1.]);LGT=V([-.25,.35,.9]);LGT=LGT/np.linalg.norm(LGT)
class Cam:
    def __init__(s,p,q,f=1500,cx=540,cy=800):
        s.p=V(p,float);d=V(q,float)-s.p;s.d=d/np.linalg.norm(d);r=np.cross(UP if abs(s.d[2])<.999 else V([1.,0,0]),s.d);s.r=r/np.linalg.norm(r);s.u=np.cross(s.d,s.r);s.f=f;s.cx=cx;s.cy=cy
    def __call__(s,P):
        Q=np.asarray(P,float)-s.p;z=Q@s.d;zz=np.maximum(z,.05);return s.cx+s.f*(Q@s.r)/zz,s.cy-s.f*(Q@s.u)/zz,z
class Mesh:   # quads with outward normals and base colours
    def __init__(s): s.Q=[];s.N=[];s.C=[]
    def tube(s,rings,col,cap=True):   # rings: list of (n,3) loops; col: colour or f(i,j)
        R_=[V(r) for r in rings];n=len(R_[0])
        for i in range(len(R_)-1):
            c0=(R_[i].mean(0)+R_[i+1].mean(0))/2
            for j in range(n):
                q=V([R_[i][j],R_[i][(j+1)%n],R_[i+1][(j+1)%n],R_[i+1][j]]);s.add(q,c0,col(i,j) if callable(col) else col)
        if cap:
            m=V([r.mean(0) for r in R_])
            for e,k in((0,1),(-1,-2)):
                L=R_[e];h=n//2
                for j in range(h-1): s.add(V([L[j],L[j+1],L[n-2-j],L[n-1-j]]),m[k],col(e,j) if callable(col) else col)
    def add(s,q,inside,col):
        a=np.cross(q[2]-q[0],q[3]-q[1]);l=np.linalg.norm(a)
        if l<1e-9: return
        a=a/l
        if a@(q.mean(0)-inside)<0: a=-a
        s.Q.append(q);s.N.append(a);s.C.append(hx(col)[:3])
    def done(s): s.Q=V(s.Q);s.N=V(s.N);s.C=V(s.C);return s
PROF=[(0,0),(.08,.045),(.3,.075),(.6,.05),(1,.004),(1,-.004),(.6,-.022),(.3,-.035),(.08,-.028)]
def wing(m,side,ang,L=2.9,half=15.5,col='e9ecf7',tip=CORAL,fadd=0):
    st=[]
    for q in range(8):
        u=q/7;y=1.2+(half-1.2)*u;st.append((y,-.9+.10*y,4.6-.50*y,7.0-5.1*u,.10))
    y,z,le,ch,th=st[-1];n=6
    for q in range(1,n+1):
        u=q/n;th=.10+(ang-.10)*min(1,u*1.9);d=L/n;y+=d*math.cos(th);z+=d*math.sin(th);le-=d*.75;ch-=(1.9-.75)/n;st.append((y,z,le,ch,th))
    R_=[]
    for y,z,le,ch,th in st: R_.append([(le-ch*a,side*(y-math.sin(th)*b*ch*1.5),z+math.cos(th)*b*ch*1.5) for a,b in PROF])
    m.tube(R_,lambda i,j:tip if (i>=7 or i==-1) else col);return st[-1],st[7]
def ring(x,ry,rz,zc,n=12,y=0): return [(x,y+ry*math.cos(2*math.pi*(j+.5)/n),zc+rz*math.sin(2*math.pi*(j+.5)/n)) for j in range(n)]
def plane3(ang,L=2.9,eng=1,half=15.5,body='f6f3ff',tip=CORAL):
    m=Mesh();F_=[(17.6,.12,.12,-.45),(16.8,.8,.75,-.35),(15.4,1.35,1.35,-.15),(13,1.8,1.85,0),(8,1.9,1.95,0),(3,1.9,1.95,0),(-3,1.9,1.95,0),(-8,1.85,1.9,.05),(-12,1.4,1.4,.45),(-15.5,.75,.75,.9),(-18,.25,.3,1.2)]
    m.tube([ring(*f) for f in F_],lambda i,j:(NAVY if i==2 and j in(2,3) else body))
    T_=[wing(m,s,ang,L,half,tip=tip) for s in(-1,1)]
    for s in(-1,1):
        for y0 in((4.9,) if eng==1 else (5.0,9.6)):
            x0=5.6-.5*y0+.0;zc=-1.0+.1*y0-1.2;m.tube([[(x,s*y0+a*.16,z) for a,z in((-1,zc+.7),(1,zc+.7),(1,-.95+.1*y0),(-1,-.95+.1*y0))] for x in(x0+1.6,x0-2.2)],'c9c6e6');m.tube([ring(x0+2.6,.95,.95,zc,10,s*y0),ring(x0+.6,1.1,1.1,zc,10,s*y0),ring(x0-1.6,.65,.65,zc,10,s*y0)],lambda i,j:NAVY if i in(-1,) or i==0 and j<0 else '8f86c9')
        R_=[[(-13.2-.75*y-(3.3-.34*y)*a,s*(y+.4),1.0+.08*y+b*(3.3-.34*y)*1.3) for a,b in PROF] for y in(0,2.7,5.4)];m.tube(R_,'d9dcf0')
    R_=[[(-10.6-.85*h-(5.2-.5*h)*a,b*(5.2-.5*h)*1.3,1.5+h) for a,b in PROF] for h in(0,2.8,5.8)];m.tube(R_,tip);return m.done(),T_
_c={}
def P3(ang,**k):
    key=(round(ang,3),tuple(k.items()))
    if key not in _c:
        if len(_c)>40:_c.clear()
        _c[key]=plane3(ang,**k)
    return _c[key]
def items(c,cam,m,amb=.52,tint=(1,1,1),off=(0,0,0)):   # visible shaded faces
    o=V(off,float);Q=m.Q+o;ctr=Q.mean(1);vis=((cam.p-ctr)*m.N).sum(1)>0;x,y,z=cam(Q);ok=vis&(z.min(1)>.3)
    l=amb+(1-amb)*np.clip(m.N@LGT,0,1)+.12*np.clip(-(m.N@LGT),0,1);sh=1-l;C_=m.C*l[:,None]+V([.32,.20,.52])*sh[:,None]*.55
    return [(z[i].mean(),'q',x[i],y[i],np.minimum(1,C_[i]*V(tint))) for i in np.where(ok)[0]]
def line3(cam,P,col,w,al,bias=0):   # smoke polyline: al is a list of alphas per point
    x,y,z=cam(V(P));o=[]
    for i in range(len(P)-1):
        if z[i]>.4 and z[i+1]>.4 and al[i]>.01: o.append(((z[i]+z[i+1])/2+bias,'l',(x[i],x[i+1]),(y[i],y[i+1]),(col,al[i],w*cam.f/z[i])))
    return o
def paintall(c,I):
    I.sort(key=lambda a:-a[0]);c.set_line_join(1);c.set_line_cap(1)
    for it in I:
        _,k,x,y,C_=it;c.new_path()
        if k=='q':
            c.move_to(x[0],y[0]);[c.line_to(x[j],y[j]) for j in range(1,len(x))];c.close_path();c.set_source_rgb(*C_);c.fill_preserve();c.set_line_width(1.4);c.stroke()
        else: c.set_line_cap(0);c.move_to(x[0],y[0]);c.line_to(x[1],y[1]);c.set_line_width(max(1.5,C_[2]));c.set_source_rgba(*hx(C_[0],C_[1]));c.stroke()
def vortex(cam,tp,side,t,R,length=34,n=5,col=WHT,turns=3.2,w=.09,a=1,grow=.28,r0=.25,col2=None):   # spiral behind the tip; right tip turns up on the outside
    o=[];N_=60
    for q in range(n):
        P=[];al=[]
        for i in range(N_):
            u=i/(N_-1);d=length*u;r=r0+(R*(.55+.45*q/n)-r0)*min(1,(u/grow))**.7;ph=-math.pi/2+q*2*math.pi/n+u*turns*2*math.pi-0*t+t*2.4
            P.append((tp[0]-1-d,tp[1]+side*r*math.cos(ph),tp[2]+r*math.sin(ph)));al.append(a*(1-u)**.8*(.45+.55*max(0,math.sin(u*26-t*9+q*1.3))))
        o+=line3(cam,P,col2 if (col2 and q%2) else col,w,al)
    return o
def sky(c,*st): c.set_source(lin(0,0,0,H,*[(p,*hx(h)) for p,h in st]));c.paint()
_r=np.random.default_rng(8);HG=_r.random((40,40))
def land(cam,t,z0=-55,v=26,cols=('5a3f86','7a4f98','e88a8f'),n=15,cell=22,amp=15):   # scrolling low-poly hills
    o=[];sh=t*v;b=math.floor(sh/cell);fr=sh-b*cell;ax=round(cam.p[0]/cell);ay=round(cam.p[1]/cell)
    g=lambda i,j:(i*cell-fr,j*cell,z0+amp*HG[(i+b)%40,j%40]*(1+.0*i))
    far=V(hx(cols[2])[:3])
    for i in range(ax-3,ax+n):
        for j in range(ay-9,ay+10):
            q=V([g(i,j),g(i+1,j),g(i+1,j+1),g(i,j+1)])
            for tri in(q[[0,1,2]],q[[0,2,3]]):
                x,y,z=cam(tri)
                if z.min()<1: continue
                N_=np.cross(tri[1]-tri[0],tri[2]-tri[0]);N_=N_/np.linalg.norm(N_);l=abs(N_@LGT);f=min(1,z.mean()/(cell*(n-2)));C_=V(hx(cols[0])[:3])*(1-l)*2.2+V(hx(cols[1])[:3])*l;C_=np.clip(C_*(1-f**1.5)+far*f**1.5,0,1);o.append((z.mean()+500,'q',x,y,C_))
    return o
def tagr(c,s,x,y,sz,bg,fg,k): pill(c,s,x,y+sz*.26,sz,bg,fg,ez(k))
def lerp(a,b,u): return [p+(q-p)*u for p,q in zip(a,b)]
WA=1.36
def s0(c,t):
    u=ez(t/3.4);sky(c,(0,'39306f'),(.30,'a8619f'),(.46,'ff9f7e'),(.50,'ffd1a6'),(1,'6a4a8f'))
    ci=lambda x,y,r,a:(c.new_path(),c.arc(x,y,r,0,7),c.set_source_rgba(*hx('fff2cf',a)),c.fill())
    ci(250,700,150,.18);ci(250,700,95,.9)
    cam=Cam(lerp((-5.5,7.2,3.3),(-7.2,10.6,3.1),u),lerp((-3.8,17.4,1.75),(-5.6,18.4,1.85),u),lerp((1250,),(1330,),u)[0],540,850)
    m,T_=P3(WA);I=land(cam,t,cell=26,z0=-60)+items(c,cam,m,.86)
    r=random.Random(2)
    for q in range(16):   # wind streaks
        y,z=r.uniform(12,26),r.uniform(-1.5,5);x=8-((t*26+r.random()*40)%40);I+=line3(cam,[(x-i*.6,y,z) for i in range(5)],WHT,.03,[.0,.35,.5,.35])
    paintall(c,I)
    # attention ring around the bent tip
    x,y,z=cam(V([[T_[1][0][2]-.6,T_[1][0][0],T_[1][0][1]-.6]]));q=((t-.7)*.9)%1;a=ez((t-.7)/.3)
    c.new_path();c.arc(x[0],y[0],250+50*q,0,7);c.set_line_width(12*(1-q)+2);c.set_source_rgba(*hx(GOLD,a*(1-q)));c.stroke()
    head(c,'Why is the wing tip','BENT UP?!',1)
def rear(t,f=1.0): return Cam((-24,10.5,3.0),(0,10.2,.5),1350*f,540,850)
def flat(): return P3(.10,L=.6,half=17,tip='e9ecf7')
def s1(c,t):
    k=t-A[1];sky(c,(0,'2b7fa8'),(.44,'bfeef0'),(.46,'ffd9c9'),(1,'e2506c'))
    cam=Cam((-24,10.6+.5*math.sin(t*.5),2.4),(0,10.4,.3),1330,540,850);m,T_=flat();tip=T_[1][0]
    I=items(c,cam,m);paintall(c,I)
    zw=lambda y:-.9+.10*y;r=random.Random(5);hi=ez((k-.2)/.4);lo=ez((k-1.9)/.4)
    for q in range(150):   # packed below, sparse above: same jiggle
        up=q%5==0;y=r.uniform(2.6,17.2);z=zw(y)+(r.uniform(.9,3.7) if up else -r.uniform(.75,3.1));y+=.12*math.sin(t*5+q*1.7);z+=.12*math.cos(t*6+q*2.3)
        if not up and 3.5<y<6.5 and z>-2.6: continue
        x,yy,zz=cam(V([[-4.,y,z]]));c.new_path();c.arc(x[0],yy[0],11,0,7);a=lo if up else hi;c.set_source_rgba(*hx('1c5f8c' if up else ROSE,.25+.75*a));c.fill()
    for q,y in enumerate((8.2,11.2,14.2)):
        x,yy,zz=cam(V([[-4.,y,zw(y)-.45]]));z=.5+.5*math.sin(t*5+q);arr(c,x[0],yy[0]+190,0,-150-20*z,WHT,ez((k-.8-.12*q)/.25),24)
    tagr(c,'LOWER PRESSURE',540,470,70,'1c5f8c',WHT,(k-1.9)/.2);tagr(c,'HIGH PRESSURE',540,1210,70,ROSE,WHT,(k-.6)/.2)
    tagr(c,'wing, seen from behind',540,345,42,WHT,NAVY,(k-.1)/.2)
def s2(c,t):
    k=t-A[2];sky(c,(0,'150f33'),(.5,'4b2a7a'),(1,'b0447f'));u=ez((k-1.0)/2.6)
    cam=Cam(lerp((-13,14.5,2.2),(-21,21.5,5.2),u),lerp((-4,16.2,.7),(-9,16.6,.5),u),1500,540,850);m,T_=flat();y,z=T_[1][0][0],T_[1][0][1]
    I=items(c,cam,m,.62);tp=(-4.6,y,z)
    # ribbons that start under the wing, wrap the edge and join the spiral
    g=ez((k-.15)/1.2)
    for q in range(6):
        x0=-4.7-.5*q;P=[];al=[]
        for i in range(34):
            v=i/33;ph=-math.pi/2-1.1+v*3.9;rr_=1.15+.12*q
            if v<.35: p=(x0,y-3.6*(1-v/.35)-.1,z-.75-.06*q)
            else: h=(v-.35)/.65;ph=-math.pi/2+h*math.pi*1.25;p=(x0-1.3*h,y-.1+1.0*math.cos(ph),z+(.75+.06*q)*math.sin(ph))
            P.append(p);al.append((1 if v<g else 0)*(.35+.65*max(0,math.sin(v*14-t*8+q*.5))))
        I+=line3(cam,P,ROSE if q%2 else PEACH,.10,al)
    a=ez((k-1.7)/.7)
    if a>0: I+=vortex(cam,tp,1,t,2.1,30,7,WHT,3.6,.10,a,.35,.5,CY)
    paintall(c,I);
    tagr(c,'AIR SLIPS AROUND THE TIP',540,345,58,WHT,NAVY,on(k,.3,2.4)*1.0 if k<2.6 else 0);
    if k>2.6: head(c,'A sideways','TORNADO',ez((k-2.6)/.25))
def s3(c,t):
    k=t-A[3];sky(c,(0,'ff8f6b'),(.38,'ffc79a'),(.5,'ffe6c4'),(1,'c2577d'))
    an=-.5+.10*k;cam=Cam((-80*math.cos(an*.7),-80*math.sin(an*.7),40),(-13,0,-1),1450,540,790);m,T_=P3(.10,L=.6,half=17,tip='8f86c9')
    I=land(cam,t,-70,40,('8a3f78','c05f86','ffd9b8'),13,26,16)+items(c,cam,m);y,z=T_[1][0][0],T_[1][0][1]
    for s in(-1,1): I+=vortex(cam,(-4.3,s*y,z),s,t,2.3,40,5,WHT,3.0,.30,1,.35,.4,'8a3cff')
    paintall(c,I);a=ez((k-.3)/.3)
    x,yy,_=cam(V([[-19.,0,1.],[-31.,0,1.]]));f=1+.08*math.sin(t*7);arr(c,x[0],yy[0],(x[1]-x[0])*f*.9,(yy[1]-yy[0])*f*.9,ROSE,a,30)
    tagr(c,'DRAG',540,345,92,ROSE,WHT,(k-.35)/.2)
    # fuel gauge
    b=ez((k-1.7)/.3)
    if b>0:
        rr(c,120,1140,840,130,40);c.set_source_rgba(*hx(NAVY,b));c.fill();v=.92-.42*ez((k-1.9)/1.5);txt(c,'FUEL',250,1226,58,hx(WHT,b));rr(c,370,1172,550,66,22);c.set_source_rgba(1,1,1,.18*b);c.fill();rr(c,370,1172,550*v,66,22);c.set_source_rgba(*hx(GOLD if v>.62 else ROSE,b));c.fill()
def s4(c,t):
    k=t-A[4];b=ez((k-1.5)/.35)
    for q,(y0,h,ang,L,half,R,lab,bg,st) in enumerate(((430,425,.10,.6,17,2.3,'FLAT TIP',ROSE,('5b2a63','c4507c')),(865,425,WA,2.9,15.5,1.0,'WINGLET','12806f',('14566b','52c7b0')))):
        c.save();rr(c,50,y0,980,h-18,44);c.clip();c.set_source(lin(0,y0,0,y0+h,(0,*hx(st[0])),(1,*hx(st[1]))));c.paint()
        cam=Cam((-19.5,22.0,4.6),(-7.5,16.6,.9),1500 if q==0 else 1300,470,y0+(225 if q==0 else 262));tp_=dict(tip='e9ecf7') if q==0 else {};m,T_=P3(ang,L=L,half=half,**tp_)
        e=T_[1][0];I=items(c,cam,m,.6);a=1 if q==0 else b;I+=vortex(cam,(-4.3 if q==0 else -5.2,e[0],e[1]-(0 if q==0 else .2)),1,t,R,26,6,WHT,3.2,.10 if q==0 else .06,a*(1 if q==0 else .75),.35,.35,PEACH if q==0 else CY)
        paintall(c,I);c.restore()
        tagr(c,lab,860,y0+62,50,bg,WHT,(k-.1-.2*q)/.2)
    tagr(c,'BIG SWIRL',830,785,50,WHT,ROSE,(k-1.6)/.2);tagr(c,'WEAKER SWIRL',785,1220,50,WHT,'12806f',(k-2.7)/.2)
_bg=None
def s4_(c,t): c.set_source_rgba(*hx('f4e9ff'));c.paint();s4(c,t);head_(c,'BENT TIP = WINGLET',t-A[4])
def head_(c,s,k): txt(c,s,540,350,78,hx(NAVY,ez(k/.2)))
def s5(c,t):
    k=t-A[5];sky(c,(0,'0f3b5c'),(.42,'3f9fb5'),(.5,'ffe2b8'),(1,'d98b4a'))
    cam=Cam((40-1.0*k,-24+1.6*k,9),(-1,0,1),1010,540,640);m,T_=P3(1.45,L=2.9,eng=2,half=17,body='eef1f5',tip=GOLD)
    I=land(cam,t,-60,40,('9a5a35','d59a55','ffe2b8'),2,26,12) if 0 else [];I+=items(c,cam,m);paintall(c,I)
    tagr(c,'NASA TESTS, 1979-80',540,300,64,WHT,'0f3b5c',(k-.1)/.2)
    v=ez((k-2.3)/1.2);x0,w=120,840
    for q,(y,f,s,cl_) in enumerate(((960,1,'NO WINGLETS',ROSE),(1130,1-.2*v,'WITH WINGLETS','12806f'))):
        a=ez((k-1.0-.35*q)/.3)
        if a<=0: continue
        rr(c,x0,y,w,112,26);c.set_source_rgba(1,1,1,.35*a);c.fill();rr(c,x0,y,max(60,w*f*a),112,26);c.set_source_rgba(*hx(cl_,1));c.fill();txt(c,s,x0+34,y+72,48,hx(WHT,a),0)
    tagr(c,'drag from the swirl',540,900,44,NAVY,WHT,(k-1.0)/.2)
    if v>0: big(c,'-20%',860,130,WHT,0);txt(c,'-20%',874,1210,62,hx(NAVY,ez((k-3.0)/.2)))
def truck(c,x,y,s,col):
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_join(1)
    rr(c,-120,-62,190,74,34);c.set_source(lin(0,-62,0,12,(0,*hx('ffffff')),(.5,*hx(col)),(1,*hx('6b4a8f'))));c.fill()
    rr(c,76,-52,56,66,12);c.set_source_rgba(*hx(NAVY));c.fill();rr(c,100,-42,26,26,6);c.set_source_rgba(*hx(CY));c.fill();c.rectangle(-120,10,250,10);c.set_source_rgba(*hx(NAVY));c.fill()
    for q in(-95,-62,30,104): c.new_path();c.arc(q,24,17,0,7);c.set_source_rgba(*hx('120f28'));c.fill();c.arc(q,24,7,0,7);c.set_source_rgba(*hx('c9c4e6'));c.fill()
    c.restore()
def s6(c,t):
    k=t-A[6];sky(c,(0,'ffe08a'),(.55,'ffb35c'),(1,'f07a4a'));v=ez((k-1.3)/2.3);big(c,f'{int(round(100000*v,-3)):,}',420,170,WHT,ez((k-1.2)/.25));txt(c,'gallons saved',540,505,60,hx(NAVY,ez((k-1.4)/.25)))
    n=11;L=[(230+310*(q%3)+(155 if q>8 else 0),705+128*(q//3)) for q in range(11)]
    if k<1.35:   # a 3D jet makes the entrance first
        cam=Cam((38,-32+5*k,11),(-1,0,1),1200,540,800);m,T_=P3(WA);c.push_group();paintall(c,items(c,cam,m));c.pop_group_to_source();c.paint_with_alpha(1-ez((k-1.05)/.3));tagr(c,'ONE JET, ONE YEAR',540,345,72,NAVY,WHT,min(ez(k/.2),1-ez((k-1.0)/.2)))
    for q,(x,y) in enumerate(L):
        z=ez((k-1.45-.19*q)/.3)
        if z>0:
            c.new_path();truck(c,x-900*(1-z),y+3*math.sin(t*16+q)*(1-z),1.05,(CORAL,LILAC,CY)[q%3])
    tagr(c,'ABOUT 11 TANKER TRUCKS',540,1215,58,NAVY,WHT,(k-3.8)/.25);txt(c,'per jet, per year (737-700)',540,575,40,hx(NAVY,ez((k-1.8)/.25)))
def s7(c,t):
    k=t-A[7];sky(c,(0,'6d6a8f'),(1,'8d89ad'));cam=Cam((-34,0,46),(0,0,0),1130,540,800);b=ez((k-1.55)/.7)
    def poly(P,col,a=1):
        x,y,z=cam(V(P,float));c.new_path();c.move_to(x[0],y[0]);[c.line_to(x[j],y[j]) for j in range(1,len(P))];c.close_path();c.set_source_rgba(*hx(col,a));c.fill()
    g=-4;lim=18.1;gl=.7
    poly([(23,-60,g),(23,60,g),(60,60,g),(60,-60,g)],'e8d9f5');poly([(23,-60,g),(23,60,g),(24.6,60,g),(24.6,-60,g)],CORAL)
    for s in(-1,1): poly([(19,s*lim-.2,gl),(19,s*lim+.2,gl),(-21,s*lim+.2,gl),(-21,s*lim-.2,gl)],GOLD)
    poly([(22,-.2,g),(22,.2,g),(-26,.2,g),(-26,-.2,g)],WHT,.6)
    for s in(-1,1):   # neighbours, dimmed
        m,_=P3(WA);paintall(c,items(c,cam,m,.5,(.72,.70,.84),(-1,s*36,0)))
    ang=.10+(1.45-.10)*b;m,T_=P3(ang,L=4.3,half=14.7,tip=ROSE if b<.5 else CORAL)
    c.new_path();paintall(c,[(z,kk,x+10,y+16,V([.33,.31,.45])) for z,kk,x,y,C_ in items(c,cam,m,off=(0,0,-3))]);paintall(c,items(c,cam,m))
    e=T_[1][0]
    for s in(-1,1):
        x,y,z=cam(V([[e[2]-.8,s*e[0],e[1]]]))
        if b<.5: q=(t*1.3)%1;c.new_path();c.arc(x[0],y[0],48+22*q,0,7);c.set_line_width(9);c.set_source_rgba(*hx(ROSE,ez((k-.3)/.2)*(1-.6*q)));c.stroke()
    if k<1.5: tagr(c,'LONGER WING: TOO WIDE',540,1215,60,ROSE,WHT,(k-.3)/.2)
    else: tagr(c,'BENT UP: IT FITS',540,1235,64,'12806f',WHT,(k-1.9)/.2)
    head(c,'Can\'t go wider?','Go UP.',ez((k-1.5)/.25) if k>1.5 else 0)
    if k<1.5: tagr(c,'AT THE GATE',540,330,80,WHT,NAVY,(k-.05)/.2)
def scene(c,t,i):
    c.new_path();c.set_dash([]);(s0,s1,s2,s3,s4_,s5,s6,s7)[i](c,t)
GROUP=[0,1,2,3,4,5,6,7]
