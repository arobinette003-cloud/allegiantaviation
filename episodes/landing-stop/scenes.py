from kit import *
# ================= LANDING STOP: 16-bit arcade look. Art is drawn at 1/6 size without smoothing, then enlarged; text stays sharp.
Z=6;INK,WHT,CYA,GRN,DGR,ASP,LAS,YEL,RED,ORA,MAG,GRY,LGR='14112b','fff8e7','4fd0f0','55c23a','2c8a3c','3b3f58','565b78','ffe03a','f0344a','ff8a1f','d63ad0','8b93b0','ced5e6'
def poly(c,P,col,a=1): c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path();c.set_source_rgba(*hx(col,a));c.fill()
def box(c,x,y,w,h,col,a=1): c.rectangle(x,y,w,h);c.set_source_rgba(*hx(col,a));c.fill()
def dsc(c,x,y,r,col,a=1): c.new_sub_path();c.arc(x,y,max(r,.1),0,7);c.set_source_rgba(*hx(col,a));c.fill()
def ln(c,P,w,col): c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.set_line_width(w);c.set_source_rgba(*hx(col));c.stroke()
def par(c,x,y,dx,dy,col,w=18):   # blocky arrow
    l=math.hypot(dx,dy)
    if l<w*2: return
    c.save();c.translate(x,y);c.rotate(math.atan2(dy,dx));poly(c,((0,-w),(l-w*2,-w),(l-w*2,-w*2.2),(l,0),(l-w*2,w*2.2),(l-w*2,w),(0,w)),col);c.restore()
