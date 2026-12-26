from kit import *
# ================= ENGINE SPIRAL: op-art look, ink + cream + yellow + violet
INK,CRM,YEL,HOT,VIO,LIL='15121f','f7f0df','ffd21f','ff3f6e','4b32d6','6a52ee'
def flat(c,h): c.set_source_rgba(*hx(h));c.paint()
def dsc(c,x,y,r,col,a=1): c.new_sub_path();c.arc(x,y,max(r,.1),0,7);c.set_source_rgba(*hx(col,a));c.fill()
def box(c,x,y,w,h,r,col,a=1,ol=0):
    rr(c,x,y,w,h,r);c.set_source_rgba(*hx(col,a));c.fill_preserve();c.set_line_width(max(ol,.1));c.set_source_rgba(*hx(INK,a if ol else 0));c.stroke()
def rings(c,x,y,a,b,t,w=95):
    flat(c,a);n=int(2100/w);o=(t*26)%(2*w)
    for q in range(n,-1,-1): dsc(c,x,y,q*w+o-w,a if q%2 else b)
def swirl(c,R,turns=1.75,wd=.17,a=1,col=CRM):   # one arm, thin in the middle and thick outside
    n=90;o=[];i=[]
    for q in range(n+1):
        u=q/n;th=u*turns*2*math.pi;r=R*(.05+.84*u);h=R*wd*(.35+.75*u)*min(1,(1-u)*9+.05)/2
        o.append(((r+h)*math.cos(th),(r+h)*math.sin(th)));i.append(((r-h)*math.cos(th),(r-h)*math.sin(th)))
    c.move_to(*o[0]);[c.line_to(*p) for p in o[1:]+i[::-1]];c.close_path();c.set_source_rgba(*hx(col,a));c.fill()
def comma(c,R,a=1):
    c.move_to(R*.12,-R*.62);c.curve_to(R*.78,-R*.5,R*.86,R*.34,R*.2,R*.66);c.curve_to(R*.52,R*.2,R*.42,-R*.18,R*.12,-R*.62);c.close_path();c.set_source_rgba(*hx(CRM,a));c.fill()
def eng(c,x,y,R,ang,blur=0,kind='swirl',ka=1,sp=None,see=1):
    c.save();c.translate(x,y)
    dsc(c,0,0,R*1.2,INK);dsc(c,0,0,R*1.17,CRM);dsc(c,0,0,R*1.045,'b9b2c9');dsc(c,0,0,R*1.0,INK)
    for q in range(12):            # fixed vanes that sit behind the fan
        c.save();c.rotate(q*math.pi/6+.2);c.rectangle(R*.2,-R*.045,R*.74,R*.09);c.set_source_rgba(*hx(YEL,see));c.fill();c.restore()
    n=18;al=1-.86*blur
    for q in range(n):
        c.save();c.rotate(ang+q*2*math.pi/n);c.move_to(R*.2,-R*.05);c.curve_to(R*.5,-R*.2,R*.8,-R*.2,R*.965,-R*.09);c.line_to(R*.94,R*.17);c.curve_to(R*.75,R*.13,R*.5,R*.08,R*.2,R*.07);c.close_path()
        c.set_source(lin(R*.3,-R*.18,R*.45,R*.14,(0,*hx('8d86a6',al)),(.55,*hx('d6d1e4',al)),(1,*hx('4a4463',al))));c.fill();c.restore()
    if blur>0:
        dsc(c,0,0,R*.965,'a39cc0',.34*blur)
        for q in(.45,.6,.75,.88): c.new_sub_path();c.arc(0,0,R*q,0,7);c.set_line_width(R*.022);c.set_source_rgba(1,1,1,.16*blur);c.stroke()
    r=R*(.4 if kind!='none' else .36);dsc(c,0,0,r*1.05,'5f587c');dsc(c,0,0,r,INK);c.rotate(ang if sp is None else sp)
    if kind=='swirl': swirl(c,r,a=ka)
    elif kind=='thin': swirl(c,r,2.6,.1,a=ka)
    elif kind=='comma': comma(c,r,ka)
    c.restore()
def limb(c,P,w,col):
    for ww,cc in((w+12,INK),(w,col)):
        c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.set_line_width(ww);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgba(*hx(cc));c.stroke()
