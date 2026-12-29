from kit import *
# ================= TURBULENCE: a doodle in an engineer's notebook. Wobbly pen lines redrawn 7 times a second, marker fills slightly off register.
PEN,COR,TEA,YEL,PNK,SKY,PAP,GRY='1c2a5e','ff6b4a','1fa595','ffd93b','ff9fc0','8fd0f5','fdfdf8','c9d2e3'
def boil(t,s): return random.Random(int(t*7)*977+s*131)
def dens(P,cl_,st=46):
    o=[];Q=P+[P[0]] if cl_ else P
    for a,b in zip(Q,Q[1:]):
        n=max(1,int(math.hypot(b[0]-a[0],b[1]-a[1])/st));o+=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n)]
    return o if cl_ else o+[Q[-1]]
def trace(c,P,cl_):
    c.new_path();n=len(P)
    if cl_:
        m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2);c.move_to(*m(P[-1],P[0]))
        for i in range(n):
            e=m(P[i],P[(i+1)%n]);p=P[i];s=c.get_current_point();c.curve_to(s[0]+(p[0]-s[0])*.75,s[1]+(p[1]-s[1])*.75,e[0]+(p[0]-e[0])*.75,e[1]+(p[1]-e[1])*.75,*e)
        c.close_path()
    else: c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]]
def ink(c,t,P,fill=None,closed=True,w=8,pen=PEN,sd=1,j=2.6,a=1):
    r=boil(t,sd);D=[(x+r.uniform(-j,j),y+r.uniform(-j,j)) for x,y in dens(P,closed)]
    if fill: c.save();c.translate(7,6);trace(c,D,closed);c.set_source_rgba(*hx(fill,a));c.fill();c.restore()
    if w: trace(c,D,closed);c.set_line_width(w);c.set_line_join(1);c.set_line_cap(1);c.set_source_rgba(*hx(pen,a));c.stroke()
