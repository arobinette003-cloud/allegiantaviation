from kit import *
# ================= WEST vs EAST: cut-paper collage. Layered paper with soft shadows, paper grain, no outlines.
CRE,TOM,OLI,MUS,NVY,BLU,PAL,INK,SAN,PLU='f6ead2','d9472b','7d8c3c','e3a72f','22355c','3f77a8','a9cfd8','23202b','e0bd8f','7b3a5a'
_g=np.random.default_rng(8);_n=cv2.GaussianBlur(_g.normal(size=(H,W)).astype(np.float32),(0,0),1.1);_n+=.6*cv2.GaussianBlur(_g.normal(size=(H,W)).astype(np.float32),(0,0),9)*6;_n/=abs(_n).max()
_o=np.zeros((H,W,4),np.uint8);_o[...,3]=(np.clip(abs(_n),0,1)*70);_o[...,:3]=np.where(_n>0,_o[...,3],0)[...,None];GRAIN=surf(_o)
def path(c,P):
    c.new_path();c.move_to(*P[0])
    for p in P[1:]: (c.curve_to if len(p)==6 else c.line_to)(*p)
    c.close_path()
def cut(c,P,col,d=9,a=1):   # paper piece with a soft drop shadow; P is a point list or a path-making function
    f=(lambda:path(c,P)) if not callable(P) else P
    if d:
        for q,al in((1.5,.07),(1.0,.10),(.55,.13)): c.save();c.translate(d*q*.7,d*q);f();c.restore();c.set_source_rgba(.08,.05,.12,al*a);c.fill()
    f();c.set_source_rgba(*hx(col,a));c.fill();c.new_path()
def circ(c,x,y,r): return lambda:(c.new_path(),c.arc(x,y,max(r,.1),0,7))
def rec(c,x,y,w,h,r=6): return lambda:(c.new_path(),rr(c,x,y,w,h,r))
def bgp(c,col): c.set_source_rgba(*hx(col));c.paint()
def label(c,s,x,y,sz,bg,fg,k,rot=0):
    if k<=0: return
    c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(sz);w=c.text_extents(s)[4]
    c.save();c.translate(x,y-30*(1-k));c.rotate(rot);a=sz*.78;L=-w/2-30;R_=w/2+30
    cut(c,[(L,-a+3),(R_,-a-3),(R_+5,a),(L-4,a-4)],bg,9,k);txt(c,s,0,sz*.35,sz,hx(fg,k));c.restore()
def jet(c,x,y,s,flip=1,col=CRE,trim=TOM,rot=0,d=9,big4=0):
    c.save();c.translate(x,y);c.scale(flip*s,s);c.rotate(rot)
    cut(c,[(-300,-30),(-392,-180),(-330,-186),(-170,-40)],trim,d)
    cut(c,[(60,-40),(-40,-120),(-84,-120),(-20,-34)],'cdbfa4',d)
    if big4: cut(c,[(80,-56),(130,-104,250,-106,325,-46)],col,d)
    cut(c,[(-420,-34),(-340,-58,-260,-60,-190,-60),(260,-60),(350,-58,410,-20,412,4),(404,34,330,50,250,50),(-180,50),(-290,42,-370,6,-420,-34)],col,d)
    for q in range(15): c.new_path();rr(c,-205+q*32,-30,16,22,7);c.set_source_rgba(*hx(NVY));c.fill()
    path(c,[(322,-36),(350,-30),(378,-8),(326,-8)]);c.set_source_rgba(*hx(NVY));c.fill()
    cut(c,[(-300,-16),(-410,16),(-440,12),(-360,-24)],trim,d*.7)
    if big4: cut(c,rec(c,-92,80,104,44,22),trim,d*.7)
    cut(c,rec(c,36,62,112,46,22),trim,d*.7);cut(c,[(130,18),(-120,120),(-176,120),(-60,18)],'ddcfb2',d)
    c.restore()