def worker(c,x,y,s,t,pose=0,worry=0):      # feet at y; pose 1 = arms out "stop"
    c.save();c.translate(x,y);c.scale(s,s);b=3*math.sin(t*3)
    for q in(-1,1): limb(c,((q*32,-150),(q*36,-18)),44,'2b2f57');box(c,q*38-34,-26,68,28,12,INK)
    ay=-300+b
    for q in(-1,1):
        P=((q*62,ay),(q*96,ay+72),(q*82,ay+140)) if pose==0 else ((q*62,ay),(q*124,ay-12),(q*134,ay-104))
        limb(c,P,32,'2b2f57');dsc(c,*P[-1],25,INK);dsc(c,*P[-1],19,'a86b45')
    box(c,-70,-342+b,140,206,34,YEL,1,9);c.set_source_rgba(*hx(CRM));c.rectangle(-65,-214+b,130,24);c.rectangle(-65,-174+b,130,20);c.fill()
    for q in(-36,16): c.rectangle(q,-338+b,20,124);c.set_source_rgba(*hx(CRM));c.fill()
    dsc(c,0,-404+b,64,INK);dsc(c,0,-404+b,56,'a86b45')
    c.new_path();c.arc(0,-408+b,60,math.pi,2*math.pi);c.close_path();c.set_source_rgba(*hx(HOT));c.fill();box(c,-66,-416+b,132,16,8,HOT)
    c.new_path();c.arc(0,-408+b,72,math.pi*1.02,math.pi*1.98);c.set_line_width(13);c.set_source_rgba(*hx(INK));c.stroke()
    for q in(-1,1): box(c,q*68-19,-424+b,38,66,16,VIO,1,8)
    for q in(-20,20): dsc(c,q,-388+b,7,INK)
    c.set_line_width(7);c.set_line_cap(1);c.set_source_rgba(*hx(INK));c.new_path()
    if worry: c.arc(0,-352+b,13,math.pi*1.1,math.pi*1.9)
    else: c.move_to(-13,-364+b);c.line_to(13,-364+b)
    c.stroke();c.restore()
def s0(c,t,i):
    k1=ez((t-A[1])/.45);z=1+2.3*(1-ez(t/1.5))
    rings(c,540,845,VIO,LIL,t)
    x=540-190*k1;y=845-55*k1;R=365*(1-.16*k1)
    eng(c,x,y,R*z,t*3.6,.6,see=.8,sp=t*3.6)
    if k1>0:
        c.rectangle(0,1275,W,H);c.set_source_rgba(*hx(INK,k1));c.fill()
        c.save();c.translate(560*(1-ez((t-A[1]-.35)/.5)),0);worker(c,875,1282,1.12,t);c.restore()
        k=t-A[1];a=on(k,.15,1.35,.2);b=ez((k-1.4)/.2)
        pill(c,'JUST DECORATION?',540,330,70,CRM,INK,a)
        if a>.05 and k>.55: u=ez((k-.55)/.2);c.move_to(205,308);c.line_to(205+670*u,308);c.set_line_width(16);c.set_source_rgba(*hx(HOT,a));c.stroke()
        pill(c,'IT\'S A WARNING',540,330,86,YEL,INK,b)
    head(c,'Why is there a SPIRAL','in this jet engine?',(1-ez((t-A[1])/.2)))
def s2(c,t):
    k=t-A[2];flat(c,CRM)
    for q in range(-2,16): c.move_to(q*160-200,0);c.line_to(q*160-120,0);c.line_to(q*160-720,H);c.line_to(q*160-800,H);c.close_path()
    c.set_source_rgba(*hx('efe4c8'));c.fill()
    b=ez((k-.7)/1.9);ang=.35*k+9*max(0,k-.5)**2*.35 if k<2.3 else .8+10.2+(k-2.3)*5
    eng(c,540,860,370,ang,b,'none')
    # throttle-style meter
    pill(c,'STOPPED' if b<.12 else 'SPINNING UP' if b<.95 else 'RUNNING',540,330,80,INK,CRM if b<.95 else YEL,1)
    v=ez((k-3.2)/.25)
    if v>0:
        c.set_line_width(9);c.set_source_rgba(*hx(HOT,v));c.new_sub_path();c.arc(745,690,62,0,7);c.stroke();c.move_to(792,650);c.line_to(860,530);c.stroke();pill(c,'parts BEHIND the blades',620,500,50,HOT,'ffffff',v)
def ramp(c,t):
    flat(c,'241a5e');c.set_source(lin(0,0,0,900,(0,*hx('ff8b4a')),(1,*hx('ffd21f'))));c.rectangle(0,0,W,905);c.fill()
    c.rectangle(0,900,W,H);c.set_source_rgba(*hx('3a3260'));c.fill()
    c.move_to(500,905);c.line_to(580,905);c.line_to(760,H);c.line_to(320,H);c.close_path();c.set_source_rgba(*hx('4a4178'));c.fill()
    # wings and bodies of two parked jets, front view
    for m in(-1,1):
        c.save();c.translate(540,0);c.scale(m,1);c.move_to(20,440);c.line_to(560,555);c.line_to(560,625);c.line_to(20,462);c.close_path();c.set_source_rgba(*hx('8f86b8'));c.fill()
        box(c,236,540,48,90,8,'8f86b8');c.restore()
