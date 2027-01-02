from kit import *
# ================= WHY 35,000 FEET: a cut-paper shadow box. Every shape is a sheet of colored paper with a soft shadow.
NV,BL,SKY,PL,CO,YE,GR,WH='15204a','2f5fc4','7db7f0','cfe6fb','ff5a4e','ffcb3d','3aa76d','fbf7ee'
def at(i,w): s=T[i][2];return A[i]+(T[i][1]-A[i])*s.index(w)/len(s)
rg=np.random.default_rng(11);_n=cv2.GaussianBlur(rg.random((H,W)).astype(np.float32),(0,0),1.1);_n=(_n-_n.mean())/_n.std();_a=np.clip(abs(_n)*9,0,34);_o=np.zeros((H,W,4),np.uint8)
_o[...,3]=_a
for _i in range(3): _o[...,_i]=_a*(_n>0)
GRAIN=surf(_o)
def F(c,h,a=1): c.set_source_rgba(*hx(h,a));c.fill()
def paper(c,fn,col,sh=14,a=1,col2=None):   # fn builds a path; soft stacked shadow, then the sheet
    for q in(1.5,1.0,.55): c.save();c.translate(sh*.55*q,sh*q);c.new_path();fn(c);c.restore();c.set_source_rgba(.02,.03,.12,.15*a);c.fill()
    c.new_path();fn(c);c.set_source_rgba(*hx(col,a));c.fill_preserve();c.set_line_width(2.5);c.set_source_rgba(1,1,1,.28*a);c.stroke()
def poly(pts):
    def f(c):
        c.move_to(*pts[0])
        for p in pts[1:]: (c.curve_to if len(p)==6 else c.line_to)(*p)
        c.close_path()
    return f
def disc(x,y,r): return lambda c:(c.new_sub_path(),c.arc(x,y,r,0,7))
def rbox(x,y,w,h,r): return lambda c:rr(c,x,y,w,h,r)
def puff(x,y,s,sd=0):   # one-piece cloud outline
    L=((-150,0,52),(-88,-46,66),(0,-78,86),(84,-40,64),(146,0,50))
    def f(c):
        for dx,dy,r in L: c.new_sub_path();c.arc(x+dx*s*(1 if sd%2==0 else -1),y+dy*s,r*s,0,7)
        rr(c,x-196*s,y-22*s,392*s,74*s,36*s)
    def g(c): f(c)
    return g
def cloudp(c,x,y,s,col=WH,sh=14,sd=0):
    for q in(1.4,.8): c.save();c.translate(sh*.5*q,sh*q);c.new_path();puff(x,y,s,sd)(c);c.restore();c.set_source_rgba(.02,.03,.12,.15);c.fill()
    c.new_path();puff(x,y,s,sd)(c);F(c,col)
def strip(c,s,x,y,sz,k,bg_=WH,fg=NV,rot=-.02):   # paper label
    if k<=0:return
    k=ez(k);c.save();c.translate(x,y-60*(1-k));c.rotate(rot);c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(sz);w=c.text_extents(s)[4];q=min(1,930/w);c.scale(q,q)
    paper(c,rbox(-w/2-34,-sz*.95,w+68,sz*1.42,10),bg_,12,k);txt(c,s,0,sz*.1,sz,hx(fg,k));c.restore()
def jet(c,x,y,s,rot=0,sh=14):   # side view facing right, glued from separate pieces
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    paper(c,poly([(-236,-20),(-300,-158),(-244,-158),(-140,-34)]),CO,sh*.7);paper(c,poly([(50,-26),(-30,-100),(-76,-100),(-44,-26)]),'b9c6de',sh*.5)
    paper(c,poly([(-300,-26),(-236,-44),(190,-44),(262,-44,314,-14,316,6),(314,28,262,44,180,44),(-110,44),(-220,38,-280,2,-300,-26)]),WH,sh)
    c.new_path();poly([(-236,14),(315,10),(306,30,256,44,180,44),(-110,44),(-170,40,-210,28,-236,14)])(c);F(c,CO)
    for q in range(14): rr(c,-170+q*27,-20,13,19,6);F(c,NV)
    c.new_path();poly([(246,-31),(284,-16),(296,-4),(252,-6)])(c);F(c,NV)
    paper(c,rbox(-6,62,112,48,22),YE,sh*.6);c.rectangle(88,66,10,40);F(c,NV);paper(c,poly([(86,16),(-128,136),(-174,136),(-60,16)]),'dfe6f3',sh*.8);paper(c,poly([(-236,-8),(-318,28),(-350,28),(-294,-14)]),'dfe6f3',sh*.5);c.restore()