def cloudp(c,x,y,s,col=CRE,a=1):
    c.save();c.translate(x,y);c.scale(s,s);cut(c,[(-150,40),(-190,40,-190,-20,-130,-20),(-120,-80,-30,-90,-10,-45),(20,-85,100,-70,100,-15),(160,-20,170,40,130,40)],col,10,a);c.restore()
def wave(y,amp,L,ph,bot=H+40): return [(-40,bot)]+[(x,y+amp*math.sin(x/L+ph)) for x in range(-40,W+61,20)]+[(W+60,bot)]
def city(c,x,y,kind):
    if kind=='ny':
        for dx,w,h,col in((-120,80,190,NVY),(-30,74,300,PLU),(46,90,230,BLU)): cut(c,rec(c,x+dx,y-h,w,h+60,2),col,9);[(c.rectangle(x+dx+14+i*(w-28)/2-0,y-h+24+j*44,14,20),c.set_source_rgba(*hx(MUS,.9)),c.fill()) for i in range(3) for j in range(int(h/50))]
        cut(c,[(x-10,y-300),(x+7,y-380),(x+24,y-300)],PLU,6)
    else:
        cut(c,rec(c,x-130,y-130,270,190,2),SAN,9)
        for q in range(6): c.new_path();rr(c,x-112+q*42,y-100,20,60,10);c.set_source_rgba(*hx(PLU));c.fill()
        cut(c,rec(c,x-30,y-300,76,360,2),MUS,9);cut(c,[(x-40,y-300),(x+8,y-392),(x+56,y-300)],TOM,8);cut(c,circ(c,x+8,y-246,28),CRE,5);c.set_line_width(6);c.set_source_rgba(*hx(INK));c.move_to(x+8,y-264);c.line_to(x+8,y-246);c.line_to(x+20,y-240);c.stroke()
def s0(c,t):
    bgp(c,'f1c9a5');cut(c,circ(c,820,640,170),'f7dfae',0)
    cloudp(c,560-12*t,520,.8);cloudp(c,300+10*t,1010,.6)
    for q,(y,col) in enumerate(((1130,PAL),(1190,BLU),(1270,NVY))):
        if q==1: city(c,150,1180,'ny');city(c,930,1180,'uk')
        cut(c,wave(y,14,70-8*q,t*(1.5+q*.4)*(1 if q%2 else -1)),col,-9)
    p=t/A[1];jet(c,-60+760*ez(.46+p*.54),600,.78,1,CRE,TOM,-.03);jet(c,1130-620*ez(.42+p*.48),830,.78,-1,CRE,OLI,-.03)
    head(c,'Same ocean.','1 hour longer?!',1)
    label(c,'TO LONDON  ~7 h',800,492,46,TOM,CRE,ez((t-.7)/.25));label(c,'TO NEW YORK  ~8 h',740,985,46,OLI,CRE,ez((t-2.5)/.25))
