from kit import *
# ================= BLACK BOX: layered cut-paper look with soft shadows, teal against orange
INK,PAP,ORG,TEA,DEP='17232b','f6ecd9','ff6a13','0f6a70','0a3340'
def flat(c,h): c.set_source_rgba(*hx(h));c.paint()
def cut(c,f,col,sh=16,a=1):           # paper layer: soft drop shadow, then the shape
    if sh:
        for q in(1,.72,.44):
            c.save();c.translate(sh*.35*q,sh*q);f(c);c.restore();c.set_source_rgba(0,.04,.07,.13*a);c.fill()
    f(c)
    if isinstance(col,str): c.set_source_rgba(*hx(col,a))
    else: c.set_source(col)
    c.fill()
def P(*p):
    def f(c): c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.close_path()
    return f
def R_(x,y,w,h,r): return lambda c: rr(c,x,y,w,h,r)
def O(x,y,r): return lambda c:(c.new_sub_path(),c.arc(x,y,max(r,.1),0,7),c.close_path())
def wave(y,amp,L,ph,down=1):
    def f(c):
        c.move_to(-60,H+60 if down else -60);[c.line_to(x,y+amp*math.sin(x/L+ph)+amp*.4*math.sin(x/L*2.3+ph*1.4)) for x in range(-60,W+80,20)];c.line_to(W+60,H+60 if down else -60);c.close_path()
    return f
COL={'org':(ORG,'ff9248','c9480a','ffffff'),'blk':('26292f','3b4048','15171b','6d737d')}
def rec(c,x,y,s,col='org',rot=0,led=0,lab=1):   # generic flight recorder: chassis, round memory unit, small beacon
    m,l,d,tp=COL[col];c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    cut(c,R_(-330,92,680,34,8),d,20)
    cut(c,P((-310,-100),(-250,-160),(40,-160),(-10,-100)),l,0);cut(c,P((-10,-100),(40,-160),(40,40),(-10,96)),d,0);cut(c,R_(-310,-100,300,196,6),m,12)
    for q in(0,1): c.rectangle(-310,-72+q*122,300,20);c.set_source_rgba(*hx(tp,.95));c.fill()
    if lab:
        txt(c,'FLIGHT',-160,-2,48,hx(tp));txt(c,'RECORDER',-160,40,44,hx(tp))
    # memory unit, a thick can lying on its side
    cut(c,R_(30,-92,250,186,30),lin(0,-92,0,94,(0,*hx(l)),(.45,*hx(m)),(1,*hx(d))),12)
    c.rectangle(92,-92,24,186);c.rectangle(196,-92,24,186);c.set_source_rgba(*hx(tp,.95));c.fill()
    c.save();c.translate(282,1);c.scale(.36,1);c.new_sub_path();c.arc(0,0,93,0,7);c.restore();c.set_source_rgba(*hx(l));c.fill()
    # beacon
    cut(c,R_(120,-138,150,40,20),lin(0,-138,0,-98,(0,*hx('ffffff')),(1,*hx('8c9aa3'))),8);c.rectangle(148,-138,10,40);c.rectangle(232,-138,10,40);c.set_source_rgba(*hx(d));c.fill()
    if led: spark(c,195,-118,120,led)
    c.restore()
LV=random.Random(8);LEAF=[(LV.uniform(-60,1140),LV.uniform(-20,420),LV.uniform(.7,1.5),LV.uniform(0,6.3),LV.randrange(4)) for _ in range(120)]
def leaves(c,y0,n=120,back=1):
    for x,y,s,r,k in LEAF[:n]:
        c.save();c.translate(x,y0+y);c.rotate(r);c.scale(s,s)
        def f(c): c.move_to(-70,0);c.curve_to(-30,-40,30,-40,75,0);c.curve_to(30,40,-30,40,-70,0);c.close_path()
        cut(c,f,('1d2a2a','24352f','1a2326','2b3b34')[k],9);c.move_to(-60,0);c.line_to(60,0);c.set_line_width(3);c.set_source_rgba(0,0,0,.25);c.stroke();c.restore()
