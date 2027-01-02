from kit import *
# ================= CABIN DINGS: a 1970s screen-print poster. Five flat inks, halftone dots, cartoon people.
CR,TA,MU,TE,BR,PK='f7e8c9','e5602b','f3b02f','1d7874','3a2117','f2a48b'
def at(i,w): s=T[i][2];return A[i]+(T[i][1]-A[i])*s.index(w)/len(s)
def F(c,h,a=1): c.set_source_rgba(*hx(h,a));c.fill()
def St(c,h,w,a=1): c.set_line_width(w);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgba(*hx(h,a));c.stroke()
def P(c,pts):
    c.new_path();c.move_to(*pts[0])
    for p in pts[1:]: (c.curve_to if len(p)==6 else c.line_to)(*p)
    c.close_path()
def O(c,x,y,r): c.new_path();c.arc(x,y,r,0,7)
def box(c,x,y,w,h,r,col,o=None,ow=9):
    rr(c,x,y,w,h,r)
    if o: c.set_source_rgba(*hx(col));c.fill_preserve();St(c,o,ow)
    else: F(c,col)
def bg(c,col): c.set_source_rgba(*hx(col));c.paint()
def dots(c,x,y,w,h,col,up=1,st=34,mx=15):   # halftone fade
    for j in range(int(h/st)+1):
        q=j*st/h;q=q if up else 1-q
        for i in range(int(w/st)+2):
            r=mx*(1-q)
            if r>1: c.new_sub_path();c.arc(x+i*st+(j%2)*st/2,y+h-j*st if up else y+j*st,r,0,7)
    F(c,col)
def rays(c,x,y,n,rot,col,R=1800):
    for i in range(n):
        a=rot+i*2*math.pi/n;b=a+math.pi/n;P(c,[(x,y),(x+R*math.cos(a),y+R*math.sin(a)),(x+R*math.cos(b),y+R*math.sin(b))]);F(c,col)
def T2(c,s,x,y,sz,k,col=CR,ol=BR,rot=0,ow=.2):
    if k<=0:return
    k=ez(k);c.save();c.translate(x,y);c.rotate(rot);z=.7+.3*k+.12*math.sin(math.pi*k);c.scale(z,z);c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(sz);w=c.text_extents(s)[4];q=min(1,980/w);c.scale(q,q)
    c.move_to(-w/2+sz*.05,sz*.05);c.text_path(s);St(c,ol,sz*ow,k);c.move_to(-w/2,0);c.text_path(s);c.set_line_width(sz*ow);c.set_line_join(1);c.set_source_rgba(*hx(ol,k));c.stroke_preserve();F(c,col,k);c.restore()
def rings(c,x,y,age,col,r0=90,n=3,sp=430,w=20,life=1.3,a0=0,a1=7):
    for j in range(n):
        q=age-j*.16
        if 0<q<life: c.new_path();c.arc(x,y,r0+sp*q,a0,a1);St(c,col,w*(1-q/life)+2,1-(q/life)**2)
def burst(c,s,x,y,z,age,col=MU,fg=TA,life=9,rot=-.08):
    if age<0 or age>life:return
    k=ez(age/.14);a=1-ez((age-life+.2)/.2);c.save();c.translate(x,y);c.rotate(rot+.04*math.sin(age*9)*math.exp(-age*2));c.scale(z*(.5+.5*k),z*(.5+.5*k))
    for d,cc in((14,BR),(0,col)):
        c.new_path()
        for q in range(32): r=1 if q%2==0 else .78;c.line_to(260*r*math.cos(math.pi*q/16)+d,165*r*math.sin(math.pi*q/16)+d)
        c.close_path();F(c,cc,a)
    c.restore();c.save();c.translate(x,y);c.rotate(rot);c.scale(z*(.5+.5*k),z*(.5+.5*k));txt(c,s,0,40,112,hx(fg,a));c.restore()
