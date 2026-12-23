from kit import *
# ================= EARS: warm flat-colour anatomy, no sky backdrop
PLUM,TIS,TIS2,AIR,TEAL,SKIN='2b1838','f0907c','d96f62','fff4e2','0b8f9c','f2b48f'
P=[];_r=random.Random(5)
for _ in range(400): P.append((_r.random(),_r.random(),_r.random()*7,_r.random()))
def rgb(c,h,a=1): c.set_source_rgba(*hx(h,a))
def circ(c,x,y,r,h,a=1): c.arc(x,y,r,0,7);rgb(c,h,a);c.fill()
def adot(c,x,y,a=1,r=10): circ(c,x,y,r,TEAL,a)
YO=70
def chamber(c):
    c.move_to(604,650);c.curve_to(650,590,800,590,822,680);c.curve_to(838,760,800,840,760,868);c.curve_to(700,890,640,870,616,830);c.close_path()
def tubepath(c): c.move_to(742,838);c.curve_to(790,950,850,1010,930,1110)
def tp(u):
    a,b,d,e=(742,838),(790,950),(850,1010),(930,1110);v=1-u
    return tuple(v**3*a[i]+3*v*v*u*b[i]+3*v*u*u*d[i]+u**3*e[i] for i in(0,1))
def drum(c,b,line=True):
    c.move_to(600,640);c.curve_to(606+b,700,612+b,780,618,840)
def dx(b,y): # drum x at height y
    u=cl((y-640)/200);return 600+18*u+b*3*u*(1-u)
def ear(c,t,b=0,out=.6,mid=.6,op=.12,flow=0,ph=0,hl=0,push=0,lab=1):
    """b: eardrum bulge px (+ = inward). out/mid: how crowded the air is. op: tube opening. flow: -1 air leaves, +1 air enters."""
    rgb(c,PLUM);c.paint()
    c.save();c.translate(0,YO)
    c.rectangle(0,430,260,1500);rgb(c,'3d2550');c.fill()
    # head tissue
    c.move_to(200,430);c.curve_to(150,560,180,600,200,680);c.line_to(200,880);c.curve_to(190,1000,250,1100,240,1330);c.curve_to(235,1500,200,1700,120,1900);c.line_to(W+20,1900);c.line_to(W+20,430);c.close_path();c.set_source(lin(200,0,W,0,(0,*hx('f7ab92')),(1,*hx(TIS2))));c.fill()
    # bone
    c.move_to(420,470);c.curve_to(600,420,980,440,1010,560);c.curve_to(1030,700,1000,830,900,860);c.curve_to(860,950,700,960,620,930);c.curve_to(520,900,440,900,420,860);c.close_path();rgb(c,'ffd9b8');c.fill()
    # outer ear
    c.move_to(215,520);c.curve_to(120,430,20,500,40,650);c.curve_to(50,760,90,830,110,930);c.curve_to(130,1010,205,1000,215,900);c.close_path();rgb(c,'f7ab92');c.fill_preserve();c.set_line_width(8);rgb(c,'b9524d');c.stroke()
    c.move_to(180,560);c.curve_to(110,520,80,580,95,660);c.curve_to(100,720,140,740,150,800);c.set_line_width(14);c.set_line_cap(1);rgb(c,'cf6a5e');c.stroke()
    # canal
    c.move_to(120,690);c.curve_to(260,690,420,640,602,640);c.line_to(618,842);c.curve_to(420,850,300,820,130,850);c.curve_to(100,800,100,740,120,690);c.close_path();rgb(c,AIR);c.fill()
    # throat space + tube
    c.move_to(860,1090);c.curve_to(930,1060,1010,1080,1100,1070);c.line_to(1100,1900);c.line_to(960,1900);c.line_to(945,1330);c.curve_to(930,1230,890,1170,860,1090);c.close_path();rgb(c,AIR);c.fill()
    tubepath(c);c.set_line_cap(0);c.set_line_width(60);rgb(c,'b9524d');c.stroke()
    tubepath(c);c.set_line_width(5+37*op);rgb(c,AIR);c.stroke()
    circ(c,742,838,20,AIR);
    chamber(c);rgb(c,AIR);c.fill()
    # filled bulge regions so the drum always borders air
    drum(c,b);c.line_to(560,840);c.line_to(560,640);c.close_path();rgb(c,AIR);c.fill()
    # inner ear spiral
    c.set_line_width(20);c.set_line_cap(1);rgb(c,'c98bd0')
    for q in range(60):
        an=q*.21;r=66-q*1.0;x,y=925+r*math.cos(an+2.6),690+r*math.sin(an+2.6);(c.move_to if q==0 else c.line_to)(x,y)
    c.stroke()
    # little bones
    dxm=dx(b,720);c.set_line_width(13);rgb(c,'e3b27f');c.move_to(dxm+4,735);c.line_to(664+b*.4,650);c.line_to(720+b*.25,672);c.line_to(738+b*.2,730);c.line_to(820,722);c.stroke();circ(c,664+b*.4,650,15,'e3b27f');circ(c,738+b*.2,730,11,'e3b27f')
    # air dots
    wob=lambda p:(8*math.sin(t*2.3+p[2]),8*math.cos(t*2+p[2]*1.7))
    for q in range(70):
        p=P[q];a=ez((out*70-q)/3)
        if a<=0: continue
        x=150+p[0]*420;y0=705-(x-150)*.09;y=y0+p[1]*(830-y0)
        ox,oy=wob(p);x=min(x+ox,dx(b,y)-20);adot(c,x,y+oy*.5,a)
    n=0
    for q in range(100,190):
        p=P[q];x=630+p[0]*180;y=640+p[1]*215
        if ((x-715)/98)**2+((y-745)/112)**2>1: continue
        n+=1;a=ez((mid*50-n)/3)
        if a<=0: continue
        ox,oy=wob(p);adot(c,max(x+ox,dx(b,y)+20),y+oy,a)
    for q in range(200,230):
        p=P[q];ox,oy=wob(p);k=ez((out*31-(q-200))/2);(adot(c,970+p[0]*110+ox*.6,1100+p[1]*220+oy,k) if k>0 else 0)
    if flow:
        for q in range(7):
            u=(ph*.75+q/7)%1;u=u if flow<0 else 1-u;x,y=tp(u);adot(c,x,y,math.sin(math.pi*u)**.4,11)
    # drum
    if hl>0: drum(c,b);c.set_line_width(44);c.set_line_cap(1);c.set_source_rgba(*hx('ffd23f',.55*hl));c.stroke()
    drum(c,b);c.set_line_width(17);c.set_line_cap(1);rgb(c,'c8203f');c.stroke()
    if push>0:
        for y in(715,775): arr(c,390+14*math.sin(t*6),y+10,170,0,'c8203f',push,20)
    c.restore()