def jtop(c,x,y,s,rot=0):   # from above, nose up
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);sh=46
    for m in(-1,1): paper(c,poly([(m*20,-60),(m*270,90),(m*276,124),(m*20,50)]),'dfe6f3',sh);paper(c,rbox(m*100-17,-36,34,70,14),YE,12);paper(c,poly([(m*12,196),(m*96,246),(m*96,268),(m*10,244)]),'dfe6f3',26)
    paper(c,poly([(0,-290),(22,-284,34,-240,34,-200),(34,150),(28,220,10,280,0,286),(-10,280,-28,220,-34,150),(-34,-200),(-34,-240,-22,-284,0,-290)]),WH,sh*.7)
    paper(c,poly([(-6,160),(6,160),(8,284),(-8,284)]),CO,8);c.new_path();poly([(-20,-250),(20,-250),(25,-226),(-25,-226)])(c);F(c,NV);c.restore()
def bgc(c,a,b): c.set_source(lin(0,0,0,H,(0,*hx(a)),(1,*hx(b))));c.paint()
def s0(c,t):   # looking straight down through cut-out layers of sky
    c.set_source_rgba(*hx('cfe3a8'));c.paint();ex,ey=540,800;z=1+.05*t;r=random.Random(5)
    c.save();c.translate(ex,ey);c.scale(z*.9,z*.9);c.rotate(.12)   # patchwork land, a road, a tiny town
    for i in range(-4,4):
        for j in range(-4,4): c.rectangle(i*84+2,j*84+2,80,80);F(c,r.choice(('8fc46a','6fb06a','e6c65c','b9d47c','4f9a63')))
    c.rectangle(-330,-16,660,11);F(c,WH);c.rectangle(40,-330,11,660);F(c,WH)
    for q in range(34): x,y=r.randrange(-180,190),r.randrange(-180,190);paper(c,rbox(x,y,15,15,1),r.choice((CO,WH,YE)),4)
    c.restore()
    cols=('9ccbf4','76b2ee','5294e2','3b76d2','2b59b4','1f4192','18306f')
    for j,col in enumerate(cols):   # holes get wider toward the viewer
        R0=(225+j*72)*(1+.012*j*t);rot=(.05 if j%2 else -.04)*t+j
        def hole(c,R0=R0,rot=rot):
            n=9
            for q in range(n): an=rot+q*2*math.pi/n;c.new_sub_path();c.arc(ex+R0*.86*math.cos(an),ey+R0*.86*math.sin(an),R0*.36,0,7)
            c.new_sub_path();c.arc(ex,ey,R0*.9,0,7)
        for q in(1.5,.8): c.push_group();c.set_source_rgba(.02,.03,.12,.17);c.paint();c.set_operator(C.OPERATOR_CLEAR);c.translate(12*q,26*q);c.new_path();hole(c);c.fill();c.pop_group_to_source();c.paint()
        c.push_group();c.set_source_rgba(*hx(col));c.paint();c.set_operator(C.OPERATOR_CLEAR);c.new_path();hole(c);c.fill();c.pop_group_to_source();c.paint()
    jtop(c,540+30*math.sin(t*.9),860-40*t,.92,.06*math.sin(t*.9));head(c,'6 MILES straight down',"Why fly SO high?",1)
def air(c,x0,y0,w,h,n,t,v,col,seed,r=15,hole=None):   # paper confetti = air molecules
    g=random.Random(seed)
    for _ in range(n):
        x=x0+(g.random()*w-v*t)%w;y=y0+g.random()*h+6*math.sin(t*2+g.random()*7);q=min(1,(x-x0)/50,(x0+w-x)/50)
        if hole:
            dx,dy=(x-hole[0])/hole[2],(y-hole[1])/hole[3];d=math.hypot(dx,dy)
            if d<1: y=hole[1]+(dy/max(d,.01) if abs(dy)>.02 else -1)*hole[3]
        c.new_path();c.arc(x+4,y+7,r*q,0,7);c.set_source_rgba(.02,.03,.12,.2);c.fill();c.new_path();c.arc(x,y,r*q,0,7);F(c,col)
def gauge(c,x,y,lev,k=1):   # paper fuel tank
    paper(c,rbox(x-165,y,330,96,20),NV,12,k);c.save();rr(c,x-151,y+14,302,68,12);c.clip();c.rectangle(x-151,y+14,302,68);F(c,'33407a',k);c.rectangle(x-151,y+14,302*lev,68);F(c,YE if lev>.35 else CO,k);c.restore();c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(48);w=c.text_extents('FUEL')[4];c.move_to(x-w/2,y+66);c.text_path('FUEL');c.set_line_join(1);c.set_line_width(13);c.set_source_rgba(*hx(NV,k));c.stroke_preserve();F(c,WH,k)