def pix(c,f):
    s=C.ImageSurface(C.FORMAT_ARGB32,W//Z,H//Z);d=C.Context(s);d.set_antialias(C.ANTIALIAS_NONE);d.scale(1/Z,1/Z);f(d);s.flush()
    p=C.SurfacePattern(s);p.set_filter(C.FILTER_NEAREST);c.save();c.scale(Z,Z);c.set_source(p);c.paint();c.restore()
def step(v,q=6): return round(v/q)*q
def skyb(c,t,v=0,cols=('2a7de1','3f9bee','5bb8f5','86d3fa','b9ebfd')):
    for q,h in enumerate(cols): box(c,0,q*190,W,200 if q<4 else 900,h)
    for q in range(5):
        x=(q*330-t*v*.25)%1650-300;y=560+(q*97)%220
        for a,b,w,h in((0,0,200,40),(40,-34,120,40),(-30,24,260,30)): box(c,x+a,y+b,w,h,WHT)
def hillb(c,o,y=930):
    for amp,sp,col,k in((110,260,'3aa58a',.25),(70,190,GRN,.5)):
        c.move_to(0,1900)
        for x in range(0,W+12,12): c.line_to(x,step(y-amp*abs(math.sin((x+o*k)/sp)),12))
        c.line_to(W,1900);c.close_path();c.set_source_rgba(*hx(col));c.fill()
SPD=[(0,160),(A[1],160),(A[2],150),(A[3],138),(A[4],112),(A[5],100),(A[6]-.3,84)]
def mph(t): return float(np.interp(t,*zip(*SPD)))
def hud(c,t,s=None):
    v=mph(t) if s is None else s
    rr(c,60,1165,960,112,14);c.set_source_rgba(*hx(INK));c.fill_preserve();c.set_line_width(6);c.set_source_rgba(*hx(WHT));c.stroke()
    n=20;on_=math.ceil(v/160*n)
    for q in range(n): box(c,360+q*31,1190,23,62,(GRN if q<8 else YEL if q<14 else RED) if q<on_ else '35325a')
    txt(c,f'{v:.0f}',178,1244,70,hx(YEL),.5);txt(c,'MPH',288,1240,34,hx(WHT),.5)
def wheel(c,x,y,r,a,col='2a2a3c'):
    dsc(c,x,y,r,col);dsc(c,x,y,r*.55,LGR);
    for q in range(5): dsc(c,x+r*.36*math.cos(a+q*1.257),y+r*.36*math.sin(a+q*1.257),r*.1,INK)
    dsc(c,x,y,r*.14,INK)
def jet(c,x,y,s,wa,sp=0,rot=0,rev=0):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(rot)
    poly(c,((-300,-40),(-390,-190),(-320,-190),(-200,-50)),MAG);poly(c,((-300,-40),(-372,-160),(-350,-160),(-262,-50)),'8a2391')
    poly(c,((60,-30),(-60,-90),(-100,-90),(-20,-30)),GRY)
    poly(c,((-400,-50),(-300,-62),(290,-62),(350,-46),(396,0),(384,24),(330,46),(-180,46),(-300,20)),WHT);poly(c,((-352,-2),(396,-2),(388,20),(330,46),(-180,46),(-300,20)),LGR);poly(c,((-352,-2),(396,-2),(393,8),(-330,8)),MAG)
    poly(c,((306,-48),(346,-44),(372,-18),(316,-18)),INK)
    for q in range(17): box(c,-230+q*30,-34,14,16,INK)
    for xx in(270,): box(c,xx-7,40,14,66,GRY);wheel(c,xx,116,24,wa)
    box(c,-40,40,18,60,GRY);wheel(c,-62,112,30,wa);wheel(c,2,112,30,wa)
    if sp>0: poly(c,((-30,20),(-66,20-70*sp),(-54,20-76*sp),(-8,20)),RED)
    poly(c,((110,16),(-130,84),(-190,84),(-60,16)),GRY);poly(c,((-130,84),(-190,84),(-206,50),(-192,50)),MAG)
    rr(c,10,46,130,56,18);c.set_source_rgba(*hx(LGR));c.fill();box(c,122,50,18,48,INK);box(c,10,64,24,24,INK)
    c.restore()
def run(c,o,y=930,wet=0):
    box(c,0,y,W,1000,DGR if not wet else 'b9c8da');box(c,0,y+45,W,1000,ASP if not wet else '54688c');box(c,0,y+45,W,12,LGR)
    for q in range(-1,6): box(c,(q*300-o)%1500-200,y+170,170,20,WHT)
    for q in range(60): r=random.Random(q);box(c,(r.random()*1400-o)%1400-100,y+75+r.random()*600,18,6,LAS if not wet else '6f86ad')
def s0(c,t):
    def f(d):
        o=t*900;skyb(d,t,260);hillb(d,o);run(d,o)
        for q in range(12):
            r=random.Random(q);L=120+160*r.random();x=(r.random()*1500-t*2200)%1500-300;box(d,x,600+r.random()*380,L,8,WHT,.9)
        k=ez((t-4.2)/1.2);jet(d,540-150*k,795+12*math.sin(t*3),1.12,t*20,0,-.05)         # end-of-runway sign slides in
        x=W+260-450*k
        if k>0:
            box(d,x-120,985,14,100,GRY);box(d,x+106,985,14,100,GRY)
            box(d,x-160,850,320,150,INK);box(d,x-150,860,300,130,RED)
    pix(c,f);k=ez((t-4.2)/1.2)
    if k>0: txt(c,'RUNWAY',W+260-450*k-0,915,46,hx(WHT));txt(c,'ENDS',W+260-450*k,968,46,hx(YEL))
    head(c,'160 mph.','How does it STOP?',1);hud(c,t)
def s1(c,t):
    k=t-A[1]
    def f(d):
        o=t*700;skyb(d,t,200);box(d,0,760,W,200,GRN);box(d,0,860,W,500,ASP)
        for q in range(6): box(d,(q*260-o)%1560-240,905,150,14,WHT)
        # wing seen from a cabin window: root at the bottom right, tip far left
        poly(d,((1100,1010),(1100,1290),(700,1290),(90,800),(70,752),(120,748)),LGR);poly(d,((1100,1010),(1100,1050),(130,772),(70,752),(120,748)),WHT);poly(d,((70,752),(52,690),(82,690),(120,748)),MAG)
        poly(d,((1100,1290),(700,1290),(90,800),(74,772),(820,1290)),GRY)
        for q in range(5):       # spoiler panels hinge up one row, together
            u=ez((k-.75-q*.05)/.3);a0,a1=q*.17+.12,q*.17+.26
            def P(z,w): return (190+760*z,848+0*z+330*z-w*(26+64*z))
            p,r_=P(a0,0),P(a1,0);h=(50+110*a0)*u;h2=(50+110*a1)*u
            p2,r2=P(a0,-.5),P(a1,-.5)
            if u<.05: poly(d,(p,r_,r2,p2),GRY)
            else: poly(d,(p,r_,r2,p2),INK);poly(d,(p,r_,(r_[0]+20*u,r_[1]-h2),(p[0]+20*u,p[1]-h)),RED);poly(d,((p[0]+20*u,p[1]-h),(r_[0]+20*u,r_[1]-h2),(r_[0]+18*u,r_[1]-h2+16),(p[0]+18*u,p[1]-h+16)),YEL)
        # window frame
        d.set_fill_rule(C.FILL_RULE_EVEN_ODD);d.rectangle(0,0,W,H);rr(d,60,470,960,850,240);d.set_source_rgba(*hx('e8dcc8'));d.fill();rr(d,60,470,960,850,240);rr(d,84,494,912,802,220);d.set_source_rgba(*hx(GRY));d.fill();d.set_fill_rule(C.FILL_RULE_WINDING)
        box(d,0,1320,W,700,'c9b99f')
    pix(c,f);pill(c,'TOUCHDOWN!',540,330,96,YEL,INK,on(k,-.2,2.6,.15));pill(c,'SPOILERS UP',540,330,96,RED,WHT,ez((k-2.85)/.15))
def s2(c,t):
    k=t-A[2];u=ez((k-.5)/.9)
    def f(d):
        box(d,0,0,W,H,'2b3f8f');
        for q in range(24): box(d,0,q*80,W,4,'3a52ab')
        X=540;box(d,0,1080,W,900,ASP);box(d,0,1080,W,12,LGR)
        # airflow over the wing (wing section, nose to the right, air moving left)
        for q in range(4):
            for j in range(26):
                x=1080-((j*44+t*300)%1144);y=560-q*44
                hump=85*math.exp(-((x-640)/250)**2);y-=hump*(1-.15*q)
                if u>.1 and x<470: y+=u*(60*math.sin(j*2.1+t*9+q)+10);
                box(d,x,step(y),26,10,CYA if not(u>.1 and x<470) else WHT)
        sy=16*u
        poly(d,((860,650+sy),(830,608+sy),(740,574+sy),(600,562+sy),(430,590+sy),(200,664+sy),(430,676+sy),(740,690+sy),(840,676+sy)),WHT);poly(d,((860,650+sy),(200,664+sy),(430,676+sy),(740,690+sy),(840,676+sy)),LGR)
        if u>0: poly(d,((500,574+sy),(500-120*u,574+sy-120*u),(500-140*u,574+sy-104*u),(470,584+sy)),RED)
        # strut + wheel; strut compresses
        box(d,X-22,680+sy,44,260-30*u,GRY);box(d,X-13,820,26,150,LGR);wheel(d,X,990,92,t*14)
        box(d,X-60-30*u,1072,120+60*u,10,INK)
        par(d,200,540,0,-(250*(1-u)+0),GRN,24)
        par(d,890,760,0,(110+195*u) if k>.4 else 0,YEL,26)
    pix(c,f)
    pill(c,'LIFT',200,600,54,GRN,INK,1-u);pill(c,'LIFT DUMPED',215,760,48,INK,WHT,ez((k-1.5)/.2));pill(c,'WEIGHT',890,745,50,YEL,INK,ez((k-.5)/.2))
    pill(c,'WHEELS TAKE THE LOAD',540,330,68,YEL,INK,ez((k-2.0)/.2));hud(c,t)
def heat(u):
    a,b=(('4a4a66','d8361f') if u<.5 else ('d8361f','ffb52e'));v=(u*2)%1 if u<1 else 1
    return ''.join(f'{int(int(a[i:i+2],16)*(1-v)+int(b[i:i+2],16)*v):02x}' for i in(0,2,4))
def s3(c,t):
    k=t-A[3];u=ez((k-.5)/2.6)
    def f(d):
        for q in range(14): box(d,0,q*140,W,140,'2a1747' if q%2 else '331c56')
        box(d,0,1120,W,900,ASP);X,Y=540,820
        # wheel cut in half, seen from the front: tire left and right of a stack of brake discs
        sq=10*ez((k-.3)/.3)
        for m in(-1,1):
            rr(d,X+m*330-95,Y-300,190,600,60);d.set_source_rgba(*hx('1d1b30'));d.fill();rr(d,X+m*330-70,Y-250,140,500,40);d.set_source_rgba(*hx('34314f'));d.fill();box(d,X+m*250-26,Y-170,52,340,LGR)
        box(d,X-260,Y-20,520,40,GRY)
        for q in range(9):
            x=X-176+q*44-(q-4)*sq*.9;L=200 if q%2 else 172;box(d,x-15,Y-L,30,2*L,heat(u) if q%2 else heat(max(0,u-.12)));box(d,x-15,Y-L,8,2*L,heat(min(1,u+.12)))
        for m in(-1,1):
            for y in(-260,): par(d,X+m*250,Y+y,-m*(70+10*math.sin(t*8)),0,YEL,14)
        if u>.5:
            for q in range(16):
                r=random.Random(q);z=(t*.9+r.random())%1;box(d,X-170+340*r.random(),step(Y-210-190*z),12,12,(ORA,YEL,RED)[q%3],1-z)
    pix(c,f);pill(c,'BRAKES ON',540,330,96,RED,WHT,on(k,-.2,1.75,.15));pill(c,'MOST OF THE WORK',540,330,84,YEL,INK,ez((k-2.1)/.15));pill(c,'on a dry runway',540,430,46,INK,WHT,ez((k-2.1)/.15))
    pill(c,'brake discs squeeze together',540,1105,42,INK,WHT,ez((k-.4)/.25));hud(c,t)
def s4(c,t):
    k=t-A[4]
    def f(d):
        box(d,0,0,W,H,'2a1747');box(d,0,1130,W,900,ASP)
        for y,h,lo in((230+230,330,1),(230+230+350,340,0)):
            box(d,0,y,W,h,'6b1f3a' if lo else '1c5a49');box(d,0,y+h-90,W,90,ASP);box(d,0,y+h-90,W,8,LGR)
            o=t*600
            for q in range(6): box(d,(q*230-o)%1380-200,y+h-40,120,10,WHT)
            wy=y+h-90-104;x=590
            if lo:
                box(d,0,y+h-94,x,16,INK);wheel(d,x,wy,104,.4)
                for q in range(16): r=random.Random(q);z=(t*1.1+r.random())%1;dsc(d,x-40-430*z,y+h-110-90*z*r.random(),20+44*z,LGR,.9*(1-z))
            else:
                a=t*9;wheel(d,x,wy,104,a);p=(t*2.6)%1<.6   # brake pressure pulses
                box(d,x-20,wy-150,40,34,RED if p else '3b3f58')
    pix(c,f)
    pill(c,'LOCKED: SKIDS',250,530,50,RED,WHT,1);pill(c,'ANTI-SKID: ROLLS',275,880,50,GRN,INK,1)
    pill(c,'A LOT LIKE ABS',540,330,84,YEL,INK,ez((k-2.4)/.2))
    pill(c,'NO LOCKED WHEELS',540,330,80,INK,WHT,on(k,-.2,2.25,.15))
    hud(c,t)
def s5(c,t):
    k=t-A[5];u=ez((k-.7)/.6)
    def f(d):
        skyb(d,t,300);box(d,0,1060,W,900,ASP);box(d,0,1060,W,12,LGR)
        X,Y=560,790
        box(d,X-80,430,100,180,GRY);poly(d,((0,430),(W,400),(W,470),(0,500)),LGR)     # wing + pylon
        d.save();d.translate(X,Y);d.scale(.82,.82);d.translate(-X,-Y);sh=130*u                                           # rear sleeve slides back (left), uncovering the opening
        # core
        poly(d,((X+150,Y-70),(X-250,Y-80),(X-400,Y-40),(X-400,Y+40),(X-250,Y+80),(X+150,Y+70)),GRY);poly(d,((X-250,Y-80),(X-400,Y-40),(X-400,Y+40),(X-250,Y+80)),INK)
        for m in(-1,1):
            poly(d,((X+300,Y+m*190),(X+270,Y+m*232),(X+30,Y+m*236),(X+30,Y+m*180),(X+250,Y+m*170)),WHT)       # fixed front cowl
            poly(d,((X+30-sh,Y+m*236),(X-190-sh,Y+m*180),(X-250-sh,Y+m*120),(X-180-sh,Y+m*130),(X+30-sh,Y+m*180)),MAG)
            if u>.3:
                for q in range(4): box(d,X+18-q*32,Y+m*208-22,10,44,YEL)
                poly(d,((X-88,Y+m*80),(X-68,Y+m*80),(X-88,Y+m*182),(X-108,Y+m*182)),INK)    # blocker door
        # fan, always turning the same way
        box(d,X+205,Y-172,34,344,INK)
        for j in range(8): yy=((j/8+t*.9)%1)*344-172;box(d,X+205,step(Y+yy),34,20,CYA)
        poly(d,((X+240,Y-40),(X+290,Y),(X+240,Y+40)),RED)
        # air
        for q in range(26):
            r=random.Random(q);m=1 if q%2 else -1;z=(t*.75+q*.382)%1;ln_=r.random()*60
            if z<.35: x=W+20-(W+20-X-240)*z/.35;y=Y+m*(110+ln_*.8)
            elif u<.5: v=(z-.35)/.65;x=X+240-v*(X+240+60);y=Y+m*(125+ln_*.6-35*v)
            else:
                v=(z-.35)/.65
                if v<.45: x=X+240-(v/.45)*285;y=Y+m*(110+ln_*.8)
                else: w=(v-.45)/.55;x=X-45+w*430;y=Y+m*(190+115*min(1,w*1.8)+8*w)
            box(d,step(x),step(y),36,12,CYA if u<.5 or z<.6 else YEL)
        for q in range(8): z=(t*.8+q/8)%1;box(d,X-400-z*260,step(Y+((q*37)%60)-30),30,12,ORA)
        if u>.6:
            for m in(-1,1): par(d,X+60,Y+m*300,260*ez((k-1.4)/.3),0,YEL,18)
        d.restore()
    pix(c,f)
    pill(c,'REVERSE THRUST',540,330,90,RED,WHT,on(k,.2,2.25,.15));pill(c,'NOT RUNNING BACKWARDS',540,330,68,INK,WHT,on(k,2.5,4.0,.15));pill(c,'AIR PUSHED FORWARD',540,330,78,YEL,INK,ez((k-4.3)/.15))
    pill(c,'PLANE ROLLS THIS WAY >>',620,1118,36,INK,WHT,ez((k-1.0)/.2));hud(c,t)
def s6(c,t):
    k=t-A[6]
    def f(d):
        o=float(t*380);skyb(d,t,120,('33415f','43557a','566b93','6f86ad','8ea4c6'))
        for q in range(70):
            r=random.Random(q);x=(r.random()*1300-t*380*(.6+.5*r.random()))%1300-100;y=(r.random()*1250+t*760)%1250;ln(d,((x,y),(x-16,y+46)),6,'c5dcf5')
        hillb(d,o);box(d,0,930,W,1000,DGR);run(d,o,930,1)
        for q in range(4): x=(q*400-o)%1600-250;box(d,x,1020+(q%2)*70,230,22,CYA);box(d,x+30,1012+(q%2)*70,120,8,WHT)
        jet(d,500,880-60,1.0,t*7,1)
        for q in range(16): r=random.Random(q);z=(t*1.6+r.random())%1;box(d,step(450-260*z),step(950-110*z*r.random()),14,14,WHT,1-z)   # spray
        for q in range(12):
            z=(t*1.3+q/12)%1;box(d,step(560+260*z),step(880+((q*31)%70)-34+30*(1 if q%2 else -1)*z),40,12,YEL,1-.6*z)
        par(d,690,700,-250*ez((k-1.0)/.3),0,YEL,24)
    pix(c,f);pill(c,'SLICK RUNWAY',540,330,92,INK,CYA,on(k,-.2,1.55,.15));pill(c,'REVERSE HELPS MORE',540,330,78,YEL,INK,ez((k-1.8)/.15));pill(c,'less grip for the tires',540,1125,46,INK,WHT,ez((k-2.7)/.2))
def s7(c,t):
    k=t-A[7];b=ez((k-.3)/.5)
    def f(d):
        box(d,0,0,W,H,'3a2b6e');box(d,0,1130,W,900,'241a4a')
        for q in range(3): rr(d,120+q*330,560,170,230,70);d.set_source_rgba(*hx(WHT));d.fill();rr(d,138+q*330,578,134,194,56);d.set_source_rgba(*hx(CYA));d.fill();box(d,138+q*330,700,134,30,GRN)
        def tilt(p,a=.34*b,o=(440,1050)): x,y=p[0]-o[0],p[1]-o[1];return(o[0]+x*math.cos(a)-y*math.sin(a),o[1]+x*math.sin(a)+y*math.cos(a))
        # seat
        poly(d,((270,700),(350,690),(400,1040),(640,1040),(640,1110),(330,1110)),MAG);box(d,380,1110,30,60,GRY);box(d,580,1110,30,60,GRY)
        # passenger facing right: torso leans about the hips
        T_=[tilt(p) for p in((380,790),(480,790),(500,1050),(390,1050))];ln(d,((440,1020),(650,1020),(670,1160)),66,'27406e');box(d,640,1140,100,34,INK)
        poly(d,T_,GRN);h=tilt((440,715));dsc(d,*h,66,'a86b45');hx_=tilt((425,690));dsc(d,*hx_,58,INK);dsc(d,*tilt((462,718)),48,'a86b45');e=tilt((486,708));box(d,e[0]-6,e[1]-8,12,16,INK)
        sH=tilt((450,850));ln(d,(sH,(sH[0]+90,sH[1]+110),(sH[0]+190,sH[1]+95)),36,'a86b45');ln(d,((400,1000),(480,985),(530,1050)),24,YEL)
        par(d,640,720,230*b,0,YEL,24)
        d.set_source_rgba(0,0,0,0)
    pix(c,f)
    head(c,'That push you feel?','All three at once.',1)
    for q,(n,col) in enumerate((('SPOILERS',RED),('BRAKES',ORA),('REVERSE',GRN))):
        a=ez((k-1.7-q*.3)/.2);rr(c,60+q*325,1180,310,92,14);c.set_source_rgba(*hx(col if a>.5 else INK));c.fill_preserve();c.set_line_width(6);c.set_source_rgba(*hx(WHT));c.stroke();txt(c,n,215+q*325,1243,46,hx(INK if a>.5 else GRY))
def scene(c,t,i): c.new_path();(s0,s1,s2,s3,s4,s5,s6,s7)[i](c,t)
GROUP=[0,1,2,3,4,5,6,7]