def panel(c,t,up,p,k):
    """altitude strip on top: small plane + cabin pressure gauge (p 0..1)"""
    c.save();rr(c,50,220,980,250,36);c.clip();c.set_source(lin(0,220,0,470,(0,*hx('3f9bd8')),(1,*hx('c9ebf7'))));c.paint()
    for q in range(3): c.save();c.translate((q*330-t*70)%1150-300,300+q*24);c.scale(.5,.5);c.set_source_surface(CL[q]);c.paint_with_alpha(.9);c.restore()
    plane(c,300,(385-60*k) if up else (315+60*k),.42,-.16 if up else .1,0,None,0,t);c.restore()
    rr(c,560,250,440,190,28);c.set_source_rgba(*hx('16203a',.93));c.fill()
    txt(c,'CABIN PRESSURE',748,302,36,(1,1,1,1));rr(c,590,330,300,44,22);c.set_source_rgba(1,1,1,.2);c.fill()
    rr(c,590,330,max(44,300*p),44,22);rgb(c,'ffd23f' if up else 'ff6b6b');c.fill();arr(c,958,(378 if up else 326),0,54 if up else -54,'ffd23f' if up else 'ff6b6b',1,16)
    txt(c,'GOING UP' if up else 'COMING DOWN',780,420,36,(1,1,1,.85))
