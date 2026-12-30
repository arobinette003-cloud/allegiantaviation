from kit import *
# ================= OXYGEN MASKS: a retro seat-back safety card. Cream laminated card, four spot inks, thick rounded keylines, numbered panels.
INK,CR,BLU,LB,RED,YE,GR,WH_='16324a','f7efdc','2f7fb8','bfe0ee','e2473b','ffc531','8b98a5','ffffff'
def pt(c,P,fill,w=9,closed=True,pen=INK):
    c.new_path();c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]]
    if closed: c.close_path()
    fs(c,fill,w,pen)
def fs(c,fill,w=9,pen=INK,a=1):
    c.set_line_join(1);c.set_line_cap(1)
    if fill: c.set_source_rgba(*hx(fill,a));c.fill_preserve()
    if w: c.set_line_width(w);c.set_source_rgba(*hx(pen,a));c.stroke()
    c.new_path()
def bx(c,x,y,w,h,r,fill,lw=9,pen=INK): rr(c,x,y,w,h,r);fs(c,fill,lw,pen)
def ci(c,x,y,r,fill,lw=9,pen=INK): c.new_path();c.arc(x,y,r,0,7);fs(c,fill,lw,pen)
def ln(c,P,col,w): pt(c,P,None,w,False,col)
def card(c,bg,n=None,panel=(60,450,960,840),pb=CR):   # coloured card with a rounded panel
    c.set_source_rgba(*hx(bg));c.paint()
    if n is None: return
    x,y,w,h=panel;bx(c,x,y,w,h,54,pb,12)
    # laminated sheen
def num(c,n,k):
    if k<=0:return
    z=ez(k);c.save();c.translate(128,322);c.scale(z,z);ci(c,0,0,62,YE,10);txt(c,str(n),0,31,88,hx(INK));c.restore()
def ttl(c,s,k,col=WH_,sz=74,x=585,y=350):
    if k<=0:return
    c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(sz);w=c.text_extents(s)[4];q=min(1,740/w);c.save();c.translate(x,y);c.scale(q,q);txt(c,s,0,0,sz,hx(col,ez(k)));c.restore()
def tag(c,s,x,y,sz,bg,fg,k):
    if k<=0:return
    z=.7+.3*ez(k);c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(sz);w=c.text_extents(s)[4]
    c.save();c.translate(x,y);c.scale(z,z);bx(c,-w/2-26,-sz*.78,w+52,sz*1.56,18,bg,7);txt(c,s,0,sz*.36,sz,hx(fg));c.restore()
def mask(c,x,y,s,rot=0,bag=.4,strap=1):   # yellow cup, elastic, clear bag
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    b=26+44*bag
    c.new_path();c.move_to(-20,70);c.curve_to(-b-8,95,-b-14,215,-34,250);c.line_to(34,250);c.curve_to(b+14,215,b+8,95,20,70);c.close_path();fs(c,'e3f3f8',8)
    ln(c,[(-b*.45,130),(-b*.45,205)],WH_,9)
    if strap:
        for m in(-1,1): c.new_path();c.move_to(m*78,8);c.curve_to(m*165,-10,m*150,110,m*66,58);fs(c,None,8,WH_ if strap==2 else GR)
    c.new_path();c.move_to(-92,-26);c.curve_to(-88,46,-52,82,0,82);c.curve_to(52,82,88,46,92,-26);c.close_path();fs(c,YE,9)
    c.save();c.scale(1,.34);c.new_path();c.arc(0,-76,92,0,7);c.restore();fs(c,'ffdf86',9)
    c.save();c.scale(1,.34);c.new_path();c.arc(0,-76,58,0,7);c.restore();fs(c,'c98d12',6)
    c.restore()
def tube(c,x0,y0,x1,y1,sag=0,w=13):
    for ww,col in((w+9,INK),(w,WH_)):
        c.new_path();c.move_to(x0,y0);c.curve_to(x0+sag,y0+(y1-y0)*.4,x1-sag,y0+(y1-y0)*.7,x1,y1);fs(c,None,ww,col)
