from kit import *
# ================= WHITE TRAILS: screen-print poster look, cobalt + coral + lemon + cream, with paper grain
COB,NAV,COR,LEM,CRM,SKY,TEA='2350d6','10205c','ff6b57','ffd93b','f8f3e6','6fb1ff','1f8f9c'
_r=np.random.default_rng(8);_n=(_r.random((H//2,W//2))*255).astype(np.uint8);_g=np.zeros((H//2,W//2,4),np.uint8);_g[...,3]=np.where(_n>205,26,0);GR=surf(_g)
def grain(c): c.save();c.scale(2,2);c.set_source_surface(GR);c.paint();c.restore()
def dsc(c,x,y,r,col,a=1): c.new_sub_path();c.arc(x,y,max(r,.1),0,7);c.set_source_rgba(*hx(col,a));c.fill()
def poly(c,P,col,a=1): c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path();c.set_source_rgba(*hx(col,a));c.fill()
def bg(c,a,b): c.set_source(lin(0,0,0,1500,(0,*hx(a)),(1,*hx(b))));c.paint()
def top(c,x,y,s,rot=0,body=CRM,acc=COR):   # airliner from below, nose up at rot=0
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    for m in(-1,1):
        poly(c,((m*14,-34),(m*188,70),(m*190,92),(m*14,42)),body);poly(c,((m*10,132),(m*66,168),(m*66,184),(m*10,166)),body)
        poly(c,((m*150,47),(m*188,70),(m*190,92),(m*150,80)),acc)
        rr(c,m*68-13,-26,26,58,11);c.set_source_rgba(*hx(NAV));c.fill()
    c.move_to(0,-172);c.curve_to(22,-150,23,-120,23,-90);c.line_to(20,110);c.curve_to(17,150,8,180,0,192);c.curve_to(-8,180,-17,150,-20,110);c.line_to(-23,-90);c.curve_to(-23,-120,-22,-150,0,-172);c.set_source_rgba(*hx(body));c.fill()
    poly(c,((0,120),(5,196),(-5,196)),acc);c.restore()
def trail(c,x,y,s,rot,L,w0,w1,a=1,fade=1,wob=0):      # two lines behind the engines; L in px
    c.save();c.translate(x,y);c.rotate(rot);n=44
    for m in(-1,1):
        P=[]
        for q in range(n+1):
            u=q/n;cx=m*68*s*(1-.35*min(1,u*1.6))+wob*24*math.sin(u*9+m)*u;P.append((cx,60*s+u*L,(w0+(w1-w0)*u)/2*(1+.12*math.sin(u*38+m*2))))
        c.move_to(P[0][0]-P[0][2],P[0][1]);[c.line_to(p[0]-p[2],p[1]) for p in P];[c.line_to(p[0]+p[2],p[1]) for p in P[::-1]];c.close_path()
        c.set_source(lin(0,60*s,0,60*s+L,(0,1,1,1,0),(.05,1,1,1,a),(.55,1,1,1,a*(1-.35*fade)),(1,1,1,1,a*(1-fade))));c.fill()
    c.restore()
def hills(c,t):
    for y,col,ph,am in((1180,'1b3fae',0,60),(1270,'16318a',2,46),(1330,NAV,4,30)):
        c.move_to(0,H);[c.line_to(x,y+am*math.sin(x/190+ph)+am*.4*math.sin(x/83+ph*2)) for x in range(0,W+20,20)];c.line_to(W,H);c.close_path();c.set_source_rgba(*hx(col));c.fill()
def kid(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_cap(1);c.set_line_join(1)
    def L(P,w,col): c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.set_line_width(w);c.set_source_rgba(*hx(col));c.stroke()
    L(((-14,-60),(-18,0)),20,LEM);L(((14,-60),(18,0)),20,LEM);L(((0,-128),(0,-74)),52,COR)
    a=.12*math.sin(t*3);L(((14,-138),(56,-178+20*a),(88,-226+40*a)),15,'c98a62');L(((-16,-136),(-38,-92)),15,'c98a62')
    dsc(c,4,-188,30,'c98a62');c.new_path();c.arc(0,-194,33,math.pi*.75,math.pi*1.85);c.close_path();c.set_source_rgba(*hx('2a1a1a'));c.fill();c.restore()
RA,RB=.62,-.5
def look(c,t,k,mode):
    bg(c,'1a3fc0','7fb8ff')
    dsc(c,960,1160,105,LEM,.95);dsc(c,960,1160,150,LEM,.18)
    # plane A draws, plane B does not
    xa,ya=530+13*k,730-18*k
    trail(c,xa,ya,1.02,RA,1250,26,74,1,.25)
    top(c,xa,ya,1.02,RA)
    xb,yb=850-16*k,960-29*k
    top(c,xb,yb,.66,RB,CRM,LEM)
    hills(c,t);kid(c,330,1292,.9,t)
    if mode==0:
        head(c,'Why does only ONE','leave a white line?',1)
        v=on(k,2.7,9);
        pill(c,'NO LINE?',xb+20,yb+215,46,CRM,NAV,v)
    else:
        head(c,'Long white trail?','Cold, humid air.',ez((k-1.7)/.25))
def puffs(c,t,x,y,k,wh):
    r=random.Random(5);n=34
    P=[]
    for q in range(n):
        u=((q/n)+t*.16)%1;sd=-1 if q%2 else 1;P.append((u,sd,r.random()))
    for u,sd,z in sorted(P,reverse=True):
        R=(26+96*u)*(.75+.5*z);xx=x+sd*(100-30*u)+60*(z-.5)*u;yy=y+130+430*u
        a=min(1,u*9)*(1-ez((u-.8)/.2));g=[.36+(1-.36)*wh]*3
        c.new_sub_path();c.arc(xx+10,yy+14,R,0,7);c.set_source_rgba(*[v*(.80+.02*i) for i,v in enumerate(g)],a*.9);c.fill();c.new_sub_path();c.arc(xx,yy,R*.93,0,7);c.set_source_rgba(*g,a);c.fill()
def s1(c,t):
    k=t-A[1];wh=ez((k-.9)/.7);bg(c,COR,'ffb27a')
    for q in range(5): c.move_to(-50,300+q*260+((t*60)%260));c.line_to(W+50,120+q*260+((t*60)%260));c.set_line_width(5);c.set_source_rgba(1,1,1,.18);c.stroke()
    puffs(c,t,540,560,k,wh);top(c,540,660,1.5,0,CRM,NAV)
    a=on(k,-.3,1.05,.15);pill(c,'SMOKE?',540,330,96,NAV,CRM,a)
    if k>.45: u=ez((k-.45)/.25);c.move_to(320,300);c.line_to(320+440*u,300);c.set_line_width(18);c.set_source_rgba(*hx(COR,a));c.stroke()
    pill(c,"IT'S A CLOUD",540,330,96,CRM,NAV,ez((k-1.25)/.2))
def s2(c,t):
    k=t-A[2];bg(c,NAV,'2a49b8');y=800
    # engine cutaway: air enters left, exhaust leaves right
    ex=ez((k-1.9)/.6)
    r=random.Random(2)
    if ex>0:
        poly(c,((690,y-88),(W+40,y-300),(W+40,y+300),(690,y+88)),COR,.22*ex)
        for q in range(64):
            u=((q*.618)+t*.55)%1;yy=y+(r.random()-.5)*(150+430*u);xx=690+u*430;z=q%4==0 and k>3.6
            if q%4==0 and not z: continue
            if z: dsc(c,xx,yy,11,'05070f',ex);dsc(c,xx-3,yy-3,3.5,'6b7390',ex)
            else: c.save();c.translate(xx,yy);dsc(c,0,0,13,SKY,ex);dsc(c,-11,-11,7,CRM,ex);dsc(c,11,-11,7,CRM,ex);c.restore()
    c.move_to(150,y-250);c.curve_to(300,y-300,520,y-270,700,y-120);c.line_to(700,y+120);c.curve_to(520,y+270,300,y+300,150,y+250);c.close_path();c.set_source_rgba(*hx(CRM));c.fill()
    c.move_to(150,y-212);c.curve_to(300,y-250,520,y-220,700,y-88);c.line_to(700,y+88);c.curve_to(520,y+220,300,y+250,150,y+212);c.close_path();c.set_source_rgba(*hx('0b1540'));c.fill()
    for q in range(3):        # spinning blade rows, side view
        x=205+q*82;h=(205,150,120)[q]
        for j in range(9):
            yy=((j/9+t*1.3)%1)*2-1;c.move_to(x-12,y+yy*h);c.line_to(x+14,y+yy*h+16);c.set_line_width(11);c.set_source_rgba(*hx('8ea6e8'));c.stroke()
        c.rectangle(x-5,y-h,10,2*h);c.set_source_rgba(*hx(SKY,.5));c.fill()
    rr(c,170,y-22,400,44,20);c.set_source_rgba(*hx('8ea6e8'));c.fill()
    f=ez((k-.5)/.4)
    for q in range(9):        # flame
        for m in(-1,1):
            L=(120+34*math.sin(t*9+q*2))*f;yy=y+m*(42+q%3*26);poly(c,((440,yy-17),(440+L*1.5,yy),(440,yy+17)),(COR,LEM,'ff9a3c')[q%3],.85)
    # fuel line
    c.move_to(470,470);c.line_to(470,y-62);c.set_line_width(26);c.set_source_rgba(*hx(CRM));c.stroke();c.set_line_width(13);c.set_source_rgba(*hx('ff9a3c'));c.set_dash([26,16],-t*120);c.move_to(470,470);c.line_to(470,y-62);c.stroke();c.set_dash([])
    pill(c,'JET FUEL',470,440,58,'ff9a3c',NAV,1)
    pill(c,'WATER VAPOR',800,1185,52,SKY,NAV,ez((k-1.1)/.25))
    pill(c,'+ SOOT SPECKS',285,1185,50,'05070f',CRM,ez((k-3.9)/.25))
def s3(c,t):
    k=t-A[3];u=ez((k-.5)/2.2);bg(c,'0e1a4c','4f8dea')
    for q in range(46):
        r=random.Random(q);x=r.random()*W+18*math.sin(t+q);y=(r.random()*1500+t*(30+50*r.random()))%1500;dsc(c,x,y,3+5*r.random(),CRM,.75*u)
    x,y0,y1=300,470,1080;T0=70-140*u
    rr(c,x-62,y0-60,124,y1-y0+90,62);c.set_source_rgba(*hx(CRM));c.fill();dsc(c,x,y1+70,108,CRM);dsc(c,x,y1+70,82,COR if u<.55 else SKY)
    f=(T0+90)/180;yy=y1-(y1-y0)*f;rr(c,x-28,yy,56,y1+70-yy,20);c.set_source_rgba(*hx(COR if u<.55 else SKY));c.fill()
    for v in(70,30,-10,-50,-70): 
        q=y1-(y1-y0)*((v+90)/180);c.rectangle(x+70,q-4,44,8);c.set_source_rgba(*hx(CRM));c.fill();txt(c,f'{v}°'.replace('-','−') ,x+128,q+14,42,hx(CRM),0)
    c.save();c.translate(250,0);big(c,f'{T0:.0f}°F'.replace('-','−'),700,150,LEM if u<.6 else CRM,1);c.restore()
    pill(c,'CRUISING ALTITUDE',540,330,70,CRM,NAV,1);pill(c,'as cold as this',790,800,48,NAV,CRM,ez((k-2.6)/.25))
def flake(c,x,y,R,g,rot,a=1,lw=.1):
    c.save();c.translate(x,y);c.rotate(rot);c.set_line_cap(1);c.set_source_rgba(1,1,1,a)
    for q in range(6):
        c.save();c.rotate(q*math.pi/3);L=R*g;c.set_line_width(R*lw);c.move_to(0,0);c.line_to(L,0);c.stroke();c.set_line_width(R*lw*.7)
        for p in(.42,.68):
            if g>p:
                h=R*.34*(g-p)/(1-p)*(1.25-p)
                for m in(-1,1): c.move_to(R*p,0);c.line_to(R*p+h*.8,m*h);c.stroke()
        c.restore()
    c.new_path()
    for q in range(6): c.line_to(R*.3*g*math.cos(q*math.pi/3),R*.3*g*math.sin(q*math.pi/3))
    c.close_path();c.set_line_width(R*lw*.7);c.stroke();c.restore()
def s4(c,t):
    k=t-A[4];fz=ez((k-2.1)/1.2);bg(c,TEA,'0f4a6b')
    for q in range(14):
        r=random.Random(q+40);x=r.random()*W;y=560+r.random()*720;z=ez((k-2.0-r.random())/.6)
        if math.hypot(x-540,y-850)<330: continue
        dsc(c,x,y,13,'0a1a2e',.8);flake(c,x,y,46,z,t*.3+q,.75) if z>0 else dsc(c,x+8,y-8,12,SKY,.6)
    X,Y=540,860
    for q in range(40):       # vapor gathers on the soot speck
        r=random.Random(q);an=r.random()*6.28;d0=360+260*r.random();u=ez((k-.1-1.3*r.random())/.9);d=d0*(1-u)+95*u;x,y=X+d*math.cos(an+.5*u),Y+d*(.66+.34*u)*math.sin(an+.5*u);dsc(c,x,y,20,SKY,.95*(1-fz));dsc(c,x-6,y-7,6,CRM,.9*(1-fz))
    gl=ez((k-.7)/1.2);dsc(c,X,Y,150*gl,SKY,.75*(1-.6*fz))
    if fz>0: flake(c,X,Y,345,fz,.26+.05*t,1,.085)
    c.new_path()
    for q in range(11): rr_=(62 if q%2 else 78);c.line_to(X+rr_*math.cos(q*.571),Y+rr_*math.sin(q*.571))
    c.close_path();c.set_source_rgba(*hx('0a1222'));c.fill();dsc(c,X-20,Y-22,13,'46506b')
    pill(c,'SOOT SPECK',540,330,80,'0a1222',CRM,1-ez((k-2.0)/.15));pill(c,'ICE CRYSTAL',540,330,88,CRM,'0f4a6b',ez((k-2.4)/.2))
def clock(c,x,y,r,h,col,hours):
    dsc(c,x,y,r+8,NAV);dsc(c,x,y,r,CRM)
    for q in range(12): a=q*math.pi/6;dsc(c,x+r*.8*math.cos(a),y+r*.8*math.sin(a),4,NAV)
    c.set_line_cap(1);c.set_source_rgba(*hx(NAV))
    for a,l,w in((h*2*math.pi/12,.45,9),(h*2*math.pi,.68,6)): c.move_to(x,y);c.line_to(x+r*l*math.sin(a),y-r*l*math.cos(a));c.set_line_width(w);c.stroke()
def s56(c,t):
    k=t-A[5];g=t-A[6];c.set_source_rgba(*hx(NAV));c.paint();m=ez((g+.1)/.45)
    h1=1000-500*m;y0=230                                    # dry panel shrinks to make room for the humid one
    c.save();rr(c,40,y0,1000,h1,36);c.clip();c.set_source(lin(0,y0,0,y0+h1,(0,*hx('ff8f5a')),(1,*hx(LEM))));c.paint()
    x=(120+330*k)%1560;yy=y0+h1*(.62-.08*m)
    c.save();trail(c,x,yy,.62,math.pi/2,330,16,20,1,1);c.restore();top(c,x,yy,.62,math.pi/2,CRM,NAV)
    r=random.Random(4)
    for q in range(26):       # the last crystals shrinking away
        xx=60+q*38;age=(x-xx)/330
        if 1<age<2.0: dsc(c,xx,yy+(r.random()-.5)*70,7*(2.0-age),CRM,.9)
    pill(c,'DRY AIR',230,y0+95,60,NAV,LEM,1);clock(c,930,y0+95,62,min(k,2.6)*.05,CRM,0);pill(c,'GONE IN MINUTES',540,y0+h1-34,46,CRM,NAV,ez((k-1.7)/.2));c.restore()
    if m>0:
        y1=y0+h1+30;h2=1270-y1+0
        c.save();rr(c,40,y1,1000,max(h2,1),36);c.clip();c.set_source(lin(0,y1,0,y1+520,(0,*hx('155f9c')),(1,*hx('5fb7c9'))));c.paint()
        x=140+520*g;yy=y1+300;sp=ez((g-1.6)/2.6)
        r=random.Random(9)
        for q in range(46):   # trail widening into wisps
            xx=20+q*24
            if xx>x-60: continue
            z=r.random();wv=math.sin(q*.5+z*3)
            for j in(-1,0,1):
                c.save();c.translate(xx+40*sp*wv,yy+j*(12+68*sp)*(.7+.6*z)-20*sp*wv);c.rotate(-.18*sp);c.scale(1,(.42-.18*sp));G=C.RadialGradient(0,0,0,0,0,34+90*sp);G.add_color_stop_rgba(0,1,1,1,.85-.35*sp);G.add_color_stop_rgba(1,1,1,1,0);c.set_source(G);c.new_sub_path();c.arc(0,0,34+90*sp,0,7);c.fill();c.restore()
        top(c,x,yy,.62,math.pi/2,CRM,COR)
        pill(c,'HUMID AIR',260,y1+90,60,CRM,'155f9c',1);clock(c,930,y1+90,62,max(0,g-.4)*1.5,CRM,1);pill(c,'LASTS FOR HOURS',540,y1+470,50,NAV,CRM,on(g,1.5,2.7,.2));pill(c,'SPREADS INTO WISPY CLOUDS',540,y1+470,46,NAV,CRM,ez((g-2.9)/.2));c.restore()
def scene(c,t,i):
    if i==0: look(c,t,t,0)
    elif i==7: look(c,t,t-A[7],1)
    elif i in(5,6): s56(c,t)
    else: {1:s1,2:s2,3:s3,4:s4}[i](c,t)
    grain(c)
GROUP=[0,1,2,3,4,5,5,7]
