from kit import *
# ================= FUEL DUMP: printed comic-book look: thick ink lines, flat color, halftone dots, panels.
INK,PAP,YEL,COR,TEA,NAV,FUE,PNK,SKY,GRY='1a1423','fff4dc','ffc62e','f2503b','17a398','233067','ffb000','ff8fa3','8fd6e8','c9c3d6'
def shp(c,P,col,lw=9,a=1,cl_=True):
    c.new_path();c.move_to(*P[0])
    for p in P[1:]: (c.curve_to if len(p)==6 else c.line_to)(*p)
    if cl_: c.close_path()
    c.set_line_join(1);c.set_line_cap(1)
    if col: c.set_source_rgba(*hx(col,a));c.fill_preserve() if lw else c.fill()
    if lw: c.set_line_width(lw);c.set_source_rgba(*hx(INK,a));c.stroke()
def cir(c,x,y,r,col,lw=9,a=1):
    c.new_path();c.arc(x,y,max(r,.1),0,7);c.set_source_rgba(*hx(col,a));c.fill_preserve();c.set_line_width(lw);c.set_source_rgba(*hx(INK,a if lw else 0));c.stroke()
def bx(c,x,y,w,h,col,r=10,lw=9,a=1): c.new_path();rr(c,x,y,w,h,r);c.set_source_rgba(*hx(col,a));c.fill_preserve();c.set_line_width(lw);c.set_source_rgba(*hx(INK,a if lw else 0));c.stroke()
_H={}
def tone(c,base,dot,k=0,step_=30,y0=0,y1=H):   # flat color + halftone dots that grow downward (k=0) or upward (k=1)
    key=(base,dot,k,step_)
    if key not in _H:
        s=C.ImageSurface(C.FORMAT_ARGB32,W,H);d=C.Context(s);d.set_source_rgba(*hx(base));d.paint();d.set_source_rgba(*hx(dot))
        for j in range(H//step_+2):
            v=j*step_/H;v=1-v if k else v
            for i in range(W//step_+2): d.arc(i*step_+(j%2)*step_/2,j*step_,max(.1,step_*.62*v),0,7);d.fill()
        _H[key]=s
    c.save();c.rectangle(0,y0,W,y1-y0);c.set_source_surface(_H[key]);c.fill();c.restore()
def drop(c,x,y,r,col=FUE,a=1,lw=5): shp(c,((x,y-r*1.7),(x+r*.5,y-r*.8,x+r,y-r*.2,x+r,y+r*.2),(x+r,y+r*1.2,x-r,y+r*1.2,x-r,y+r*.2),(x-r,y-r*.2,x-r*.5,y-r*.8,x,y-r*1.7)),col,lw,a)
def top(c,x,y,s,rot=0,eng=4,col=PAP,trim=COR,lw=9):   # plane from above, nose up
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    for m in(-1,1):
        for ex,ey in (((150,-20),(262,52)) if eng==4 else ((150,-10),)): bx(c,m*ex-19,ey-60,38,80,GRY,14,lw)
        shp(c,((m*30,-90),(m*390,130),(m*398,176),(m*372,176),(m*170,92),(m*30,80)),col,lw)
        shp(c,((m*372,120),(m*390,130),(m*398,176),(m*372,176)),trim,lw)
        shp(c,((m*16,250),(m*140,330),(m*140,362),(m*14,335)),trim,lw)
    shp(c,((0,-370),(38,-350,46,-290,46,-220),(46,180),(40,270,20,340,0,390),(-20,340,-40,270,-46,180),(-46,-220),(-46,-290,-38,-350,0,-370)),col,lw)
    shp(c,((-26,-318),(-14,-336,14,-336,26,-318),(20,-296),(-20,-296)),NAV,lw*.6);shp(c,((-9,250),(9,250),(6,385),(-6,385)),trim,lw*.7)
    c.restore()
def side(c,x,y,s,rot=0,eng=2,gear=0,flip=1,lw=9,trim=COR,sq=0):   # plane from the side, nose right
    c.save();c.translate(x,y);c.scale(flip*s,s);c.rotate(rot)
    shp(c,((-300,-46),(-390,-200),(-318,-200),(-190,-56)),trim,lw)
    if gear:
        for gx in(-50,18,268): c.new_path();c.move_to(gx,30);c.line_to(gx,96-sq);c.set_line_width(16);c.set_source_rgba(*hx(INK));c.stroke();cir(c,gx-14,104-sq,22,GRY,lw);cir(c,gx+16,104-sq,22,GRY,lw)
    shp(c,((-410,-34),(-330,-58,-250,-62,-180,-62),(250,-62),(330,-62,396,-24,400,4),(396,34,330,50,250,50),(-170,50),(-270,44,-350,4,-410,-34)),PAP,lw)
    if eng==4: shp(c,((90,-62),(140,-96,250,-96,318,-52)),PAP,lw)
    c.save();c.new_path();c.rectangle(-350,8,744,14);c.set_source_rgba(*hx(trim));c.fill();c.restore()
    for q in range(16): c.new_path();rr(c,-210+q*30,-34,15,20,6);c.set_source_rgba(*hx(NAV));c.fill()
    shp(c,((316,-36),(344,-30),(368,-10),(322,-10)),NAV,lw*.6)
    shp(c,((-290,-20),(-390,10),(-420,8),(-350,-24)),GRY,lw)
    for ex in ((90,-40) if eng==4 else (60,)): bx(c,ex-10,50,104,46,GRY,20,lw)
    shp(c,((120,20),(-110,92),(-170,92),(-60,20)),GRY,lw)
    c.restore()
def stream(c,x0,y0,L,w0,w1,t,sd,a=1):   # spray falling away straight down from (x0,y0)
    P=[(x0-w0,y0)];n=14
    for q in range(1,n+1): u=q/n;P.append((x0-w0-(w1-w0)*u+10*math.sin(q*1.7-t*16+sd),y0+L*u))
    for q in range(n,0,-1): u=q/n;P.append((x0+w0+(w1-w0)*u+10*math.sin(q*1.9-t*16+sd+2),y0+L*u))
    P.append((x0+w0,y0));shp(c,P,FUE,9,a)
    r=random.Random(sd)
    for q in range(16):
        z=(t*1.5+r.random())%1;yy=y0+z*L;xx=x0+(r.random()*1.5-.75)*(w0+(w1-w0)*z);c.new_path();c.move_to(xx,yy);c.line_to(xx,yy+50);c.set_line_width(9);c.set_line_cap(1);c.set_source_rgba(*hx('fff0a8' if q%2 else 'e07a00',a));c.stroke()
    for q in range(12):
        z=(t*1.2+r.random())%1;sg=1 if q%2 else -1;drop(c,x0+sg*(w0+(w1-w0)*z+14+40*z*r.random()),y0+60+z*L,9+9*r.random(),FUE,a)
def burst(c,x,y,r,col,n=14,k=1,rot=0):
    P=[]
    for q in range(2*n): R=r*(1 if q%2 else .74)*k;P.append((x+R*math.cos(q*math.pi/n+rot),y+R*.72*math.sin(q*math.pi/n+rot)))
    shp(c,P,col,10)
def tag(c,s,x,y,sz,bg,fg,k,rot=0):   # comic caption box with a hard shadow
    if k<=0: return
    c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(sz);w=c.text_extents(s)[4]
    c.save();c.translate(x,y);c.rotate(rot);z=.7+.3*k;c.scale(z,z);c.new_path();c.rectangle(-w/2-18,-sz*.78+12,w+60,sz*1.5);c.set_source_rgba(*hx(INK,k));c.fill()
    bx(c,-w/2-30,-sz*.78,w+60,sz*1.5,bg,3,8,k);txt(c,s,0,sz*.33,sz,hx(fg,k));c.restore()
def sea(c,t):
    tone(c,'1c8f9c','1a7f90')
    for q in range(34):
        r=random.Random(q);x=r.random()*1150-40;y=(r.random()*2100+t*260)%2100-90;c.new_path();c.move_to(x,y);c.curve_to(x+20,y-22,x+44,y-22,x+60,y);c.curve_to(x+76,y-22,x+100,y-22,x+120,y);c.set_line_width(8);c.set_line_cap(1);c.set_source_rgba(*hx('7fd6cf',.75));c.stroke()
def s0(c,t):
    sea(c,t);x=540+10*math.sin(t*1.3);y=800+8*math.sin(t*1.9)
    for m in(-1,1): stream(c,x+m*314,y+152,1300,12,92,t,3+m)
    top(c,x,y,.91)
    head(c,"That's jet fuel.",'On purpose?!',1);k=ez((t-1.1)/.2);tag(c,'FUEL',x,1235,64,YEL,INK,k,-.04)
    if k>0:
        for m in(-1,1): arr(c,x+m*130,1235,m*105,0,PAP,k,16)
def s1(c,t):
    k=t-A[1];tone(c,'f7b733','f4a259',1)
    # two comic panels
    c.save();c.new_path();c.rectangle(50,250,980,480);c.clip();tone(c,SKY,'6fc3dc');bx(c,0,640,W,300,'6d6a86',0);[bx(c,(q*260-t*700)%1560-240,682,130,14,PAP,0,0) for q in range(6)]
    u=ez((k-.2)/1.4);side(c,430+60*u,600-90*u,.8,-.16*u,4,1);c.restore();c.new_path();c.rectangle(50,250,980,480);c.set_line_width(12);c.set_source_rgba(*hx(INK));c.stroke()
    c.save();c.new_path();c.rectangle(50,770,980,480);c.clip();tone(c,PNK,'ff7d8f');bx(c,0,1160,W,300,'6d6a86',0);[bx(c,(q*260-t*500)%1560-240,1202,130,14,PAP,0,0) for q in range(6)]
    v=ez((k-1.4)/1.2);side(c,470,980+86*v,.8,-.05*(1-v),4,1);c.restore();c.new_path();c.rectangle(50,770,980,480);c.set_line_width(12);c.stroke()
    tag(c,'TAKEOFF: HEAVIER',385,318,52,YEL,INK,ez((k-.3)/.2));tag(c,'LANDING: LIGHTER',385,838,52,TEA,PAP,ez((k-1.7)/.2))
def car(c,x,y,s,col):
    c.save();c.translate(x,y);c.scale(s,s);shp(c,((-50,10),(-50,-8),(-28,-12),(-14,-34),(20,-34),(36,-12),(50,-8),(50,10)),col,6);cir(c,-27,12,11,INK,4);cir(c,27,12,11,INK,4);c.restore()
CUT=T[2][0]+(T[2][1]-T[2][0])*.62
def s2(c,t):
    k=t-A[2];tone(c,'3b4ba3','2f3d8c');g=ez((k-.9)/1.9);v=int(245000*g/500)*500
    p=cl((t-CUT)/max(.1,T[2][1]-CUT-.2))
    big(c,f'{v:,} lb',345,132,YEL,ez((k-.5)/.3));txt(c,'747-400: max takeoff vs. max landing',540,415,40,hx(PAP,ez((k-.6)/.3)))
    gone=60*p
    for q in range(60):
        i,j=q%10,q//10;a=ez((k-.9-q*.03)/.15);x=108+i*96;y=560+j*82
        if a<=0: continue
        if q<gone:
            z=ez((gone-q)/4)
            if z<1: car(c,x,y,.82*(1-z),COR)
        else: car(c,x,y,.82*a,(COR,TEA,YEL,PNK)[(i+j*3)%4])
    a=ez((k-2.9)/.3)*(1-ez((t-CUT+.1)/.3));tag(c,'ABOUT 60 CARS',540,1115,64,YEL,INK,a,-.02)
    f=ez((t-CUT)/.3)
    if f>0:
        c.new_path();c.move_to(120,1150);c.line_to(960,1150);c.set_dash([24,22]);c.set_line_width(9);c.set_source_rgba(*hx(PAP,f));c.stroke();c.set_dash([])
        cir(c,110,1150,18,COR,8,f);cir(c,970,1150,18,TEA,8,f);c.push_group();side(c,190+700*p,1145,.3,0,4,0,1,14);c.pop_group_to_source();c.paint_with_alpha(f)
        txt(c,'burned along the way',540,1250,46,hx(PAP,f))
def s3(c,t):
    k=t-A[3];tone(c,'7fc4a0','6cb592');shp(c,((-20,1100),(300,1010,700,1060,1100,960),(1100,1950),(-20,1950)),'e9c46a')
    # airport
    c.save();c.translate(250,1160);c.rotate(-.12);bx(c,-170,-34,340,68,'6d6a86',4);[bx(c,-140+q*70,-5,40,10,PAP,0,0) for q in range(4)];c.restore()
    # out, then a U-turn back
    pts=[(250,1120)]+[(250+q*24,1120-q*28) for q in range(1,15)]
    ex,ey=pts[-1];cx,cy=ex+150,ey+20
    pts+=[(cx+165*math.cos(a),cy+150*math.sin(a)) for a in np.linspace(-2.75,1.7,26)];lx,ly=pts[-1];pts+=[(lx+(420-lx)*q/14,ly+(1120-ly)*q/14) for q in range(1,15)]
    u=cl(k/3.3);n=u*(len(pts)-1-9);i=int(n);f=n-i;px=pts[i][0]*(1-f)+pts[i+1][0]*f;py=pts[i][1]*(1-f)+pts[i+1][1]*f
    c.new_path();c.move_to(*pts[0]);[c.line_to(*q) for q in pts[1:i+1]];c.line_to(px,py);c.set_dash([26,20]);c.set_line_width(12);c.set_source_rgba(*hx(INK));c.stroke();c.set_dash([])
    q0=pts[max(0,i-1)];q1=pts[min(len(pts)-1,i+2)];top(c,px,py,.3,math.atan2(q1[0]-q0[0],-(q1[1]-q0[1])),4,PAP,COR,20)
    tag(c,'TURNING BACK EARLY',540,300,66,COR,PAP,ez((k-.3)/.2))
    # weight bar
    a=ez((k-1.5)/.25)
    if a>0:
        bx(c,120,400,840,84,PAP,8,9,a);bx(c,130,410,820*.94*a,64,COR,4,0,a);lx=130+820*.72;c.new_path();c.move_to(lx,384);c.line_to(lx,500);c.set_line_width(12);c.set_source_rgba(*hx(INK,a));c.stroke();txt(c,'WEIGHT',160,458,44,hx(PAP,a),0);txt(c,'landing limit',lx-190,546,40,hx(INK,a))
def s4(c,t):
    k=t-A[4];o=ez((k-.35)/.35);tone(c,'ff9f68','f58a55')
    lv=.12+.5*cl((k-.6)/3.6)
    for q in range(9): y=300+q*120;x=(q*370-t*900)%1500-250;c.new_path();c.move_to(x,y);c.line_to(x+170,y);c.set_line_width(8);c.set_source_rgba(*hx(PAP,.8));c.stroke()
    # wing cut open: nose of the wing left, trailing edge right, nozzle behind it
    OUT=((70,760),(80,640,240,560,430,560),(620,560,760,680,850,770),(700,840,300,860,150,830),(90,815,68,790,70,760))
    c.save();c.translate(20,-10);c.scale(.8,.8);c.translate(0,190)
    shp(c,OUT,GRY,14)
    TK=((150,745),(170,660,280,612,430,612),(540,612,610,660,670,715),(670,790),(560,812,300,815,200,795),(165,785,148,770,150,745))
    c.save();c.new_path();c.move_to(*TK[0]);[(c.curve_to if len(p)==6 else c.line_to)(*p) for p in TK[1:]];c.close_path();c.clip();c.set_source_rgba(*hx(NAV));c.paint()
    yy=612+200*lv;c.move_to(100,yy);[c.line_to(x,yy+7*math.sin(x/38+t*5)) for x in range(100,720,20)];c.line_to(720,900);c.line_to(100,900);c.close_path();c.set_source_rgba(*hx(FUE));c.fill();c.restore();shp(c,TK,None,10)
    # pipe, valve, nozzle
    bx(c,664,742,250,44,PAP,4,9)
    if o>.1: bx(c,672,750,236,28,FUE,2,0)
    c.save();c.translate(765,764);c.rotate(math.pi/2*(1-o));cir(c,0,0,40,TEA);bx(c,-40,-9,80,18,YEL if o>.5 else COR,3,6);c.restore()
    shp(c,((905,732),(960,718),(960,810),(905,796)),COR,9)
    if o>.3:
        g=(o-.3)/.7;c.save();c.translate(958,764);c.rotate(-.62);stream(c,0,0,1500*g,16,120,t,5);c.restore()
    shp(c,((905,732),(960,718),(960,810),(905,796)),COR,9)
    c.restore();a=ez((k-.1)/.2);tag(c,'FUEL TANK',345,515,48,YEL,INK,a);tag(c,'VALVE',640,665,42,TEA,PAP,a)
    tag(c,'inside a wing (simplified)',300,890,34,PAP,INK,a)
    b=ez((k-2.6)/.2);tag(c,'1+ TON A MINUTE',540,310,84,COR,PAP,b,-.03)
def s5(c,t):
    k=t-A[5];tone(c,'25356f','31458c',1)
    # layers of sky down to a small town
    for y,col in((620,'3f5fa8'),(850,'6e93cc'),(1050,'a9cbe6')): shp(c,((-20,y),(260,y-50,420,y+50,700,y),(860,y-30,980,y+20,1100,y),(1100,1950),(-20,1950)),col,0)
    shp(c,((-20,1180),(260,1110,620,1210,1100,1130),(1100,1950),(-20,1950)),'5fae57')
    for q,(x,h,col) in enumerate(((150,70,COR),(240,95,PAP),(840,85,YEL),(930,60,PNK))): bx(c,x-38,1190-h,76,h+20,col,2,7);shp(c,((x-50,1190-h),(x,1190-h-44),(x+50,1190-h)),NAV,7)
    x=640+20*math.sin(t);side(c,x,500,.72,0,4)
    for q in range(90):
        r=random.Random(q);z=(k*.42+r.random())%1;sx=x-200-560*z*(.45+.55*r.random())-60*r.random();y=590+z*560;a=1-ez((z-.35)/.5);R=17*(1-z*.9)
        if a<=0: continue
        if z<.42: drop(c,sx,y,max(3,R),FUE,min(1,z*12),4)
        else: c.new_path();c.arc(sx,y,20+60*z,0,7);c.set_source_rgba(*hx('fff0c4',.22*a));c.fill()
    tag(c,'UP HIGH',800,345,70,YEL,INK,ez((k-.2)/.2),-.03);a=ez((k-2.0)/.2)
    tag(c,'DROPS',860,725,42,FUE,INK,ez((k-1)/.2));tag(c,'MOST TURNS TO VAPOR',720,935,46,PAP,INK,a);txt(c,'not to scale',1020,1275,34,hx(INK,.8),1)
C6=T[6][0]+(T[6][1]-T[6][0])*.48;L6=T[6][0]+(T[6][1]-T[6][0])*.76
def s6(c,t):
    k=t-A[6];tone(c,'d9c8f5','c9b3ee')
    a=1-ez((t-C6+.1)/.25)
    if a>0:
        c.push_group();side(c,540,720,1.05,0.0,2,0,1,9,TEA);tag(c,'SMALLER JETS',540,320,88,TEA,PAP,1);k2=ez((k-1.2)/.2);tag(c,'NO DUMP SYSTEM',540,1010,72,COR,PAP,k2,-.03);c.pop_group_to_source();c.paint_with_alpha(a)
    b=ez((t-C6)/.25)
    if b>0:
        c.save();c.translate(0,-60*(1-b));c.new_path();c.rectangle(50,250,980,480);c.clip();c.push_group();tone(c,SKY,'6fc3dc')
        an=t*1.7;c.new_path();c.save();c.translate(540,545);c.scale(1,.32);c.arc(0,0,330,0,7);c.restore();c.set_dash([24,20]);c.set_line_width(9);c.set_source_rgba(*hx(INK));c.stroke();c.set_dash([])
        fx_=1 if math.sin(an)<0 else -1
        side(c,540+330*math.cos(an),545+106*math.sin(an),.3+.05*math.sin(an),0,2,0,fx_,16,TEA)
        lv=1-.6*cl((t-C6)/4);bx(c,475,470,130,110,PAP,8);bx(c,485,480+90*(1-lv),110,90*lv,FUE,4,0);txt(c,'FUEL',540,540,36,hx(INK))
        c.pop_group_to_source();c.paint_with_alpha(b);c.restore();c.new_path();c.rectangle(50,250,980,480);c.set_line_width(12);c.set_source_rgba(*hx(INK,b));c.stroke();tag(c,'BURN IT OFF',275,318,52,YEL,INK,b)
    d=ez((t-L6)/.2)
    if d>0:
        c.save();c.new_path();c.rectangle(50,770,980,480);c.clip();c.push_group();tone(c,PNK,'ff7d8f');bx(c,0,1160,W,300,'6d6a86',0)
        u=ez((t-L6)/.55);side(c,430,960+100*u,.78,0,2,1,1,9,TEA,14*math.exp(-max(0,t-L6-.5)*5) if u>=1 else 0)
        m=ez((t-L6-.7)/.4)
        if m>0: gx,gy=760-330*m+26*math.sin(t*3),1130;c.new_path();c.move_to(gx+50,gy+50);c.line_to(gx+115,gy+112);c.set_line_width(30);c.set_line_cap(1);c.set_source_rgba(*hx(INK));c.stroke();cir(c,gx,gy,74,'dff6ff',14,1);cir(c,gx-24,gy,34,GRY,10);cir(c,gx-24,gy,10,INK,4)
        c.pop_group_to_source();c.paint_with_alpha(d);c.restore();c.new_path();c.rectangle(50,770,980,480);c.set_line_width(12);c.set_source_rgba(*hx(INK,d));c.stroke()
        tag(c,'LAND HEAVY',270,838,52,COR,PAP,d);tag(c,'+ INSPECTION',780,838,52,PAP,INK,ez((t-L6-.7)/.2))
def s7(c,t):
    k=t-A[7];tone(c,'ffd35c','ffb93a');u=ez((k-.7)/1.4)
    for q in range(16): a=q*math.pi/8+t*.1;shp(c,((540,820),(540+1500*math.cos(a),820+1500*math.sin(a)),(540+1500*math.cos(a+.19),820+1500*math.sin(a+.19))),'fff0b8',0,.55)
    # jet standing on a bathroom scale
    bob=8*math.sin(t*3);side(c,530,650+bob-12*u,1.0,0,4,1)
    shp(c,((150,775),(930,775),(985,1250),(95,1250)),PAP,14);bx(c,190,790,700,30,TEA,8,8)
    cir(c,540,1050,178,'ffffff',14)
    for q in range(11): a=math.pi*(1.0+q/10);c.new_path();c.move_to(540+158*math.cos(a),1070+150*math.sin(a));c.line_to(540+126*math.cos(a),1070+120*math.sin(a));c.set_line_width(8);c.set_source_rgba(*hx(COR if q>7 else INK));c.stroke()
    a=math.pi*(1.93-.42*u)+.02*math.sin(t*20)*(1-u);shp(c,((540-12*math.sin(a),1070+12*math.cos(a)),(540+130*math.cos(a),1070+130*math.sin(a)),(540+12*math.sin(a),1070-12*math.cos(a))),COR,5);cir(c,540,1070,18,INK,4)
    txt(c,'POUNDS',540,1165,38,hx(INK));z=t*1.2%1
    for m in(-1,1):
        for q in range(4): zz=(t*1.3+q*.25)%1;drop(c,540+m*(400+20*q),700+zz*330,13,FUE,1-zz)
    head(c,'Not a leak.','Losing weight, fast.',1)
def scene(c,t,i): c.new_path();(s0,s1,s2,s3,s4,s5,s6,s7)[i](c,t)
GROUP=[0,1,2,3,4,5,6,7]