def bounce(k): return 0 if k<=0 else 1-math.exp(-5*k)*math.cos(11*k)
def s0(c,t):   # looking up: masks already falling at you
    c.set_source_rgba(*hx(RED));c.paint()
    for q in range(18):
        a=q*math.pi/9+t*.12;pt(c,[(540,520),(540+2200*math.cos(a),520+2200*math.sin(a)),(540+2200*math.cos(a+.17),520+2200*math.sin(a+.17))],'d23a30',0)
    bx(c,-40,440,1160,130,0,'e9e0ca',12)
    for x in(190,540,890): bx(c,x-120,520,240,38,10,INK,6);pt(c,[(x-118,556),(x-150,640),(x+90,640),(x+118,556)],'d8cdb2',8)
    for q,(x,s,L,d) in enumerate(((190,1.0,330,.05),(890,1.0,310,.12),(540,1.6,245,0))):
        k=t+.32-d;y=600+L*bounce(k);sw=.13*math.sin(t*3.1+q*2)*math.exp(-t*.18);X=x+sw*320
        tube(c,x,560,X,y-20*s,30*math.sin(t*2.7+q));mask(c,X,y,s,-sw,.25+.1*math.sin(t*4+q))
    a=on(t,2.1,9)
    if a>0:
        for q,(x,y) in enumerate(((330,760),(750,740),(150,1260),(940,1250))): txt(c,'?',x,y+14*math.sin(t*4+q),150,hx(YE,a))
    head(c,'The masks DROPPED.','Where\'s the oxygen?',1)
def seat(c,x,y,s,col=BLU):
    c.save();c.translate(x,y);c.scale(s,s);bx(c,-80,-190,70,240,30,col,9);bx(c,-80,20,190,56,24,col,9);bx(c,-40,76,30,60,4,GR,7);bx(c,70,76,30,60,4,GR,7);c.restore()
def person(c,x,y,s,skin,shirt,hair,m=0,t=0):   # side view, sitting, facing right; m = mask on
    c.save();c.translate(x,y);c.scale(s,s);bx(c,-22,-86,72,116,30,shirt,8);ln(c,[(20,22),(96,26),(100,120)],INK,44);ln(c,[(20,22),(96,26),(100,120)],'41556b',28)
    ci(c,18,-140,46,skin,8);c.new_path();c.arc(14,-148,50,math.pi*.8,math.pi*1.93);c.close_path();fs(c,hair,7);ci(c,42,-142,5,INK,0)
    if m: pt(c,[(50,-134),(92,-126),(92,-104),(46,-108)],YE,6)
    c.restore()
def s1(c,t):
    k=t-A[1];card(c,BLU,1);num(c,1,(k+.1)/.25)
    c.save();rr(c,66,456,948,828,50);c.clip();c.set_source_rgba(*hx(LB));c.paint();
    # fuselage cutaway
    bx(c,-60,560,1200,560,40,'fff8e6',12);bx(c,-60,560,1200,110,20,'e4d9c0',10)
    for x in(170,440,710,980): bx(c,x-44,740,88,118,40,'8fd0f5',8)
    bx(c,-60,1096,1200,40,0,'b9ab8b',9)
    for q,x in enumerate((165,415,665,915)):
        seat(c,x,960,.98);person(c,x,955,.98,('c98f62','f0c29a','7b4a2e','e0a878')[q],('e2473b','ffc531','2f9d8a','8b5fb0')[q],('2b1b14','a8561f','191417','5b3a20')[q],1)
        tube(c,x+20,668,x+72,832,10,7)
    tk=k-2.0   # no-tank, then units light up
    a=1-ez((tk+.2)/.25)
    if a>0:
        c.push_group();rr(c,300,1145,480,110,55);fs(c,'9fb0ba',10);bx(c,770,1180,46,40,8,GR,8);txt(c,'BIG TANK?',540,1220,58,hx(INK))
        x=ez((k-.95)/.25)
        if x>0: ln(c,[(330,1130),(330+420*x,1130+140*x)],RED,24);ln(c,[(750,1130),(750-420*x,1130+140*x)],RED,24)
        c.pop_group_to_source();c.paint_with_alpha(a*ez(k/.2))
    if tk>0:
        for q,x in enumerate((165,415,665,915)):
            z=ez((tk-.12*q-.25)/.2)
            if z>0: ci(c,x+20,615,(64+6*math.sin(t*5+q))*z,YE,7);bx(c,x+20-36*z,595,72*z,40,16,RED,7)
        z=ez((tk-.5)/.3);tag(c,'OXYGEN MADE HERE',540,510,48,WH_,INK,z)
        tag(c,'some jets use gas bottles instead',540,1205,44,WH_,INK,(tk-.3)/.25)
    c.restore();rr(c,60,450,960,840,54);fs(c,None,12)
    ttl(c,'NOT A BIG TANK' if tk<0 else 'ABOVE YOUR SEAT',(k-.7)/.2 if tk<0 else tk/.2,WH_)
