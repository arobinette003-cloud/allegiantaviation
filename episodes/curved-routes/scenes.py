from kit import *
# ================= CURVED ROUTES: paper atlas that wraps into a globe
_L=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'land.json')))   # simplified Natural Earth coastlines (public domain)
LC,K,Y00=-147,5.35,1240                 # map centre longitude, px per degree, equator height
NYC,TYO=(40.64,-73.78),(35.55,139.78-360)
RED,GOLD,INK,PAPER='d1352b','ffb703','1d2a44','f3e6c8'
def _dens(r):
    o=[]
    for (a,b),(d,e) in zip(r,r[1:]+r[:1]):
        n=max(1,int(max(abs(d-a),abs(e-b))/3)) if abs(d-a)<180 else 1
        o+=[(a+(d-a)*q/n,b+(e-b)*q/n) for q in range(n)]
    return np.array(o)
RG=[]
for r in _L:
    r=np.array(r,float);r[:,0]=np.degrees(np.unwrap(np.radians(r[:,0])));a=_dens([tuple(p) for p in r])
    if a[:,1].mean()<-60: continue
    m=a[:,0].mean();a[:,0]+=-360*round((m-LC)/360);RG.append(a)
def merc(lo,la): la=np.radians(np.clip(la,-84,84.5));return W/2+(lo-LC)*K,Y00-np.degrees(np.log(np.tan(np.pi/4+la/2)))*K
CX0,CY0,RR=540,850,440
def orth(lo,la,c0,l0):
    lo,la=np.radians(np.asarray(lo)-l0),np.radians(la);c=math.radians(c0)
    x=np.cos(la)*np.sin(lo);y=math.cos(c)*np.sin(la)-math.sin(c)*np.cos(la)*np.cos(lo);z=math.sin(c)*np.sin(la)+math.cos(c)*np.cos(la)*np.cos(lo)
    h=np.hypot(x,y)+1e-9;f=np.where(z<0,1/h,1);return CX0+RR*x*f,CY0-RR*y*f,z
def proj(lo,la,k,v):
    if k<=0: return (*merc(lo,la),np.ones(np.shape(lo)))
    X,Y,z=orth(lo,la,*v)
    if k>=1: return X,Y,z
    a,b=merc(lo,la);return a+(X-a)*k,b+(Y-b)*k,z
def _v(p): a,b=map(math.radians,p);return np.array([math.cos(a)*math.cos(b),math.cos(a)*math.sin(b),math.sin(a)])
_a,_b=_v(NYC),_v(TYO);_w=math.acos(_a@_b)
def gc(u):
    p=(math.sin((1-u)*_w)*_a+math.sin(u*_w)*_b)/math.sin(_w);lo=math.degrees(math.atan2(p[1],p[0]));return (lo-360 if lo>0 else lo),math.degrees(math.asin(p[2]))
GC=np.array([gc(q/80) for q in range(81)])
_m=lambda la:math.log(math.tan(math.pi/4+math.radians(la)/2))
RH=np.array([(NYC[1]+(TYO[1]-NYC[1])*q/80,math.degrees(2*math.atan(math.exp(_m(NYC[0])+(_m(TYO[0])-_m(NYC[0]))*q/80))-math.pi/2)) for q in range(81)])
mix=lambda a,b,k:tuple(x+(y-x)*k for x,y in zip(hx(a),hx(b)))
_s=random.Random(8);ST=[(_s.random()*W,_s.random()*H,_s.random()*2.4+.6,_s.random()*7) for _ in range(150)]
def world(c,t,k=0,v=(69.9,-146.5)):
    if k>0:
        c.set_source(lin(0,0,0,H,(0,*hx('0b1030')),(1,*hx('241a4a'))));c.paint()
        for x,y,r,p in ST: c.arc(x,y,r,0,7);c.set_source_rgba(1,1,1,.45+.35*math.sin(t*1.3+p));c.fill()
        if k>.9: g=C.RadialGradient(CX0,CY0,RR*.95,CX0,CY0,RR*1.22);g.add_color_stop_rgba(0,.45,.75,1,.6*(k-.9)*10);g.add_color_stop_rgba(1,.45,.75,1,0);c.set_source(g);c.arc(CX0,CY0,RR*1.22,0,7);c.fill()
    c.save();x0,x1=(CX0-RR)*k,W+(CX0+RR-W)*k;y0,y1=(CY0-RR)*k,H+(CY0+RR-H)*k
    if k>0: rr(c,x0,y0,x1-x0,y1-y0,max(1,min(RR,(x1-x0)/2,(y1-y0)/2)*k));c.clip()
    c.set_source_rgba(*mix(PAPER,'1f6fb2',k));c.paint()
    c.set_line_width(2);c.set_source_rgba(*mix('b59b6a','9fd0f5',k)[:3],.38)
    lines=[(np.full(40,float(lo)),np.linspace(-80,84,40)) for lo in range(LC-168,LC+181,15)]+[(np.linspace(LC-179,LC+179,90),np.full(90,float(la))) for la in range(-60,85,15)]
    for lo,la in lines:
        X,Y,z=proj(lo,la,k,v);pen=0
        for a,b,q in zip(X,Y,z):
            if q<0 and k>.3: pen=0;continue
            (c.line_to if pen else c.move_to)(a,b);pen=1
    c.stroke()
    fill=mix('93b07a','74c476',k);edge=mix('5f7d4c','3f8f57',k)
    for a in RG:
        X,Y,z=proj(a[:,0],a[:,1],k,v)
        if k>.5 and z.max()<0: continue
        c.move_to(X[0],Y[0])
        for x,y in zip(X[1:],Y[1:]): c.line_to(x,y)
        c.close_path();c.set_source_rgba(*fill);c.fill_preserve();c.set_line_width(2);c.set_source_rgba(*edge);c.stroke()
    if k>.9: g=C.RadialGradient(CX0-150,CY0-170,60,CX0,CY0,RR);g.add_color_stop_rgba(0,1,1,1,.16);g.add_color_stop_rgba(.6,0,0,0,0);g.add_color_stop_rgba(1,0,0,.1,.45*(k-.9)*10);c.set_source(g);c.paint()
    c.restore()