def s1(c,t):
    k=t-A[1];bgc(c,'f7a15c','ffd79a')
    paper(c,poly([(0,1190),(200,1090),(420,1180),(640,1070),(860,1170),(1080,1100),(1080,1920),(0,1920)]),'3b8f63',26);paper(c,poly([(0,1290),(300,1215),(620,1290),(1080,1220),(1080,1920),(0,1920)]),'2c7350',22)
    for q in range(4): x=(q*340-k*120)%1360-120;paper(c,rbox(x,1190,54,60,2),WH,8);paper(c,poly([(x-10,1194),(x+27,1158),(x+64,1194)]),CO,6)
    X,Y=480+5*math.sin(t*23),790+4*math.sin(t*19)
    air(c,-60,480,1200,640,210,t,330,'fff3d6',3,15,(X+30,Y,370,125));jet(c,X,Y,.95,-.02)
    u=ez((t-at(1,'Pushing')) /.3)
    for q in range(3): arr(c,1050,690+q*100,-170-14*math.sin(t*6+q),0,CO,u,22)
    strip(c,'DOWN LOW: THICK AIR',540,330,76,(k-.1)/.25)
    gauge(c,540,400,1-.72*ez((t-at(1,'Pushing'))/2.8),ez((t-at(1,'Pushing'))/.2))
def s2(c,t):
    k=t-A[2];bgc(c,'2f5fc4','8fc4f5');n=at(2,'only')
    for m,(x,nm,cnt,b) in enumerate(((285,'SEA LEVEL',60,'f7a15c'),(795,'35,000 FT',19,NV))):
        a=ez((k-(.1 if m==0 else .25))/.3);c.save();c.translate(0,500*(1-a))
        paper(c,rbox(x-225,560,450,560,34),WH,26);c.save();rr(c,x-200,585,400,510,22);c.clip();c.rectangle(x-200,585,400,510);F(c,b)
        g=random.Random(8);cells=[(i,j) for i in range(8) for j in range(10)];g.shuffle(cells)
        for i,j in cells[:cnt]:
            px=x-172+i*49+7*math.sin(t*2.2+i*3+j);py=614+j*50+7*math.cos(t*2+j*2+i);c.new_path();c.arc(px+4,py+7,17,0,7);c.set_source_rgba(.02,.03,.12,.25);c.fill();c.new_path();c.arc(px,py,17,0,7);F(c,'fff3d6' if m==0 else SKY)
        c.restore();strip(c,nm,x,1200,58,a,(CO,YE)[m],(WH,NV)[m],(-.03,.03)[m]);c.restore()
    strip(c,'SAME SIZE BOX OF AIR',540,500,54,(k-.5)/.25) if t<n else strip(c,'of the air, same space',540,500,54,1)
    if t>=n: big(c,'ABOUT 1/3',390,150,YE,ez((t-n)/.2))
    else: big(c,f'{int(35000*ez((k-.1)/1.3)):,} FT',370,130,WH,ez(k/.2))
def s3(c,t):
    k=t-A[3]
    for m,(y0,a,b) in enumerate(((0,'12235c','2f5fc4'),(800,'f7a15c','ffd79a'))):
        c.save();c.rectangle(0,y0,W,800 if m==0 else H);c.clip();c.set_source(lin(0,y0,0,y0+800,(0,*hx(a)),(1,*hx(b))));c.paint();Y=(655,1015)[m]
        X=(430+70*ez(k/3.5),430)[m]+(0,4*math.sin(t*23))[m]
        air(c,-60,y0+(440 if m==0 else 30),1200,(330,450)[m],(26,120)[m],t,(900,330)[m],(SKY,'fff3d6')[m],4+m,13,(X+20,Y,260,90))
        if m==0:
            for q in range(6): x=(q*260-t*1500)%1500-250;rr(c,x,500+q*47%270,150,7,3);F(c,WH,.5)
        jet(c,X,Y,.66,-.01);d=at(3,'less drag');u=ez((t-d)/.3);arr(c,(900,1050)[m],Y,-(95,300)[m],0,CO,u,(15,30)[m]);c.restore()
    paper(c,rbox(-20,790,1120,18,0),WH,10);strip(c,'35,000 FT',210,465,52,k/.2,YE);strip(c,'DOWN LOW',210,868,52,k/.2,WH)
    dg=ez((t-at(3,'less drag'))/.25);strip(c,'LESS DRAG',540,330,92,dg,CO,WH)
    txt(c,'small push back',880,750,42,hx(WH,dg));txt(c,'big push back',880,1118,42,hx(NV,dg))
    f=at(3,'fast');g=ez((t-f)/.25)
    if g>0: gauge(c,300,1170,1-.7*ez((t-f)/1.8),g) ;gauge(c,800,400,1-.25*ez((t-f)/1.8),g) 