def oval(x,y,rx,ry=None,n=22): return [(x+rx*math.cos(q*2*math.pi/n),y+(ry or rx)*math.sin(q*2*math.pi/n)) for q in range(n)]
def box(x,y,w,h,r=0):
    if not r: return [(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
    o=[]
    for cx,cy,a0 in((x+w-r,y+r,-.5),(x+w-r,y+h-r,0),(x+r,y+h-r,.5),(x+r,y+r,1)): o+=[(cx+r*math.cos((a0+q/8)*math.pi),cy+r*math.sin((a0+q/8)*math.pi)) for q in range(5)]
    return o
def paper(c,bg=PAP,grid='cfe0f2',g=54,margin=1):
    c.set_source_rgba(*hx(bg));c.paint();c.set_line_width(2);c.set_source_rgba(*hx(grid))
    for q in range(1,36): c.new_path();c.move_to(0,q*g);c.line_to(W,q*g);c.stroke()
    for q in range(1,20): c.new_path();c.move_to(q*g,0);c.line_to(q*g,H);c.stroke()
    if margin: c.set_line_width(5);c.set_source_rgba(*hx('ff9aa2'));c.new_path();c.move_to(66,0);c.line_to(66,H);c.stroke()
def tag(c,t,s,x,y,sz,bg,fg,k,rot=-.02,sd=50):   # marker swatch label
    if k<=0: return
    c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(sz);w=c.text_extents(s)[4];u=ez(k)
    c.save();c.translate(x,y);c.rotate(rot);L=w/2+30;h=sz*.72;ink(c,t,[(-L,-h+5),(L*(2*u-1),-h-3),(L*(2*u-1)+6,h-3),(-L-5,h+4)],bg,True,0,sd=sd);c.new_path();c.rectangle(-L-20,-h-20,(2*L+40)*u,2*h+40);c.clip();txt(c,s,0,sz*.35,sz,hx(fg));c.restore()
def wind(c,t,x,y,s,col=PEN,a=1,sd=9):
    P=[(x+q*14*s,y+14*s*math.sin(q*.55)) for q in range(20)];ink(c,t,P,None,False,8*s,col,sd,1.5,a)
def arrow(c,t,x0,y0,x1,y1,col=COR,w=16,a=1,sd=3):
    ink(c,t,[(x0,y0),(x1,y1)],None,False,w,col,sd,2.5,a);an=math.atan2(y1-y0,x1-x0);h=w*2.6;ink(c,t,[(x1-h*math.cos(an-.6),y1-h*math.sin(an-.6)),(x1,y1),(x1-h*math.cos(an+.6),y1-h*math.sin(an+.6))],None,False,w,col,sd+1,1.5,a)
def clouddo(c,t,x,y,s,col='ffffff',sd=20):
    P=[]
    for cx,cy,r,a0,a1 in((-110,10,60,.5,1.35),(-45,-50,72,1.0,1.75),(55,-45,66,1.25,1.95),(120,15,55,1.6,2.45)): P+=[(x+s*(cx+r*math.cos(math.pi*(a0+(a1-a0)*q/5))),y+s*(cy+r*math.sin(math.pi*(a0+(a1-a0)*q/5)))) for q in range(6)]
    ink(c,t,P,col,True,7,sd=sd)
def wingview(c,t,fl,x0=1120,y0=1010,x1=250,y1=880):   # wing seen from a cabin window; fl = upward bend in px at the tip
    f=lambda u,e:(x0+(x1-x0)*u,y0+(y1-y0)*u+e*(1-.80*u)-fl*u*u)
    T_=[f(q/12,-70) for q in range(13)];B=[f(q/12,95) for q in range(12,-1,-1)];tip=[(x1-34,T_[-1][1]-96),(x1-54,T_[-1][1]-94)]
    ex,ey=f(.36,95);ink(c,t,box(ex-120,ey-6,230,110,50),COR,sd=31);ink(c,t,[(ex-60,ey-8),(ex-60,ey+98)],None,False,6,sd=32)
    ink(c,t,T_+tip+B,'dfe7f2',sd=33);ink(c,t,[f(q/12,58) for q in range(1,12)],None,False,5,sd=34);
    for u in(.2,.45,.68): a,b=f(u,58),f(u,95);ink(c,t,[a,b],None,False,5,sd=35)
    ink(c,t,tip+[T_[-1],B[0]],COR,sd=36);return T_[-1]
def s0(c,t):
    sh=lambda f,p:math.sin(t*f+p)*math.sin(t*3.1+p);paper(c)
    c.save();c.translate(540+9*sh(21,0),810+13*sh(17,1));c.rotate(.014*sh(13,2));c.translate(-540,-810)
    ink(c,t,box(70,450,940,810,250),'e8ecf4',w=10,sd=1);R_=box(130,505,820,700,205)
    ink(c,t,R_,SKY,w=9,sd=2);c.save();trace(c,dens(R_,True),True);c.clip()
    for q in range(3): clouddo(c,t,(q*430+1200-t*330)%1500-200,(640,1120,760)[q],(.9,1.1,.7)[q],sd=20+q)
    fl=95+125*math.sin(t*5.2);tx,ty=wingview(c,t,fl)
    c.restore();trace(c,dens(R_,True),True);c.set_line_width(9);c.set_source_rgba(*hx(PEN));c.stroke()
    a=1 if t>.0 else 0;arrow(c,t,212,ty-150 if 0 else 720,212,600,COR,15,a,60);arrow(c,t,212,1010,212,1120,COR,15,a,63)
    c.restore()
    for q in range(3): ink(c,t,[(26+q*5,620+q*190),(54,650+q*190),(26,680+q*190),(54,710+q*190)],None,False,8,COR,70+q);ink(c,t,[(1054,620+q*190),(1028,650+q*190),(1054,680+q*190),(1028,710+q*190)],None,False,8,COR,75+q)
    head(c,'The wing is BENDING.','Will it snap?!',1)
def front(c,t,x,y,s,fl,col='ffffff',pen=PEN,eng=COR,sd=100,fin=COR):   # airliner from the front; fl in px at the wing tip
    c.save();c.translate(x,y);c.scale(s,s)
    g=lambda u:-34*u-fl/s*u*u+26
    ink(c,t,[(-12,-80),(-8,-270),(8,-270),(12,-80)],fin,w=8,pen=pen,sd=sd);
    for m in(-1,1): ink(c,t,[(m*20,-70),(m*190,-104),(m*190,-90),(m*20,-44)],'dfe7f2',w=7,pen=pen,sd=sd+1+m)
    for m in(-1,1):
        U=[(m*(60+420*q/10),g(q/10)-14*(1-q/10)-3) for q in range(11)];D_=[(m*(60+420*q/10),g(q/10)+22*(1-q/10)+3) for q in range(10,-1,-1)]
        ink(c,t,U+D_,'dfe7f2',w=8,pen=pen,sd=sd+4+m,j=2);ex=m*190;ey=g(.31)+58;ink(c,t,oval(ex,ey,48,n=14),eng,w=8,pen=pen,sd=sd+7+m);ink(c,t,oval(ex,ey,30,n=10),pen,w=0,sd=sd+9+m)
    ink(c,t,oval(0,0,88),col,w=9,pen=pen,sd=sd+12);ink(c,t,[(-52,-34),(-40,-58),(40,-58),(52,-34),(4,-28),(-4,-28)],SKY,w=7,pen=pen,sd=sd+13,j=1.5);c.restore()
    return lambda u:(x+s*(60+420*u),y+s*g(u))
def spring(c,t,x,y0,y1,col,sd):
    n=9;ink(c,t,[(x,y0)]+[(x+(26 if q%2 else -26),y0+(y1-y0)*(q+.5)/n) for q in range(n)]+[(x,y1)],None,False,8,col,sd,1.5)
def s1(c,t):
    k=t-A[1];paper(c,'e3f6ef','bfe3d8',margin=0);v=math.sin(t*6.2);fl=60+88*v
    for q in range(4): clouddo(c,t,(q*330+150),(1180,1235,1190,1240)[q],.8,sd=20+q)
    yb=770-16*v;tip=front(c,t,540,yb,1.02,fl)
    for m in(-1,1):
        for q,u in enumerate((.6,.93)):
            X,Y=tip(u);X=540+m*(X-540);y1=Y+30;ph=(t*2.2+q*.4)%1;arrow(c,t,X,1140-30*ph,X,1040-30*ph,TEA,15,1,60+q+3*m)
    a=ez((k-2.0)/.25)
    for m in(-1,1):
        if a>0: X,Y=tip(.8);spring(c,t,540+m*(X-540),Y+24,985,COR,80+m)
    tag(c,t,'EXTREMELY UNLIKELY',540,330,76,TEA,'ffffff',ez((k-.35)/.25)*(1-ez((k-1.6)/.15)))
    tag(c,t,'BUILT TO FLEX',540,330,92,COR,'ffffff',ez((k-1.75)/.25));tag(c,t,'like a giant spring',540,455,50,YEL,PEN,ez((k-2.9)/.25),.01,52)
def s2(c,t):
    k=t-A[2];paper(c,'17337a','2a4a99',margin=0);WH_='f4f8ff';u=ez((k-3.0)/2.2);fl=-20+122*u-0
    for q in range(7): ink(c,t,[(40+q*166,560),(40+q*166+83,500),(40+q*166+166,560)],None,False,6,'7f9be0',10+q)
    ink(c,t,[(30,500),(1050,500)],None,False,9,'7f9be0',2);ink(c,t,[(30,560),(1050,560)],None,False,9,'7f9be0',3)
    ink(c,t,box(440,1080,200,130),'35549f',pen='7f9be0',sd=4);ink(c,t,[(20,1212),(1060,1212)],None,False,8,'7f9be0',5)
    # rest shape, dashed
    c.set_dash([16,14]);c.set_line_width(6);c.set_source_rgba(*hx(YEL,.9))
    for m in(-1,1): c.new_path();[c.line_to(540+m*(60+420*q/10),970+26-34*q/10+20*(q/10)**2) for q in range(11)];c.stroke()
    c.set_dash([])
    tip=front(c,t,540,970,1.0,fl,'dfe9ff','0d1f52',YEL,fin=YEL)
    for m in(-1,1):
        for uu in(.35,.55,.75,.95): X,Y=tip(uu);X=540+m*(X-540);ink(c,t,[(X,565),(X,Y-10)],None,False,5,WH_,int(uu*100)+m,1.2);ink(c,t,oval(X,Y-6,9,n=8),COR,w=4,pen=WH_,sd=90)
    # ruler at right tip
    a=ez((k-2.7)/.25)
    if a>0:
        X=1036;y0=tip(1)[1]+fl;y0=970+26-34+20
        ink(c,t,[(X,y0),(X,y0-122*u-4)],None,False,12,COR,40,1);ink(c,t,[(X-20,y0),(X+20,y0)],None,False,8,COR,41,1);ink(c,t,[(X-20,y0-122*u),(X+20,y0-122*u)],None,False,8,COR,42,1)
        big(c,f'{25*u:.0f} feet up',360,130,YEL,a)
    tag(c,t,'BOEING 787 WING TEST',540,330,66,WH_,PEN,ez((k-.2)/.25)*(1-ez((k-2.5)/.15)));tag(c,t,'on the ground, 2010',540,450,46,COR,'ffffff',ez((k-.7)/.25),.01,55)
def s3(c,t):
    k=t-A[3];paper(c,'fff6c9','eedf98',margin=0);y0=1200;px=5.0
    ink(c,t,[(110,y0),(1000,y0)],None,False,10,sd=1)
    for v in(50,100,150): y=y0-v*px;c.set_dash([14,14]);c.new_path();c.move_to(200,y);c.line_to(1010,y);c.set_line_width(4);c.set_source_rgba(*hx(PEN,.35));c.stroke();c.set_dash([]);txt(c,f'{v}%',185,y+16,46,hx(PEN),1)
    u1=ez((k-.05)/.5)*100;u2=ez((k-.3)/1.3)*150
    def bar(x,v,col,sd):
        if v<1: return
        P=box(x,y0-v*px,250,v*px);ink(c,t,P,col,w=9,sd=sd);c.save();c.new_path();c.rectangle(x+6,y0-v*px,250,v*px);c.clip();c.set_line_width(7);c.set_source_rgba(1,1,1,.35)
        for q in range(30): c.new_path();c.move_to(x-40,y0-q*46);c.line_to(x+300,y0-q*46-120);c.stroke()
        c.restore()
    bar(270,u1,SKY,5);bar(680,u2,COR,7)
    if u2>105: ink(c,t,[(640,y0-500),(970,y0-500)],None,False,10,sd=9)
    tag(c,t,'WORST LOAD',395,1010,42,'ffffff',PEN,ez((k-.4)/.2),0,51);tag(c,t,'EXPECTED',395,1095,40,'ffffff',PEN,ez((k-.5)/.2),0,52)
    tag(c,t,'THE TEST',805,1010,50,'ffffff',PEN,ez((k-.9)/.2),0,53)
    a=ez((k-1.7)/.25);
    if a>0: arrow(c,t,600,y0-505,600,y0-745,TEA,16,a,70);tag(c,t,'+50%',470,y0-640,72,TEA,'ffffff',a,-.05,71)
    big(c,'150%',330,170,COR,ez((k-1.3)/.25))
def sidep(c,t,x,y,s,sd=100,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    ink(c,t,[(-330,-40),(-420,-190),(-360,-195),(-230,-52)],COR,sd=sd)
    ink(c,t,[(-430,-30),(-330,-54),(300,-54),(370,-40),(415,-4),(400,22),(320,48),(-220,48),(-340,20)],'ffffff',w=9,sd=sd+1)
    for q in range(12): ink(c,t,box(-240+q*42,-28,18,26),SKY,w=4,sd=sd+2+q,j=1)
    ink(c,t,[(318,-34),(350,-32),(384,-8),(324,-8)],SKY,w=6,sd=sd+20,j=1.5);ink(c,t,box(10,52,120,52,22),COR,w=7,sd=sd+21);ink(c,t,[(110,20),(-90,122),(-150,122),(-60,20)],'dfe7f2',w=8,sd=sd+22);ink(c,t,[(-320,-16),(-430,22),(-465,20),(-390,-18)],'dfe7f2',w=7,sd=sd+23);c.restore()
def face(c,t,x,y,s,skin,hair,shirt,mood,sd=200,belt_=1,arms=0):
    c.save();c.translate(x,y);c.scale(s,s)
    ink(c,t,[(-86,300),(-92,130),(-50,88),(50,88),(92,130),(86,300)],shirt,sd=sd)
    if arms:
        for m in(-1,1): ink(c,t,[(m*84,140),(m*150,60),(m*138,-40)],None,False,30,skin,sd+7+m);
    else:
        for m in(-1,1): ink(c,t,[(m*80,150),(m*104,250),(m*60,292)],None,False,28,skin,sd+7+m)
    ink(c,t,box(-22,60,44,40),skin,w=6,sd=sd+1);ink(c,t,oval(0,0,78,84),skin,sd=sd+2);ink(c,t,[(-82,-8),(-74,-66),(-20,-100),(44,-92),(82,-50),(80,-8),(48,-46),(-30,-44)],hair,sd=sd+3)
    for m in(-1,1):
        if mood: ink(c,t,oval(m*30,4,15,n=10),'ffffff',w=5,sd=sd+4,j=1)
        c.new_path();c.arc(m*30,4,6,0,7);c.set_source_rgba(*hx(PEN));c.fill()
    if mood: ink(c,t,oval(0,46,18,14,10),PEN,w=0,sd=sd+5,j=1)
    else: ink(c,t,[(-26,34),(-10,46),(10,46),(26,34)],None,False,7,sd=sd+5,j=1)
    if belt_: ink(c,t,[(-86,262),(86,262)],None,False,24,YEL,sd+6,1);ink(c,t,box(-24,242,48,40),'dfe7f2',w=6,sd=sd+9,j=1)
    c.restore()
def s4(c,t):
    k=t-A[4];paper(c,'ffe4ec','f5c3d2');cut=1.35
    if k<cut:   # what it feels like
        p=cl(k/cut);path=lambda u:(120+840*u,560+ (560*ez((u-.35)/.3)))
        ink(c,t,[path(q/24) for q in range(25)],None,False,12,COR,3);x,y=path(ez(p)*.95+.02);sl=math.atan2(path(min(1,ez(p)*.95+.05))[1]-y,30);sidep(c,t,x,y-40,.36,rot=min(1.05,sl))
        face(c,t,270,960,.95,'c98f62','2b1b14',TEA,1,arms=1);tag(c,t,'WHAT IT FEELS LIKE',540,330,76,COR,'ffffff',ez((k-.05)/.2))
        for q in range(3): ink(c,t,[(420+q*40,1130-q*50),(420+q*40,1060-q*50)],None,False,8,sd=30+q)
        return
    q_=k-cut;ft=6.2;g=1200   # 20 ft drawn at the same scale as a ~129 ft jet: 850 px / 137 ft
    ink(c,t,[(60,g),(1020,g)],None,False,9,sd=1);d=ez((q_-.35)/.5)*(1-.0)
    dy=20*ft*d;sidep(c,t,560,620+dy,1.0)
    c.set_dash([14,12]);c.set_line_width(5);c.set_source_rgba(*hx(PEN,.5));
    for y in(620-54,620-54+20*ft): c.new_path();c.move_to(60,y);c.line_to(1020,y);c.stroke()
    c.set_dash([]);ink(c,t,[(960,566),(960,566+20*ft)],None,False,14,COR,40,1);
    for y in(566,566+20*ft): ink(c,t,[(936,y),(984,y)],None,False,9,COR,41,1)
    # house, 20 ft tall at the same scale
    h=20*ft;X=430;ink(c,t,box(X,g-h*.66,170,h*.66),YEL,sd=50);ink(c,t,[(X-20,g-h*.66),(X+85,g-h),(X+190,g-h*.66)],COR,sd=51)
    for a,b in((22,18),(112,18),(112,50)): ink(c,t,box(X+a,g-h*.66+b-6,34,22),SKY,w=5,sd=52,j=1)
    ink(c,t,box(X+28,g-38,30,38),TEA,w=5,sd=53,j=1);ink(c,t,[(X+225,g),(X+225,g-h)],None,False,12,COR,54,1)
    tag(c,t,'WHAT IT USUALLY IS',540,300,76,TEA,'ffffff',ez(q_/.2));big(c,'~20 feet or less',470,96,COR,ez((q_-.6)/.2))
    tag(c,t,'a two-story house, same scale',540,985,48,'ffffff',PEN,ez((q_-1.0)/.2),0,56)
def s5(c,t):
    k=t-A[5];paper(c,'e6f0ff','c3d8f5');v=1-.45*ez((k-.4)/1.3)
    # speedometer
    X,Y=540,670;ink(c,t,[(X+230*math.cos(math.pi*(1+q/16)),Y+230*math.sin(math.pi*(1+q/16))) for q in range(17)],'ffffff',w=10,sd=1)
    for q in range(9): a=math.pi*(1+q/8);ink(c,t,[(X+212*math.cos(a),Y+212*math.sin(a)),(X+180*math.cos(a),Y+180*math.sin(a))],None,False,8,COR if q>5 else PEN,3+q,1)
    a=math.pi*(1+.9*v);ink(c,t,[(X,Y),(X+165*math.cos(a),Y+165*math.sin(a))],None,False,15,COR,20,1.5);ink(c,t,oval(X,Y,18,n=10),PEN,w=0,sd=21)
    tag(c,t,'SLOW DOWN',540,330,92,COR,'ffffff',ez((k-.35)/.2))
    x=540+0;sidep(c,t,540,840+14*math.sin(t*7*v),.62)
    for q in range(3): z=(t*(1.1*v)+q/3)%1;wind(c,t,1000-1200*z,(770,860,930)[q],.6,TEA,1,60+q)
    # road with a speed bump
    y0=1230;sp=(k-.3)*330;bx=1130-430*ez((k-.5)/2.2);f=lambda q:y0-52*math.exp(-((q-bx)/62)**2)
    ink(c,t,[(q,f(q)) for q in range(20,1070,30)],None,False,12,sd=30)
    ink(c,t,[(bx+q*22,f(bx+q*22)+4) for q in range(-4,5)],None,False,16,YEL,31,1)
    cx=470;fw,bw=f(cx+85)-26,f(cx-85)-26;c.save();c.translate(cx,(fw+bw)/2);c.rotate(math.atan2(fw-bw,170));ink(c,t,[(-150,0),(-150,-52),(-90,-62),(-50,-112),(50,-112),(92,-60),(150,-46),(152,0)],TEA,w=8,sd=40);ink(c,t,[(-62,-62),(-38,-96),(40,-96),(68,-62)],SKY,w=6,sd=41,j=1.5);c.restore()
    for w_,yy in((cx+85,fw),(cx-85,bw)): ink(c,t,oval(w_,yy,30,n=12),PEN,w=0,sd=42);ink(c,t,oval(w_,yy,12,n=8),'ffffff',w=0,sd=43)
def s6(c,t):
    k=t-A[6];paper(c,'fff0dc','f3d7b4',margin=0)
    b=1.95;q_=max(0,k-b);j=16*math.sin(t*19)*(ez((k-.3)/.3))*(.5+.5*math.sin(t*2.7));up=250*math.sin(math.pi*cl(q_/1.15))+ (26*abs(math.sin((q_-1.15)*5))*math.exp(-(q_-1.15)*2) if q_>1.15 else 0)
    c.save();c.translate(0,j)
    ink(c,t,[(40,450),(1040,450)],None,False,12,sd=1);ink(c,t,box(90,450,900,66),'f1e3cf',sd=2)
    ink(c,t,[(40,1262),(1040,1262)],None,False,12,sd=3)
    for x in(300,780): ink(c,t,box(x-70,580,140,170,60),SKY,sd=5+x)
    for x,cl_ in((300,'6d8df0'),(780,'6d8df0')): ink(c,t,box(x-135,850,270,390,50),cl_,sd=7+x)
    face(c,t,300,920,1.0,'8a5a3c','191417',TEA,0,sd=220)
    face(c,t,780,920-up*.75,1.0,'f0c29a','7a4a24',PNK,1 if k>b-.1 else 0,sd=240,belt_=0,arms=1 if k>b else 0)
    # cup flies too
    cy=1120-1.35*up;ink(c,t,[(560-30,cy-70),(560+30,cy-70),(560+22,cy),(560-22,cy)],'ffffff',w=7,sd=60)
    if q_>0:
        for n in range(5): r=random.Random(n);z=cl(q_/1.2);ink(c,t,oval(560+(n-2)*36*z,cy-90-120*math.sin(math.pi*z)*r.uniform(.4,1),9,12,8),'8a5a3c',w=0,sd=61+n)
    c.restore()
    tag(c,t,'INSIDE THE CABIN',540,300,80,PEN,'ffffff',ez((k-.4)/.2)*(1-ez((k-b)/.15)))
    tag(c,t,'200+ SERIOUS INJURIES',540,275,72,COR,'ffffff',ez((k-b-.1)/.2));tag(c,t,'2009-2024, U.S. airlines. Most were crew.',540,385,38,'ffffff',PEN,ez((k-b-.4)/.2),0,57)
    tag(c,t,'BUCKLED',300,805,50,TEA,'ffffff',ez((k-1.0)/.2),0,58);tag(c,t,'NOT BUCKLED',780,1225,50,COR,'ffffff',ez((k-b-.3)/.2),0,59)
def s7(c,t):
    k=t-A[7];paper(c,'dff5f0','b5e2d8',margin=0);h=k-1.72
    R_=box(300,440,480,420,150);ink(c,t,R_,SKY,w=10,sd=2);c.save();trace(c,dens(R_,True),True);c.clip();clouddo(c,t,(900-t*120)%900+100,560,.6,sd=21)
    c.save();c.translate(255,190);c.scale(.52,.52);wingview(c,t,70+75*math.sin(t*4.4));c.restore();c.restore();trace(c,dens(R_,True),True);c.set_line_width(10);c.set_source_rgba(*hx(PEN));c.stroke()
    # lap belt closes with a click
    s=1-ez((k-1.2)/.5);y=1080;L=[(-20,y-70),(420-170*s,y-52),(420-170*s,y+52),(-20,y+70)];ink(c,t,L,COR,w=9,sd=40)
    ink(c,t,[(1100,y-70),(660+170*s,y-52),(660+170*s,y+52),(1100,y+70)],COR,w=9,sd=41)
    for q in(-26,26): ink(c,t,[(0,y+q*1.2),(400-170*s,y+q)],None,False,5,'ffffff',42,1);ink(c,t,[(1080,y+q*1.2),(680+170*s,y+q)],None,False,5,'ffffff',43,1)
    ink(c,t,box(410-170*s,y-34,130,68),'aeb9cc',w=8,sd=44);ink(c,t,box(500+170*s,y-84,200,168,26),'eef2f8',w=10,sd=45);ink(c,t,box(532+170*s,y-46,136,92,16),YEL,w=7,sd=46)
    if h>0:
        a=1-ez((h-.5)/.4)
        for q in range(9): an=math.pi*(1.08+q*.105);z=ez(h/.2);ink(c,t,[(580+190*math.cos(an),y-10+135*math.sin(an)),(580+(190+60*z)*math.cos(an),y-10+(135+60*z)*math.sin(an))],None,False,11,COR,50+q,1,a)
        tag(c,t,'CLICK!',560,1240,72,PEN,'ffffff',ez(h/.15),-.04,70)
    head(c,'Wing: bend away.','You: buckle up.',1)
def scene(c,t,i):
    c.new_path();(s0,s1,s2,s3,s4,s5,s6,s7)[i](c,t)
GROUP=[0,1,2,3,4,5,6,7]
