from kit import *
# ================= AIRBUS BARK: a black-and-white detective case file. Only green, yellow and a little red have color.
BK,CH,G1,G2,G3,PAP,RED,GR,YE='0c0c0e','1b1b1f','3a3a40','77777f','b9b9bf','f1ead9','d2331f','2fc862','ffd21f'
def P(c,pts):
    c.new_path();c.move_to(*pts[0])
    for p in pts[1:]: (c.curve_to if len(p)==6 else c.line_to)(*p)
    c.close_path()
def F(c,h,a=1): c.set_source_rgba(*hx(h,a));c.fill()
def box(c,x,y,w,h,r,col,a=1): rr(c,x,y,w,h,r);F(c,col,a)
def ln(c,pts,w,col,a=1):
    c.new_path();c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:]];c.set_line_width(w);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgba(*hx(col,a));c.stroke()
def grain(c,t,a=.05):
    r=random.Random(int(t*12));c.set_line_width(2)
    for _ in range(160): x,y=r.random()*W,r.random()*H;c.rectangle(x,y,3,3)
    c.set_source_rgba(1,1,1,a*2);c.fill()
def vign(c,a=.75):
    g=C.RadialGradient(540,800,420,540,800,1250);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,0,0,0,a);c.set_source(g);c.paint()
def label(c,s,x,y,sz,k,bg=PAP,fg=BK,rot=-.03):   # typed paper strip
    k=ez(k)
    if k<=0:return
    c.save();c.translate(x,y);c.rotate(rot);z=1.25-.25*k;c.scale(z,z);c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(sz);w=c.text_extents(s)[4]
    c.rectangle(-w/2-26,-sz*.85+8,w+60,sz*1.35);F(c,'000000',.45*k);c.rectangle(-w/2-30,-sz*.9,w+60,sz*1.35);F(c,bg,k);txt(c,s,0,sz*.1,sz,hx(fg,k));c.restore()
def stamp(c,s,x,y,sz,k,col=RED,rot=-.16):
    if k<=0:return
    k=ez(k);c.save();c.translate(x,y);c.rotate(rot);z=1.7-.7*k;c.scale(z,z);c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(sz);w=c.text_extents(s)[4]
    rr(c,-w/2-40,-sz*.95,w+80,sz*1.5,18);c.set_source_rgba(*hx(PAP,.93*k));c.fill_preserve();c.set_line_width(12);c.set_source_rgba(*hx(col,k));c.stroke();txt(c,s,0,sz*.15,sz,hx(col,k));c.restore()
def woof(c,x,y,s,k,rot=0,life=.55):   # paper-cut shout; k = seconds since it started
    if k<0 or k>life+.25:return
    a=1-ez((k-life)/.25);z=s*(.6+.4*ez(k/.1));c.save();c.translate(x,y);c.rotate(rot);c.scale(z,z);n=14;c.new_path()
    for q in range(2*n):
        r=(1.0 if q%2==0 else .72);c.line_to(215*r*math.cos(math.pi*q/n),125*r*math.sin(math.pi*q/n))
    c.close_path();c.set_source_rgba(*hx(PAP,a));c.fill_preserve();c.set_line_width(10);c.set_source_rgba(*hx(BK,a));c.stroke();txt(c,'WOOF!',0,26,80,hx(RED,a));c.restore()