def s1(c,t):
    k=t-A[1];bgp(c,'2d3f6b');r=random.Random(2)
    for q in range(46): c.new_path();c.arc(r.random()*W,r.random()*H,2+4*r.random(),0,7);c.set_source_rgba(*hx(CRE,.7));c.fill()
    X,Y=540,800;an=-k*.42
    cut(c,circ(c,X,Y,425),'5f8fb8',14);cut(c,circ(c,X,Y,300),BLU,12)
    c.save();c.translate(X,Y);c.rotate(an)
    # land seen from above the pole (stylized)
    cut(c,[(-30,-40),(-60,-150,-190,-150,-200,-60),(-250,20,-170,60,-130,120),(-90,150,-70,70,-20,40)],OLI,6);cut(c,[(40,-70),(80,-200,200,-170,240,-60),(260,40,180,40,150,120),(110,190,60,120,70,40)],'93a04a',6);cut(c,[(-60,190),(-20,160,60,190,40,240),(0,270,-60,250,-60,190)],OLI,6);cut(c,circ(c,0,0,40),CRE,5)
    for a in(.5,2.2,3.9,5.3): c.save();c.rotate(a);cloudp(c,0,-362,.42);c.restore()
    c.save();c.rotate(-.35);c.translate(0,-372);jet(c,0,0,.36,-1,CRE,TOM);c.restore();c.restore()
    # all turning the same way: arrows outside
    for a0 in(-.4,3.75):
        c.new_path();c.arc_negative(X,Y,468,a0+.0,a0-.75);c.set_line_width(20);c.set_line_cap(1);c.set_source_rgba(*hx(MUS));c.stroke();e=a0-.75;ex,ey=X+468*math.cos(e),Y+468*math.sin(e);c.save();c.translate(ex,ey);c.rotate(e-math.pi/2);path(c,[(48,0),(-8,-36),(-8,36)]);c.set_source_rgba(*hx(MUS));c.fill();c.restore()
    label(c,"NOT EARTH'S SPIN",540,290,76,TOM,CRE,ez((k-.4)/.25),-.02)
    label(c,'GROUND + AIR + PLANE',540,1160,54,CRE,INK,ez((k-1.9)/.25));label(c,'turn together',540,1262,46,MUS,INK,ez((k-2.9)/.25))
def river(c,t,y0,amp,th,a=1,v=330):   # layered ribbons flowing left to right
    f=lambda x,o:y0+o+amp*math.sin((x-90*t)/210)
    for q,(o0,o1,col) in enumerate(((-th,th,'c5dfe0'),(-th*.68,th*.62,PAL),(-th*.34,th*.3,'6fa6bf'))):
        cut(c,[(x,f(x,o0)) for x in range(-40,W+61,20)]+[(x,f(x,o1)) for x in range(W+60,-41,-20)],col,9,a)
    for q in range(11):
        r=random.Random(q);L=130+120*r.random();x=(r.random()*1500+t*v*(1+.4*r.random()))%1500-260;o=(q/10-.5)*th*1.7
        c.new_path();[c.line_to(xx,f(xx,o)) for xx in np.linspace(x,x+L,10)];c.set_line_width(9);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgba(*hx(CRE,a));c.stroke()
        xx=x+L;m=(f(xx+4,o)-f(xx-4,o))/8;c.save();c.translate(xx,f(xx,o));c.rotate(math.atan(m));path(c,[(26,0),(-6,-18),(-6,18)]);c.set_source_rgba(*hx(CRE,a));c.fill();c.restore()
def s2(c,t):
    k=t-A[2];bgp(c,'e8a48a')
    river(c,t,640,34,135*ez((k+.1)/.5)+4)
    for q,(y,col) in enumerate((('0',PLU),('1',TOM),('2',OLI))):
        b=(1080,1130,1200)[q];r=random.Random(q+4);P=[(-40,H+40)];x=-40
        while x<W+80: P.append((x,b-(130-45*q)*r.random()));x+=90+70*r.random()
        P.append((W+100,b));P.append((W+100,H+40));cut(c,P,col,-10)
    label(c,'JET STREAM',540,330,100,NVY,CRE,ez((k-.4)/.25),-.02)
    a=ez((k-2.0)/.3)
    if a>0:
        c.set_line_width(8);c.set_source_rgba(*hx(INK,a));c.set_dash([16,16]);c.move_to(880,800);c.line_to(880,1085);c.stroke();c.set_dash([]);label(c,'MILES UP',830,935,50,CRE,INK,a)
    b=ez((k-3.0)/.25);label(c,'WEST',130,855,50,MUS,INK,b);label(c,'EAST',430,855,50,MUS,INK,b);arr(c,225,855,115,0,INK,b,14)