def canister(c,x,y,s,glow=0,cut=0,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    bx(c,-190,-70,360,140,34,'d5dde2' if not cut else 'fff8e6',10);c.restore()
def s2(c,t):
    k=t-A[2];card(c,'2f9d8a',2);num(c,2,(k+.1)/.25);ttl(c,'PULL = START',(k-.1)/.2)
    p=ez((k-.45)/.45);go=ez((k-.95)/.2);dy=70*p
    c.save();rr(c,66,456,948,828,50);c.clip()
    bx(c,40,440,1000,350,0,'e4d9c0',10);bx(c,150,500,780,230,40,'cfc3a6',9)
    # canister with firing cord
    if go>0:
        for q in range(12):
            a=q*math.pi/6+t*.8;r0=175;c.new_path();c.move_to(560+r0*1.35*math.cos(a),615+r0*.62*math.sin(a));c.line_to(560+(r0+48*go)*1.35*math.cos(a),615+(r0+48*go)*.62*math.sin(a));fs(c,None,13,YE)
    bx(c,370,545,380,140,40,'ff9d5c' if go>.5 else 'd5dde2',10);bx(c,420,545,26,140,0,RED,7);txt(c,'O2 GENERATOR',598,628,34,hx(INK))
    bx(c,300-34*p,592,64,46,10,GR,8);ci(c,290-34*p,615,17,RED,7)
    # cord from the pin to the mask, plus the tube
    X,Y=540,960+dy
    c.new_path();c.move_to(280-34*p,630);c.curve_to(250,800,330,860,X-60,Y-20);fs(c,None,8,RED)
    tube(c,700,684,X+10,Y-20,50,15)
    mask(c,X,Y,1.25,0,.25+.5*ez((k-1.4)/1.5),1)
    # hand
    hx_,hy=X+150,Y+70;c.new_path();c.move_to(1060,hy+230);c.line_to(hx_+70,hy+40);fs(c,None,96);c.move_to(1060,hy+230);c.line_to(hx_+70,hy+40);fs(c,None,78,'c98f62')
    bx(c,hx_-58,hy-44,140,112,46,'c98f62',9)
    for q in range(3): ln(c,[(hx_-46,hy-14+q*30),(hx_+6,hy-14+q*30)],INK,7)
    for q in range(3):
        if go>0: z=(t*1.1+q/3)%1;ci(c,640-60*z+30*math.sin(z*5),720+190*z,13,BLU,5)
    a=1-ez((k-1.2)/.3)
    if a>0: arr(c,250,880,0,240,RED,a,26)
    c.restore();rr(c,60,450,960,840,54);fs(c,None,12)
    tag(c,'CORD',215,850,44,RED,WH_,(k-1.5)/.2)
def s3(c,t):
    k=t-A[3];card(c,INK,3);num(c,3,(k+.1)/.25);ttl(c,'INSIDE THE CAN',(k-.05)/.2,WH_)
    c.save();rr(c,66,456,948,828,50);c.clip();c.set_source_rgba(*hx(CR));c.paint()
    bx(c,120,650,800,330,90,'c7d1d8',12);bx(c,160,690,720,250,60,'fffdf4',9)
    f=.06+.55*ez((k-.5)/4.2);xf=190+650*f   # reaction front moves left to right, like a candle
    c.save();rr(c,190,752,650,166,40);c.clip();c.set_source_rgba(*hx('f3f7fa'));c.paint()
    r=random.Random(3)
    for q in range(90):
        x,y=190+650*r.random(),712+206*r.random();s=9+9*r.random();c.save();c.translate(x,y);c.rotate(r.random()*3);bx(c,-s,-s,2*s,2*s,3,LB if x>xf else 'b7a58a',4);c.restore()
    c.rectangle(190,712,xf-190,206);c.set_source_rgba(*hx('8a7760',.35));c.fill()
    P=[(xf-34,712)]+[(xf+26*math.sin(q*1.9+t*7),712+206*q/8) for q in range(9)]+[(xf-34,918)];pt(c,P,'ff7a2f',0)
    P=[(xf-34,712)]+[(xf-14+14*math.sin(q*2.3+t*8),712+206*q/8) for q in range(9)]+[(xf-34,918)];pt(c,P,YE,0)
    c.restore();rr(c,190,752,650,166,40);fs(c,None,8)
    bx(c,905,690,95,62,12,GR,9)
    # O2 pairs slip along the gap above the core and out of the outlet
    for q in range(15):
        z=((k-.6)*.40+q/15)%1
        if (k-.6)*.40<q/15 and k<3.1: 
            if (k-.6)*.40+q/15<1: continue
        L1=960-xf;L=L1+330;d=z*L
        if d<L1: x,y=xf-10+d,721
        else: x,y=960+34*math.sin(q*2.1)*(d-L1)/330,721-(d-L1)*.78
        a=min(1,(1-z)*5)
        c.push_group()
        for m in(-1,1): ci(c,x+m*13,y,16,BLU,5)
        c.pop_group_to_source();c.paint_with_alpha(a)
    tag(c,'SODIUM CHLORATE',540,1060,64,WH_,INK,(k-1.15)/.2);txt(c,'a salt, packed solid',540,1160,46,hx(INK,ez((k-1.5)/.25)))
    tag(c,'OXYGEN',760,560,60,BLU,WH_,(k-3.1)/.2);txt(c,'simplified',900,1262,30,hx(INK,.6))
    if k>1.5: ln(c,[(620,1008),(690,900)],INK,7)
    c.restore();rr(c,60,450,960,840,54);fs(c,None,12)
def s4(c,t):
    k=t-A[4];card(c,'f08a24',4);num(c,4,(k+.1)/.25);b=k>2.35
    ttl(c,'IT GETS HOT' if not b else 'BURNING SMELL?',(k-.05)/.2 if not b else (k-2.35)/.2,INK)
    c.save();rr(c,66,456,948,828,50);c.clip();c.set_source_rgba(*hx('fff3d6'));c.paint()
    if not b:
        v=ez((k-.2)/1.0);T_=int(70+410*v)
        bx(c,170,560,130,560,65,WH_,11);ci(c,235,1120,105,RED,11);h=70+440*v;bx(c,199,1080-h,72,h+20,20,RED,0);c.rectangle(199,1080-h,72,h);c.set_source_rgba(*hx(RED));c.fill()
        for q,(d,l) in enumerate(((100,'100'),(212,'212'),(350,'350'),(480,'480'))): y=1010-440*(d-70)/410;ln(c,[(300,y),(345,y)],INK,8)
        txt(c,f'{T_}°F'+('+' if v>=1 else ''),675,740,150,hx(RED if v>.6 else INK))
        # canister with heat waves
        bx(c,470,960,420,150,44,'ff7a2f' if v>.6 else 'e8b27a',11);bx(c,525,960,28,150,0,RED,7)
        for q in range(4): x=660+q*68;c.new_path();[c.line_to(x+16*math.sin(j*.9+t*7),935-j*13) for j in range(9)];fs(c,None,11,RED,.35+.65*v)
        tag(c,'water boils',480,1010-440*(212-70)/410-0,38,WH_,INK,(k-.8)/.2)
        txt(c,'outside of the canister',675,1185,42,hx(INK))
    else:
        q_=k-2.35
        # calm passenger, smell wisps from the panel
        bx(c,40,440,1000,150,0,'e4d9c0',10);bx(c,420,560,240,34,10,INK,6)
        for q in range(4):
            z=(t*.35+q/4)%1;x=470+q*48;c.new_path();[c.line_to(x+24*math.sin(j*.7+t*3+q),600+260*z*j/9) for j in range(10)];fs(c,None,12,'8a7760',1-z)
        bx(c,250,800,580,560,120,BLU,11);bx(c,370,1120,340,300,90,'2f9d8a',11);bx(c,495,1050,90,110,20,'b87d52',9);ci(c,540,965,135,'c98f62',11)
        c.new_path();c.arc(540,950,142,math.pi*1.02,math.pi*1.98);c.curve_to(630,880,470,870,402,945);c.close_path();fs(c,'2b1b14',9)
        for m in(-1,1): ci(c,540+m*50,965,11,INK,0);ln(c,[(540+m*78,932),(540+m*30,926-6*ez(q_/.3))],INK,8)
        c.save();c.translate(540,1030);c.scale(.95,.95);mask(c,0,0,.95,0,.3+.1*math.sin(t*3),0);c.restore()
        for m in(-1,1): ln(c,[(540+m*80,1010),(540+m*130,985)],WH_,11)
        z=ez((q_-1.35)/.2);tag(c,'CAN BE NORMAL',540,1225,66,'2f9d8a',WH_,(q_-1.2)/.2)
    c.restore();rr(c,60,450,960,840,54);fs(c,None,12)
def s5(c,t):
    k=t-A[5];card(c,'7b5ea7',5);num(c,5,(k+.1)/.25);ttl(c,'FLAT BAG?',(k-.05)/.2)
    c.save();rr(c,66,456,948,828,50);c.clip();c.set_source_rgba(*hx('efe6fb'));c.paint()
    s=ez((k-1.35)/.3)
    x0=540;tube(c,x0,430,x0,690,0,34)
    fl=.05+.12*(.5+.5*math.sin(t*2.6));mask(c,x0,740,2.05,0,-.35+fl,1)
    # oxygen keeps coming: dots down the tube and into the cup
    if k>1.7:
        for q in range(9):
            z=((k-1.7)*.75+q/9)%1
            if (k-1.7)*.75<q/9: continue
            y=440+250*z;ci(c,x0,y,13,BLU,0)
        for q in range(8):
            z=((k-1.9)*.6+q/8)%1;a=q*2.4;c.new_path();c.arc(x0+130*z*math.cos(a),690+34*z*math.sin(a),12,0,7);c.set_source_rgba(*hx(BLU,ez((k-2)/.3)*(1-z)));c.fill()
    tag(c,'BAG LOOKS FLAT',262,1100,40,WH_,INK,(k-.3)/.2)
    if k>.5: ln(c,[(330,1055),(480,1020)],INK,7)
    tag(c,'STILL FLOWING',795,550,46,BLU,WH_,(k-2.2)/.2)
    c.restore();rr(c,60,450,960,840,54);fs(c,None,12)
    tag(c,'DON\'T PANIC',812,1190,46,'2f9d8a',WH_,(k-1.3)/.2)
def jet(c,x,y,s,rot):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    pt(c,[(-190,-20),(-250,-120),(-205,-120),(-120,-34)],RED,9)
    c.new_path();c.move_to(-235,-22);c.line_to(-150,-42);c.line_to(170,-42);c.curve_to(230,-40,262,-8,258,8);c.curve_to(240,36,200,42,160,42);c.line_to(-120,42);c.curve_to(-180,38,-225,8,-235,-22);c.close_path();fs(c,WH_,9)
    for q in range(8): bx(c,-120+q*33,-22,15,20,6,INK,0)
    pt(c,[(170,-28),(200,-26),(226,-4),(178,-6)],INK,0);bx(c,-10,44,86,42,18,GR,8);pt(c,[(50,18),(-90,100),(-140,100),(-50,18)],LB,9);c.restore()
def s6(c,t):
    k=t-A[6];card(c,BLU,6);num(c,6,(k+.1)/.25);b=k>1.9
    ttl(c,'10 TO 20 MINUTES' if not b else 'DOWN TO 10,000 FT',(k-.05)/.2 if not b else (k-1.9)/.2)
    c.save();rr(c,66,456,948,828,50);c.clip()
    c.set_source(lin(0,450,0,1290,(0,*hx('2b5f95')),(.55,*hx('8cc7e6')),(1,*hx('d9eef2'))));c.paint()
    if not b:
        c.set_source_rgba(*hx(CR));c.paint();X,Y=540,870;ci(c,X,Y,320,WH_,14)
        for lo,hi,col,al in((0,10,YE,1),(10,20,YE,.45)):
            e=min(hi,20*ez((k-.15)/1.3))
            if e>lo: c.new_path();c.move_to(X,Y);c.arc(X,Y,290,-math.pi/2+lo*math.pi/30,-math.pi/2+e*math.pi/30);c.close_path();c.set_source_rgba(*hx(col,al));c.fill()
        for q in range(60):
            a=q*math.pi/30;r=262 if q%5==0 else 282;ln(c,[(X+r*math.sin(a),Y-r*math.cos(a)),(X+300*math.sin(a),Y-300*math.cos(a))],INK,9 if q%5==0 else 4)
        for q in(10,20): a=q*math.pi/30;txt(c,str(q),X+385*math.sin(a),Y-385*math.cos(a)+24,68,hx(INK))
        a=20*ez((k-.15)/1.3)*math.pi/30;ln(c,[(X,Y),(X+235*math.sin(a),Y-235*math.cos(a))],RED,16);ci(c,X,Y,22,INK,0);tag(c,'depends on the jet',540,1235,42,WH_,INK,(k-1.0)/.2)
    else:
        q_=k-1.9;u=ez((q_-.15)/2.3);yy=lambda ft:1210-(ft/37000)*570
        for ft in(0,10000,20000,30000): ln(c,[(90,yy(ft)),(130,yy(ft))],WH_ if ft>9999 else INK,8)
        pt(c,[(60,1300),(60,1225),(250,1190),(420,1215),(640,1185),(830,1220),(1020,1195),(1020,1300)],'5fa268',9)
        y=yy(10000);c.set_dash([26,20]);ln(c,[(70,y),(1010,y)],YE,10);c.set_dash([]);tag(c,'10,000 FT',235,y+62,46,YE,INK,1)
        alt=35000-25000*u;x=330+330*ez((q_-.0)/2.6);jet(c,x,yy(alt)-75+0,.78,.30*math.sin(math.pi*u))
        tag(c,f'{int(round(alt,-2)):,} ft',820,yy(alt)-75-(150 if u<.0 else 0) if False else 545,60,INK,WH_,1)
    c.restore();rr(c,60,450,960,840,54);fs(c,None,12)
def bust(c,x,y,s,skin,hair,shirt,on_,t,kid=0):
    c.save();c.translate(x,y);c.scale(s,s);bx(c,-140,110,280,400,100,shirt,10);bx(c,-40,70,80,90,18,skin,8);ci(c,0,0,115,skin,10)
    c.new_path();c.arc(0,-12,122,math.pi*.98,math.pi*2.02);c.curve_to(70,-70,-40,-90,-118,-20);c.close_path();fs(c,hair,9)
    for m in(-1,1): ci(c,m*42,2,10,INK,0)
    if on_>0:
        for m in(-1,1): ln(c,[(m*62,45),(m*108,24)],WH_,9)
        mask(c,0,60-70*(1-on_)*0,.78,0,.35+.15*math.sin(t*3),0)
    else: c.new_path();c.arc(0,40,26,.3,math.pi-.3);fs(c,None,8)
    c.restore()
def s7(c,t):
    k=t-A[7];c.set_source_rgba(*hx('2f9d8a'));c.paint()
    for q in range(18):
        a=q*math.pi/9-t*.1;pt(c,[(540,900),(540+2200*math.cos(a),900+2200*math.sin(a)),(540+2200*math.cos(a+.17),900+2200*math.sin(a+.17))],'278977',0)
    m1=k>1.75;m2=k>3.0
    bx(c,60,450,960,840,54,CR,12);c.save();rr(c,66,456,948,828,50);c.clip()
    bx(c,40,440,1000,120,0,'e4d9c0',10)
    y1=700 if not m1 else 900;
    bust(c,340,840,1.18,'f0c29a','a8561f',RED,1 if m1 else 0,t);bust(c,760,930,.9,'e0a878','5b3a20',YE if 0 else BLU,1 if m2 else 0,t)
    for x,d,mm,yy_,s in((340,0,m1,905,.92),(760,.3,m2,980,.70)):
        g=1 if x<500 else -1;x_=x+(175 if g>0 else -112)
        if mm:
            for ww,col in((19,INK),(10,WH_)): c.new_path();c.move_to(x_,560);c.curve_to(x_+10*g,760,x_+4*g,yy_+20,x+(58 if g>0 else -44),yy_+22);fs(c,None,ww,col)
        else: sw=14*math.sin(t*2.6+d);tube(c,x_,560,x_+sw,640,8,10);mask(c,x_+sw,655,s*.62,0,.2,0)
    if m1: z=ez((k-1.75)/.2);ci(c,165,690,64*z,YE,9);txt(c,'1',165,722,88*z+1,hx(INK))
    if m2: z=ez((k-3.0)/.2);ci(c,935,770,64*z,YE,9);txt(c,'2',935,802,88*z+1,hx(INK))
    tag(c,'YOU FIRST',340,1225,54,RED,WH_,(k-1.85)/.2);tag(c,'THEN OTHERS',760,1225,54,BLU,WH_,(k-3.1)/.2)
    c.restore();rr(c,60,450,960,840,54);fs(c,None,12)
    head(c,'No big tank.','Just chemistry.',1)
def scene(c,t,i):
    c.new_path();c.set_dash([]);(s0,s1,s2,s3,s4,s5,s6,s7)[i](c,t)
GROUP=[0,1,2,3,4,5,6,7]