def dog(c,x,y,s,col,a=1,mouth=0,flip=1,eye=None):   # standing dog silhouette, facing right
    c.save();c.translate(x,y);c.scale(s*flip,s);c.push_group();c.set_source_rgba(*hx(col))
    P(c,[(-150,-120),(-100,-150,20,-140,80,-150),(110,-170,120,-200,140,-215),(180,-170),(150,-90,130,-60,110,-40),(40,-20,-60,-40,-110,-30),(-160,-40,-170,-90,-150,-120)]);c.fill()
    for lx,d in((-140,-14),(-105,6),(62,-4),(96,12)): P(c,[(lx-20,-70),(lx+24,-70),(lx+12+d,-8),(lx+30+d,0),(lx-10+d,0),(lx-8+d,-10)]);c.fill()
    w=.15*math.sin(mouth*9);c.set_line_width(20);c.set_line_cap(1);c.move_to(-148,-112);c.curve_to(-190,-140,-205,-180,-190-40*w,-215);c.stroke()
    c.save();c.translate(150,-205);c.rotate(-.22*mouth)
    P(c,[(-50,40),(-58,-10,-40,-52,0,-54),(26,-54,40,-40,48,-24),(104,-14),(116,-8,114,8,102,12),(40,16),(20,44)]);c.fill()   # skull and upper jaw
    c.save();c.translate(20,18);c.rotate(.5*mouth);P(c,[(-20,-6),(70,-2),(76,10,62,18,50,18),(0,26)]);c.fill();c.restore()
    P(c,[(-22,-44),(-60,-84),(-74,-30),(-66,6),(-36,-10)]);c.fill()
    if eye: c.new_path();c.arc(22,-24,8,0,7);c.set_source_rgba(*hx(eye));c.fill()
    c.restore();c.pop_group_to_source();c.paint_with_alpha(a);c.restore()
def cone(c,x,y,tx,ty,w,a):   # flashlight beam
    L=math.hypot(tx-x,ty-y);c.save();c.translate(x,y);c.rotate(math.atan2(ty-y,tx-x));g=C.LinearGradient(0,0,L*1.15,0);g.add_color_stop_rgba(0,1,.98,.9,a);g.add_color_stop_rgba(1,1,.98,.9,a*.25);P(c,[(0,-14),(L,-w),(L,w),(0,14)]);c.set_source(g);c.fill();c.restore()
def spot(c,x,y,r,a):
    g=C.RadialGradient(x,y,r*.2,x,y,r);g.add_color_stop_rgba(0,1,.98,.9,a);g.add_color_stop_rgba(.8,1,.98,.9,a*.7);g.add_color_stop_rgba(1,1,.98,.9,0);c.set_source(g);c.new_path();c.arc(x,y,r,0,7);c.fill()
def case_(c,x,y,w,h,col):
    box(c,x,y,w,h,18,col);rr(c,x+w/2-34,y-24,68,34,12);c.set_line_width(9);c.set_source_rgba(*hx(col));c.stroke()
    for q in(.22,.78): c.rectangle(x+w*q-7,y,14,h);F(c,'000000',.3)
def machine(c,x,y,s,run,t,g=1,yv=1):   # the PTU: two pumps back to back on one shaft, a green side and a yellow side
    c.save();c.translate(x+(3*math.sin(t*70) if run>.5 else 0),y);c.scale(s,s)
    for m,col in((-1,GR),(1,YE)):
        ln(c,[(m*210,-60),(m*400,-60),(m*400,-330)],46,BK);ln(c,[(m*210,-60),(m*400,-60),(m*400,-330)],32,col)
        ln(c,[(m*210,60),(m*400,60),(m*400,330)],46,BK);ln(c,[(m*210,60),(m*400,60),(m*400,330)],32,col)
        rr(c,min(m*70,m*250),-110,180,220,34);c.set_source(lin(0,-110,0,110,(0,*hx('e4e4e8')),(.5,*hx('a2a2aa')),(1,*hx('55555c'))));c.fill_preserve();c.set_line_width(9);c.set_source_rgba(*hx(BK));c.stroke()
        c.rectangle(min(m*120,m*160),-106,40,212);F(c,col)
        for q in(-78,78): c.new_path();c.arc(m*225,q,9,0,7);F(c,BK)
    rr(c,-84,-58,168,116,14);c.set_source(lin(0,-58,0,58,(0,*hx('85858d')),(1,*hx('3a3a40'))));c.fill_preserve();c.set_line_width(9);c.set_source_rgba(*hx(BK));c.stroke()
    c.save();rr(c,-62,-40,124,80,8);c.clip();c.rectangle(-62,-40,124,80);F(c,BK)
    for q in range(6): yy=((q*26+(t*260 if run>.5 else 0))%156)-60;c.rectangle(-62,yy,124,11);F(c,G3)
    c.restore();c.restore()