def s3(c,t):
    k=t-A[3];bgp(c,CRE);label(c,'HOW FAST IS IT?',540,300,70,NVY,CRE,1)
    mx=830/290
    rows=(('Highway car',65,OLI,.1,560),('Jet stream, average',115,BLU,.7,790),('Jet stream, strongest',275,TOM,3.0,1020))
    for n,v,col,d,y in rows:
        u=ez((k-d)/.7)
        if k<d-.1: continue
        txt(c,n,110,y-62,46,hx(INK,ez((k-d+.1)/.2)),0);L=max(24,v*mx*u);n_=8;hh=54
        cut(c,[(110,y-hh+16)]+[(110+L*q/n_,y-hh+16+4*math.sin(q*2+v)) for q in range(1,n_+1)]+[(110+L+18,y+8),(110+L,y+hh+0),(110,y+hh-3)],col,10)
        for q in range(int(L/85) if v<200 else 0): x=125+((q*85+t*v*1.6)%max(85,L-50));path(c,[(x,y-18),(x+30,y+6),(x,y+30),(x+12,y+6)]);c.set_source_rgba(*hx(CRE,.45));c.fill()
        s={65:'65 mph',115:'110-120 mph',275:'275+ mph'}[v]
        if v<200: txt(c,s,110+L+44,y+24,60,hx(col),0)
        else: txt(c,s,110+L/2,y+26,72,hx(CRE,u),.5)
    # a paper windsock whipped straight out to the east
    c.save();c.translate(0,0);c.restore()
    for q in range(6): x=(q*260+t*(260+200*ez((k-3)/.5)))%1500-200;y=1140+q%3*38;c.new_path();c.move_to(x,y);c.curve_to(x+60,y-22,x+110,y+22,x+180,y);c.set_line_width(10);c.set_line_cap(1);c.set_source_rgba(*hx(PAL));c.stroke()
def walker(c,x,y,s,flip,ph,shirt,skin,lean=0):
    c.save();c.translate(x,y);c.scale(s*flip,s)
    def limb(x0,y0,a,b,l1,l2,w,col):
        x1,y1=x0+l1*math.sin(a),y0+l1*math.cos(a);x2,y2=x1+l2*math.sin(b),y1+l2*math.cos(b);c.new_path();c.move_to(x0,y0);c.line_to(x1,y1);c.line_to(x2,y2);c.set_line_width(w);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgba(*hx(col));c.stroke();return x2,y2
    sw=math.sin(ph)
    for m in(-1,1):
        a=.5*sw*m;b=a-.55*max(0,math.cos(ph)*m);e=limb(0,-118,a,b,58,58,30,'2b3350' if m>0 else '1d2338');c.new_path();rr(c,e[0]-14,e[1]-8,44,20,9);c.set_source_rgba(*hx(TOM));c.fill()
    c.rotate(lean);limb(0,-225,-.6*sw,-.6*sw+.5,46,44,20,skin)
    cut(c,[(-34,-250),(-10,-262,14,-262,34,-248),(32,-108),(-34,-108)],shirt,7);cut(c,circ(c,6,-300,38),skin,6);c.new_path();c.arc(0,-310,39,math.pi*.8,math.pi*1.95);c.set_source_rgba(*hx(INK));c.fill();c.new_path();c.arc(24,-300,4.5,0,7);c.fill()
    limb(0,-225,.6*sw,.6*sw+.5,46,44,20,skin)
    # rolling suitcase
    hx_,hy=-70,-150;c.new_path();c.move_to(-20,-150);c.line_to(-84,-90);c.set_line_width(8);c.set_source_rgba(*hx(INK));c.stroke();c.save();c.translate(-108,-52);c.rotate(.0);cut(c,rec(c,-36,-52,72,92,12),MUS,6);c.restore()
    c.restore()
def belt(c,y,t):
    cut(c,rec(c,-40,y,W+80,62,4),NVY,9)
    for q in range(9): x=(q*150+t*190)%1350-120;path(c,[(x,y+12),(x+34,y+31),(x,y+50),(x+18,y+31)]);c.set_source_rgba(*hx(MUS));c.fill()
    cut(c,rec(c,-40,y-150,W+80,20,10),'8b7f92',6)
    for q in range(5): c.rectangle(80+q*230,y-132,10,132);c.set_source_rgba(*hx('8b7f92',.8));c.fill()