def big_head(c,t,puls):
    """side view passenger, big ear in the middle"""
    c.set_source(lin(0,0,0,H,(0,*hx('ffb35c')),(1,*hx('f0647a'))));c.paint()
    # window tilting down
    c.save();rr(c,800,560,330,460,140);c.set_line_width(40);rgb(c,'fff1dc');c.stroke_preserve();c.clip();c.set_source(lin(0,560,0,1020,(0,*hx('3f9bd8')),(1,*hx('bfe8f7'))));c.paint()
    c.translate(960,860);c.rotate(-.16);c.rectangle(-400,0,800,500);rgb(c,'5aa469');c.fill()
    for q in range(5): c.rectangle(-330+q*150+(t*-40)%150,30+(q%2)*50,60,30);rgb(c,'3f7f55');c.fill()
    c.restore()
    # seat
    rr(c,-120,620,400,800,90);rgb(c,'3a3f7a');c.fill();rr(c,-120,700,360,330,70);rgb(c,'50569c');c.fill()
    rr(c,40,1230,720,800,150);rgb(c,'2a9d8f');c.fill()
    # head
    c.move_to(330,1340);c.curve_to(320,1180,190,1090,190,860);c.curve_to(190,600,350,480,530,480);c.curve_to(700,480,790,580,790,700);c.curve_to(792,740,784,752,792,780);c.curve_to(812,850,852,880,846,912);c.curve_to(838,936,800,930,796,940);c.curve_to(792,960,812,968,806,986);c.curve_to(800,998,790,996,790,1004);c.curve_to(808,1016,800,1036,788,1044);c.curve_to(786,1090,790,1150,720,1170);c.curve_to(660,1184,620,1180,610,1230);c.line_to(620,1340);c.close_path()
    c.set_source(lin(200,0,850,0,(0,*hx('d98e68')),(1,*hx('f7c19c'))));c.fill()
    # hair
    c.move_to(790,650);c.curve_to(790,540,690,440,530,440);c.curve_to(320,440,150,590,160,850);c.curve_to(165,980,220,1080,290,1140);c.curve_to(330,1100,340,1010,360,960);c.curve_to(340,840,370,700,470,690);c.curve_to(600,690,700,700,790,650);c.close_path();rgb(c,'3b2433');c.fill()
    # eye, brow, cheek (wincing)
    c.set_line_cap(1);c.set_line_width(13);rgb(c,'3b2433');c.move_to(700,800);c.curve_to(715,822,745,822,762,802);c.stroke();c.move_to(690,745);c.line_to(768,768);c.stroke()
    c.set_line_width(9);c.move_to(800,1002);c.curve_to(780,996,765,1004,752,1016);c.stroke();circ(c,690,930,46,'f0647a',.35)
    # ear
    ex,ey=470,860
    for q in(0,.5):
        u=(t*.8+q)%1;c.arc(ex,ey,130+150*u,0,7);c.set_line_width(16*(1-u)+2);c.set_source_rgba(1,.95,.6,puls*(1-u));c.stroke()
    c.save();c.translate(ex,ey);z=1+.05*math.sin(t*5);c.scale(z,z)
    c.move_to(-10,120);c.curve_to(-70,60,-110,-20,-90,-80);c.curve_to(-60,-160,70,-160,90,-60);c.curve_to(100,20,60,40,50,90);c.curve_to(44,140,10,146,-10,120);c.close_path();rgb(c,'ff9d84');c.fill_preserve();c.set_line_width(9);rgb(c,'b9524d');c.stroke()
    c.move_to(52,-46);c.curve_to(30,-118,-60,-100,-56,-36);c.curve_to(-52,10,-14,30,-4,70);c.set_line_width(12);rgb(c,'cf6a5e');c.stroke();c.save();c.translate(20,10);c.scale(1,1.3);circ(c,0,0,24,'5b2233');c.restore()
    c.restore()
def face(c,x,y,s,skin,hair,mode,t,eyes=1):
    c.save();c.translate(x,y);c.scale(s,s)
    if mode!='baby': c.save();c.translate(0,-22);c.scale(1,1.06);circ(c,0,0,122,hair);c.restore()
    for q in(-1,1): circ(c,q*108,8,24,skin)
    c.save();c.scale(1,1.1);circ(c,0,8,106,skin);c.restore()
    if mode!='baby': c.arc(0,-28,108,math.pi*1.07,math.pi*1.93);c.curve_to(60,-80,-40,-84,-104,-52);c.close_path();rgb(c,hair);c.fill()
    else: c.set_line_width(9);c.set_line_cap(1);rgb(c,hair);c.move_to(-6,-106);c.curve_to(-20,-140,26,-146,18,-118);c.stroke()
    c.set_line_cap(1);c.set_line_width(9);rgb(c,'2b1838')
    for q in(-1,1):
        if eyes: circ(c,q*42,-4,12 if mode!='baby' else 15,'2b1838');circ(c,q*42+4,-9,4,'ffffff')
        else: rgb(c,'2b1838');c.move_to(q*42-18,-4);c.curve_to(q*42-8,8,q*42+8,8,q*42+18,-4);c.stroke()
        circ(c,q*62,40,16,'f0647a',.35)
    if mode=='yawn': c.save();c.translate(0,64);c.scale(1,1.25);circ(c,0,0,30+3*math.sin(t*3),'5b2233');c.restore();c.save();c.translate(0,86);c.scale(1,.5);circ(c,0,0,20,'f0647a');c.restore()
    elif mode=='gum': 
        r=20+22*(.5+.5*math.sin(t*3.4));rgb(c,'2b1838');c.move_to(-22,58);c.line_to(22,58);c.stroke();circ(c,0,60+r*.35,r,'ff7ac0');circ(c,-r*.3,60,r*.2,'ffffff',.8)
    elif mode=='swallow': rgb(c,'2b1838');c.move_to(-24,60);c.curve_to(-10,68,10,68,24,60);c.stroke()
    elif mode=='smile': rgb(c,'2b1838');c.move_to(-34,50);c.curve_to(-18,80,18,80,34,50);c.stroke()
    c.restore()