SK=('c98158','f0b98d','7a4a32','e0a078')
def person(c,x,y,s,sk,hair,shirt,st=0,look=(0,0),mouth=0,crew=0,blink=0):   # bust, chin near y
    c.save();c.translate(x,y);c.scale(s,s)
    if st==1: P(c,[(-88,-120),(-96,-10,-104,40,-84,70),(84,70),(104,40,96,-10,88,-120)]);F(c,hair)   # long hair behind
    P(c,[(-150,250),(-150,120,-110,62,-34,52),(34,52),(110,62,150,120,150,250)]);F(c,shirt)
    rr(c,-30,0,60,74,20);F(c,sk);P(c,[(-30,34),(0,52,0,52,30,34),(30,26),(-30,26)]);F(c,BR,.35)
    if crew: P(c,[(-44,56),(44,56),(20,92),(54,150),(8,128),(-26,156),(-16,92)]);F(c,TA)
    rr(c,-76,-150,152,186,74);F(c,sk)
    for m in(-1,1): O(c,m*78,-52,16);F(c,sk)
    lx,ly=look
    for m in(-1,1):
        O(c,m*30+lx*4,-64+ly*6,17);F(c,'ffffff')
        if blink: P(c,[(m*30-18,-84),(m*30+18,-84),(m*30+18,-62),(m*30-18,-62)]);F(c,sk)
        O(c,m*30+lx*10,-64+ly*13,9);F(c,BR);c.new_path();c.move_to(m*30-17,-96+ly*8);c.curve_to(m*30-6,-104+ly*8,m*30+6,-104+ly*8,m*30+17,-96+ly*8);St(c,BR,6)
    c.new_path();c.move_to(-4,-46);c.line_to(-9,-28);c.line_to(4,-28);St(c,BR,4,.55)
    if mouth>0: c.save();c.translate(0,2);c.scale(1,.35+.75*mouth);O(c,0,0,17);F(c,BR);c.restore()
    else: c.new_path();c.move_to(-20,-4);c.curve_to(-8,9,8,9,20,-4);St(c,BR,6)
    if st==0: P(c,[(-80,-84),(-92,-180,-20,-184,10,-176),(80,-176,90,-120,80,-84),(64,-110,50,-128,20,-126),(-20,-122,-60,-124,-80,-84)]);F(c,hair)
    if st==1: P(c,[(-84,-60),(-96,-190,96,-190,84,-60),(70,-100,30,-128,-20,-128),(-50,-126,-74,-96,-84,-60)]);F(c,hair)
    if st==2:
        for q in range(9): an=math.pi+math.pi*q/8;O(c,78*math.cos(an),-92+68*math.sin(an),33);F(c,hair)
    if crew: P(c,[(-52,-150),(-46,-192,46,-196,56,-154),(20,-168,-20,-166,-52,-150)]);F(c,TE);c.rectangle(-52,-160,106,9);F(c,MU)
    c.restore()
def grille(c,x,y,r,age):
    j=6*math.exp(-age*5)*math.sin(age*70) if age>0 else 0
    O(c,x+12,y+14,r+26);F(c,BR);O(c,x,y,r+26);F(c,MU);O(c,x+j,y,r);F(c,BR)
    for a in range(4):
        for q in range(max(1,a*6)): an=q*2*math.pi/max(1,a*6);c.new_sub_path();c.arc(x+j+a*r*.24*math.cos(an),y+a*r*.24*math.sin(an),r*.07,0,7)
    F(c,CR)
DG=(.18,1.5)
def s0(c,t):
    bg(c,TA);rays(c,540,590,14,t*.10,'ee7a3c');ag=min([t-x for x in DG if t>=x] or [-1])
    rings(c,540,610,ag,CR,150);grille(c,540,610,125,ag)
    dots(c,0,980,W,330,'c44a1c',1)
    for q,x in enumerate((175,540,905)):
        b=16*math.exp(-max(0,ag)*5)*abs(math.sin(ag*12)) if ag>0 else 0;rr(c,x-170,1010,340,520,70);F(c,TE);rr(c,x-170,1010,340,40,20);F(c,'2b9a94')
        person(c,x,1185-b,1.0,SK[q],(BR,'8d3b1a','20130d')[q],(MU,CR,PK)[q],(0,1,2)[q],((1,-1),(0,-1),(-1,-1))[q],.7*math.exp(-max(0,ag-.1)*.8))
    c.rectangle(0,1310,W,700);F(c,BR)
    for x,tt,xx,r in((DG[0],0,250,-.14),(DG[1],0,835,.1)): burst(c,'DING!',xx,780,.72,t-x,MU if r<0 else CR,TA,1.25 if r<0 else 1.2,r)
    k=t-at(0,'not for you')+.55   # envelope drops in
    if k>0:
        e=ez(k/.25);c.save();c.translate(540,800-420*(1-e));c.rotate(-.05+.25*(1-e));box(c,-280,-165,560,330,18,CR,BR,12);c.new_path();c.move_to(-276,-158);c.line_to(0,30);c.line_to(276,-158);St(c,BR,10);txt(c,'TO: THE CREW',0,120,66,hx(TA));O(c,0,20,38);F(c,TA);c.restore()
    T2(c,'What does that',540,290,92,1);T2(c,'DING really mean?',540,395,100,1,MU)
