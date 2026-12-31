from kit import *
# ================= PLANE FOOD: a night-time wall of neon signs. Glass tubes glow, dim and power up as flavors fade or grow.
PNK,CYN,YEL,GRN,ORG,RED,VIO,ICE,DUL='ff4f9a','35ecff','ffd84a','62ff9b','ff9440','ff4141','a98bff','eaf6ff','5a5f86'
def mixc(a,b,u): a,b=hx(a),hx(b);u=cl(u);return ''.join('%02x'%int(round(255*(a[i]+(b[i]-a[i])*u))) for i in range(3))
_w={}
def wall(c,base,mort,bw=150,bh=62,tile=0):
    k=(base,mort,bw,bh,tile)
    if k not in _w:
        s=C.ImageSurface(C.FORMAT_ARGB32,W,H);d=C.Context(s);d.set_source_rgba(*hx(mort));d.paint();r=random.Random(3);b=hx(base)
        for j in range(H//bh+1):
            for i in range(-1,W//bw+2):
                q=.78+.40*r.random();rr(d,i*bw+(0 if tile else (j%2)*bw/2)+3,j*bh+3,bw-6,bh-6,6);d.set_source_rgb(*[min(1,v*q) for v in b[:3]]);d.fill()
                if tile: rr(d,i*bw+12,j*bh+10,bw-24,bh*.22,8);d.set_source_rgba(1,1,1,.05);d.fill()
        g=C.RadialGradient(540,800,300,540,900,1250);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,0,0,.03,.82);d.set_source(g);d.paint();_w[k]=s
    c.set_source_surface(_w[k]);c.paint()
def halo(c,x,y,r,col,a):
    if a<=0:return
    g=C.RadialGradient(x,y,0,x,y,r);R_,G_,B_=hx(col)[:3]
    for p,k in((0,.55),(.3,.30),(.65,.09),(1,0)): g.add_color_stop_rgba(p,R_,G_,B_,k*a)
    c.new_path();c.set_source(g);c.arc(x,y,r,0,7);c.fill()
def tube(c,f,col,l=1,w=11,fill=0):   # l: brightness 0..1.3; f builds the path
    l=max(0,l);c.set_line_join(1);c.set_line_cap(1)
    if fill: c.new_path();f();c.set_source_rgba(*hx(col,fill*l));c.fill()
    c.save();c.translate(7,10);c.new_path();f();c.restore();c.set_line_width(w);c.set_source_rgba(0,0,0,.45);c.stroke()
    for k,a in((6.5,.05),(4.2,.09),(2.6,.17)): c.new_path();f();c.set_line_width(w*k);c.set_source_rgba(*hx(col,a*l));c.stroke()
    c.new_path();f();c.set_line_width(w);c.set_source_rgba(*hx(mixc('3b3f5c',col,l)));c.stroke()
    c.new_path();f();c.set_line_width(w*.42);c.set_source_rgba(*hx(mixc('4a4f70',mixc(col,'ffffff',.78),l)));c.stroke();c.new_path()
def poly(c,P,closed=False):
    def f():
        c.move_to(*P[0])
        for p in P[1:]: (c.curve_to if len(p)==6 else c.line_to)(*p)
        if closed: c.close_path()
    return f
def cir(c,x,y,r,a0=0,a1=2*math.pi): return lambda:(c.new_sub_path(),c.arc(x,y,r,a0,a1))
def box(c,x,y,w,h,r): return lambda:rr(c,x,y,w,h,r)
def sign(c,s,x,y,sz,col,l=1,maxw=960):   # lit lettering
    if l<=0:return
    c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(sz);w=c.text_extents(s)[4];q=min(1,maxw/w)
    c.save();c.translate(x,y);c.scale(q,q);c.new_path();c.move_to(-w/2,0);c.text_path(s);c.set_line_join(1)
    c.set_line_width(26);c.set_source_rgba(.03,.02,.09,.80*min(1,l));c.stroke_preserve()
    for k,a in((40,.07),(22,.13),(10,.3)): c.set_line_width(k);c.set_source_rgba(*hx(col,a*l));c.stroke_preserve()
    c.set_source_rgba(*hx(mixc(col,'ffffff',.72),min(1,l)));c.fill_preserve();c.set_line_width(2.5);c.set_source_rgba(*hx(col,min(1,l)));c.stroke();c.restore()
def at(c,x,y,s=1,r=0): c.save();c.translate(x,y);c.rotate(r);c.scale(s,s)
def hum(t,q=0): return 1+.04*math.sin(t*9+q)
def jet(c,x,y,s,l,col=CYN,t=0):
    at(c,x,y,s);tube(c,poly(c,[(-300,-20),(-262,-26,-240,-28,-200,-28),(210,-28),(268,-28,300,-8,306,6),(296,26,240,34,200,34),(-190,34),(-250,30,-290,8,-300,-20)],1),col,l,10,.10)
    tube(c,poly(c,[(-292,-22),(-334,-118),(-286,-118),(-218,-28)]),PNK,l,10);tube(c,poly(c,[(60,10),(-70,112),(-116,112),(-52,10)]),PNK,l,10)
    for q in range(8): tube(c,cir(c,-150+q*44,0,5),YEL,l,6)
    c.restore()
def steam(c,x,y,t,col,l,h=150,q=0):
    P=[(x+22*math.sin(i*.75-t*3+q),y-i*h/9) for i in range(10)];tube(c,poly(c,P),col,l,8)
def drum(c,l,g):   # drumstick, peas, potato on a plate; g = greyness
    m=lambda col:mixc(col,DUL,g)
    tube(c,lambda:(c.save(),c.scale(1,.42),c.new_sub_path(),c.arc(0,0,400,0,7),c.restore()),m(ICE),l,13,.08)
    tube(c,lambda:(c.save(),c.scale(1,.40),c.new_sub_path(),c.arc(0,0,300,0,7),c.restore()),m(CYN),l,8)
    tube(c,poly(c,[(-190,-10),(-200,-130,-90,-215,10,-190),(100,-165,120,-60,60,-20),(10,20,-120,40,-190,-10)],1),m(ORG),l,14,.30)
    tube(c,poly(c,[(92,-110),(176,-160),(172,-196,214,-206,224,-178),(258,-176,254,-134,222,-136),(196,-112),(106,-62)]),m(YEL),l,12)
    tube(c,poly(c,[(-120,-60),(-110,-120,-60,-150,-20,-145)]),m(RED),l,9)
    for q,(x,y) in enumerate(((120,10),(168,-14),(216,8),(144,48),(194,44),(240,42),(98,56))): tube(c,cir(c,x,y,19),m(GRN),l,9,.35)
def s0(c,t):
    down=ez((t-.55)/.45);up=ez((t-2.75)/.4);g=down*(1-up);l=(1-.42*g)*hum(t)
    wall(c,'2b1a4d','130b29');halo(c,540,900,640,mixc(ORG,'39406b',g),.85*(1-.5*g))
    jet(c,540+16*math.sin(t*1.3),555+8*math.sin(t*2),.88,(1-.65*up)*hum(t,2))
    at(c,540,1010,1.02);drum(c,l,g)
    for q in(-1,0,1): steam(c,q*85-50,-235,t,mixc(PNK,DUL,g),l*(1-.7*g),72,q*2)
    c.restore()
    head(c,'Why does plane food','TASTE SO BLAND?',1)
    if up<=0: sign(c,'IN THE AIR',540,1282,70,CYN,ez((t-.8)/.2))
    else: sign(c,'ON THE GROUND',540,1282,70,YEL,up)
def seat(c,l):
    tube(c,poly(c,[(-70,-190),(-96,-190,-100,-160,-92,-130),(-70,10),(60,10),(78,10,84,40,60,42),(-70,42),(-104,40,-110,10,-116,-20)]),VIO,l,12)
    tube(c,cir(c,-18,-150,36),ICE,l,11,.12);tube(c,poly(c,[(-24,-108),(-34,-4),(56,-4),(66,74)]),YEL,l,12);tube(c,poly(c,[(-26,-80),(20,-40),(62,-52)]),YEL,l,11);tube(c,lambda:(c.new_sub_path(),c.arc(-12,-144,20,.5,1.6)),PNK,l,6)
def s1(c,t):
    k=t-A[1];wall(c,'122c4a','071427',120,120,1);u=ez((k-.9)/2.2);py=1190-520*u
    halo(c,540,760,560,CYN,.5);r=random.Random(4)
    for q in range(16): tube(c,cir(c,r.uniform(70,1010),r.uniform(480,800),3),ICE,.5+.3*math.sin(t*2+q),5)
    tube(c,poly(c,[(40,1250),(210,1010),(270,1060),(520,700),(560,740),(610,690),(800,1000),(860,950),(1040,1250)]),CYN,hum(t),14)
    tube(c,poly(c,[(404,872),(470,900),(520,850),(585,905),(640,850),(706,850)]),ICE,1,11)
    a=ez((k-.5)/.35);at(c,556,655,.82);seat(c,a*hum(t,1));c.restore()
    sign(c,'YOUR CABIN FEELS LIKE',540,318,66,PNK,ez(k/.2))
    sign(c,f'{int(round(8000*u,-2)):,} FT' if u<1 else 'UP TO 8,000 FT',540,425,92,YEL,ez((k-.8)/.2))
    # altitude scale
    tube(c,poly(c,[(120,1190),(120,670)]),DUL,.8,9)
    for q in range(5): tube(c,poly(c,[(104,1190-130*q),(140,1190-130*q)]),ICE,.7,7)
    if u>0: tube(c,poly(c,[(120,1190),(120,py)]),YEL,1,13);tube(c,poly(c,[(160,py),(198,py-22),(198,py+22)],1),YEL,1,9,.6)
    d=ez((k-4.75)/.3)
    if d>0:
        rr(c,250,985,580,270,50);c.set_source_rgba(.03,.05,.13,.94*d);c.fill();lev=1-.85*ez((k-4.85)/.6);D=poly(c,[(370,1020),(400,1078,440,1110,440,1155),(440,1200,410,1228,370,1228),(330,1228,300,1200,300,1155),(300,1110,340,1078,370,1020)],1)
        c.save();c.new_path();D();c.clip();c.rectangle(290,1228-208*lev,160,208*lev);c.set_source_rgba(*hx('35a8ff',.85*d));c.fill();c.restore();tube(c,D,CYN,d,11);sign(c,'VERY',635,1110,84,ORG,d,330);sign(c,'DRY AIR',635,1198,84,ORG,d,330)
def bowl(c,l,t):
    tube(c,poly(c,[(-170,0),(-150,110,-90,150,0,150),(90,150,150,110,170,0)]),ORG,l,14,.22);tube(c,poly(c,[(-190,0),(190,0)]),YEL,l,13);tube(c,poly(c,[(-70,172),(70,172)]),ORG,l,12)
def s2(c,t):
    k=t-A[2];wall(c,'3a1230','180614');d=ez((k-.9)/.6);l=1-.62*d;halo(c,360,760,560,PNK,.8*l)
    # face in profile, facing right
    F_=poly(c,[(200,1230),(196,1090),(110,1000,80,860,110,730),(150,580,300,520,440,560),(520,586,556,640,552,700),(552,720,566,735,576,752),(640,835),(660,868,640,896,592,892),(572,892),(566,912,600,926,596,948),(592,964,570,966,566,972),(592,986,592,1012,562,1026),(556,1070,540,1112,460,1110),(420,1108),(424,1230)])
    tube(c,F_,ICE,.95*hum(t),15,.07);tube(c,poly(c,[(432,700),(452,680,490,680,506,704)]),ICE,.9,10);tube(c,poly(c,[(420,650),(450,626,490,628,512,646)]),VIO,.9,11)
    nose=poly(c,[(552,725),(566,750),(640,838),(660,868,640,896,592,892),(560,890,540,876,548,852)]);tube(c,nose,mixc(RED,DUL,d*.8),l*hum(t,1)+.1,18,.35)
    tube(c,poly(c,[(536,800),(470,770,420,770,360,790)]),mixc(RED,DUL,d*.8),l,8)
    at(c,850,1085,.95);bowl(c,1,t);c.restore()
    for q in range(5):   # aroma drifting from bowl to nose; it fades out once the air is dry
        P=[];n=16;s=.62-(.0 if d<.01 else .0)
        for i in range(n+1):
            v=i/n;e=v*v*(3-2*v);P.append((850+34*(q-2)*(1-v)+(668-850)*e+12*math.sin(v*8-t*4),1062-(178-9*(q-2))*v-(95+16*(2-q))*math.sin(v*math.pi)*v**.5))
        m=max(2,int((n+1)*(1-.62*d)));tube(c,poly(c,P[:m]),mixc((YEL,ORG,PNK,YEL,ORG)[q],DUL,d*.4),1-.35*d,8)
    if k<2.05: sign(c,'THIN, DRY AIR',540,330,82,CYN,ez(k/.2));sign(c,'DULLS YOUR NOSE',540,440,82,PNK,ez((k-.9)/.2))
    else: sign(c,'SMELL = A BIG PART',540,330,82,YEL,ez((k-2.05)/.2));sign(c,'OF FLAVOR',540,440,82,YEL,ez((k-2.05)/.2))
def shaker(c,l):
    tube(c,poly(c,[(-62,120),(-46,-60),(46,-60),(62,120)],1),ICE,l,12,.16);tube(c,poly(c,[(-50,-66),(-48,-130,48,-130,50,-66)],1),CYN,l,12,.25)
    for x in(-20,0,20): tube(c,cir(c,x,-98,3),ICE,l,6)
def sugar(c,l):
    for x,y in((-58,62),(58,62),(0,-46)): tube(c,box(c,x-50,y-46,100,92,12),PNK,l,12,.20);tube(c,poly(c,[(x-24,y-20),(x-2,y-20)]),ICE,l,7)
def s3(c,t):
    k=t-A[3];wall(c,'0f3a3c','051819',120,120,1);t1,t2=1.75,4.5
    halo(c,290,840,430,CYN,.6);halo(c,790,840,430,PNK,.6)
    sign(c,'LOW-PRESSURE',540,320,84,YEL,ez(k/.2));sign(c,'TEST CABIN',540,425,84,YEL,ez(k/.2))
    for q,(x,col,tt,lo,hi,nm,lb) in enumerate(((290,CYN,t1,.70,.80,'SALT','20-30%'),(790,PNK,t2,.80,.85,'SUGAR','15-20%'))):
        u=ez((k-tt-.2)/.9);y0,y1=1080,560;h=y0-y1;v=1-(1-(lo+hi)/2)*u;x0=x-20
        at(c,x-150,955,.92);(shaker if q==0 else sugar)(c,1-.45*u);c.restore()
        tube(c,box(c,x0,y1,170,h,30),ICE,.8,9)
        n=20
        for i in range(n):   # stacked glass bars; the uncertain range glows half-bright
            z=(i+.5)/n;yy=y0-14-(h-28)*z;full=1-(1-lo)*u;top=1-(1-hi)*u;on_=1 if z<full else .42 if z<top else .06
            rr(c,x0+20,yy-9,130,17,7);c.set_source_rgba(*hx(col if on_>.05 else DUL,on_ if on_>.06 else .18));c.fill()
        sign(c,nm,x-5,1172,80,col,1,400);sign(c,'weaker: '+lb,x-5,1255,58,YEL,ez((k-tt-.5)/.25),440)
def cup(c,l):
    tube(c,poly(c,[(-84,20),(-60,130),(60,130),(84,20)],1),VIO,l,11,.2)
    for x in(-36,0,36): tube(c,poly(c,[(x*1.1,30),(x*.8,122)]),VIO,l,6)
    tube(c,poly(c,[(-96,14),(-120,-40,-60,-60,-56,-60),(-60,-110,60,-110,56,-60),(60,-60,120,-40,96,14)],1),PNK,l,12,.25);tube(c,cir(c,0,-118,18),RED,l,10,.5)
def shroom(c,l):
    tube(c,poly(c,[(-150,10),(-150,-100,-70,-140,0,-140),(70,-140,150,-100,150,10),(60,34,-60,34,-150,10)],1),ORG,l,13,.32);tube(c,poly(c,[(-46,32),(-40,130),(-20,150,20,150,40,130),(46,32)]),ICE,l,12,.12)
    for x,y,r in((-70,-50,20),(6,-84,24),(76,-42,17)): tube(c,cir(c,x,y,r),YEL,l,8,.3)
def s4(c,t):
    k=t-A[4];wall(c,'33203f','150b1c');lo=ez((k-3.35)/.6);up=ez((k-5.2)/.6);halo(c,540,610,430,CYN,.6);halo(c,800,1010,430,ORG,.25+.8*up);halo(c,270,1010,360,PNK,.6*(1-.75*lo))
    at(c,540,620,1)
    for q in range(4):
        z=(k*.7+q/4)%1;r=190+300*z
        for s in(0,math.pi): tube(c,cir(c,0,0,r,s-.42,s+.42),GRN,(1-z)*.95,10)
    tube(c,cir(c,0,0,168),CYN,1,16,.10);tube(c,cir(c,0,0,140),VIO,.9,7)
    for q in range(12):
        a=q*math.pi/6+t*3.2;tube(c,poly(c,[(34*math.cos(a),34*math.sin(a)),(100*math.cos(a+.16),100*math.sin(a+.16),120*math.cos(a+.3),120*math.sin(a+.3),130*math.cos(a+.42),130*math.sin(a+.42))]),CYN,.75,6)
    tube(c,cir(c,0,0,30),YEL,1,10,.5);c.restore()
    sign(c,'NOISE MATTERS TOO' if k<1.45 else 'CORNELL STUDY',540,350,84,GRN if k<1.45 else YEL,ez(k/.2) if k<1.45 else ez((k-1.45)/.2))
    j=2*math.sin(t*40);at(c,270+j,1010,1.0-.12*lo);cup(c,(1-.72*lo)*1);c.restore();z=1+.16*up;at(c,815,1000-20*up,z);shroom(c,.55+.6*up);c.restore()
    sign(c,'SWEET',270,1262,78,mixc(PNK,DUL,lo*.8),1-.25*lo,360);sign(c,'UMAMI',810,1262,78+12*up,ORG,.75+.4*up,400)
    if lo>0: arr(c,440,950,0,130,'8f95c4',lo,24)
    if up>0: arr(c,568,1100,0,-140,YEL,up,28)
def s5(c,t):
    k=t-A[5];wall(c,'4a1420','1d060b');v=ez((k-.3)/1.3);w=ez((k-3.0)/1.5);halo(c,290,840,460,RED,.8);halo(c,790,840,460,YEL,.25+.55*w)
    sl=5*math.sin(t*4)
    def liquid(P,y0,y1,u,col):
        c.save();c.new_path();P();c.clip();y=y1-(y1-y0)*u;c.move_to(0,y+sl);c.curve_to(W*.3,y-14-sl,W*.7,y+14+sl,W,y-sl);c.line_to(W,y1+20);c.line_to(0,y1+20);c.close_path();c.set_source_rgba(*hx(col,.62));c.fill();c.restore()
    G=poly(c,[(130,560),(170,1130),(410,1130),(450,560)],1);liquid(G,650,1130,v,RED);tube(c,G,ICE,1,14,.05)
    tube(c,poly(c,[(400,640),(470,430)]),GRN,1,12);tube(c,poly(c,[(470,430),(440,392),(452,440)]),GRN,.9,9)
    at(c,135,560);tube(c,cir(c,0,0,74),RED,1,12,.35);tube(c,poly(c,[(-30,-66),(0,-46),(8,-92),(20,-46),(50,-56)]),GRN,1,9);c.restore()
    if w>0 or k>2.4:
        a=ez((k-2.6)/.3);M=box(c,630,640,300,490,34);c.push_group();liquid(M,700,1130,w,YEL);tube(c,M,ICE,1,14,.05);tube(c,poly(c,[(932,740),(1030,740,1030,1010,932,1010)]),ICE,1,14)
        for x in(700,780,860): tube(c,poly(c,[(x,790),(x,1070)]),ORG,.55,7)
        f=ez((k-4.1)/.4);tube(c,poly(c,[(622,690),(590,620,660,580,690,614),(710,560,800,560,820,604),(850,570,950,590,940,690)]),ICE,f,13,.4*f);c.pop_group_to_source();c.paint_with_alpha(a)
    r=random.Random(6)
    for q in range(12):
        x=r.uniform(660,900);y=1110-((t*160+r.random()*400)%380)
        if w>.95: tube(c,cir(c,x,y,5),YEL,.9,4)
    if k<2.4: sign(c,'THE SKY-HIGH HIT',540,330,88,YEL,ez(k/.2))
    else: sign(c,'ABOUT AS MUCH AS BEER',540,330,88,YEL,ez((k-3.6)/.2))
    sign(c,'TOMATO JUICE',290,1235,66,RED,ez((k-.8)/.2),440);sign(c,'BEER',790,1235,80,YEL,ez((k-2.7)/.2),440)
    if k>3.6: sign(c,'=',540,900,150,ICE,ez((k-3.7)/.2))
def s6(c,t):
    k=t-A[6];wall(c,'16224f','080c20');z=ez((k-1.95)/.35);halo(c,540,900,620,PNK,.6+.4*z);b=1+.04*z*math.sin(t*8)
    at(c,540,930,1.0*b);c.set_line_join(1)
    L=poly(c,[(-300,-60),(-190,-170,-70,-190,0,-140),(70,-190,190,-170,300,-60),(200,100,110,150,0,150),(-110,150,-200,100,-300,-60)],1);c.new_path();L();c.set_source_rgba(.10,.02,.08,.95);c.fill()
    tube(c,poly(c,[(-238,-62),(-130,-84,-60,-70,0,-64),(60,-70,130,-84,238,-62)]),ICE,1,11);y=70+110*z
    T_=poly(c,[(-120,20),(-140,y+80,-80,y+140,0,y+140),(80,y+140,140,y+80,120,20),(60,-10,-60,-10,-120,20)],1);tube(c,L,RED,hum(t),18);c.new_path();T_();c.set_source_rgba(.16,.03,.10,1);c.fill();tube(c,T_,PNK,1.05,14,.45);tube(c,poly(c,[(0,30),(0,y+70)]),RED,.9,8);c.restore()
    m=ez((k-.7)/.25);n=ez((k-1.3)/.25)
    at(c,230,620,1.25*max(.01,m),-.12+.06*math.sin(t*3));tube(c,poly(c,[(-90,0),(-92,-70,-40,-84,0,-66),(40,-84,92,-70,90,0),(88,64,40,86,0,86),(-40,86,-88,64,-90,0)],1),RED,m*hum(t),13,.4);tube(c,poly(c,[(-44,-86),(0,-60),(4,-112),(14,-60),(52,-84)]),GRN,m,10);tube(c,poly(c,[(-56,-20),(-50,-40),(-34,-48)]),ICE,m,7);c.restore()
    at(c,840,625,.85*max(.01,n),.1+.06*math.sin(t*3+1));shroom(c,n*hum(t));c.restore()
    if k<1.95: sign(c,'NEXT FLIGHT, TRY',540,320,84,YEL,ez(k/.2));sign(c,'TOMATO + MUSHROOM',540,430,84,ORG,ez((k-.7)/.2))
    else: sign(c,'GO FOR UMAMI!',540,390,118,GRN,z)
def scene(c,t,i): [s0,s1,s2,s3,s4,s5,s6][i](c,t);c.new_path()
GROUP=list(range(7))