def line(c,A_,u,col,k=0,v=(69.9,-146.5),w=13,dash=None,slack=0,al=1,t=0):
    if u<=0:return
    X,Y,z=proj(A_[:,0],A_[:,1],k,v);n=len(X)-1;m=u*n;pts_=[]
    for q in range(n+1):
        if q>m: break
        s=q/n;b=slack*math.sin(math.pi*s);pts_.append((X[q]+18*slack*math.sin(s*15+t*5)*math.sin(math.pi*s)*.5,Y[q]+b*150+slack*26*math.sin(s*21+t*4)*math.sin(math.pi*s)))
    q=int(m)
    if q<n: f=m-q;pts_.append((X[q]+(X[q+1]-X[q])*f,Y[q]+(Y[q+1]-Y[q])*f))
    for wd,cc,aa in((w+10,'fffaf0',.9*al),(w,col,al)):
        c.set_dash(dash or []);c.move_to(*pts_[0])
        for p in pts_[1:]: c.line_to(*p)
        c.set_line_width(wd);c.set_line_join(1);c.set_line_cap(1 if not dash else 0);c.set_source_rgba(*hx(cc,aa if not dash or wd==w else 0));c.stroke()
    c.set_dash([])
def jet(c,A_,u,k=0,v=(69.9,-146.5),s=.62):
    f=lambda q:[float(r[0]) for r in proj(np.array([np.interp(q*80,range(81),A_[:,0])]),np.array([np.interp(q*80,range(81),A_[:,1])]),k,v)[:2]]
    x,y=f(u);a,b=f(max(0,u-.012));d,e=f(min(1,u+.012));c.save();c.translate(x,y);c.rotate(math.atan2(e-b,d-a));c.scale(s,s)
    c.move_to(110,0);c.curve_to(104,-15,90,-17,70,-17);c.line_to(35,-17);c.line_to(-30,-120);c.line_to(-54,-120);c.line_to(-20,-17);c.line_to(-80,-12);c.line_to(-112,-48);c.line_to(-128,-48);c.line_to(-110,0);c.line_to(-128,48);c.line_to(-112,48);c.line_to(-80,12);c.line_to(-20,17);c.line_to(-54,120);c.line_to(-30,120);c.line_to(35,17);c.line_to(70,17);c.curve_to(90,17,104,15,110,0);c.close_path()
    c.set_line_width(20);c.set_line_join(1);c.set_source_rgba(*hx(INK));c.stroke_preserve();c.set_source_rgba(1,1,1,1);c.fill();c.restore()
def city(c,p,n,k=0,v=(69.9,-146.5),dy=62,ax=0):
    X,Y,_=proj(np.array([p[1]]),np.array([p[0]]),k,v);x,y=float(X[0]),float(Y[0]);c.arc(x,y,17,0,7);c.set_source_rgba(1,1,1,1);c.fill_preserve();c.set_line_width(8);c.set_source_rgba(*hx(INK));c.stroke();pill(c,n,x+ax,y+dy,38,INK,'ffffff',1)