def fin(c,x,y,col,col2,s=1):
    c.save();c.translate(x,y);c.scale(s,s);P(c,[(-120,240),(-60,-40),(-40,-120,-10,-170,40,-180),(120,-184),(110,-120,120,100,140,240)]);c.set_source_rgba(*hx(col));c.fill_preserve();c.save();c.clip();O(c,30,60,90);F(c,col2);c.rectangle(-200,150,400,26);F(c,col2);c.restore();c.restore()
def s1(c,t):
    k=t-A[1];bg(c,CR);dots(c,0,0,W,560,MU,0,40,16)
    for q,(y,col,c2,pat,n) in enumerate(((520,TA,MU,((0,0),),'AIRLINE A'),(785,TE,CR,((0,0),(.26,0)),'AIRLINE B'),(1050,BR,PK,((0,-1),(.3,1)),'AIRLINE C'))):
        a=ez((k-.1-q*.25)/.3);c.save();c.translate(-700*(1-a),0);box(c,50,y-110,980,232,40,('fff6e2','fff6e2','fff6e2')[q],BR,9);c.save();rr(c,54,y-106,972,224,36);c.clip();fin(c,200,y+10,col,c2,.62);c.restore()
        txt(c,n,330,y-45,44,hx(BR),0)
        ph=(k-.9-q*.55);ph=ph%1.9 if ph>0 else -1
        for j,(d,hl) in enumerate(pat):
            x=430+j*190;yy=y+40+hl*26;ag=ph-d;O(c,x,yy,36+(14*math.exp(-ag*5) if ag>0 else 0));F(c,col if ag>0 else 'dcc9a3');
            if ag>0: rings(c,x,yy,ag,col,44,2,90,8,.7)
        txt(c,('ding','ding ding','ding dong')[q],985,y+55,52,hx(col),1);c.restore()
    T2(c,'NO UNIVERSAL CODE',540,330,92,(k-.15)/.25,TA,CR)
def belt(c,x,y,s,col):   # our own seat belt icon
    c.save();c.translate(x,y);c.scale(s,s);P(c,[(-150,-34),(-40,-20),(-40,28),(-150,14)]);F(c,col);P(c,[(150,-34),(64,-20),(64,28),(150,14)]);F(c,col);rr(c,-46,-42,96,88,14);c.set_line_width(14);c.set_source_rgba(*hx(col));c.stroke();c.rectangle(-22,-14,48,32);F(c,col);c.restore()