def gauge(c,x,y,r,v,col,name,a=1):
    c.new_path();c.arc(x,y,r+12,0,7);F(c,BK,a);c.arc(x,y,r,0,7);F(c,PAP,a);q0,q1=math.pi*.8,math.pi*2.2
    c.new_path();c.arc(x,y,r*.78,q0,q1);c.set_line_width(r*.16);c.set_line_cap(0);c.set_source_rgba(*hx('cfc7b4',a));c.stroke()
    if v>.01: c.arc(x,y,r*.78,q0,q0+(q1-q0)*v);c.set_source_rgba(*hx(col,a));c.stroke()
    z=q0+(q1-q0)*v;ln(c,[(x,y),(x+r*.66*math.cos(z),y+r*.66*math.sin(z))],r*.08,BK,a);c.new_path();c.arc(x,y,r*.1,0,7);F(c,BK,a);txt(c,name,x,y+r*.62,r*.26,hx(BK,a))
BARK=(.25,.95,1.65,2.9,3.6)
def s0(c,t):
    c.set_source_rgba(*hx(BK));c.paint()
    b=min([t-x for x in BARK if t>=x] or [9]);sh=10*math.exp(-b*7)*math.sin(t*60)
    c.save();c.translate(0,sh)
    c.set_source(lin(0,430,0,840,(0,*hx('5c5c64')),(1,*hx('8d8d95'))));c.rectangle(0,430,W,420);c.fill();c.rectangle(0,430,W,46);F(c,'3f3f46')
    for q in range(5):   # cabin
        x=40+q*220;box(c,x+20,505,92,124,42,'1b1b22');box(c,x+30,515,72,104,34,'c9c9d2')
    hop=18*math.exp(-b*6)*abs(math.sin(b*14))
    for q in range(5):
        x=30+q*220;box(c,x,640,40,190,16,G1);box(c,x,770,140,60,18,G1);y=690-hop*(1 if q%2 else .6)
        box(c,x+44,y+40,72,94,26,('d9d9de','a5a5ad','e9e9ee','8c8c94','c4c4cb')[q]);c.new_path();c.arc(x+84,y,42,0,7);F(c,('e6e6ea','9a9aa2','cfcfd5','6f6f77','dcdce1')[q]);c.arc(x+84,y-8,43,math.pi*1.0,math.pi*1.95);F(c,'26262b')
        for e in(0,24): c.new_path();c.arc(x+88+e*.9,y+2,5,0,7);F(c,BK)
        c.new_path();c.arc(x+100,y+21,6+4*math.exp(-b*3),0,7);F(c,BK)
    c.restore()
    c.rectangle(0,846,W,34);F(c,'d9d9de');c.rectangle(0,880,W,14);F(c,G1)
    c.set_source(lin(0,894,0,1310,(0,*hx('15151a')),(1,*hx('232329'))));c.rectangle(0,894,W,416);c.fill()   # cargo hold
    for q in range(7): c.rectangle(q*175-20,894,12,416);F(c,'2c2c33')
    fx=560+70*math.sin(t*1.1);cone(c,60,1290,fx,1085,210,.5);spot(c,fx,1085,235,.95)
    m=math.exp(-b*5);dog(c,fx-120,1290,1.28,BK,1,m,eye=None)
    c.rectangle(0,1290,W,30);F(c,G2);case_(c,20,1180,150,112,'4a4a52');case_(c,905,1150,150,142,'4a4a52');case_(c,880,1052,120,78,'5d5d66');c.rectangle(0,1320,W,600);F(c,BK)
    for j,x in enumerate(BARK): woof(c,(880,890,875,890,880)[j],(965,975,960,975,965)[j],.86,t-x,(-.1,.1,.08,-.08,-.1)[j])
    grain(c,t);head(c,'This plane is BARKING?!',"What's down there?",1)