def flake(c,x,y,r,rot,a=1):
    c.save();c.translate(x,y);c.rotate(rot)
    for o,col,al in((7,NV,.25),(0,WH,1)):
        c.new_path()
        for q in range(6):
            an=q*math.pi/3;p=lambda d,e=0:(d*math.cos(an)-e*math.sin(an),d*math.sin(an)+e*math.cos(an)+o);c.move_to(0,o);c.line_to(*p(r));[(c.move_to(*p(r*.55)),c.line_to(*p(r*.8,s*r*.26))) for s in(-1,1)]
        c.set_line_width(r*.13);c.set_line_cap(1);c.set_source_rgba(*hx(col,al*a));c.stroke()
    c.restore()
def s4(c,t):
    k=t-A[4];bgc(c,'0f2f6b','58b6e0');r=random.Random(3);e=ez((t-at(4,'and jet')) /.4)
    for q in range(16): flake(c,(r.random()*1300-t*(50+40*r.random()))%1250-80,(r.random()*760+t*(60+50*r.random()))%760+500,22+26*r.random(),t*.6+q,.9)
    v=ez((t-at(4,'around'))/1.5);x=200   # thermometer: 60 F down to -65 F
    paper(c,rbox(x-62,470,124,640,62),WH,20);paper(c,disc(x,1130,104),WH,20);F0=59-124*v
    top=1070-(F0+80)/150*560;rr(c,x-26,500,52,600,26);F(c,'d5dff0');rr(c,x-26,top,52,1120-top,26);F(c,BL if F0<32 else CO);c.new_path();c.arc(x,1130,76,0,7);F(c,BL if F0<32 else CO)
    for d in range(-60,61,20): y=1070-(d+80)/150*560;c.rectangle(x+36,y-3,26,6);F(c,NV);txt(c,str(d).replace('-','−'),x+84,y+13,36,hx(WH),0)
    big(c,f'{int(round(F0))}°F'.replace('-','−'),390,170,WH if v<1 else 'bfe9ff',ez(k/.2));txt(c,'typical, outside at 35,000 ft',540,452,38,hx(WH,ez((k-1.2)/.2)))
    c.save();c.translate(690+900*(1-e),810)   # engine, cut open
    paper(c,poly([(-270,-170),(-180,-200,120,-190,250,-110),(250,110),(120,190,-180,200,-270,170)]),YE,26);paper(c,poly([(-240,-130),(-100,-150,100,-140,222,-80),(222,80),(100,140,-100,150,-240,130)]),NV,-6)
    for q in range(7): x=-210+q*(30 if q<5 else 34);h=(120,92,82,72,62,74,84)[q];w=10+5*abs(math.sin(t*9+q*.8));paper(c,rbox(x-w/2,-h,w,2*h,5),SKY if q<4 else CO,6)
    paper(c,rbox(-235,-13,440,26,12),WH,6);paper(c,poly([(-262,0),(-240,-40,-215,-40,-205,-40),(-205,40),(-215,40,-240,40,-262,0)]),WH,8);g=.8+.2*math.sin(t*11)
    for q,(l,col) in enumerate(((130*g,CO),(80*g,YE))): paper(c,poly([(40,-46+q*14),(70+l,0),(40,46-q*14)]),col,5)
    for q in(-1,0,1): arr(c,-400+18*math.sin(t*7),q*85,110,0,'bfe9ff',e,15)
    c.restore();strip(c,'COLD AIR = MORE EFFICIENT',690,1110,44,(t-at(4,'more efficient'))/.2,WH,NV,.02) if e>.9 else None