def swallow_neck(c,x,y,s,skin,t):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-44,80,88,120,20);rgb(c,'d98e68');c.fill();u=(t*1.1)%1;c.save();c.translate(0,130+50*u);c.scale(1,.7);circ(c,0,0,18,TEAL,math.sin(math.pi*u));c.restore();c.restore()
def scene(c,t,i):
    if i==0:
        k=ez((t-2.75)/.75);z=1+3.2*k*k;c.save();c.translate(470,860);c.scale(z,z);c.translate(-470,-860);big_head(c,t,1);c.restore();head(c,'Why do your ears','pop on a plane?',1-ez((t-2.7)/.25))
        return
    if i==1:
        ear(c,t,0,.6,.6 if t>A[1]+1.4 else .6*ez((t-A[1])/1.4),.12,hl=on(t,A[1]+.4,A[1]+1.7))
        pill(c,'EARDRUM',560,430,52,'c8203f','ffffff',ez((t-A[1]-.35)/.2));arr(c,585,470,20,215,'c8203f',ez((t-A[1]-.35)/.2),12)
        k=ez((t-A[1]-1.7)/.2);pill(c,'AIR POCKET',800,560,52,TEAL,'ffffff',k);arr(c,775,600,-30,80,TEAL,k,12)
        txt(c,'EAR, CUT OPEN',W/2,300,60,(1,1,1,1));return
    if i==2:
        u=ez((t-A[2]-.2)/1.9);fl=ez((t-A[2]-2.3)/.3);w=ez((t-A[2]-2.5)/2)
        ear(c,t,-46*u*(1-w),.62-.36*u,.62-.34*w,.12+.75*fl,-1 if fl>.3 else 0,t-A[2],push=0)
        panel(c,t,1,1-.42*u,u);k=ez((t-A[2]-3.4)/.2);pill(c,'NARROW TUBE',420,1160,50,TEAL,'ffffff',k);arr(c,640,1140,190,-40,TEAL,k,14);return
    if i==3:
        u=ez((t-A[3]-.3)/2.6);q=ez((t-A[3]-2.6)/.5)
        ear(c,t,56*u+3*u*math.sin(t*9),.26+.72*u,.28,.0,hl=q,push=q)
        panel(c,t,0,.58+.42*u,u);pill(c,'PUSHED IN',560,1150,56,'c8203f','ffffff',q);return
    if i==4:
        ear(c,t,56+4*math.sin(t*9),.98,.28,0,hl=on(t,A[4],A[4]+1.5),push=on(t,A[4],A[4]+1.5))
        k=ez((t-A[4]-1.6)/.25);big(c,'STUFFY',330,130,'ffd23f',1-ez((t-A[4]-1.45)/.2));big(c,'TUBE CLOSED',330,110,'ff6b6b',k)
        x,y=tp(.55);y+=YO
        if k>0: c.arc(x,y,92+6*math.sin(t*6),0,7);c.set_line_width(14);c.set_source_rgba(*hx('ffd23f',k));c.stroke();c.set_line_width(20);c.set_line_cap(1);rgb(c,'c8203f',k);c.move_to(x-36,y-36);c.line_to(x+36,y+36);c.move_to(x+36,y-36);c.line_to(x-36,y+36);c.stroke()
        return
    if i==5:
        t0=A[5]+2.05
        if t<t0:
            c.set_source(lin(0,0,0,H,(0,*hx('12a3a8')),(1,*hx('0a5d78'))));c.paint()
            for j,(n,x,y,at,sk,hr,m) in enumerate((('SWALLOW',300,480,.25,'c98a5e','2a1a1a','swallow'),('YAWN',760,720,.8,'f2c09c','b5562b','yawn'),('CHEW GUM',300,1000,1.35,'8d5a3b','1d1420','gum'))):
                k=ez((t-A[5]-at)/.18)
                if k<=0: continue
                c.save();c.translate(x,y);c.scale(.7+.3*k,.7+.3*k);circ(c,0,0,196,'fff4e2',k)
                if k>.3:
                    c.save();c.arc(0,0,196,0,7);c.clip()
                    if j==0: swallow_neck(c,0,-14,1,sk,t)
                    face(c,0,-20 if j==0 else 0,1.05,sk,hr,m,t,0 if m=='yawn' else 1);c.restore()
                c.restore();pill(c,n,x+(370 if j!=1 else -400),y+20,58,'ffd23f',PLUM,k)
            return
        pt=A[5]+3.6;o=ez((t-A[5]-2.3)/.5);p=ez((t-pt)/.12);fill=ez((t-pt)/1.4)
        ear(c,t,56*(1-p)+10*p*math.exp(-(t-pt)*5)*math.sin((t-pt)*45) if t>pt else 56,.98-.18*fill,.28+.52*fill,o,1 if o>.4 else 0,t)
        if t>pt:
            u=ez((t-pt)/.5)
            for q in range(12):
                an=q*math.pi/6;r0=120+170*u;c.move_to(610+r0*math.cos(an),810+r0*math.sin(an));c.line_to(610+(r0+60)*math.cos(an),810+(r0+60)*math.sin(an));c.set_line_width(16);c.set_line_cap(1);rgb(c,'ffd23f',1-u);c.stroke()
            big(c,'POP!',390,220,'ffd23f',p)
            pill(c,'PRESSURE EVEN',360,1160,46,TEAL,'ffffff',ez((t-pt-.7)/.2))
        else: big(c,'TUBE OPENS',330,110,'ffffff',o)
        return
    # tips
    c.rectangle(0,0,W,760);c.set_source(lin(0,0,0,760,(0,*hx('ff9f6b')),(1,*hx('ffd08a'))));c.fill()
    c.rectangle(0,760,W,H);c.set_source(lin(0,760,0,1500,(0,*hx('6a4c93')),(1,*hx(PLUM))));c.fill()
    # window with runway
    c.save();rr(c,690,270,290,400,125);c.set_line_width(34);rgb(c,'fff4e2');c.stroke_preserve();c.clip();c.set_source(lin(0,270,0,670,(0,*hx('3f9bd8')),(1,*hx('d6f1fa'))));c.paint();h=520-60*ez((t-A[6])/4);c.rectangle(600,h,500,400);rgb(c,'5aa469');c.fill()
    c.move_to(820,h);c.line_to(850,h);c.line_to(960,700);c.line_to(720,700);c.close_path();rgb(c,'4b5563');c.fill()
    for q in range(4):
        u=((q/4+t*.5)%1)**2;y=h+u*(690-h);wd=3+9*u;c.rectangle(835-wd/2,y,wd,8+22*u);c.set_source_rgba(1,1,1,1);c.fill()
    c.restore()
    c.save();c.rectangle(0,0,W,760);c.clip();rr(c,170,640,340,240,70);rgb(c,'2a9d8f');c.fill();face(c,340,500,1.25,'f2c09c','3b2433','smile',t);c.restore()
    c.new_path();pill(c,'STAY AWAKE',340,300,54,PLUM,'ffd23f',ez((t-A[6]-.9)/.2))
    k=ez((t-A[6]-2.5)/.3)
    if k>0:
        c.save();c.translate((1-k)*300,0);c.rectangle(-400,760,W+800,H);c.clip();rr(c,240,1130,380,260,120);rgb(c,'ffe9a8',k);c.fill();face(c,430,1010,1.3,'f7c9a8','a5683f','baby',t)
        c.translate(432,1088);c.rotate(.38+.03*math.sin(t*6));circ(c,0,0,22,'d9a05b');rr(c,14,-30,34,60,10);rgb(c,'ff6b6b');c.fill();rr(c,46,-44,210,88,26);c.set_source_rgba(1,1,1,.95);c.fill();rr(c,110,-34,136,68,18);rgb(c,'fff0cf');c.fill()
        for q in range(4): c.rectangle(110+q*30,-34,5,24);rgb(c,'9fb0c6');c.fill()
        c.restore();pill(c,'GIVE A BOTTLE',740,900,54,'ffd23f',PLUM,k)
GROUP=[0,1,2,3,4,5,6]