def s1(c,t):
    k=t-A[1];m=ez((k-1.95)/.35);c.set_source_rgba(*hx('17171b'));c.paint()
    if m<1:   # wanted poster
        c.save();c.translate(540,800);c.rotate(-.03);c.rectangle(-330,-390,680,830);F(c,'000000',.5);c.rectangle(-340,-400,680,830);F(c,PAP);c.set_line_width(8);c.rectangle(-310,-370,620,770);c.set_source_rgba(*hx(BK));c.stroke()
        txt(c,'SUSPECT #1',0,-270,84,hx(BK));c.rectangle(-260,-220,520,430);F(c,G3);dog(c,-10,190,1.3,BK,1,.3+.3*math.sin(t*8),eye=PAP);txt(c,'DOG IN THE HOLD',0,310,54,hx(BK));c.restore()
        stamp(c,'NOT A DOG',540,830,118,(k-.55)/.18);vign(c,.6)
    if m>0:
        c.push_group();c.set_source_rgba(*hx('17171b'));c.paint()
        for q in range(7): c.rectangle(q*175-20,0,12,1400);F(c,'24242a')
        cone(c,540,1420,540,800,470,.35);spot(c,540,800,560,.9);machine(c,540,800,1.12,1 if k>2.9 else 0,t)
        label(c,'THE REAL CULPRIT',540,330,76,(k-2.3)/.2,RED,'ffffff');label(c,'POWER TRANSFER UNIT',540,1110,66,(k-3.4)/.2);label(c,'aka the PTU',540,1215,52,(k-3.9)/.2,BK,PAP,.02)
        vign(c,.8);c.pop_group_to_source();c.paint_with_alpha(m)
    grain(c,t)
def cork(c,a='5b5b62',b='46464d'):
    c.set_source(lin(0,0,W,H,(0,*hx(a)),(1,*hx(b))));c.paint();r=random.Random(8)
    for q in range(500): c.new_path();c.arc(r.uniform(0,W),r.uniform(0,H),r.uniform(2,6),0,7);c.set_source_rgba(0,0,0,.14);c.fill()
def photo(c,x,y,w,h,rot,k,name,draw):
    k=ez(k)
    if k<=0:return
    c.save();c.translate(x,y-60*(1-k));c.rotate(rot);c.push_group();c.rectangle(-w/2+10,-h/2+12,w,h);F(c,'000000',.4);c.rectangle(-w/2,-h/2,w,h);F(c,PAP)
    c.save();c.rectangle(-w/2+20,-h/2+20,w-40,h-100);c.clip();c.rectangle(-w/2,-h/2,w,h);F(c,'cfcfd5');draw(c);c.restore();txt(c,name,0,h/2-24,50,hx(BK));c.new_path();c.arc(0,-h/2+6,16,0,7);F(c,RED);c.pop_group_to_source();c.paint_with_alpha(k);c.restore()