def s2(c,t):
    k=t-A[2];a2=at(2,'the seat belt');a3=at(2,'someone');bg(c,TE);rays(c,540,300,18,t*.06,'238682')
    o=ez((t-a2)/.2);o3=ez((t-a3-.35)/.15)
    T2(c,'1 DING',540,350,150,(t-at(2,'one ding'))/.2,MU);rings(c,540,300,t-at(2,'one ding'),CR,220,2,400,14,1.1)
    od=at(2,'one ding');g=1-ez((t-a2+.3)/.3)
    if g>0: c.save();c.translate(540,760);c.scale(g,g);grille(c,0,0,190,t-od);c.restore()
    if t<od: T2(c,'ON MANY FLIGHTS',540,350,100,k/.2,CR)
    e=ez((t-a2+.25)/.3)
    if e>0:
        c.save();c.translate(-900*(1-e),0);box(c,70,470,940,350,50,BR,CR,10);box(c,120,520,420,250,34,MU if o>.5 else '5a3a2b');belt(c,330,645,1.15,BR if o>.5 else '7b5644')
        if o>.5: rings(c,330,645,t-a2,MU,230,2,260,12,.8)
        txt(c,'SEAT BELT',775,630,66,hx(CR));txt(c,'SIGN',775,710,66,hx(CR));c.restore()
    e=ez((t-a3+.25)/.3)
    if e>0:
        c.save();c.translate(900*(1-e),0);box(c,70,870,940,370,50,CR,BR,10);O(c,320,1055,120);F(c,BR);O(c,320,1055,104-6*o3);F(c,MU if o3>.5 else 'd8c49c');person(c,320,1070,.42,BR if o3>.5 else '9c8663',BR if o3>.5 else '9c8663',BR if o3>.5 else '9c8663',0) if 0 else None
        col=BR if o3>.5 else '9c8663';O(c,320,1022,24);F(c,col);P(c,[(270,1112),(270,1060,296,1052,320,1052),(344,1052,370,1060,370,1112)]);F(c,col)
        if o3>.5: rings(c,320,1055,t-a3-.35,TA,130,2,220,12,.8)
        u=1-ez((t-a3+.1)/.4);d=8*o3;hx0,hy0=330+190*u,1090+150*u-d   # pointing hand
        c.save();c.translate(hx0+30,hy0+10);c.rotate(-.5);rr(c,-24,0,48,150,24);c.set_source_rgba(*hx(SK[0]));c.fill_preserve();St(c,BR,7);rr(c,-40,105,120,110,36);c.set_source_rgba(*hx(SK[0]));c.fill_preserve();St(c,BR,7);c.restore()
        box(c,560,905,420,300,20,CR);txt(c,'CALL',775,1045,66,hx(BR));txt(c,'BUTTON',775,1125,66,hx(BR));c.restore()
def handset(c,x,y,s,f):
    c.save();c.translate(x,y);c.scale(s*f,s);c.rotate(.15);[(rr(c,*b),c.set_source_rgba(*hx(BR)),c.set_line_width(12),c.stroke()) for b in((-20,-70,40,140,18),(-34,-82,50,46,16),(-34,36,50,46,16))];[(rr(c,*b),F(c,MU)) for b in((-20,-70,40,140,18),(-34,-82,50,46,16),(-34,36,50,46,16))];c.restore()
def s3(c,t):
    k=t-A[3];bg(c,MU);dots(c,0,930,W,420,'e0922a',1,38,17)
    for q in range(7): c.new_path();c.arc(540,760,1100-q*130,math.pi,0);F(c,(PK,MU)[q%2],.55)
    rr(c,30,560,1020,720,90);F(c,BR);rr(c,46,576,988,688,78);F(c,CR)
    for q in range(4): rr(c,345+q*105,640,70,96,34);F(c,TE);rr(c,345+q*105,640,70,40,20);F(c,'8cc7bd')
    for q in range(3): rr(c,380+q*115,1010,80,250,26);F(c,TE);rr(c,372+q*115,985,62,86,22);F(c,'2b9a94')
    c.rectangle(46,1225,988,20);F(c,TA)
    sp=at(3,"That's");tk=.5+.5*math.sin(t*16)
    L=1 if sp<t<sp+1.1 else 0;R2=1 if t>=sp+1.1 else 0
    person(c,190,1010,1.0,SK[0],BR,TE,1,(1,0),L*tk*.7,1);person(c,890,1010,1.0,SK[3],'8d3b1a',TE,0,(-1,0),R2*tk*.7,1)
    handset(c,278,985,1,1);handset(c,802,985,1,-1)
    for x,y,f in((278,1065,1),(802,1065,-1)): c.new_path();c.move_to(x,y);c.curve_to(x+f*10,y+60,x+f*60,y+40,x+f*44,1250);St(c,BR,8)
    a=at(3,'ding dong');b=at(3,'dong')
    u=ez((t-a)/.35);v=ez((t-b)/.35)
    c.new_path();c.move_to(290,870);c.curve_to(400,760,680,760,790,870);c.set_dash([4,26]);St(c,TA,10,ez((t-a)/.2));c.set_dash([])
    for m,(x,y,al,ag,s,col) in enumerate(((430,800,u,t-a,'HIGH',TA),(650,880,v,t-b,'LOW',TE))):
        if al>0: rings(c,x,y,ag,col,60,2,200,12,.8);O(c,x+6,y+8,62*al);F(c,BR);O(c,x,y,62*al);F(c,col);txt(c,s,x,y+14,38,hx(CR,al))
    T2(c,'DING',340,390,140,(t-a)/.15,TA,CR,-.06);T2(c,'DONG',740,450,140,(t-b)/.15,TE,CR,.05)