def s4(c,t):
    k=t-A[4];bgp(c,'d8dcc0');cut(c,rec(c,-40,790,W+80,40,0),'b9bf98',6)
    for q in range(3): cut(c,rec(c,90+q*330,300,240,150,26),PAL,7)
    d=T[4][1]-A[4];z=ez((k-1.4)/.3)
    belt(c,720,t);walker(c,(-80+(1.0*k+.3)*270)%1300-60,720,1.02,1,t*7.5,TOM,'c98f62',.06)
    belt(c,1200,t);walker(c,860-30*k,1200,1.02,-1,t*7.5,OLI,'8a5a3c',.12)
    label(c,'WITH IT',800,390,72,TOM,CRE,ez((k-1.7)/.2));label(c,'AGAINST IT',330,905,64,OLI,CRE,ez((k-2.9)/.2))
    a=ez((k-1.7)/.3);arr(c,700,520,230,0,TOM,a,22);b=ez((k-2.9)/.3);arr(c,370,1005,-130,0,OLI,b,18)
def topjet(c,x,y,s,a,trim):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s)
    for m in(-1,1): cut(c,[(40,m*20),(-90,m*230),(-140,m*230),(-60,m*20)],'ddcfb2',7);cut(c,[(-190,m*10),(-250,m*90),(-280,m*90),(-250,m*8)],trim,6)
    cut(c,[(260,0),(250,-36,190,-34,120,-34),(-180,-30),(-250,-20,-290,-6,-290,0),(-290,6,-250,20,-180,30),(120,34),(190,34,250,36,260,0)],CRE,8);cut(c,[(-180,-6),(-290,-6),(-290,6),(-180,6)],trim,3);path(c,[(206,-20),(226,-14),(226,14),(206,20)]);c.set_source_rgba(*hx(NVY));c.fill();c.restore()
def s5(c,t):
    k=t-A[5];W2=A[5]+(T[5][1]-A[5])*.47;bgp(c,BLU)
    for q in range(26): r=random.Random(q);x,y=r.random()*W,430+r.random()*850;c.new_path();c.move_to(x,y);c.curve_to(x+16,y-14,x+30,y-14,x+44,y);c.set_line_width(6);c.set_line_cap(1);c.set_source_rgba(*hx('5b90bd'));c.stroke()
    river(c,t,840,46,120)
    cut(c,[(-40,380),(120,400,190,520,110,640),(200,760,60,860,120,990),(60,1100,40,1200,-40,1240)],OLI,12);cut(c,[(1120,480),(960,500,930,620,1000,700),(900,800,960,930,1010,980),(960,1100,1020,1200,1120,1230)],SAN,12)
    cut(c,circ(c,96,850,17),TOM,4);cut(c,circ(c,985,790,17),TOM,4);
    # east: inside the ribbon
    u=cl((k-.1)/(W2-A[5]-.1));f=lambda x:840+46*math.sin((x-90*t)/210)
    x=130+830*u
    c.new_path();[c.line_to(q,f(q)) for q in np.linspace(120,max(121,x),30)];c.set_line_width(9);c.set_source_rgba(*hx(TOM));c.set_dash([22,18]);c.stroke();c.set_dash([])
    if u<1: topjet(c,x,f(x),.44,math.atan((f(x+5)-f(x-5))/10),TOM)
    # west: arcs around it
    v=cl((t-W2)/(T[5][1]-W2+.05));B=lambda p:((1-p)**3*985+3*(1-p)**2*p*800+3*(1-p)*p*p*330+p**3*96,(1-p)**3*790+3*(1-p)**2*p*395+3*(1-p)*p*p*395+p**3*850)
    if v>0:
        w=v*.9;c.new_path();[c.line_to(*B(q)) for q in np.linspace(0,w,40)];c.set_line_width(9);c.set_source_rgba(*hx(CRE));c.set_dash([22,18]);c.stroke();c.set_dash([]);p0,p1=B(max(0,w-.01)),B(w+.01);topjet(c,*B(w),.44,math.atan2(p1[1]-p0[1],p1[0]-p0[0]),MUS)
    label(c,'EAST: RIDE IT',540,300,80,TOM,CRE,ez((k-.3)/.2)*(1-ez((t-W2)/.2)));label(c,'WEST: DODGE IT',540,300,80,MUS,INK,ez((t-W2-.1)/.2))
    label(c,'NEW YORK',150,985,36,CRE,INK,1);label(c,'LONDON',950,900,36,CRE,INK,1);label(c,'JET STREAM',540,1050,44,CRE,INK,ez((k-.2)/.2));txt(c,'simplified map, not to scale',540,1275,34,hx(CRE,.9))