def s0(c,t):
    flat(c,TEA)
    for q in range(6,0,-1): cut(c,O(540,850,q*150+10*math.sin(t*1.2+q)),('0f6a70','127a80','168b90','1c9ca0','2bb0b0','46c5c0')[6-q],18)
    x=540+0*t;y=860+8*math.sin(t*2);s=1.3;e=ez((t-.05)/1.75);wx=130+980*e;tilt=-.05
    rec(c,x,y,s,'blk',tilt)
    c.save();c.rectangle(-50,0,wx+50,H);c.clip();rec(c,x,y,s,'org',tilt);c.restore()
    if e<1:                     # paint roller sweeping across
        yy=860+190*math.sin(t*9);c.save();c.translate(wx,0)
        cut(c,R_(-34,600,68,520,30),lin(-34,0,34,0,(0,*hx('ff9248')),(1,*hx('d9530c'))),16);cut(c,R_(26,850,120,22,10),'c4ced3',8);cut(c,R_(130,850,24,190,10),'c4ced3',8);cut(c,R_(116,1020,52,170,22),'17232b',10);c.restore()
    head(c,"The black box",'is bright ORANGE?',1)
def s1(c,t):
    k=t-A[1];flat(c,'142021')
    for n,(y,col,l,bg,fg) in enumerate(((430,'blk','BLACK PAINT',INK,'c7d0d4'),(860,'org','ORANGE PAINT',ORG,'ffffff'))):
        c.save();c.rectangle(0,y,W,415);c.clip();leaves(c,y);rec(c,590 if n else 470,y+225,.78,col,.12 if n else -.1);
        for x,yy,s,r,q in LEAF[100:112]:
            c.save();c.translate(x,y+330+yy*.2);c.rotate(r);c.scale(s,s);cut(c,lambda c:(c.move_to(-70,0),c.curve_to(-30,-40,30,-40,75,0),c.curve_to(30,40,-30,40,-70,0),c.close_path()),'22322d',9);c.restore()
        if n:
            u=ez((k-.6)/.4)
            for q in range(2): v=(t*.7+q/2)%1;c.new_sub_path();c.arc(590,y+225,220+120*v,0,7);c.set_line_width(12*(1-v)+1);c.set_source_rgba(*hx('ffd9a8',u*(1-v)));c.stroke()
        c.restore();pill(c,l,250 if n==0 else 810,y+62 if n==0 else y+385,44,bg,fg,1)
    c.rectangle(0,842,W,18);c.set_source_rgba(*hx(PAP));c.fill();pill(c,'MADE TO BE FOUND',540,340,82,PAP,INK,ez((k-.9)/.2))
def s2(c,t):
    k=t-A[2];flat(c,PAP)
    for q in range(9): cut(c,wave(1500-q*0+q*90,16,150,q*1.7+t*.3),('e9d9bb','dfcaa4')[q%2],10)
    pill(c,'TWO RECORDERS',540,320,80,ORG,'ffffff',ez((k-.3)/.2))
    a=ez((k-1.9)/.35);b=ez((k-4.05)/.35)
    if a>0:
        c.save();c.translate(-1100*(1-a),0);cut(c,R_(60,410,960,370,36),TEA,20);txt(c,'COCKPIT SOUND',110,482,52,hx(PAP),0)
        cut(c,R_(130,530,86,150,43),'c4ced3',10)
        for q in range(4): c.rectangle(142,560+q*24,62,8);c.set_source_rgba(*hx(INK,.5));c.fill()
        c.new_sub_path();c.arc(173,640,68,.15,math.pi-.15);c.set_line_width(12);c.set_source_rgba(*hx('c4ced3'));c.stroke();c.rectangle(167,706,12,34);c.fill()
        for q in range(32):
            h=20+95*abs(math.sin(q*.9+t*3.1)*math.sin(q*.37-t*1.9));rr(c,290+q*21.5,620-h/2,13,h,6);c.set_source_rgba(*hx(ORG if q%4 else 'ffd9a8'));c.fill()
        c.restore()
    if b>0:
        c.save();c.translate(1100*(1-b),0);cut(c,R_(60,830,960,440,36),DEP,20);txt(c,'FLIGHT DATA',110,900,52,hx(PAP),0)
        for q,(l,st,col) in enumerate((('ALTITUDE',5.3,'5fd0c5'),('AIRSPEED',6.25,'ffd166'),('HEADING',7.35,ORG))):
            y=965+q*98;g=ez((k-st)/.3);txt(c,l,110,y+16,42,hx(PAP,.35+.65*g),0);rr(c,390,y-36,590,76,14);c.set_source_rgba(1,1,1,.07);c.fill()
            if g>0:
                n=int(1+56*g)
                for m in range(n+1):
                    u=m/57;v=(1-math.exp(-u*4))*44-24 if q==0 else 12*math.sin(u*9+1)+6*math.sin(u*23) if q==1 else (-20 if u<.35 else -20+40*ez((u-.35)/.3));v=-v if q==0 else v
                    (c.line_to if m else c.move_to)(405+u*560,y+v)
                c.set_line_width(9);c.set_line_join(1);c.set_line_cap(1);c.set_source_rgba(*hx(col));c.stroke()
        c.restore()
    k0=1-ez((k-1.75)/.3)
    if k0>0:
        for q in(0,1): z=ez((k-.15-q*.3)/.25);rec(c,540,650+q*380,.95*max(z,.01),'org',(-.05,.05)[q],lab=1) if k0>.98 else None
        if k0<=.98: c.push_group();[rec(c,540,650+q*380,.95,'org',(-.05,.05)[q]) for q in(0,1)];c.pop_group_to_source();c.paint_with_alpha(k0)