def s2(c,t):
    k=t-A[2];cork(c);T0=(2.65,3.75,4.35)
    def gear(c):
        u=ez((k-2.9)/.9);c.rectangle(-300,-160,700,90);F(c,G2);c.rectangle(-300,-76,700,8);F(c,BK);c.rectangle(-70,-76,210,10);F(c,BK)
        c.save();c.translate(100,-70);c.rotate(-1.45*(1-u));ln(c,[(0,0),(0,120)],24,BK);ln(c,[(0,0),(0,120)],12,'e9e9ee');c.new_path();c.arc(0,135,44,0,7);F(c,BK);c.arc(0,135,18,0,7);F(c,G3);c.restore()
        e=(100+80*math.sin(-1.45*(1-u))*-1,-70+80*math.cos(1.45*(1-u)));ln(c,[(-90,-68),e],22,BK);ln(c,[(-90,-68),((e[0]-90)/2,(e[1]-68)/2)],14,GR)
    def brake(c):
        u=.5+.5*math.sin((k-3.7)*5) if k>3.7 else 0;c.new_path();c.arc(0,-25,112,0,7);F(c,BK);c.arc(0,-25,80,0,7);F(c,G3);c.save();c.translate(0,-25);c.rotate(t*2.5*(1-.6*u))
        for q in range(8): c.rotate(math.pi/4);c.new_path();c.arc(50,0,10,0,7);F(c,G1)
        c.restore()
        for m in(-1,1): box(c,m*(128-18*u)-22,-72,44,94,10,GR);ln(c,[(m*(150-18*u),-25),(m*230,-25)],16,GR)
    def flap(c):
        u=ez((k-4.5)/.7);P(c,[(-330,-20),(-320,-80,-120,-90,60,-50),(70,-20),(60,0),(-300,10)]);F(c,G2);c.save();c.translate(70+30*u,-34+26*u);c.rotate(.62*u);P(c,[(-6,-20),(60,-18,130,4,170,16),(60,26),(-6,20)]);F(c,'f4f4f7');c.restore()
        ln(c,[(-80,-10),(74+34*u,0+34*u)],18,BK);ln(c,[(-80,-10),(0+10*u,-4+8*u)],11,GR)
    pts=[(540,470),(300,690),(780,790),(330,1115)]
    ln(c,[(290,545),(790,640)],9,RED,ez((k-3.6)/.2));ln(c,[(790,640),(330,965)],9,RED,ez((k-4.2)/.2))
    photo(c,290,720,440,370,-.05,(k-T0[0])/.25,'LANDING GEAR',gear);photo(c,785,815,440,370,.05,(k-T0[1])/.25,'BRAKES',brake);photo(c,330,1125,500,330,.02,(k-T0[2])/.25,'FLAPS',flap)
    label(c,'HIGH-PRESSURE FLUID',540,330,76,(k-.5)/.2)
    f=1-ez((k-2.45)/.25)   # a pipe packed with moving fluid until the photos arrive
    if f>0:
        c.push_group();c.rectangle(-20,700,1120,260);F(c,BK);c.rectangle(-20,725,1120,210);F(c,G3);c.rectangle(-20,750,1120,160);F(c,'23a552')
        r=random.Random(2)
        for q in range(46): x=(r.random()*1300+t*900)%1300-100;y=r.uniform(768,892);ln(c,[(x,y),(x+r.uniform(30,90),y)],9,'c9ffd8',.9)
        for q in(170,860): box(c,q,680,80,300,14,G1)
        for q in(0,1): arr(c,330+q*240+20*math.sin(t*5),1060,180,0,PAP,1,22)
        c.pop_group_to_source();c.paint_with_alpha(f)
    vign(c,.55);grain(c,t)
def topv(c,x,y,s,g=0,yv=0,eL=1,eR=1,t=0,body='d5d5da'):   # airliner from above, nose up, two hydraulic lines
    c.save();c.translate(x,y);c.scale(s,s)
    for m in(-1,1):
        box(c,m*104-19,-74,38,84,16,G2);c.new_path();c.rectangle(m*104-19,-74,38,12);F(c,BK);P(c,[(m*22,-60),(m*300,98),(m*308,128),(m*296,128),(m*100,62),(m*22,66)]);F(c,G3 if m<0 else 'a3a3aa');P(c,[(m*12,232),(m*100,284),(m*102,306),(m*12,290)]);F(c,G3 if m<0 else 'a3a3aa')
    P(c,[(0,-320),(22,-314,32,-270,32,-220),(32,190),(28,260,12,310,0,322),(-12,310,-28,260,-32,190),(-32,-220),(-32,-270,-22,-314,0,-320)]);F(c,body);P(c,[(-16,-276),(0,-288),(16,-276),(14,-262),(-14,-262)]);F(c,BK);P(c,[(-4,210),(4,210),(6,320),(-6,320)]);F(c,G1)
    for m,col,v in((-1,GR,g),(1,YE,yv)):
        if v>0:
            L=[[(m*104,-20),(m*60,20),(m*14,20),(m*14,-200)],[(m*14,20),(m*14,262),(m*70,284)],[(m*60,20),(m*190,84)]]
            for w,a in((26,.25),(11,1)):
                for l in L: ln(c,l,w,col,a*v)
            c.new_path();c.arc(m*104,-20,15,0,7);F(c,col,v)
    c.restore()