def waves(c,x,y,R,t,a,col=CRM):
    for q in range(3):
        u=(t*.9+q/3)%1;c.new_sub_path();c.arc(x,y,R*1.22+110*u,0,7);c.set_line_width(10*(1-u)+2);c.set_source_rgba(*hx(col,a*(1-u)*.8));c.stroke()
def s34(c,t,i):
    k=t-A[3];g=t-A[4];ramp(c,t);on_=ez((g-.15)/.35)
    for x in(258,822): waves(c,x,770,190,t+x,(1 if i==3 else (1-on_ if x<540 else 1)))
    eng(c,258,770,190,(t*4 if i==3 else .6),.8*(1-on_) if i==4 else .8,'swirl' if i==4 else 'none',on_,sp=.6)
    eng(c,822,770,190,t*4,.8,'swirl' if i==4 else 'none',on_,sp=t*4)
    worker(c,540,1284,.98,t,1 if i==4 and g>2.5 else 0,1)
    if i==3:
        for q,(x,y) in enumerate(((375,1170),(705,1170))):
            a=ez((k-2.6-q*.3)/.25);txt(c,'?',x,y+10*math.sin(t*4+q),130,hx(CRM,a))
        pill(c,'NOISY RAMP',540,330,76,INK,CRM,on(k,.2,2.5,.2));pill(c,'WHICH ONE IS ON?',540,330,80,INK,YEL,ez((k-2.7)/.2))
        a=on(k,1.3,2.7,.2);pill(c,'EAR PROTECTION',540,440,44,VIO,'ffffff',a)
    else:
        a=ez((g-1.95)/.2);pill(c,'OFF',258,1055,56,CRM,INK,a);pill(c,'RUNNING',822,1055,56,HOT,'ffffff',a)
        pill(c,'SPINNING = ON',540,330,86,INK,YEL,on(g,.3,3.15,.2));pill(c,'STAY BACK',540,330,104,HOT,'ffffff',ez((g-3.3)/.15))
def s5(c,t):
    k=t-A[5];flat(c,'3a3260');c.set_line_width(3);c.set_source_rgba(1,1,1,.07)
    for q in range(12): c.move_to(q*100-10,0);c.line_to(q*100-10,H)
    for q in range(20): c.move_to(0,q*100);c.line_to(W,q*100)
    c.stroke();F_=35;X,Y=540,800;u=ez((k-.9)/1.3);r=10*F_*u
    # danger zone, 10 ft radius ahead and to the sides, 4 ft behind the inlet
    c.save();c.rectangle(0,Y-4*F_,W,900);c.clip();dsc(c,X,Y,r,HOT,.82)
    c.new_sub_path();c.arc(X,Y,r,0,7);c.set_line_width(12);c.set_source_rgba(*hx(YEL,u));c.stroke();c.restore()
    if u>.3:
        h=math.sqrt(max(0,r*r-(4*F_)**2));c.move_to(X-h,Y-4*F_);c.line_to(X+h,Y-4*F_);c.set_line_width(12);c.set_source_rgba(*hx(YEL,u));c.stroke()
        for q in range(22):       # air drawn toward the inlet
            v=(t*.8+q*.382)%1;an=.15+(q/21)*(math.pi-.3);d=r*(1-v)*.95+40;x,y=X+d*math.cos(an),Y+d*math.sin(an);c.move_to(x,y);c.line_to(x+34*math.cos(an),y+34*math.sin(an));c.set_line_width(7);c.set_line_cap(1);c.set_source_rgba(1,1,1,.75*math.sin(math.pi*v)*u);c.stroke()
    # wing and nacelle from above, inlet facing down the screen
    c.move_to(-10,560);c.line_to(W+10,440);c.line_to(W+10,560);c.line_to(-10,720);c.close_path();c.set_source_rgba(*hx('cfc8e2'));c.fill_preserve();c.set_line_width(10);c.set_source_rgba(*hx(INK));c.stroke()
    w=3.6*F_;c.move_to(X-w*.72,520);c.curve_to(X-w*1.12,600,X-w*1.05,740,X-w*.92,Y);c.line_to(X+w*.92,Y);c.curve_to(X+w*1.05,740,X+w*1.12,600,X+w*.72,520);c.close_path();c.set_source_rgba(*hx(CRM));c.fill_preserve();c.set_line_width(10);c.set_source_rgba(*hx(INK));c.stroke()
    box(c,X-w*.94,Y-16,w*1.88,24,12,'b9b2c9',1,8);txt(c,'ENGINE',X,680,46,hx(INK))
    # ruler, inlet centre to edge of zone
    v=ez((k-3.3)/.5)
    if v>0:
        ex=X+10*F_*.62*v;ey=Y+10*F_*.785*v;c.set_line_width(12);c.set_line_cap(1);c.set_source_rgba(*hx(INK));c.move_to(X,Y+12);c.line_to(ex,ey);c.stroke();dsc(c,X,Y+12,13,INK);dsc(c,ex,ey,13,INK)
        pill(c,'10 FT',X+20,Y+190,64,INK,YEL,v)
    # worker from above, stepping out of the zone
    wy=1130+80*ez((k-1.2)/1.0);wx=300-120*ez((k-1.2)/1.0)
    for dx in(-1,1): dsc(c,wx+dx*34,wy+4,20,INK);dsc(c,wx+dx*34,wy+4,14,YEL)
    box(c,wx-38,wy-20,76,44,20,YEL,1,7);dsc(c,wx,wy,24,INK);dsc(c,wx,wy,18,HOT)
    pill(c,'DANGER ZONE',540,300,78,HOT,'ffffff',1);pill(c,'737 at idle: about 10 feet',540,400,48,CRM,INK,ez((k-2.4)/.2))