def jet(c,glow):        # cut-paper jet, nose right
    cut(c,P((-60,-30),(-250,-170),(-320,-170),(-200,-20)),'c9bfa9',14)
    cut(c,P((-560,-40),(-690,-310),(-590,-310),(-380,-70)),'2bb0b0',16)
    def f(c): c.move_to(-690,-60);c.curve_to(-560,-88,-400,-92,-300,-92);c.line_to(430,-92);c.curve_to(560,-92,640,-40,660,0);c.curve_to(640,50,560,78,430,78);c.line_to(-300,78);c.curve_to(-450,74,-600,10,-690,-30);c.close_path()
    cut(c,f,PAP,20);c.save();f(c);c.clip();c.rectangle(-720,34,1400,14);c.set_source_rgba(*hx('2bb0b0'));c.fill();c.restore()
    for q in range(20): rr(c,-330+q*42,-44,20,30,9);c.set_source_rgba(*hx(DEP));c.fill()
    cut(c,P((548,-58),(600,-36),(622,-10),(560,-14)),DEP,0)
    cut(c,P((-480,-30),(-650,40),(-720,40),(-610,-30)),'e3d6bd',12)
    cut(c,R_(20,96,190,84,36),'e3d6bd',14);cut(c,R_(186,98,28,80,14),INK,0)
    cut(c,P((170,30),(-230,230),(-300,230),(-120,30)),'d8c9ab',20)
def s3(c,t):
    k=t-A[3];flat(c,'8fd3d1')
    cut(c,O(850,560,130),'ffd166',18)
    for q,(y,col) in enumerate(((1010,'c5ebe6'),(1130,'e4f6f1'),(1300,'ffffff'))): cut(c,wave(y,34,95+q*25,t*(.5+.25*q)+q*2),col,20)
    z=.72+.55*ez((k-.7)/1.3);u=ez((k-.7)/1.3);cx=540+u*545;cy=800+30*u+8*math.sin(t*1.7)
    c.save();c.translate(cx,cy);c.scale(z,z);jet(c,0)
    g=ez((k-1.7)/.35)
    if g>0:                       # window cut into the rear fuselage
        c.save();c.translate(-440,-5);c.scale(g,g);cut(c,O(0,0,150),DEP,16);c.new_sub_path();c.arc(0,0,150,0,7);c.set_line_width(12);c.set_source_rgba(*hx(ORG));c.stroke();rec(c,-4,-52,.33,'org',0,lab=0);rec(c,-4,58,.33,'org',0,lab=0);c.restore()
    c.restore();pill(c,'NEAR THE TAIL',540,330,86,INK,PAP,ez((k-1.0)/.2));pill(c,'usually takes the least damage',540,430,46,ORG,'ffffff',ez((k-2.4)/.2))
def flame(x,y,w,h,ph):
    def f(c):
        c.move_to(x-w,y);c.curve_to(x-w*1.1,y-h*.45,x-w*.3+18*math.sin(ph),y-h*.5,x+26*math.sin(ph*1.3),y-h*(1+.06*math.sin(ph*1.7)));c.curve_to(x+w*.35+14*math.sin(ph),y-h*.5,x+w*1.1,y-h*.4,x+w,y);c.close_path()
    return f