def cities(c,k=0,v=(69.9,-146.5)): city(c,NYC,'NEW YORK',k,v,78,0 if k<.5 else 0);city(c,TYO,'TOKYO',k,v,78)
def scene(c,t,i):
    if i==0:
        world(c,t);line(c,GC,1,GOLD,al=.35);u=.36+.2*ez(t/4.2);line(c,GC,u,GOLD);cities(c);jet(c,GC,u,s=.8+.06*math.sin(t*4));head(c,'Tokyo flight...','over the ARCTIC?',1)
    elif i==1:
        world(c,t);line(c,GC,1,GOLD,al=.4);u=ez((t-A[1])/1.1);line(c,RH,u,RED,dash=[34,20]);cities(c)
        k=ez((t-A[1]-1.0)/.2);pill(c,'LOOKS SHORTER?',540,1190,62,RED,'ffffff',k)
    elif i==2:
        world(c,t);line(c,GC,1,GOLD,al=.4);line(c,RH,1,RED,dash=[34,20],al=.4)
        for q,la in enumerate((0,32,56,71,78)):
            k=ez((t-A[2]-.5-q*.28)/.25)
            if k<=0: continue
            x,y=merc(np.array([-147.]),np.array([float(la)]));r=6*K/math.cos(math.radians(la))*k;c.arc(float(x[0]),float(y[0]),r,0,7);c.set_source_rgba(*hx('7b2cbf',.42));c.fill_preserve();c.set_line_width(7);c.set_source_rgba(*hx('7b2cbf'));c.stroke()
        k=ez((t-A[2]-1.8)/.2);pill(c,'SAME SIZE IN REAL LIFE',540,1130,54,'7b2cbf','ffffff',k)
    elif i in(3,4,5,6):
        k=ez((t-A[3]-.1)/1.7);r=ez((t-A[3]-.4)/2.6);v=(69.9-34*(1-r),-146.5+26*(1-r)+(3*math.sin(t*.5)*0))
        world(c,t,k,v)
        if i==3:
            line(c,GC,1,GOLD,k,v,al=.4*(1-ez((t-A[3])/.5)));sl=ez((t-A[3]-1.9)/.4);sn=t-A[3]-3.3
            slack=1-ez(sn/.25) if sn>0 else 1
            if sn>.25: slack=.12*math.exp(-(sn-.25)*6)*math.sin(sn*50)
            if sl>0: line(c,GC,1,GOLD,k,v,slack=slack,al=sl,t=t)
            cities(c,k,v);pill(c,'PULLED TIGHT',540,330,72,GOLD,INK,ez((sn-.1)/.2))
        else:
            if i==6: line(c,RH,ez((t-A[6]-.2)/1.5),RED,k,v,dash=[30,18],w=12)
            line(c,GC,1,GOLD,k,v);cities(c,k,v)
            if i==4:
                jet(c,GC,.12+.4*ez((t-A[4])/3.2),k,v,.6);q=ez((t-A[4]-1.7)/.2);X,Y,_=orth(np.array([-152.]),np.array([64.5]),*v);x,y=float(X[0]),float(Y[0])
                pill(c,'ALASKA',x+20,y+185,54,'ffffff',INK,q);arr(c,x+10,y+108,-6,-92,'ffffff',q,16)
                pill(c,'NORTH POLE',540,340,40,'9fd0f5',INK,ez((t-A[4]-.3)/.2));X,Y,_=orth(np.array([0.]),np.array([89.9]),*v);q=ez((t-A[4]-.3)/.2);arr(c,540,368,float(X[0])-540,float(Y[0])-385,'9fd0f5',q,12)
            if i==5:
                u=ez((t-A[5]-.1)/1.3);jet(c,GC,.52+.13*ez((t-A[5])/2),k,v,.6);big(c,f'~{int(round(6750*u,-1)):,} miles',330,140,GOLD,1)
            if i==6:
                jet(c,GC,.65,k,v,.6);f=1040/8400
                for y,ml,col,n,q in((235,6750,GOLD,'~6,750 mi',1),(320,7950,RED,'~7,950 mi',ez((t-A[6]-.3)/1.6))):
                    rr(c,40,y,max(60,ml*f*q),66,18);c.set_source_rgba(*hx(col));c.fill()
                    if q>.55: txt(c,n,66,y+48,44,hx(INK if col==GOLD else 'ffffff'),0)
                pill(c,'+1,200 miles',540,1215,80,RED,'ffffff',ez((t-A[6]-2.0)/.2))
    else:
        # seatback screen
        c.set_source(lin(0,0,0,H,(0,*hx('d9c2a0')),(1,*hx('a98a68'))));c.paint()
        rr(c,60,140,960,1900,120);c.set_source(lin(60,0,1020,0,(0,*hx('4b3f72')),(.5,*hx('6a5a9c')),(1,*hx('4b3f72'))));c.fill()
        rr(c,110,420,860,800,50);c.set_source_rgba(*hx('12141f'));c.fill();c.save();rr(c,140,450,800,740,28);c.clip()
        c.translate(540,820);c.scale(.72,.72);c.translate(-540,-880);world(c,t)
        e=ez((t-A[7]-3.9)/.4)
        for q,(d,s) in enumerate(((-7,.5),(6,1.5),(12,2.4))):
            a=ez((t-A[7]-.4-q*.45)/.3)*(1-e)
            if a>0: X=GC.copy();X[:,1]-=d*np.sin(np.linspace(0,math.pi,81))+1.5*np.sin(np.linspace(0,math.pi*3,81));line(c,X,1,'5b8def',w=8,al=.75*a)
        line(c,GC,1,GOLD,w=16);cities(c);jet(c,GC,.25+.35*ez((t-A[7])/5.5),s=.85);c.restore()
        for q,(n,x) in enumerate((('WIND',235),('WEATHER',500),('AIRSPACE',820))): pill(c,n,x,330,46,'5b8def','ffffff',ez((t-A[7]-1.3-q*.42)/.2)*(1-e))
        head(c,'The curve IS','the shortcut',e)
GROUP=[0,0,0,3,3,3,3,7]