def s6(c,t):
    k=t-A[6];bgp(c,'5a2e4a');river(c,t,560,26,150,1,1100)
    jet(c,540+14*math.sin(t*2),560+8*math.sin(t*3),.95,1,CRE,MUS,-.01,9,1)
    # speedometer
    X,Y=540,1130;u=ez((k-2.2)/1.6);cut(c,lambda:(c.new_path(),c.arc(X,Y,300,math.pi,0),c.close_path()),CRE,14)
    for q in range(10): a=math.pi*(1+q/9);c.new_path();c.move_to(X+276*math.cos(a),Y+276*math.sin(a));c.line_to(X+240*math.cos(a),Y+240*math.sin(a));c.set_line_width(9);c.set_source_rgba(*hx(TOM if q>=7 else INK));c.stroke()
    for q in(0,3,6,9): a=math.pi*(1+q/9);ax=X+196*math.cos(a);txt(c,str(q*100),ax,Y+204*math.sin(a)+(8 if q in(3,6) else -8),34,hx(INK))
    sp=560+265*u;a=math.pi*(1+sp/900)+.012*math.sin(t*30)*u;cut(c,[(X-12*math.sin(a),Y+12*math.cos(a)),(X+225*math.cos(a),Y+225*math.sin(a)),(X+12*math.sin(a),Y-12*math.cos(a))],TOM,7);cut(c,circ(c,X,Y,26),INK,5)
    big(c,f'{sp:.0f} mph',330,130,OR,ez((k-1.9)/.3));txt(c,'speed over the ground',540,1200,46,hx(CRE,ez((k-2)/.3)))
    label(c,'New York to London: 4 h 56 min',540,1270,44,MUS,INK,ez((k-5.0)/.25))
def s7(c,t):
    k=t-A[7];bgp(c,NVY);cut(c,circ(c,830,560,95),'f7dfae',10);cut(c,circ(c,868,535,84),NVY,0)
    for q in range(4): cloudp(c,(q*420+t*210)%1700-300,(560,1010,700,1150)[q],(.7,.9,.55,.7)[q],'5c6f98')
    sh=7*math.sin(t*13)*math.sin(t*3);jet(c,560-20*k,800+sh,1.02,-1,CRE,TOM,.02+.01*math.sin(t*5))
    for q in range(10):
        r=random.Random(q);y=560+q*58;z=(t*1.0+r.random())%1;x=-420+1700*z;c.new_path();c.move_to(x,y);c.curve_to(x+90,y-34,x+170,y+34,x+260,y);c.curve_to(x+320,y-26,x+330,y-70,x+290,y-66);c.set_line_width(12);c.set_line_cap(1);c.set_source_rgba(*hx(PAL,.95));c.stroke()
    head(c,'+1 hour home?','Blame the wind.',1)
    label(c,'WIND >>',215,1130,56,PAL,INK,ez((k-.5)/.2));label(c,'<< HOME',850,1130,56,TOM,CRE,ez((k-.5)/.2))
def scene(c,t,i):
    c.new_path();(s0,s1,s2,s3,s4,s5,s6,s7)[i](c,t);c.set_source_surface(GRAIN);c.paint_with_alpha(.55)
GROUP=[0,1,2,3,4,5,6,7]