def s4(c,t):
    k=t-A[4];flat(c,'3a0f1c')
    for row,(y,h,col) in enumerate(((1500,1000,'7d1a22'),(1560,900,'b92a1c'),(1640,800,'e8501a'),(1760,700,'ff9a2e'),(1900,600,'ffd166'))):
        for q in range(-1,7): cut(c,flame(q*200+(row%2)*100,y+400,150,h*(.8+.2*((q*7+row*3)%5)/4)+300,t*3+q*1.9+row),col,14)
        if row==1:              # memory unit cut in half, layer by layer
            n=[ez((k-.3-.28*q)/.3) for q in range(4)];X,Y=540,800
            for r,cc,q in((300,'c9480a',0),(278,'aebac1',1),(236,'f1e3c6',2)): cut(c,O(X,Y,r*(.6+.4*n[q])),cc,22 if q==0 else 9,n[q])
            if n[2]>0:
                for m in range(70): r=random.Random(m);an=r.random()*6.28;d=r.uniform(140,222);c.new_sub_path();c.arc(X+d*math.cos(an),Y+d*math.sin(an),5,0,7);c.set_source_rgba(*hx('cdb68a',n[2]));c.fill()
            if n[3]>0:
                cut(c,R_(X-95,Y-95,190,190,18),TEA,10,n[3])
                for m in range(9): rr(c,X-72+(m%3)*51,Y-72+(m//3)*51,42,42,6);c.set_source_rgba(*hx(INK,n[3]));c.fill()
    if 1:
            X,Y=540,800
            for q,(s,x,y,px,py,bg,fg) in enumerate((('METAL SHELL',250,570,350,612,'e9eef0',INK),('INSULATION',830,1010,668,948,'f1e3c6',INK),('MEMORY',250,1010,475,860,TEA,'ffffff'))):
                a=ez((k-.75-.3*q)/.2)
                if a>0: c.move_to(x,y-14);c.line_to(px,py);c.set_line_width(8);c.set_source_rgba(1,1,1,a);c.stroke();O(px,py,12)(c);c.fill();pill(c,s,x,y,44,bg,fg,a)
    v=ez((k-1.9)/1.5);big(c,f'{int(2000*v/20)*20:,}°F',400,170,'ffd166',ez((k-1.8)/.2),None)
def boxsink(t): return ez((t-A[5]+.1)/1.7)
def sea(c,t,dy=0):
    flat(c,'8fd3d1')
    for q,(y,col) in enumerate(((400,'2fa9ae'),(520,'1f8d95'),(660,'166f7b'),(820,'0f5462'),(990,'0a3d4b'))): cut(c,wave(y+dy*(1-q/4),20-2*q,80+q*30,t*(1.1-.15*q)+q*2),col,-14)
    cut(c,wave(1245,22,120,1),'c9a86a',-16);cut(c,wave(1330,16,90,3),'b08e52',-12)
    for x,h,ph in((90,230,0),(150,160,1),(965,260,2),(1020,180,3)):
        c.move_to(x,1290);c.curve_to(x+30*math.sin(t+ph),1290-h*.4,x-30*math.sin(t+ph),1290-h*.7,x+24*math.sin(t*1.2+ph),1290-h);c.set_line_width(24);c.set_line_cap(1);c.set_source_rgba(*hx('1d7a5f'));c.stroke()
PT=[A[5]+2.45+q for q in range(20)]       # one ping each second
def pings(c,t,x,y,a=1,mx=620,col='ffd9a8'):
    for p in PT:
        u=(t-p)/1.7
        if 0<u<1: c.new_sub_path();c.arc(x,y,30+mx*u,0,7);c.set_line_width(16*(1-u)+2);c.set_source_rgba(*hx(col,a*(1-u)));c.stroke()
def led(t): return max([0]+[math.exp(-(t-p)*5) for p in PT if t>=p])
def s5(c,t):
    k=t-A[5];sea(c,t);u=boxsink(t);y=430+720*u;ro=.5*math.sin(u*5)*(1-u)-.04
    for q in range(12):
        v=(k*.55+q/12)%1;O(540+(q%5-2)*70+18*math.sin(t*3+q),y-120-420*v,7+q%4*4)(c);c.set_source_rgba(1,1,1,.4*(1-v)*(k<3.4));c.fill()
    pings(c,t,625,y-92);rec(c,540,y,.8,'org',ro,.75*led(t))
    pill(c,'BEACON ON',540,330,86,INK,PAP,on(k,1.7,2.75,.2));pill(c,'1 PING PER SECOND',540,330,82,ORG,'ffffff',ez((k-2.95)/.2))
def s6(c,t):
    k=t-A[6]
    if k<3.45:
        flat(c,DEP)
        for q in range(5): cut(c,wave(1330+q*110,18,110,q*2+t*.6),('0f5462','166f7b')[q%2],-10)
        B=1130;sc=17.2                      # px per kHz, drawn to scale
        c.set_source_rgba(1,1,1,.12)
        for q in(10,20,30,40): c.rectangle(80,B-q*sc,920,4)
        c.fill();[txt(c,f'{q} kHz',86,B-q*sc-12,32,(1,1,1,.7),0) for q in(10,20,30,40)]
        g=ez((k-.2)/.6);h=ez((k-1.0)/.7)
        cut(c,R_(290,B-20*sc*g,270,20*sc*g+1,14),'5fd0c5',14);cut(c,R_(660,B-37.5*sc*h,270,37.5*sc*h+1,14),ORG,14)
        c.rectangle(80,B,920,8);c.set_source_rgba(*hx(PAP));c.fill()
        txt(c,'HUMAN',425,B-150,50,hx(INK,g));txt(c,'HEARING',425,B-95,50,hx(INK,g));txt(c,'up to ~20',425,B-40,36,hx(INK,g),bold=False)
        txt(c,'BEACON',795,B-150,50,(1,1,1,h));txt(c,'37.5 kHz',795,B-90,50,(1,1,1,h))
        pill(c,'TOO HIGH TO HEAR',540,330,84,PAP,INK,ez((k-.9)/.2));txt(c,'Sound frequency',540,1210,38,(1,1,1,.8),bold=False)
    else:
        j=k-3.45;sea(c,t,150);pings(c,t,625,1058,1,560);rec(c,540,1150,.8,'org',-.04,.75*led(t))
        bx=330-90*(1-ez(j/.8));by=615+7*math.sin(t*1.8)
        c.save();c.translate(bx,by);c.rotate(.02*math.sin(t*1.5));cut(c,P((-40,-60),(-40,-125),(70,-125),(95,-60)),PAP,10);cut(c,R_(-25,-110,36,30,5),DEP,0);cut(c,R_(28,-110,36,30,5),DEP,0);cut(c,P((-190,-60),(200,-60),(150,24),(-150,24)),'d8432f',14);cut(c,R_(-196,-66,400,16,6),PAP,0);c.restore()
        d=ez((j-.2)/.7);c.move_to(bx+110,by+10);c.line_to(bx+110,by+10+160*d);c.set_line_width(7);c.set_source_rgba(*hx(PAP));c.stroke();cut(c,R_(bx+84,by+10+160*d,52,92,24),'ffd166',10)
        if d>.95:
            u=(t*1.0)%1
            for q in(-1,1): c.new_sub_path();c.arc(bx+110,by+216,54+16*u,-.6 if q>0 else math.pi-.6,.6 if q>0 else math.pi+.6);c.set_line_width(7);c.set_source_rgba(*hx('ffd166',1-u));c.stroke()
        v=ez((j-1.35)/1.2)
        if v>0:
            cut(c,R_(690,470,300,290,24),PAP,18);cut(c,P((690,494),(714,470),(966,470),(990,494),(990,535),(690,535)),'d8432f',0);txt(c,'DAY',840,520,40,(1,1,1,1));txt(c,str(max(1,round(30*v)))+('+' if v>.99 else ''),840,695,150,hx(INK))
        pill(c,'SEARCH TEAMS CAN',540,330,82,INK,PAP,1-ez((j-1.7)/.15));pill(c,'AT LEAST 30 DAYS',540,330,82,ORG,'ffffff',ez((j-1.85)/.2))
def s7(c,t):
    k=t-A[7];flat(c,ORG)
    for q in range(6,0,-1): cut(c,O(540,860,q*150+10*math.sin(t*1.2+q)),('ff7a26','ff8a3c','ff9b55','ffad70','ffc08e','ffd3ae')[6-q],18)
    rec(c,540,900,1.3,'org',-.05);a=ez((k-.2)/.25);sw=.12*math.sin(t*3)*math.exp(-k*.7)+.06
    c.save();c.translate(300,770);c.rotate(sw);c.scale(max(a,.01),max(a,.01));c.move_to(0,-20);c.line_to(0,70);c.set_line_width(7);c.set_source_rgba(*hx(PAP));c.stroke()
    cut(c,P((-190,120),(-140,60),(140,60),(190,120),(190,270),(-190,270)),INK,20);O(0,86,12)(c);c.set_source_rgba(*hx(ORG));c.fill();txt(c,'"BLACK',0,170,62,hx(PAP));txt(c,'BOX"',0,238,62,hx(PAP));c.restore()
    head(c,'Black box?',"Just a nickname.",ez((k-.1)/.2))
def scene(c,t,i): (s0,s1,s2,s3,s4,s5,s6,s7)[i](c,t)
GROUP=list(range(8))