def bird(c,x,y,s,f,col):
    c.save();c.translate(x,y);c.scale(s,s);h=-52*math.sin(f)
    for m in(-1,1): c.move_to(0,-6);c.curve_to(m*30,h*.9-26,m*62,h-16,m*108,h+10);c.curve_to(m*66,h*.7+14,m*34,h*.3+18,0,18)
    c.set_source_rgba(*hx(col));c.fill();c.save();c.scale(1,1.15);dsc(c,0,4,20,col);c.restore();dsc(c,0,-20,13,col);c.move_to(-5,-22);c.line_to(5,-22);c.line_to(0,-8);c.close_path();c.set_source_rgba(*hx(YEL));c.fill();c.restore()
def s6(c,t):
    k=t-A[6];rings(c,540,1500,'8fdcf0','a9e7f6',t*.7,130)
    eng(c,540,890,300,t*4.2,.85,sp=t*4.2,see=.6)
    for q in range(9):
        r=random.Random(q+3);sd=-1 if q%2 else 1;u=ez((k-.1*q)/1.6);bx=540+sd*(610-190*u+40*(q%3));by=520+q*82+24*math.sin(t*1.6+q)
        bird(c,bx,by,.95+.25*(q%2),t*8+q*1.3,INK)
    pill(c,'BIRD SCARER?',540,330,84,INK,CRM,1-ez((k-2.7)/.15));v=ez((k-3.0)/.14)
    if v>0:
        c.save();c.translate(540,890);z=1.6-.6*v;c.rotate(-.12);c.scale(z,z);rr(c,-400,-105,800,190,24);c.set_source_rgba(*hx(HOT,v));c.fill_preserve();c.set_line_width(14);c.set_source_rgba(*hx(CRM,v));c.stroke();txt(c,'NOT PROVEN',0,28,112,(1,1,1,v));c.restore()
def s7(c,t):
    k=t-A[7];rings(c,540,845,YEL,'ffdf5e',t)
    for q,(x,y,kd,l) in enumerate(((290,630,'swirl','SWIRL'),(790,630,'comma','COMMA'),(290,1060,'none','NONE'),(790,1060,'thin','THIN SWIRL'))):
        a=ez((k-.05-.12*q)/.25)
        if a<=0: continue
        pl=1+.05*math.sin(t*6)*ez((k-3.0)/.3)*(kd!='none');eng(c,x,y,165*a*pl,t*3+q,.6,kd,sp=t*3+q);pill(c,l,x,y+190,42,HOT if kd=='none' else INK,'ffffff',a)
    head(c,'Next flight:','spot the swirl!',ez((k-1.75)/.2));pill(c,'NOT ON EVERY ENGINE',540,340,68,INK,CRM,1-ez((k-1.6)/.15))
def scene(c,t,i):
    if i<2: s0(c,t,i)
    elif i in(3,4): s34(c,t,i)
    else: {2:s2,5:s5,6:s6,7:s7}[i](c,t)
GROUP=[0,0,2,3,3,5,6,7]