def jet(c,x,y,s,rot,body=CR,ac=TA,win=BR):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    P(c,[(-250,-20),(-320,-150),(-262,-150),(-150,-34)]);F(c,ac);P(c,[(40,-26),(-40,-96),(-84,-96),(-50,-26)]);F(c,'d9c49b')
    P(c,[(-300,-28),(-240,-44),(190,-44),(262,-44,312,-16,314,4),(314,26,262,42,180,42),(-120,42),(-220,38,-280,0,-300,-28)]);F(c,body)
    P(c,[(-210,20),(312,10),(300,26,262,42,180,42),(-120,42),(-160,40,-190,32,-210,20)]);F(c,MU)
    for q in range(13): rr(c,-170+q*28,-20,14,20,6);F(c,win)
    P(c,[(246,-30),(282,-16),(294,-4),(250,-6)]);F(c,win)
    rr(c,-10,58,110,48,22);F(c,ac);P(c,[(80,18),(-130,130),(-172,130),(-60,18)]);F(c,'e3cfa6');P(c,[(-240,-10),(-320,26),(-350,26),(-296,-16)]);F(c,'e3cfa6');c.restore()
def s4(c,t):
    k=t-A[4];x0=at(4,'double');bg(c,'f6c56a')
    O(c,820,560,210);F(c,TA);O(c,820,560,160);F(c,'ee7a3c');O(c,820,560,110);F(c,MU)
    L=800;c.rectangle(0,L,W,1200);F(c,TE)
    for q,(x,y,z) in enumerate(((620,960,1),(250,1060,.8),(960,1085,.9))):
        x=(x-k*30*z)%1400-150
        for dx,rr_ in((-80,38),(-20,62),(56,50),(108,30)): O(c,x+dx*z,y-rr_*z*.5,rr_*z);F(c,'2b8f89')
        rr(c,x-120*z,y-30*z,260*z,44*z,20*z);F(c,'2b8f89')
    for q in range(2):
        c.new_path();c.move_to(0,2000)
        for x in range(0,1100,20): c.line_to(x,1225+q*50-34*math.sin(x/(150-q*40)+q*2+k*.15))
        c.line_to(W,2000);F(c,('186660','12504c')[q])
    c.new_path();c.move_to(0,L);c.line_to(W,L);c.set_dash([36,26]);St(c,CR,12);c.set_dash([])
    box(c,40,L+30,390,92,24,BR);txt(c,'10,000 FT',235,L+95,64,hx(CR))
    d=t-x0;u=d+2.2;X=230+120*u;Y=L-110*d*.9+10;X=min(X,760)
    for m,dt in enumerate((0,.38)): rings(c,X,Y,d-dt,(TA,BR)[m],200,1,420,26,1.2)
    jet(c,X,Y,.92,-.2);burst(c,'DING!',200,640,.62,d,CR,TA,9,-.12);burst(c,'DING!',500,440,.62,d-.38,CR,TE,9,.08)
    T2(c,'ON SOME AIRLINES',540,310,80,(k-.2)/.2,CR)