def s5(c,t):
    k=t-A[5];bgc(c,'5fb4f2','dff1ff');paper(c,disc(850,560,110),YE,18)
    for q in range(12): an=q*math.pi/6+t*.2;c.new_path();c.set_line_width(14);c.set_line_cap(1);c.move_to(850+135*math.cos(an),560+135*math.sin(an));c.line_to(850+172*math.cos(an),560+172*math.sin(an));c.set_source_rgba(*hx(YE));c.stroke()
    jet(c,430+40*k,715-6*math.sin(t*1.5),.95,-.01)
    c.save();c.rectangle(0,1000,W,1000);c.clip();c.rectangle(0,1020,W,1000);F(c,'3c4470');c.restore()
    r=random.Random(2)
    for q in range(50): x=r.random()*1100;y=1120+(r.random()*800+t*700)%800;c.set_line_width(6);c.move_to(x,y);c.line_to(x-12,y+46);c.set_source_rgba(*hx(SKY,.8));c.stroke()
    for m,(x,y) in enumerate(((270,1090),(800,1110))):
        b=(t*.45+m*.5)%1;al=1 if b<.5 else 1-ez((b-.5)/.15)
        if al>0: paper(c,poly([(x,y),(x+70,y),(x+30,y+90),(x+84,y+90),(x-30,y+235),(x+6,y+125),(x-44,y+125)]),YE,12,al)
    for q,(x,y,s,col) in enumerate(((120,1080,1.0,'5a6394'),(560,1060,1.25,'4b5484'),(980,1085,1.05,'5a6394'),(330,1115,.9,'7a84b4'),(790,1125,.95,'7a84b4'))): cloudp(c,x+10*math.sin(t+q),y,s,col,20,q)
    strip(c,'ABOVE MUCH OF THE WEATHER',540,330,62,(k-.1)/.25);
def s6(c,t):
    k=t-A[6];bgc(c,'0a0f2e','3d6fd0');r=random.Random(7);b=at(6,'Because');w=at(6,'wings');en=at(6,'engines')
    for q in range(40): x,y=r.random()*W,200+r.random()*560;c.new_path();c.arc(x,y,2+3*r.random(),0,7);F(c,WH,.8)
    for q,(y,col) in enumerate(((1010,'5f95e6'),(1130,'8ab8f2'),(1240,'bcdcfa'))): paper(c,poly([(0,y),(270,y-60,500,y-60,620,y),(760,y+40,950,y-20,1080,y-30),(1080,1920),(0,1920)]),col,20)
    up=ez(k/1.5);sag=ez((t-b)/1.2);X=500;Y=980-330*up+150*sag+6*math.sin(t*9)*(up-sag*.6);rot=-.26*up+.25*sag
    air(c,-60,520,1200,420,9,t,500,SKY,5,13);jet(c,X,Y,.95,rot)
    if k>.3 and t<b: arr(c,930,880,0,-230-12*math.sin(t*7),YE,ez((k-.3)/.2),26)
    strip(c,'WHY NOT HIGHER?',540,330,88,k/.2,YE) if t<b else strip(c,'AIR GETS TOO THIN',540,330,86,(t-b)/.2,CO,WH)
    strip(c,'WINGS: LESS LIFT',300,1010,50,(t-w)/.2,WH,NV,-.03);strip(c,'ENGINES: LESS THRUST',700,1120,50,(t-en)/.2,WH,NV,.02)
def s7(c,t):
    k=t-A[7];bgc(c,'ffe0c2','ff9f7a');st=at(7,'step up');x0,dx=-60,290
    # staircase of sky: time goes right, height goes up (not to scale)
    lev=[1120,970,820,670];cols=('ff7d5c','f0566a','c23f7c','8a3585')
    u=cl((t-A[7])/(T[7][1]-A[7]+.2));px=(130+45*(t-A[7])/(st-A[7])) if t<st else 175+715*cl((t-st)/(T[7][1]-st+.1));u=(px-130)/760
    for q in range(3,-1,-1): xa=q*270;paper(c,poly([(xa if q else -40,lev[q]),(1140,lev[q]),(1140,1940),(xa if q else -40,1940)]),cols[3-q],22)
    def Yp(x):
        y=lev[0]
        for q in(1,2,3): y+=(lev[q]-lev[q-1])*ez((x-(q*270-70))/110)
        return y
    c.set_line_width(12);c.set_line_cap(1);c.set_dash([4,26]);c.new_path();c.move_to(-10,lev[0]-95)
    for x in range(0,int(px),8): c.line_to(x,Yp(x)-95)
    c.set_source_rgba(*hx(WH));c.stroke();c.set_dash([])
    sl=(Yp(px+12)-Yp(px-12))/24;jet(c,px,Yp(px)-100,.5,math.atan(sl)*.22)
    strip(c,'HEAVY: START LOWER',540,330,80,(k-.1)/.2,NV,WH) if t<st else strip(c,'LIGHTER: STEP UP',540,330,86,(t-st)/.2,CO,WH)
    gauge(c,290,430,1-.6*u)
    txt(c,'time',940,1262,44,hx(WH));arr(c,1000,1248,60,0,WH,1,9)
def scene(c,t,i):
    [s0,s1,s2,s3,s4,s5,s6,s7][i](c,t);c.new_path();c.set_source_surface(GRAIN);c.paint()
GROUP=list(range(8))