def s3(c,t):
    k=t-A[3];c.set_source(lin(0,0,0,H,(0,*hx('2b2b31')),(1,*hx('121215'))));c.paint();c.set_line_width(2)
    for q in range(0,1100,90): c.move_to(q,0);c.line_to(q,H)
    for q in range(0,1950,90): c.move_to(0,q);c.line_to(W,q)
    c.set_source_rgba(1,1,1,.06);c.stroke();g=ez((k-1.95)/.3);y=ez((k-2.65)/.3);topv(c,540,810,1.32,g,y,t=t)
    label(c,'2 HYDRAULIC SYSTEMS',540,330,76,(k-.2)/.2);label(c,'GREEN',190,690,70,(k-1.95)/.2,GR,BK,-.05);label(c,'YELLOW',885,690,70,(k-2.65)/.2,YE,BK,.05);txt(c,'simplified: a third system is not shown',540,1290,36,(1,1,1,.75*ez((k-.6)/.3)));vign(c,.5);grain(c,t)
def s4(c,t):
    k=t-A[4];c.set_source_rgba(*hx('2a2a2f'));c.paint();c.rectangle(250,0,580,H);F(c,'3d3d44')
    for q in range(12): c.rectangle(534,(q*190+t*150)%2280-190,12,110);F(c,'d8d8dc',.9)
    for q in range(12):
        for m in(0,1): y=(q*190+t*150)%2280-190;spot(c,(225,855)[m],y,34,.55)
    off=ez((k-2.3)/.5);low=.88-.68*ez((k-3.4)/1.6)
    topv(c,540,800,1.0,1,1-.75*ez((k-3.4)/1.6),t=t)
    for m in(-1,1):   # engine fans
        a=1 if m<0 else 1-off;x,y=540+m*104,738
        for j in range(3):
            u=(t*1.6+j/3)%1;ln(c,[(x-10+j*10,y+90+u*70),(x-10+j*10,y+120+u*70)],6,'ffffff',a*(1-u)*.8)
    label(c,'ON',345,655,56,(k-1.9)/.2,PAP,BK,-.04);label(c,'OFF',735,655,56,(k-2.3)/.2,RED,'ffffff',.04)
    label(c,'TAXI ON 1 ENGINE = LESS FUEL',540,330,58,(k-.5)/.2)
    gauge(c,180,1165,112,.88+.01*math.sin(t*9),GR,'GREEN',ez((k-3.0)/.2));gauge(c,900,1165,112,low,YE,'YELLOW',ez((k-3.0)/.2));label(c,'LOW!',900,1015,54,(k-4.7)/.2,RED,'ffffff',.05);vign(c,.45);grain(c,t)
def s5(c,t):
    k=t-A[5];c.set_source(lin(0,0,0,H,(0,*hx('2b2b31')),(1,*hx('141417'))));c.paint();spot(c,540,790,620,.28);run=1 if k>.55 else 0
    machine(c,540,800,1.1,run,t)
    if run:
        for j in range(3):
            u=(t*1.5+j/3)%1;arr(c,300+u*330,800,130,0,RED,math.sin(math.pi*u),24)
    v=.2+.66*ez((k-1.2)/2.0);gauge(c,175,590,125,.88-.05*ez((k-.7)/.5)+.012*math.sin(t*20)*run,GR,'GREEN');gauge(c,905,590,125,v,YE,'YELLOW')
    label(c,'STRONG SIDE HELPS WEAK SIDE',540,330,60,(k-1.1)/.2);label(c,'PRESSURE MOVES. THE FLUID NEVER MIXES.',540,1230,42,(k-1.9)/.2);woof(c,540,560,.72,k-.55,-.06,.6);vign(c,.5);grain(c,t)
