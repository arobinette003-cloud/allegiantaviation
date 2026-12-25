from kit import *
# ================= CABIN DOOR: screen-print poster look, four inks, halftone dots, thick outlines
K,PAP,RED,YEL,CYN='1b1a22','f6efdf','d92b3a','ffc52e','3fb7d6'
def flat(c,h): c.set_source_rgba(*hx(h));c.paint()
def poly(c,P,col,ol=0,a=1):
    c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path();c.set_source_rgba(*hx(col,a));c.fill_preserve() if ol else c.fill()
    if ol: c.set_line_width(ol);c.set_line_join(1);c.set_source_rgba(*hx(K,a));c.stroke()
def box(c,x,y,w,h,r,col,ol=0,a=1):
    rr(c,x,y,w,h,r);c.set_source_rgba(*hx(col,a));c.fill_preserve() if ol else c.fill()
    if ol: c.set_line_width(ol);c.set_source_rgba(*hx(K,a));c.stroke()
def circ(c,x,y,r,col,a=1): c.new_sub_path();c.arc(x,y,max(r,.1),0,7);c.set_source_rgba(*hx(col,a));c.fill()
def tone(c,col,y0,y1,rmax,a=1,flip=0,st=36):   # halftone gradient
    c.set_source_rgba(*hx(col,a));n=int((y1-y0)/st)
    for q in range(n+1):
        k=q/n;k=1-k if flip else k;r=rmax*k
        if r<1: continue
        for m in range(-1,W//st+2): c.new_sub_path();c.arc(m*st+(st/2 if q%2 else 0),y0+q*st,r,0,7)
    c.fill()
def burst(c,x,y,a,b,t,n=18):
    flat(c,a);c.set_source_rgba(*hx(b))
    for q in range(n): an=q*2*math.pi/n+t*.06;c.move_to(x,y);c.line_to(x+1900*math.cos(an),y+1900*math.sin(an));c.line_to(x+1900*math.cos(an+math.pi/n),y+1900*math.sin(an+math.pi/n));c.close_path()
    c.fill()
def limb(c,P,w,col):
    for ww,cc in((w+14,K),(w,col)):
        c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.set_line_width(ww);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgba(*hx(cc));c.stroke()
def hair(c,x,y,r):
    c.new_path();c.arc(x,y,r+5,math.pi*.95,math.pi*1.95);c.curve_to(x+r*.4,y-r*.35,x-r*.3,y-r*.3,x-r-4,y+4);c.close_path();c.set_source_rgba(*hx(K));c.fill()
def door(c,x,y,s,t,shake=0,seat=0,glow=0):   # inside face of a generic airliner door; origin = centre
    c.save();c.translate(x+shake,y);c.scale(s,s)
    box(c,-255,-440,510,880,95,'b9b0a0',12);box(c,-215,-400,430,800,75,'fffaf0',12)
    if glow: box(c,-215,-400,430,800,75,RED,0,glow)
    c.save();rr(c,-62,-290,124,170,58);c.set_source_rgba(*hx(CYN));c.fill_preserve();c.clip()
    for q in range(3):
        u=(q*150-t*70)%450-160;circ(c,u,-170+20*(q%2),26,'ffffff');circ(c,u+30,-180+20*(q%2),34,'ffffff');circ(c,u+62,-168+20*(q%2),24,'ffffff')
    c.restore();rr(c,-62,-290,124,170,58);c.set_line_width(12);c.set_source_rgba(*hx(K));c.stroke()
    box(c,-165,120,330,200,30,'e6dccb',10)                       # slide bustle
    c.restore()
def handle(c,x,y,s,rot):
    c.save();c.translate(x,y);c.scale(s,s);box(c,-120,-48,240,96,48,'d8cdb9',10);c.rotate(rot);box(c,-20,-19,150,38,19,RED,10);circ(c,0,0,27,K);circ(c,0,0,12,'ffffff');c.restore()
def puller(c,hx_,hy,lean,sweat,t):     # person at lower right heaving left on the handle
    f=(790+20*lean,1262);hip=(760+60*lean,1035);sh=(735+95*lean,850);hd=(745+125*lean,752)
    limb(c,((f[0]+130,1262),(hip[0]+75,1150),hip),50,'2f5d8c');limb(c,((f[0]-60,1262),(hip[0]-45,1150),hip),50,'2f5d8c')
    for fx in(f[0]+130,f[0]-60): box(c,fx-62,1246,96,40,18,K)
    limb(c,(hip,sh),96,YEL);limb(c,(sh,((sh[0]+hx_)/2+8,(sh[1]+hy)/2+46),(hx_,hy)),34,YEL);circ(c,hx_,hy,31,K);circ(c,hx_,hy,24,'c98a5e')
    circ(c,*hd,72,K);circ(c,*hd,64,'c98a5e');hair(c,hd[0],hd[1],64)
    c.set_line_width(7);c.set_source_rgba(*hx(K));c.set_line_cap(1)
    for q in(-44,-12): c.move_to(hd[0]+q-9,hd[1]-2);c.line_to(hd[0]+q+9,hd[1]+7);c.move_to(hd[0]+q-9,hd[1]+15);c.line_to(hd[0]+q+9,hd[1]+7)
    c.stroke();c.move_to(hd[0]-46,hd[1]+34);c.line_to(hd[0]-12,hd[1]+34);c.stroke()
    for q in range(4):
        u=(t*1.5+q*.25)%1;circ(c,hd[0]+60+80*u,hd[1]-60-70*u+130*u*u+q*8,11*(1-u*.5),CYN,sweat*(1-u))
def tug(t): return max(0,math.sin((t+.0)*2*math.pi/.6-math.pi/2+.0))**.6 if t<30 else 0
def s0(c,t,i):
    burst(c,430,800,RED,'c2212f',t);tone(c,K,1040,1900,17,.5);c.rectangle(0,1275,W,H);c.set_source_rgba(*hx(K));c.fill()
    k1=ez((t-A[1])/.2);p=max(0,math.sin(t*2*math.pi/.6-1))*(1-ez((t-A[1])/.15))
    door(c,360,850,.92,t,3*math.sin(t*60)*p)
    if k1>0:       # cabin air presses the door flat
        for q in range(26):
            r=random.Random(q);u=(t*1.3+r.random())%1;an=r.random()*6.28;d=520*(1-u)+90;circ(c,360+d*math.cos(an)*.62,850+d*math.sin(an)*.9,13,YEL,k1*math.sin(math.pi*u))
    hy=850+.92*20;handle(c,360,hy,.92,-.05-.10*p);hxx=360+.92*112;puller(c,hxx,hy-10*p,.35+.75*p,1,t)
    head(c,'Could someone open','the door mid-flight?',1-k1)
    if k1>0:
        c.save();c.translate(540,345);z=1.5-.5*k1;c.rotate(-.05);c.scale(z,z);n=22;c.move_to(400,0)
        for q in range(1,2*n): an=q*math.pi/n;m=1 if q%2==0 else .8;c.line_to(400*m*math.cos(an),165*m*math.sin(an))
        c.close_path();c.set_source_rgba(*hx(YEL,k1));c.fill_preserve();c.set_line_width(13);c.set_source_rgba(*hx(K,k1));c.stroke();txt(c,'NOPE.',0,54,150,hx(K,k1));c.restore()
    else: pass
def grid(c,x,y,s,fill,t):          # door face divided in squares; fill 0..1 turns them red
    c.save();c.translate(x,y);c.scale(s,s);box(c,-255,-440,510,880,95,'b9b0a0',12);rr(c,-215,-400,430,800,75);c.set_source_rgba(*hx('fffaf0'));c.fill_preserve();c.save();c.clip()
    nx,ny=42,74;cw,ch=430/42,800/74     # true count for a 42 x 74 inch door
    for q in range(ny):
        for m in range(nx):
            z=(q+((m*7+q*3)%5)*1.6)/(ny+7);f=ez((fill-z)*9)
            if f>0: c.rectangle(-215+m*cw,-400+q*ch,cw+.6,ch+.6);c.set_source_rgba(*hx(RED,f));c.fill()
    c.set_line_width(1.3);c.set_source_rgba(*hx(K,.4))
    for m in range(nx+1): c.move_to(-215+m*cw,-400);c.line_to(-215+m*cw,400)
    for q in range(ny+1): c.move_to(-215,-400+q*ch);c.line_to(215,-400+q*ch)
    c.stroke();c.restore();rr(c,-215,-400,430,800,75);c.set_line_width(12);c.set_source_rgba(*hx(K));c.stroke();c.restore()
def s2(c,t):
    k=t-A[2];flat(c,CYN);tone(c,'ffffff',0,900,15,.5,1);tone(c,'1d7f9c',900,1920,17,.6)
    grid(c,300,870,.88,0,t);m=ez((k-1.0)/.5)
    w=430/42*.88;sx,sy=300-215*.88+22*w,870-400*.88+37*800/74*.88
    X,Y,Q=560+0*m,720,420    # magnified square
    if m>0:
        for (a,b),(d,e) in(((sx,sy),(X,Y)),((sx,sy+w),(X,Y+Q))): c.move_to(a,b);c.line_to(a+(d-a)*m,b+(e-b)*m);c.set_line_width(8);c.set_source_rgba(*hx(K,m));c.stroke()
    c.rectangle(sx,sy,w,w);c.set_source_rgba(*hx(RED));c.fill_preserve();c.set_line_width(6);c.set_source_rgba(*hx(K));c.stroke()
    c.new_sub_path();c.arc(sx+w/2,sy+w/2,24+3*math.sin(t*7),0,7);c.set_line_width(8);c.set_source_rgba(*hx(RED));c.stroke()
    if m>0:
        q=Q*m;pr=ez((k-2.95)/.18);c.rectangle(X,Y+(Q-q)/2,q,q);c.set_source_rgba(*hx('fffaf0'));c.fill_preserve();c.set_line_width(13);c.set_source_rgba(*hx(K));c.stroke()
        if m>.95:
            txt(c,'1 inch',X+Q/2,Y+Q-28,46,hx(K));c.set_line_width(7);c.move_to(X+40,Y+Q-84);c.line_to(X+Q-40,Y+Q-84);c.set_source_rgba(*hx(K));c.stroke()
            for q in range(9):    # cabin air hits the square
                u=(t*1.5+q/9)%1;a=q*2.4;d=250*(1-u);circ(c,X+Q/2+d*math.cos(a),Y+170+d*math.sin(a)*.6,14,YEL,(1-pr)*math.sin(math.pi*u))
            if pr>0:
                y=Y+160-500*(1-pr);c.save();c.translate(X+Q/2,y);z=1;c.new_sub_path();c.arc(0,-98,52,0,7);c.set_line_width(38);c.set_source_rgba(*hx(K));c.stroke()
                poly(c,((-118,-70),(118,-70),(156,140),(-156,140)),RED,13);txt(c,'8 lb',0,72,104,(1,1,1,1));c.restore()
    pill(c,'UP TO 8 POUNDS',540,320,72,K,YEL,ez((k-3.0)/.2));pill(c,'on every square inch',540,430,52,PAP,K,ez((k-3.2)/.2)) 
    if k<2.9: pill(c,'EVERY SQUARE INCH',540,320,72,PAP,K,ez((k-1.0)/.25)*(1-ez((k-2.75)/.15)))
def s3(c,t):
    k=t-A[3];u=ez((k-.25)/2.0);flat(c,YEL);tone(c,'ff9a2e',500,1920,19,.75)
    sh=5*u*math.sin(t*47)*(1-ez((k-2.4)/.4));grid(c,540+sh,900,.84,u*1.3,t)
    for q in range(12):      # each square inch adds its share to the total
        v=(k*.95+(q//2)/6+(q%2)/12)%1;sd=-1 if q%2 else 1;x=540+sd*(330+70*((q*.618)%1));y=1230-760*v
        txt(c,'+8 lb',x,y,58,hx(K,ez(v/.15)*(1-ez((v-.75)/.25))*ez(k/.3)*(1-ez((k-2.5)/.4))))
    big(c,f'{int(20000*u/500)*500:,}{"+" if u>.99 else ""} lb',400,170,'ffffff',1)
def car(c,x,y,s,col):
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(-150,20);c.curve_to(-152,-25,-140,-34,-98,-40);c.line_to(-58,-92);c.curve_to(-50,-100,-40,-102,-28,-102);c.line_to(42,-102);c.curve_to(56,-102,62,-98,70,-88);c.line_to(102,-42);c.curve_to(145,-36,152,-24,150,20);c.close_path()
    c.set_source_rgba(*hx(col));c.fill_preserve();c.set_line_width(11);c.set_line_join(1);c.set_source_rgba(*hx(K));c.stroke()
    poly(c,((-76,-42),(-44,-84),(-4,-84),(-4,-42)),'d8f1f8',6);poly(c,((12,-42),(12,-84),(46,-84),(78,-42)),'d8f1f8',6)
    for w in(-86,86): circ(c,w,22,35,K);circ(c,w,22,15,'d8cdb9')
    circ(c,140,-10,9,YEL);c.restore()
def s4(c,t):
    k=t-A[4];burst(c,540,1000,PAP,'efe3c8',t);tone(c,CYN,1000,1920,18,.7)
    n=sum(ez((k-.35-q*.33)/.18) for q in range(6));sq=8*math.exp(-((k*3)%1)*5)*(k<2.4)
    # door lying flat, seen edge-on, on two blocks
    box(c,110,1130+sq,860,56,26,'fffaf0',12);box(c,190,1190,90,85,8,K);box(c,800,1190,90,85,8,K);pill(c,'ONE DOOR',540,1262,42,K,'ffffff',1)
    for q,(x,y) in enumerate(((340,1072),(740,1072),(340,906),(740,906),(340,740),(740,740))):
        d=ez((k-.35-q*.33)/.18)
        if k>.35+q*.33-.02: car(c,x,y-900*(1-d)+sq,1.13,(RED,CYN,YEL,'5a8f5c','e87fa0','f08a3c')[q])
    big(c,f'~{max(1,round(n))} car{"s" if round(n)>1 else ""}',380,190,YEL,ez((k-.3)/.15))
def s5(c,t):
    k=t-A[5];flat(c,'2c2350');c.rectangle(0,0,540,H);c.set_source_rgba(*hx('f0573f'));c.fill()
    # cross-section seen from the side: cabin left, sky right
    r=random.Random(4)
    for q in range(75): x,y=r.uniform(20,470),r.uniform(420,1185);circ(c,x+12*math.sin(t*3+q),y+12*math.cos(t*2.6+q*2),11,YEL)
    for q in range(9): x,y=r.uniform(700,1060),r.uniform(420,1185);circ(c,x+12*math.sin(t*3+q),y+12*math.cos(t*2+q*2),11,YEL,.9)
    inn=70*ez((k-1.6)/.7)*(1-ez((k-3.7)/.25));x=540-inn;hit=ez((k-3.85)/.12)*(1-ez((k-4.6)/.5))
    for y0,y1,e in((-40,470,1),(1090,1960,-1)):   # fuselage wall, bevelled opening: wider on the cabin side
        if e==1: P=((470,y0),(610,y0),(610,y1+38),(470,y1-38))
        else: P=((470,y1),(610,y1),(610,y0-38),(470,y0+38))
        poly(c,P,'9aa0b5',13)
    poly(c,((x-64,434),(x+64,510),(x+64,1050),(x-64,1126)),'fffaf0',13)
    if hit>0:
        for s in(500,1060): 
            for q in range(5): an=-.9+q*.45;c.move_to(640+20*math.cos(an),s+20*math.sin(an));c.line_to(640+(20+70*hit)*math.cos(an),s+(20+70*hit)*math.sin(an))
        c.set_line_width(10);c.set_line_cap(1);c.set_source_rgba(1,1,1,hit);c.stroke()
    a1=on(k,1.5,3.45,.2);arr(c,430-inn,780,-250,0,'ffffff',a1,26);pill(c,'MUST MOVE IN FIRST',270 if 0 else 540,350,60,PAP,K,a1)
    a2=ez((k-3.6)/.2)
    for q in range(3): arr(c,150+18*math.sin(t*9),620+q*160,280,0,K,a2,28)
    pill(c,'AIR JAMS IT SHUT',540,350,66,K,YEL,ez((k-3.75)/.2)*(1-ez((k-5.7)/.2)))
    lab=1-ez((k-5.6)/.2);txt(c,'CABIN',40,1250,46,(1,1,1,lab),0);txt(c,'SKY',1040,1250,46,(1,1,1,lab),1)
    d=ez((k-5.65)/.35)                             # drain plug card slides up over it
    if d>0:
        c.save();c.translate(0,1500*(1-d));c.rectangle(0,0,W,H);c.set_source_rgba(*hx('f0573f'));c.fill();box(c,90,470,900,790,50,PAP,14);c.save();rr(c,97,477,886,776,44);c.clip()
        c.rectangle(90,640,900,360);c.set_source_rgba(*hx(CYN));c.fill()
        for q in range(-1,9): c.new_sub_path();c.arc(90+q*120+(t*60)%120,640,36,0,math.pi)
        c.set_source_rgba(*hx(PAP));c.fill();c.restore()
        poly(c,((97,1000),(400,1000),(450,1100),(97,1100)),'9aa0b5',12);poly(c,((983,1000),(680,1000),(630,1100),(983,1100)),'9aa0b5',12)
        poly(c,((402,985),(678,985),(628,1095),(452,1095)),RED,12);c.new_sub_path();c.arc(540,940,34,0,7);c.set_line_width(12);c.set_source_rgba(*hx(K));c.stroke()
        for x_ in(300,540,780): arr(c,x_,700+10*math.sin(t*8),0,170,K,1,22)
        pill(c,'LIKE A DRAIN PLUG',540,350,70,K,YEL,1);txt(c,'water pushes down',540,1215,42,hx(K));c.restore()
def s6(c,t):
    k=t-A[6];flat(c,'24222e');tone(c,'000000',0,1920,13,.35);box(c,70,440,940,820,44,'3a3846',12)
    for x in(112,968):
        for y in(482,1218): circ(c,x,y,15,K);c.move_to(x-9,y);c.line_to(x+9,y);c.set_line_width(4);c.set_source_rgba(*hx('8d8a9c'));c.stroke()
    box(c,150,520,780,560,26,'0c1a1e',12)
    c.save();rr(c,150,520,780,560,26);c.clip();c.translate(540,812);c.rotate(0)
    c.move_to(0,-262);c.curve_to(46,-250,62,-200,62,-150);c.line_to(62,300);c.line_to(-62,300);c.line_to(-62,-150);c.curve_to(-62,-200,-46,-250,0,-262);c.close_path();c.set_source_rgba(*hx('17383f'));c.fill_preserve();c.set_line_width(6);c.set_source_rgba(*hx('6fe0c8'));c.stroke()
    for s in(-1,1): c.move_to(s*62,35);c.line_to(s*380,140);c.line_to(s*380,185);c.line_to(s*62,160)
    c.stroke();c.restore()
    warn=ez((k-1.05)/.12);bl=.6+.4*math.sin(t*2*math.pi*1.6)
    for n,(x,y) in enumerate(((-62,-140),(62,-140),(-62,-40),(62,-40),(-62,222),(62,222))):
        bad=n==1 and warn>0;s=-1 if x<0 else 1;col='ff4b3e' if bad else '5be08a';box(c,540+x-13,812+y-34,26,68,8,col,0,bl if bad else 1)
        txt(c,'CHECK' if bad else 'LOCKED',540+s*100,812+y+13,34,hx(col),0 if s>0 else 1)
    box(c,300,1112,480,112,22,'ff4b3e' if warn else '55222a',10,1);txt(c,'DOOR',540,1190,72,(1,1,1,1 if warn else .3))
    if warn: c.new_sub_path();c.arc(540+62,812-140,52+26*((t*1.6)%1),0,7);c.set_line_width(8);c.set_source_rgba(*hx('ff4b3e',1-(t*1.6)%1));c.stroke()
    pill(c,'COCKPIT WARNING',540,330,70,YEL,K,ez((k-.75)/.2))
def s7(c,t):
    k=t-A[7];burst(c,540,1250,RED,'c2212f',t);c.rectangle(0,1275,W,H);c.set_source_rgba(*hx(K));c.fill()
    u=ez((k-1.0)/.9);g=ez((k-.2)/.5);bx=700
    box(c,170,1275-26*g,200,26*g+6,4,YEL,10)              # you
    box(c,600,1275-700*u,300,700*u+6,10,CYN,12)
    if u>.05:
        for q in range(40):
            r=random.Random(q);y=1262-r.random()*680
            if y>1275-700*u+24: circ(c,625+r.random()*250+6*math.sin(t*4+q),y,10,'ffffff')
    # small person standing on their bar, looking up
    y=1249;limb(c,((240,y-14),(262,y-90)),24,'2f5d8c');limb(c,((300,y-14),(278,y-90)),24,'2f5d8c');limb(c,((270,y-100),(270,y-180)),50,YEL);limb(c,((270,y-178),(332,y-140),(318,y-216)),17,YEL);circ(c,270,y-250,44,K);circ(c,270,y-250,37,'c98a5e');hair(c,270,y-250,37)
    c.set_source_rgba(*hx(K));c.new_sub_path();c.arc(284,y-256,5,0,7);c.fill();c.new_sub_path();c.arc(300,y-256,5,0,7);c.fill();c.new_sub_path();c.arc(292,y-234,7,0,7);c.fill()
    pill(c,'YOU',270,900,62,PAP,K,g);pill(c,'AIR',750,1275-700*u-60,62,PAP,K,ez((k-1.5)/.3));head(c,'Human vs. air?','Air wins.',ez((k-.1)/.25))
def scene(c,t,i): s0(c,t,i) if i<2 else (s2,s3,s4,s5,s6,s7)[i-2](c,t)
GROUP=[0,0,2,3,4,5,6,7]