def s5(c,t):
    k=t-A[5];n=at(5,'no small');f=at(5,'Focus');bg(c,BR)
    P(c,[(60,800),(140,500),(510,470),(510,800)]);F(c,PK);P(c,[(1020,800),(940,500),(570,470),(570,800)]);F(c,PK)
    c.save();P(c,[(60,800),(140,500),(510,470),(510,800)]);c.line_to(570,800);c.line_to(570,470);c.line_to(940,500);c.line_to(1020,800);c.close_path();c.clip();O(c,540,830,190);F(c,TA)
    for q in range(5): xx=(q*330-k*60)%1650-300;rr(c,xx,600+q*37%150,240,40,20);F(c,CR,.85)
    c.restore();c.rectangle(510,460,60,340);F(c,BR)
    P(c,[(0,820),(200,770),(880,770),(1080,820),(1080,1330),(0,1330)]);F(c,TE)
    for q,x in enumerate((170,420,660,910)):
        box(c,x-95,835,190,170,26,BR,CR,7);O(c,x,920,58);c.set_line_width(8);c.set_source_rgba(*hx(MU));c.stroke();an=-1.2+.25*math.sin(t*1.3+q*2)+q*.5;c.new_path();c.move_to(x,920);c.line_to(x+46*math.cos(an),920+46*math.sin(an));St(c,TA,9)
    fo=ez((t-f)/.3);sm=1-ez((t-n)/.25)
    for m,x in((-1,265),(1,815)):   # pilots from behind, they turn to chat then face forward
        h=m*-26*sm;rr(c,x-180,1120,360,420,70);F(c,MU);P(c,[(x-160,1330),(x-150,1180,x-100,1150,x,1146),(x+100,1150,x+150,1180,x+160,1330)]);F(c,CR)
        rr(c,x-30+h*.4,1090,60,80,10);F(c,SK[(m+1)]);rr(c,x-84+h,960,168,180,78);F(c,SK[m+1]);P(c,[(x-86+h,1060),(x-94+h,930,x+94+h,930,x+86+h,1060),(x+50+h,1110,x-50+h,1110,x-86+h,1060)]);F(c,(BR,'','8d3b1a')[m+1])
        for g in(-1,1): rr(c,x+h+g*86-22,1020,44,74,20);F(c,TA)
        c.new_path();c.arc(x+h,1040,94,math.pi,0);St(c,TA,14)
        for g in(-1,1): c.rectangle(x+g*112-26,1190,52,12);F(c,MU);c.rectangle(x+g*112-26,1210,52,12);F(c,MU)
    c.rectangle(0,1310,W,620);F(c,BR)
    a=ez((k-.35)/.2)
    if a>0:
        for m,(x,y,w,s) in enumerate(((305,650,430,'Nice weekend?'),(790,560,390,'So, lunch?'))):
            kk=ez((k-.5-m*.8)/.2)
            if kk>0:
                fa=1-.0*fo;box(c,x-w/2,y-62,w,110,44,CR,BR,8);P(c,[(x-20,y+44),(x+30,y+44),(x-10 if m else x-10,y+92)]);F(c,CR);txt(c,s,x,y+12,52,hx(BR))
                z=ez((t-n-m*.12)/.18)
                if z>0: c.new_path();c.move_to(x-w/2-10,y+46);c.line_to(x-w/2-10+(w+20)*z,y+46-106*z);St(c,TA,22)
    T2(c,'BELOW 10,000 FT',540,310,88,(k-.1)/.2,CR,TE);T2(c,'NO SMALL TALK',540,415,84,(t-n)/.2,MU,TA)