ON=((-.3,.85),(2.45,3.12),(3.47,3.75),(3.97,4.23),(4.42,4.7));
def sim():
    v,o=.3,[]
    for i in range(700):
        x=i*.01-.5;on_=any(a<=x<b for a,b in ON);v+=.01*(.58 if on_ and x<3.2 else 1.15 if on_ else -.30 if x<3.2 else -.95);v=min(.97,max(.15,v));o.append((x,v,on_))
    return o
SIM=sim()
def s6(c,t):   # lie-detector style strip chart
    k=t-A[6];c.set_source_rgba(*hx('222227'));c.paint();i=min(len(SIM)-1,max(0,int((k+.5)*100)));x_,v,on_=SIM[i]
    box(c,40,640,1000,620,30,'4a4a52');c.save();c.rectangle(70,670,940,560);c.clip();c.rectangle(70,670,940,560);F(c,PAP);off=(k*210)%70
    for q in range(16): ln(c,[(70+q*70-off,670),(70+q*70-off,1230)],2,'c9bfa6')
    for q in range(9): ln(c,[(70,670+q*70),(1010,670+q*70)],2,'c9bfa6')
    Y=lambda v:1210-500*v;pen=800;txt(c,'PRESSURE',100,1215,40,hx(G2),0)
    for j in range(0,i): 
        X=pen-(x_-SIM[j][0])*210
        if SIM[j][2] and X>40: c.rectangle(X,670,2.6,560);F(c,YE,.55)
    pts=[(pen-(x_-a)*210,Y(b)) for a,b,_ in SIM[:i+1]];ln(c,pts,13,BK) if len(pts)>1 else None
    c.restore();ln(c,[(pen,Y(v)),(1035,Y(v)-90)],12,RED);c.new_path();c.arc(pen,Y(v),17,0,7);F(c,RED)
    for s,x,w,a,col in(('RUNNING',320,420,on_,YE),('STOPPED',765,420,not on_,PAP)): box(c,x-w/2,500,w,110,20,col if a else '34343a');txt(c,s,x,577,60,hx(BK if a else G2))
    label(c,'PUMP ON. PUMP OFF. REPEAT.',540,330,62,k/.2)
    for j,(a,x,y,r) in enumerate(((3.47,300,800,-.1),(3.97,560,960,.07),(4.42,330,1090,-.05))): woof(c,x,y,.95,k-a,r,2)
    grain(c,t)
def s7(c,t):
    k=t-A[7];cork(c,'8b8b93','5f5f67');c.save();c.translate(540,800);c.rotate(.02);c.rectangle(-430,-400,880,860);F(c,'000000',.4);P(c,[(-440,-400),(-440,-460),(-120,-460),(-80,-400)]);F(c,'c9b68c');c.rectangle(-440,-410,880,860);F(c,'dccb9f');c.rectangle(-400,-370,800,780);F(c,PAP)
    txt(c,'CASE FILE: THE BARKING AIRBUS',0,-305,44,hx(BK));c.restore();h=ez((k-1.7)/.3)
    c.save();c.translate(540,815);c.rotate(.02);topv(c,0,10,.95,h,h,t=t,body='c9c9cf')
    if h>0:
        for q in range(3): u=(t*.8+q/3)%1;arr(c,-120+u*150,-170,90,0,RED,h*math.sin(math.pi*u),15)
    c.restore();label(c,'GREEN',235,715,48,(k-1.9)/.2,GR,BK,-.05);label(c,'YELLOW',850,715,48,(k-2.1)/.2,YE,BK,.06)
    stamp(c,'TOTALLY NORMAL',540,1130,92,(k-.75)/.18,'1c8f45',-.07);label(c,'CASE CLOSED',540,300,92,(k-.15)/.2,BK,PAP,0);vign(c,.5);grain(c,t)
def scene(c,t,i): [s0,s1,s2,s3,s4,s5,s6,s7][i](c,t);c.new_path()
GROUP=list(range(8))
