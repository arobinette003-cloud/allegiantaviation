from kit import *
INK,CREAM,TEAL,CORAL,YEL,BRN='23304a','fff4e0','1fa39a','ff6f59','ffc93c','8a5a34'
def flat(c,a,b): c.set_source(lin(0,0,0,H,(0,*hx(a)),(1,*hx(b))));c.paint()
def poly(c,P,col,a=1): 
    c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path();c.set_source_rgba(*hx(col,a));c.fill()
def box(c,x,y,w,h,r,col,ol=0,a=1):
    rr(c,x,y,w,h,r);c.set_source_rgba(*hx(col,a))
    if ol: c.fill_preserve();c.set_line_width(ol);c.set_source_rgba(*hx(INK,a));c.stroke()
    else: c.fill()
def circ(c,x,y,r,col,a=1): c.arc(x,y,max(r,.1),0,7);c.set_source_rgba(*hx(col,a));c.fill()
def paper(c,x,y,s,rot,a=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.move_to(-34,-26);c.curve_to(-10,-40,10,-14,34,-28);c.line_to(30,24);c.curve_to(8,40,-12,12,-32,30);c.close_path();c.set_source_rgba(1,1,1,a);c.fill_preserve();c.set_line_width(4);c.set_source_rgba(*hx('b9c4d4',a));c.stroke();c.restore()
def stamp(c,s,x,y,sz,col,k,rot=-.13):
    if k<=0:return
    c.save();c.translate(x,y);c.rotate(rot);z=1.5-.5*k;c.scale(z,z);c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(sz);w=c.text_extents(s)[4]
    rr(c,-w/2-40,-sz*.72,w+80,sz*1.44,26);c.set_source_rgba(1,1,1,.95*k);c.fill_preserve();c.set_line_width(13);c.set_source_rgba(*hx(col,k));c.stroke();txt(c,s,0,sz*.35,sz,hx(col,k));c.restore()
def dial(c,x,y,r,v,lab,val,col,k):
    c.arc(x,y,r+16,0,7);c.set_source_rgba(*hx(INK));c.fill();circ(c,x,y,r,CREAM)
    for q in range(11):
        a=math.radians(150+24*q);c.move_to(x+math.cos(a)*r*.93,y+math.sin(a)*r*.93);c.line_to(x+math.cos(a)*r*.78,y+math.sin(a)*r*.78);c.set_line_width(6);c.set_source_rgba(*hx(INK));c.stroke()
    a0=math.radians(150);a1=math.radians(150+240*v/15*k);c.arc(x,y,r*.64,a0,a1);c.set_line_width(20);c.set_line_cap(0);c.set_source_rgba(*hx(col));c.stroke()
    c.move_to(x,y);c.line_to(x+math.cos(a1)*r*.72,y+math.sin(a1)*r*.72);c.set_line_cap(1);c.set_line_width(11);c.set_source_rgba(*hx(CORAL));c.stroke();circ(c,x,y,15,INK)
    txt(c,val,x,y+r*.72,38,hx(INK));pill(c,lab,x,y-r-52,46,INK,'ffffff',1)
_r=random.Random(5);IN=[(_r.uniform(0,1),_r.uniform(0,1),_r.random()*7) for _ in range(120)];OUTD=[(_r.uniform(0,1),_r.uniform(0,1),_r.random()*7) for _ in range(38)]
def bowl_top(c,t):
    flat(c,'ff9a7b','ff6f59')
    c.set_line_width(6);c.set_source_rgba(1,1,1,.22)
    for q in range(0,H,135): c.move_to(0,q);c.line_to(W,q)
    for q in range(0,W+1,135): c.move_to(q,0);c.line_to(q,H)
    c.stroke();x,y=540,850;f=t-.15
    c.save();c.translate(x,y);c.scale(1,1.12)
    circ(c,14,26,418,'000000',.18);circ(c,0,0,412,INK);circ(c,0,0,400,'ffffff');circ(c,0,0,306,INK)
    g=C.RadialGradient(0,-40,40,0,0,296)
    for p,h in((0,'3a4960'),(.35,'8d9db4'),(.75,'dfe7f0'),(1,'f8fbff')): g.add_color_stop_rgba(p,*hx(h))
    c.set_source(g);c.arc(0,0,296,0,7);c.fill()
    v=ez(f/.3)*(1-ez((f-1.45)/.4))
    for q in range(5):
        c.set_line_cap(1);c.set_line_width(15);c.set_source_rgba(*hx('35b8e0',.75*(.35+.65*v)));first=1
        for m in range(26):
            u=m/25;rr_=270*(1-u)+66*u;a=q*1.257+u*2.6+t*(1.5+6*v)
            (c.move_to if first else c.line_to)(rr_*math.cos(a),rr_*math.sin(a));first=0
        c.stroke()
    hole=62;circ(c,0,0,hole+12,'55677f');circ(c,0,0,hole,'0a1020')
    for q in range(4):
        u=cl((f-.12*q)/1.35);rad=(215-18*q)*(1-u**1.7);a=q*1.57+.6+7*u**1.5;s=(1.35-.95*u**2)
        if u<1: paper(c,rad*math.cos(a),rad*math.sin(a),s,a*1.4)
    c.restore()
    k=cl((f-1.4)/.35)
    if 0<k<1: c.arc(x,y,60+200*k,0,7);c.set_line_width(14*(1-k)+1);c.set_source_rgba(1,1,1,.8*(1-k));c.stroke()
    head(c,'You flush at 35,000 ft.','Where does it GO?',1)
def pipework(c,t,i):
    flat(c,'fff4e0','ffe2b8');x0=300;t3=t-A[3];op=ez((t3-1.35)/.25)*(1-ez((t-A[4]-1.35)/.2))
    box(c,-20,1015,W+40,50,0,'55677f');box(c,-20,1065,W+40,H,0,'2f4b7c')     # floor, hold below
    for q in range(6): box(c,40+q*190,1065,16,500,0,'27406b')
    # tank
    box(c,770,1105,270,185,44,'c9d5e4',10);
    lev=ez((t3-3.95)/.5);c.save();rr(c,776,1111,258,173,40);c.clip();c.rectangle(770,1290-60*lev,270,100);c.set_source_rgba(*hx(TEAL,.85));c.fill();c.restore()
    txt(c,'TANK',905,1180,42,hx(INK))
    # pipe: down from bowl, then along
    def pth():
        c.move_to(x0,860);c.line_to(x0,1130);c.curve_to(x0,1200,x0+20,1210,x0+80,1210);c.line_to(780,1210)
    for w,col in((84,INK),(64,'dbe6f1')): pth();c.set_line_width(w);c.set_line_cap(0);c.set_line_join(1);c.set_source_rgba(*hx(col));c.stroke()
    if op>0:
        pth();c.set_dash([34,46],-t*900);c.set_line_width(10);c.set_source_rgba(*hx(TEAL,.7*op));c.stroke();c.set_dash([])
    # toilet
    c.move_to(x0-205,640);c.line_to(x0+205,640);c.curve_to(x0+195,790,x0+110,850,x0+60,880);c.line_to(x0+75,1015);c.line_to(x0-75,1015);c.line_to(x0-60,880);c.curve_to(x0-110,850,x0-195,790,x0-205,640);c.close_path()
    c.set_source_rgba(*hx('ffffff'));c.fill_preserve();c.set_line_width(12);c.set_source_rgba(*hx(INK));c.stroke()
    c.move_to(x0-165,655);c.line_to(x0+165,655);c.curve_to(x0+150,770,x0+80,820,x0+32,850);c.line_to(x0+32,1015);c.line_to(x0-32,1015);c.line_to(x0-32,850);c.curve_to(x0-80,820,x0-150,770,x0-165,655);c.close_path();c.set_source_rgba(*hx('dbe6f1'));c.fill()
    box(c,x0-225,618,450,34,17,CORAL,9)
    c.save();c.translate(x0-190,615);c.rotate(-.12);box(c,-20,-330,34,330,16,CORAL,9);c.restore()
    # valve flap
    c.save();c.translate(x0-34,905);c.rotate(op*1.45);box(c,0,-9,68,18,8,'e23b3b' if op<.5 else '2ebd6b',4);c.restore()
    pill(c,'VALVE OPEN' if op>.5 else 'VALVE SHUT',x0+275,925,42,'2ebd6b' if op>.5 else 'e23b3b','ffffff',ez((t3-.5)/.3))
    # what goes down
    def pos(u):
        if u<.25: return x0,760+(u/.25)*370
        if u<.35: q=(u-.25)/.1;return x0+80*q*q,1130+80*(1-(1-q)**2)
        return x0+80+(u-.35)/.65*480,1210
    if i==3:
        for q in range(3):
            u=cl((t3-2.3-.16*q)/1.35);u=u**1.6
            if u<1: xx,yy=pos(u);paper(c,xx+((-42,0,42)[q]*(1-cl(u*5))),yy-(20 if q==1 else 0)*(1-cl(u*5)),.85-.2*cl(u*5),q+t*8*(u>0))
        kk=ez((t3-2.0)/.3)
        for q in(-1,0,1): arr(c,x0+q*105,420+14*math.sin(t*7)+ (0 if q else 25),0,150,TEAL,kk,20)
        pill(c,'CABIN AIR PUSHES IN',560,350,50,TEAL,'ffffff',kk);pill(c,'LOW PRESSURE',800,1040,40,'8fd8ff',INK,kk)
    else:
        k4=t-A[4]
        for d in(-1,1):
            for q in range(9):
                u=(k4*1.7+q/9)%1;al=ez(k4/.2)*(1-ez((k4-1.5)/.3));circ(c,x0+d*(158-125*u),668+165*u**1.4,9,'35b8e0',al)
        c.save();c.translate(775,560);k=ez(k4/.25);c.scale(k or .01,k or .01)   # one big droplet
        c.move_to(0,-120);c.curve_to(20,-60,85,0,85,55);c.curve_to(85,155,-85,155,-85,55);c.curve_to(-85,0,-20,-60,0,-120);c.close_path();c.set_source_rgba(*hx('35b8e0'));c.fill_preserve();c.set_line_width(12);c.set_source_rgba(*hx(INK));c.stroke();c.arc(-32,60,30,2,3.6);c.set_line_width(11);c.set_source_rgba(1,1,1,.9);c.stroke();c.restore()
        pill(c,'JUST A SMALL RINSE',540,350,58,'35b8e0',INK,ez((k4-.7)/.25))
def scene(c,t,i):
    k=t-S[i]
    if i==0: bowl_top(c,t)
    elif i==1:
        field(c,t,((0,'2aa7c9'),(.6,'9fe0e0'),(1,'fff1cf')),CL,((430,.8,20),(1010,1.1,60),(1450,2,120)));plane(c,540,690,1.0,0,0,None,0,t)
        for q in range(5):
            u=(k*.62+q/5)%1;a=1-ez((t-A[1]-1.4)/.3)
            if q%2: paper(c,330+30*math.sin(q*3)-150*u,780+430*u,.9,t*3+q,a*min(1,(1-u)*4))
            else: circ(c,330-150*u+20*q,780+430*u,17,BRN,a*min(1,(1-u)*4))
        kk=ez((t-A[1]-1.0)/.25);c.set_line_cap(1)
        for w,col in((62,'ffffff'),(40,'e23b3b')):
            c.set_line_width(w);c.set_source_rgba(*hx(col,kk));c.move_to(150,860);c.line_to(150+250*kk,860+290*kk);c.move_to(400,860);c.line_to(400-250*kk,860+290*kk);c.stroke()
        stamp(c,'MYTH',700,1010,150,'e23b3b',ez((t-A[1]-1.5)/.18))
    elif i==2:
        c.save();c.rectangle(0,0,520,H);c.clip();flat(c,'ffd98a','ff9f6b');c.restore()
        c.save();c.rectangle(560,0,520,H);c.clip();flat(c,'1b63b5','8fd0f2');c.restore()
        for pts,x0,al,col in((IN,20,1,CORAL),(OUTD,600,1,'ffffff')):
            for x,y,p in pts: circ(c,x0+x*460+10*math.sin(t*2.4+p),240+y*1010+10*math.cos(t*2+p*2),10,col,al*.95)
        box(c,515,-30,50,H+60,0,'8496b0',0)
        for q in range(12): circ(c,540,80+q*160,9,'55677f')
        m=ez((k-.25)/1.1);dial(c,265,800,178,10.9,'CABIN','~11 psi',TEAL,m);dial(c,815,800,178,3.5,'OUTSIDE','~3.5 psi',CORAL,m)
        pill(c,'THICKER AIR',265,1160,48,'ffffff',INK,ez((t-A[2]-2.4)/.25));pill(c,'THIN AIR',815,1160,48,'ffffff',INK,ez((t-A[2]-1.0)/.25))
    elif i in(3,4): pipework(c,t,i)
    elif i==5:
        flat(c,'0f766e','7fd6c2');z=ez((k-1.3)/1.1);s=1.06+1.0*z;x=540+(560)*z;y=760+20*z
        plane(c,x,y,s,0,1,None,0,t);X=lambda v:x+v*s;Y=lambda v:y+v*s
        c.move_to(X(300),Y(16));c.line_to(X(300),Y(34));c.line_to(X(-210),Y(34));c.move_to(X(30),Y(16));c.line_to(X(30),Y(34));c.move_to(X(-240),Y(16));c.line_to(X(-240),Y(28))
        for w,col in((13,INK),(8,'8fd8ff')): c.set_line_width(w*s);c.set_line_join(1);p=c.copy_path();c.set_source_rgba(*hx(col));c.stroke();c.append_path(p)
        c.set_line_width(3*s);c.set_dash([9*s,9*s],-t*150*s);c.set_source_rgba(*hx(TEAL));c.stroke();c.set_dash([])
        for v in(300,30,-240): box(c,X(v-13),Y(-30),26*s,48*s,5*s,TEAL,4);txt(c,'WC',X(v),Y(-1),15*s,(1,1,1,1))
        gl=.5+.5*math.sin(t*5);box(c,X(-272)-10*gl,Y(23)-10*gl,66*s+20*gl,24*s+20*gl,12*s,YEL,0,.45*z);box(c,X(-272),Y(23),66*s,24*s,10*s,YEL,5);txt(c,'TANK',X(-239),Y(40),15*s,hx(INK))
        pill(c,'SEALED TANK',735,330,66,YEL,INK,ez((t-A[5]-1.2)/.25))
        kk=z*ez((k-2.2)/.3);arr(c,X(-239),Y(125),0,-65*s,YEL,kk,20)
    elif i==6:
        c.set_source(lin(0,0,0,1190,(0,*hx('6a4fb3')),(.7,*hx('ff9f8a')),(1,*hx('ffd98a'))));c.paint();c.rectangle(0,1185,W,H);c.set_source_rgba(*hx('4a5166'));c.fill();c.rectangle(0,1185,W,10);c.set_source_rgba(*hx('6d7690'));c.fill()
        # rear fuselage
        poly(c,((390,480),(180,215),(300,215),(620,440)),CORAL)
        c.move_to(W+10,430);c.line_to(620,430);c.curve_to(420,440,250,480,120,530);c.curve_to(105,545,110,560,130,570);c.curve_to(330,690,560,800,760,810);c.line_to(W+10,810);c.close_path();c.set_source(lin(0,430,0,810,(0,*hx('ffffff')),(.6,*hx('e4eaf2')),(1,*hx('9fb0c6'))));c.fill()
        for q in range(5): rr(c,660+q*88,540,40,62,18);c.set_source_rgba(*hx(INK));c.fill()
        poly(c,((330,560),(560,560),(330,650),(230,650)),'c3cfdf')
        px,py=840,808;box(c,px-52,py-44,104,46,8,INK);circ(c,px,py-20,16,'c9d5e4')
        d=ez(k/1.3);tx=-620*(1-d);con=ez((t-A[6]-1.55)/.35);fl=ez((t-A[6]-2.1)/.3)
        c.save();c.translate(tx,0)
        box(c,50,1090,560,50,10,INK);box(c,60,905,370,190,60,TEAL,10);txt(c,'WASTE',245,1020,64,(1,1,1,1))
        c.move_to(445,1100);c.line_to(445,900);c.line_to(545,900);c.line_to(610,1005);c.line_to(625,1100);c.close_path();c.set_source_rgba(*hx(YEL));c.fill_preserve();c.set_line_width(10);c.set_source_rgba(*hx(INK));c.stroke();poly(c,((475,925),(535,925),(580,1005),(475,1005)),'bfe6f5')
        for wx in(150,330,535):
            circ(c,wx,1140,52,'1a2030');circ(c,wx,1140,24,'c9d5e4')
            for q in range(5): a=q*1.257+tx/52;circ(c,wx+13*math.cos(a),1140+13*math.sin(a),4,INK)
        c.restore()
        if con>0:
            hx_,hy=640+(px-640)*con,1080+(py-1080)*con
            def hose(): c.move_to(400,1060);c.curve_to(640,1230,hx_,1200,hx_,hy)
            for w,col in((46,INK),(32,'ff9a3c')): hose();c.set_line_width(w);c.set_line_cap(1);c.set_source_rgba(*hx(col));c.stroke()
            if fl: hose();c.set_dash([22,34],t*320);c.set_line_width(10);c.set_source_rgba(1,1,1,.85*fl);c.stroke();c.set_dash([])
        pill(c,'PUMPED OUT',790,330,56,TEAL,'ffffff',fl)
    else:
        flat(c,'2a3350','141a2e');box(c,60,430,960,830,40,'8b97ad',12);box(c,85,455,910,780,28,'6d7a92')
        for x in(110,970):
            for y in(480,1210): circ(c,x,y,13,'3a4560');c.move_to(x-8,y);c.line_to(x+8,y);c.set_line_width(4);c.set_source_rgba(*hx('a9b4c8'));c.stroke()
        for n,(x,y) in enumerate(((215,590),(430,590),(645,590),(860,590),(215,1120),(430,1120),(645,1120),(860,1120))):
            box(c,x-75,y-70,150,150,18,'39445e');box(c,x-20,y-34,40,78,20,'1a2030');up=n%3!=1;box(c,x-11,y-(40 if up else -2),22,48,11,'e8eef6');circ(c,x+50,y-46,9,('5be08a','ffc93c','5be08a')[n%3])
        bx,by=540,855;v=ez((t-A[7]-1.75)/.3)
        for q in range(12):   # guard stripes
            c.save();rr(c,bx-250,by-130,500,260,26);c.clip();poly(c,((bx-330+q*60,by+130),(bx-300+q*60,by+130),(bx-170+q*60,by-130),(bx-200+q*60,by-130)),YEL,.95);c.restore()
        box(c,bx-215,by-98,430,196,18,INK)
        sh=6*math.sin(t*22)*(1-v);circ(c,bx+sh,by-14,72,'7d1f1a',1-v);circ(c,bx+sh,by-24,70,'ff4b3e',1-v);txt(c,'DROP',bx+sh,by-10,40,(1,1,1,1-v));txt(c,'secret?',bx,by+88,36,(1,1,1,.8*(1-v)))
        if 0<v<1:
            for q in range(10): a=q*.628;circ(c,bx+(60+110*v)*math.cos(a),by-20+(60+70*v)*math.sin(a),24*(1-v),'ffffff',.8)
        head(c,'The secret','drop button?',1-ez((t-A[7]-1.9)/.2));stamp(c,"DOESN'T EXIST",bx,by,88,'e23b3b',ez((t-A[7]-2.1)/.18),-.07)
GROUP=[0,1,2,3,3,5,6,7]