def s6(c,t):
    k=t-A[6];bg(c,PK);u=at(6,'get up')
    for q in range(6): x=60+q*200-(k*10);rr(c,x,490,120,170,58);F(c,CR);rr(c,x+14,504,92,142,46);F(c,'8cc7bd');rr(c,x+14,590,92,40,18);F(c,CR)
    c.rectangle(0,690,W,26);F(c,TA);c.rectangle(0,716,W,14);F(c,MU)
    c.rectangle(0,1200,W,800);F(c,BR);c.rectangle(0,1200,W,16);F(c,TA)
    up=ez((t-u+.5)/.6);mv=max(0,t-u-.1);X=230+150*min(mv,1.9)
    # jump seat
    rr(c,40,840,40,360,14);F(c,TE);rr(c,40,1050,190,40,14);F(c,TE)
    y=935-90*up;leg=abs(math.sin(mv*6))*18 if mv>0 and mv<1.9 else 0
    for g in(-1,1): rr(c,X+g*34-20+g*leg*.8,y+190,40,1200-y-190-(leg if g>0 else 0),16);F(c,SK[2]);rr(c,X+g*34-24+g*leg*.8,1180-(leg if g>0 else 0),66,22,10);F(c,BR)
    person(c,X,y,1.0,SK[2],'20130d',TE,2,(1,0),0,1);rr(c,X-100,y+190,200,90*up+30,24);F(c,TE)
    CX=X+300
    c.new_path();c.move_to(X+80,y+130);c.curve_to(X+110,y+190,X+150,y+190,CX-118,905);St(c,TE,38);O(c,CX-116,905,22);F(c,SK[2])
    box(c,CX-120,900,270,262,20,CR,BR,9)
    for j in range(2): box(c,CX-96,940+j*106,222,86,12,(MU,TA)[j],BR,6);rr(c,CX-15,975+j*106,60,14,7);F(c,BR)
    for g in(-80,112): O(c,CX+g,1182,20);F(c,'15100d')
    for j,(dx,h,col) in enumerate(((-90,84,TA),(-42,66,TE),(10,92,MU),(62,70,'fff6e2'),(108,84,TA))): rr(c,CX+dx-18,900-h,36,h,8);c.set_source_rgba(*hx(col));c.fill_preserve();St(c,BR,6)
    T2(c,'ABOVE 10,000 FT',540,310,88,(k-.1)/.2,CR,TE);T2(c,'SERVICE CAN START',540,415,78,(t-u-.35)/.2,MU,BR)
def s7(c,t):
    k=t-A[7];bg(c,MU);rays(c,540,760,16,-t*.12,'f7c25a');m=at(7,'snacks');e=ez((t-at(7,'It might')+.1)/.4)
    ag=k-.5;rings(c,540,640,ag,TA,160,3,420);grille(c,540,640-300*e*0,118*(1-e)+.1,ag) if e<1 else None
    rr(c,90,1090,900,76,30);F(c,BR);rr(c,90,1074,900,70,30);F(c,CR);rr(c,120,1150,60,160,10);F(c,BR);rr(c,900,1150,60,160,10);F(c,BR)
    if e>0:
        x=360-700*(1-e);c.save();c.translate(x,840);c.rotate(-.05+.03*math.sin(t*5)*math.exp(-max(0,t-m)*2));P(c,[(-170,-240)]+[(-170+i*34,-240-(14 if i%2 else 0)) for i in range(11)]+[(184,0),(170,226)]+[(170-i*34,226+(12 if i%2 else 0)) for i in range(11)]+[(-184,0)]);c.set_source_rgba(*hx(TA));c.fill_preserve();St(c,BR,11)
        txt(c,'PRETZELS',0,-120,58,hx(CR));c.set_line_width(24);c.set_line_cap(1)
        for w,col in((36,BR),(22,'c9803a')): c.new_path();c.move_to(-50,150);c.curve_to(150,40,90,-90,0,10);c.curve_to(-90,-90,-150,40,50,150);St(c,col,w)
        c.restore()
        x=760+700*(1-e);P(c,[(x-115,720),(x+115,720),(x+88,1074),(x-88,1074)]);c.set_source_rgba(*hx('fff6e2'));c.fill_preserve();St(c,BR,11);P(c,[(x-104,800),(x+104,800),(x+84,1066),(x-84,1066)]);F(c,'8a3a1c')
        for q in range(9): yy=1050-((t*90+q*41)%235);O(c,x-60+q*37%125,yy,7);F(c,PK)
        for g,a in((-40,.2),(38,-.25)): c.save();c.translate(x+g,830);c.rotate(a);rr(c,-34,-34,68,68,12);F(c,'f6dcc8',.9);c.restore()
        c.new_path();c.move_to(x+20,1000);c.line_to(x+84,640);c.line_to(x+130,620);St(c,TE,20)
    T2(c,'DING!' if t<m-.1 else 'DING = SNACKS?',540,370,140 if t<m-.1 else 110,1 if t>m+.3 else ((k-.5)/.15 if t<m-.1 else (t-m+.1)/.2),TA,CR)
def scene(c,t,i): [s0,s1,s2,s3,s4,s5,s6,s7][i](c,t);c.new_path()
GROUP=list(range(8))
