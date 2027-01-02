from creepy import *
NOCAP=(0,1)
SEM=dict(age=46,hair='short',hc='4a3626',beard=1)
SH='d3c8a6';DAY=('8fb4bd','d9d3ae','f0dcae')
def split(c,t,k,y=900,a=1):
    """the sky tears open and fire shows through"""
    if k<=0: return
    w=(20+560*k);z=1+.05*math.sin(t*11)
    glow(c,560,y-330,1000*k+200,'ff7a2a',.75*a)
    L=[(560+20*math.sin(n*2.3)-w*(n/9)**1.1*z*.5-20*(n%2),y-1000+n*112) for n in range(10)];R_=[(570+24*math.sin(n*1.7)+w*(n/9)**1.1*z*.5+22*(n%2),y-1000+n*112) for n in range(10)]
    c.new_path();[c.line_to(*p) for p in L+R_[::-1]];c.close_path();ink(c,lin(0,y-1000,0,y,(0,'fff2c0'),(.5,'ffb040'),(1,'e8481c')),12,'5a1a10')
    for n in range(7): x=560+(n-3)*w*.11;h=300*k*(1+.25*math.sin(t*9+n*2));c.new_path();c.move_to(x-36,y);c.curve_to(x-50,y-h*.5,x+10,y-h*.6,x+4,y-h);c.curve_to(x+50,y-h*.5,x+40,y-h*.3,x+36,y);c.close_path();ink(c,'ffd870',0)
def porch(c,t,k=0,man=1,dx=0,tilt=0,heat=0):
    sky(c,*[mix(q,w,min(1,k*1.2)) for q,w in zip(DAY,('7a2a1c','e8622a','ffc058'))]);split(c,t,k,960)
    D=mix('2f4a3e','3a1a14',k*.7);pines(c,t,985,17,230,mix(D,'8fa0a0',.3*(1-k)),3);pines(c,t,1060,12,330,D,4)
    c.rectangle(-60,1055,1240,900);c.set_source_rgba(*hx(mix('6f7a50','8a3a20',k*.6)));c.fill();line(c,[(-60,1055),(540,1060),(1140,1055)],8)
    poly(c,[(-80,1560),(1160,1560),(1400,2400),(-320,2400)],mix('8a6a48','a0502a',k*.5),11)
    for x in range(-200,1400,150): line(c,[(540+(x-540)*.86,1562),(x,2000)],5,a=.7)
    if man:
        c.save();c.rectangle(-200,-200,1500,1772);c.clip();c.translate(540+dx,1926);c.rotate(tilt);figure(c,0,0,1.5,dict(la=-.3-heat*1.9,la2=.25-heat*1.3,ra=.3+heat*1.9,ra2=-.25+heat*1.3,ll=-.5,ll2=.1,rl=.5,rl2=-.1),top=SH,legs='3c3a4a',back=True,**SEM);c.restore()
        if not tilt: rect(c,330,1560,420,34,'6b4a30',10);rect(c,360,1594,30,120,'6b4a30',9);rect(c,690,1594,30,120,'6b4a30',9)
    for x in(-10,1000): rect(c,x,380,92,1200,mix('7a5a3c','a0502a',k*.4),12)
    rect(c,-60,-500,1240,896,mix('6b4a30','8a3a20',k*.4),12)
def meteor(c,x,y,s=1):
    c.save();c.translate(x,y);c.rotate(.55);c.scale(s,s)
    poly(c,[(-46,0),(-90,-700),(0,-1100),(90,-700),(46,0)],'f0762c',11,6);poly(c,[(-24,-20),(-40,-460),(0,-640),(40,-460),(24,-20)],'ffd870',0,6);oval(c,0,-10,56,52,'5a4438',11);oval(c,-14,-22,12,10,'35261f',0);oval(c,18,6,9,8,'35261f',0);c.restore()
def centre(c,t,near=1):
    sky(c,'6d7f86','b8b49a','d8c49a');pines(c,t,1000,16,150,'6a6a62',8,bare=1,w=5);c.rectangle(-60,995,1240,950);c.set_source(lin(0,995,0,1920,(0,'8a8060'),(1,'3e3a2c')));c.fill();line(c,[(-60,995),(1140,995)],7)
    r=random.Random(3)
    for _ in range(30): x,y=r.uniform(0,1080),r.uniform(1040,1800);line(c,[(x,y),(x+50,y-5)],5,a=.4)
    pines(c,t,1150,8,620,'4a4238',5,bare=1,w=8,sway=.004);pines(c,t,1420,5,1000,'332c28',6,bare=1,w=10,sway=.004)
def flat(c,t,cx=540,cy=900,seed=2,n=120,near=0):
    sky(c,'7f949a','c4c0a2','e0cfa4');c.rectangle(-60,900,1240,1050);c.set_source(lin(0,900,0,1920,(0,'94906c'),(1,'4a4630')));c.fill();line(c,[(-60,900),(300,886),(760,892),(1140,900)],9)
    r=random.Random(seed);P=sorted([(r.uniform(-60,1140),900+30+(r.random()**1.5)*1000) for _ in range(n)],key=lambda p:p[1])
    for x,y in P: q=.25+(y-900)/620;felled(c,cx,cy-60,x,y,210*q,12*q+3,r.choice(('8a7a62','9c8c70','6e6250')))
def scene(c,t,i):
    u=t-S[i];q=t-A[i]
    if i==0:
        sky(c,'1c0f1e','4a1f2a','0e0810');stars(c,t,80);sp=ez(u/2.8);cam(c,1+.05*u);globe(c,540,1090,400,-250+352*sp,10+36*sp);k=ez((u-1.6)/1.0);meteor(c,1000-400*k,480+250*k,.34)
        r=random.Random(int(t*11));c.identity_matrix();text(c,'Where, and when,',540,250,92);text(c,'do you wake up tonight?',540,350,92,'ffa040');text(c,str(r.randint(900,1999)),540,1640,150,'f3ead8','Special Elite',.9)
    elif i==1:
        c.set_source_rgba(*hx('100806'));c.paint();cam(c,1+.045*u+.1*(1-ez(u/.2)),dx=8*math.sin(t*50)*(1-ez(u/.4)));globe(c,540,1090,400,102,46,'Russia',ez(u/.15));yy=1090-400*math.sin(math.radians(14.3));ripples(c,540,yy,t,'ffd060');meteor(c,560,yy-14,.36);c.identity_matrix()
        text(c,'VANAVARA',540,270,130,'f3ead8','Special Elite',ez((u-.1)/.2));text(c,'Siberia',540,350,60,'b9aa95','Special Elite',ez((u-.8)/.3));k=ez((q-1.75)/.12);text(c,'JUNE 30, 1908',540,1660,135*(1.25-.25*k),'ffa040','Special Elite',k)
        if u<.14: c.set_source_rgba(1,.95,.85,.7*(1-u/.14));c.paint()
    elif i==2:
        if q<2.3: sky(c,*DAY);cam(c,1.02+.03*u);pines(c,t,1120,10,420,'2f4a3e',4);rect(c,-60,1100,1240,900,'8a6a48',10);bust(c,540,790,1.3,SH,t=t,look=(.25*math.sin(t*.8),-.05),lid=.3,**SEM)
        else: cam(c,1.14-.05*(q-2.3),540,1100);porch(c,t)
    elif i==3:
        sky(c,*DAY);cam(c,1+.07*u,540,1000)
        c.save();c.translate(-30*u,0);pines(c,t,900,22,150,'7f9a94',11,x0=-60,x1=1240);c.restore();fog(c,t,900,.35,'e8e4cc');pines(c,t,1040,15,260,'4f6f62',12,x0=-60,x1=1240);pines(c,t,1260,10,430,'35503f',13);pines(c,t,1620,7,700,'22352b',14);c.rectangle(-60,1600,1240,400);c.set_source_rgba(*hx('1b2a22'));c.fill()
    elif i==4:
        k=ez((q-1.5)/.5)*.35;cam(c,1.04+.06*u,540,1000,dx=10*math.sin(t*50)*on(q,1.5,1.9));porch(c,t,k)
    elif i==5:
        k=.35+.65*ez(q/1.6);sky(c,*[mix(a,b,k) for a,b in zip(DAY,('6a1e18','e8622a','ffc058'))]);cam(c,1.0+.06*u,540,900);split(c,t,k*1.15,1080);pines(c,t,1110,16,300,'3a1a14',3,sway=.03);pines(c,t,1330,9,520,'240f0e',4,sway=.03);c.rectangle(-60,1320,1240,700);c.set_source_rgba(*hx('1c0c0c'));c.fill()
    elif i==6:
        c.set_source(lin(0,0,0,H,(0,'ffb850'),(.6,'e8622a'),(1,'7a2018')));c.paint();cam(c,1.03+.05*u,540,900);glow(c,540,300,1000,'fff0b0',.6)
        for n in range(9): x=60+n*120;P=[(x+22*math.sin(y*.012+t*5+n),y) for y in range(300,1700,90)];line(c,P,9,'fff0b0',.35)
        bust(c,540,800,1.35,mix(SH,'f0762c',.35),t=t*2,lid=.3 if q>.8 else .05,look=(0,-.2),mouth='grim',sweat=1,**SEM);glow(c,540,1350,700,'ff8a30',.35)
    elif i==7:
        if q<1.45: cam(c,1.25,540,1250);porch(c,t,.95,heat=1)
        else:
            z=ez((q-2.0)/.9);f=math.sin(math.pi*min(1,z));cam(c,1.0+.03*u,540,1150,dx=14*math.sin(t*52)*on(q,1.5,2.3));porch(c,t,.95*(1-ez((q-1.45)/.35)),man=0);rect(c,330,1560,420,34,'6b4a30',10);rect(c,360,1594,30,120,'6b4a30',9);rect(c,690,1594,30,120,'6b4a30',9)
            c.save();c.translate(540+270*z,1700-240*f+60*z);c.rotate(-1.5*z);figure(c,0,0,1.15,dict(la=-1.9,la2=-2.3,ra=1.9,ra2=2.3,ll=-.5,ll2=-.2,rl=.5,rl2=.3),top=SH,legs='3c3a4a',lid=0,mouth='o',**SEM);c.restore()
            if 1.5<q<1.75: glow(c,540,900,1400,'fff0c0',.5*(1-(q-1.5)/.25))
    elif i==8:
        if q<2.5:
            sky(c,'6a5a58','b8906a','d8b080');cam(c,1.03,540,960,dx=8*math.sin(t*38),dy=6*math.sin(t*44));pines(c,t*4,1000,14,260,'3a3430',3,sway=.07)
            for n in range(3): house(c,40+n*350,1300+30*(n%2),300,300,'8a6a48','4a3a34',0,n,'plank')
            c.rectangle(-60,1300,1240,700);c.set_source_rgba(*hx('5a5240'));c.fill();line(c,[(-60,1300),(1140,1302)],9);fog(c,t*8,1420,.35,'c8b090')
            for k in range(3): z=(t*.9+k/3)%1;c.new_path();c.arc(540,700,80+z*900,0,7);c.set_line_width(10);c.set_source_rgba(*hx('f3ead8',(1-z)*.45));c.stroke()
        elif q<4.0:
            c.set_source_rgba(*hx('5a4a34'));c.paint();cam(c,1.05,540,960,dx=16*math.sin(t*43),dy=12*math.sin(t*51));r=random.Random(8)
            for n in range(60): x,y=r.uniform(-40,1100),r.uniform(0,1900);hop=abs(math.sin(t*17+n))*26;oval(c,x,y-hop,r.uniform(12,34),r.uniform(8,20),'8a7a5c',6)
            g=ez((q-2.6)/1.0);line(c,[(540+40*math.sin(n*2.1)-20*n*.3,300+n*90*g) for n in range(15)],26,'1a120e')
        else:
            z=max(0,q-4.15);c.set_source_rgba(*hx('7a5a3c'));c.paint();cam(c,1.02+.03*(q-4),540,900)
            for n in range(13): rect(c,-60,n*150-20,1240,148,mix('7a5a3c','5a4028',.4*(n%2)),8)
            rect(c,210,430,660,760,'c9b090',18);rect(c,260,480,560,660,'4a5a62',10)
            if z<=0: rect(c,260,480,560,660,'a8c4c8',10)
            line(c,[(540,480),(540,1140)],22,'c9b090');line(c,[(260,810),(820,810)],22,'c9b090');r=random.Random(5)
            if z>0:
                for n in range(26): a=r.uniform(0,6.3);v=r.uniform(200,800);x,y=540+r.uniform(-240,240)+math.cos(a)*v*z,800+r.uniform(-280,280)+math.sin(a)*v*z*.6+900*z*z;s_=r.uniform(24,70);poly(c,[(x,y-s_),(x+s_*.7,y+s_*.4),(x-s_*.5,y+s_*.6)],'d4e6e6',6)
    elif i==9:
        c.set_source_rgba(*hx('1a120e'));c.paint();cam(c,1+.05*u);poly(c,[(110,520),(960,490),(980,1480),(90,1500)],'d8c69a',13);r=random.Random(2)
        for _ in range(46):
            x,y=r.uniform(150,920),r.uniform(560,1440)
            if abs(x-540)>90 or y<700 : line(c,[(x-14,y+16),(x,y-18),(x+14,y+16)],5,'5a6a4a')
        line(c,[(120,1120),(330,1080),(560,1150),(780,1090),(960,1130)],13,'6a8a90');rect(c,500,1330,70,54,'7a5a3c',8);poly(c,[(490,1334),(535,1290),(580,1334)],'4a2a24',8);k=ez((q-.5)/1.0)
        for n in range(int(12*k)): line(c,[(540,1270-n*48),(540,1244-n*48)],10,'c8381c')
        if k>.95: 
            for rr in(40,80,120): oval(c,540,660,rr,rr*.8,None,8,'c8381c')
        text(c,'N',860,640,80,'5a3a24','IM FELL English',1,0);c.identity_matrix();text(c,'~40 MILES',540,400,140,'ffa040','Special Elite',ez((q-.9)/.2))
    elif i==10:
        sky(c,'3a5a72','d08a6a','f4cf8a');glow(c,540,900,900,'ffe0a0',.45+.08*math.sin(t*1.5));cam(c,1+.035*u,540,1000)
        for n in range(7): line(c,[(-60,360+n*74+16*math.sin(t*.7+n)),(300,340+n*74),(700,372+n*72),(1140,350+n*74+14*math.sin(t*.6+n))],12,'fff0c8',.34)
        if q<2.7:
            for n,(x,w,h) in enumerate(((-60,240,330),(190,200,430),(410,260,300),(690,190,460),(900,260,350))): house(c,x,1240,w,h,'4a4a5e','2a2838',0,n,'stone')
            c.rectangle(-60,1236,1240,800);c.set_source_rgba(*hx('3a3a48'));c.fill();line(c,[(-60,1238),(1140,1240)],9);rect(c,500,620,110,620,'3e3e52',10);poly(c,[(486,624),(555,470),(624,624)],'2a2838',10);oval(c,555,716,46,46,'f0e6c8',8);line(c,[(555,716),(555,680)],7);line(c,[(555,716),(561,688)],6)
        else:
            c.rectangle(-60,1180,1240,900);c.set_source_rgba(*hx('4a5a48'));c.fill();line(c,[(-60,1180),(540,1170),(1140,1182)],9);bust(c,540,840,1.15,'3a4258',t=t,look=(.3*math.sin(t*2.4),.6),lid=.35,age=38,hair='hat',cap='2a2a34',hc='6b4a30')
            c.save();c.translate(540,1360);poly(c,[(-330,-120),(-4,-90),(-4,280),(-340,260)],'ece2c6',11);poly(c,[(4,-90),(330,-120),(340,260),(4,280)],'ddd2b4',11)
            for d in(-1,1):
                for n in range(8): line(c,[(d*40,-50+n*38),(d*170,-62+n*38),(d*300,-76+n*40)],5,'3a3030',.7)
            c.restore()
        c.identity_matrix();text(c,'AFTER MIDNIGHT',540,330,104,'fff0c8','Special Elite',ez((q-.6)/.25))
    elif i==11:
        y=1908+int(19*ez((q-.3)/2.2));k=q/4.3;sky(c,'a8bcc4','d4d8d4','e8e4d8') if y%2 else sky(c,'8aa0a8','c8ccc0','e0d8c0');cam(c,1.02+.03*u);pines(c,t,1060,14,330,'3c5650',21);c.rectangle(-60,1050,1240,900);c.set_source_rgba(*hx('e4e8e6'));c.fill();line(c,[(-60,1050),(540,1058),(1140,1050)],8);r=random.Random(3)
        for _ in range(16): x,yy=r.uniform(0,1080),r.uniform(1120,1800);line(c,[(x,yy),(x+60,yy-10),(x+120,yy)],5,'9ab0b8')
        X=-120+900*k
        for n in range(3): figure(c,X+n*190-180,1560+n*24,.95,dict(la=.5*math.sin(t*7+n),la2=.4,ra=-.5*math.sin(t*7+n),ra2=.3,ll=.4*math.sin(t*7+n+1),rl=-.4*math.sin(t*7+n+1),lean=.1),top=('5a4438','44505a','6b4a30')[n],legs='2b2a33',hair='hat',cap=('3a2c26','2c343c','4a3424')[n],hc='5b3520',beard=n!=1,age=44,look=(.6,0))
        for _ in range(60): x,yy=(r.random()*1300+t*60)%1200-60,(r.random()*1900+t*170)%1900;oval(c,x,yy,6,6,'ffffff',0)
        c.identity_matrix();text(c,str(y),540,430,240,'ffa040' if y<1927 else 'e8442c','Special Elite')
    elif i==12:
        if q<2.0: cam(c,1.25-.16*ez(u/2.2),540,1100);flat(c,t)
        else:
            k=q-2;c.set_source(lin(0,0,0,H,(0,'8a8662'),(1,'5a5638')));c.paint();cam(c,1.0+.05*k,540,900,r=.02*k);r=random.Random(4)
            for _ in range(150):
                a=r.uniform(0,6.3);d=180+(r.random()**.7)*950;x,y=540+math.cos(a)*d,900+math.sin(a)*d;X,Y=x+math.cos(a)*100,y+math.sin(a)*100;line(c,[(x,y),(X,Y)],15);line(c,[(x,y),(X,Y)],8,'b0a080')
            glow(c,540,900,260,'ffe0a0',.35)
        c.identity_matrix();text(c,'800+ SQUARE MILES',540,330,104,'ffa040','Special Elite',ez((q-1.0)/.2))
    elif i==13:
        cam(c,1.05+.1*ez(u/2.7),540,980);flat(c,t,seed=5,n=90);k=min(1,u/2.8);figure(c,560-20*k,1640-330*k,1.25-.55*k,dict(la=.4*math.sin(t*8),la2=.3,ra=-.4*math.sin(t*8),ra2=.2,ll=.35*math.sin(t*8+1),rl=-.35*math.sin(t*8+1)),top='5a4438',legs='2b2a33',back=True,hc='3a2c26')
    elif i==14:
        centre(c,t) if 0 else None
        cam(c,1.02+.06*u,540,1000,dy=(40*ez(u/4)));centre(c,t);fog(c,t,1120,.22,'d8d0b8')
        figure(c,800,1640,.95,STAND,top='5a4438',legs='2b2a33',back=True,hc='3a2c26')
        c.identity_matrix();text(c,'NO CRATER',540,330,150,'e8442c','Special Elite',ez((q-.15)/.15))
    elif i==15:
        if q<1.5: c.set_source_rgba(*hx('0a0605'));c.paint();cam(c,1+.05*u);z=ez((q-.35)/.15);text(c,'TRUE STORY',540,900,140*(1.15-.15*z),'ffa040','Special Elite',z);line(c,[(240,960),(240+600*z,956)],12,'e8442c') if z>.1 else None
        else:
            k=(q-1.5)/5.2;sky(c,'16202e','4a5a68','c89a6a');cam(c,1+.03*u,540,900);b=ez((k-.5)/.07)
            if k<.52: meteor(c,1060-470*k/.5,-60+780*k/.5,.42)
            if b>0: glow(c,590,720,700*b+200,'ffb040',.85-.4*ez((k-.6)/.4));R=150*b+70*(k-.5);c.new_path();blob(c,[(590+math.cos(a*.57)*(R+22*math.sin(a*3+t*6)),720+math.sin(a*.57)*(R+22*math.cos(a*4+t*5))) for a in range(11)]);ink(c,'ffd870',12,'8a2a14')
            if b>0: 
                for n in range(3): z=(k-.5)*2-n*.16;z>0 and (c.new_path(),c.arc(590,720,160+z*900,0,7),c.set_line_width(10),c.set_source_rgba(*hx('fff0c8',max(0,.7-z*.7))),c.stroke())
            pines(c,t,1420,20,130,'1c2a24',3,sway=.01);c.rectangle(-60,1410,1240,600);c.set_source_rgba(*hx('141e1a'));c.fill();line(c,[(880,1400),(880,760)],8,'f3ead8');line(c,[(850,800),(880,756),(910,800)],8,'f3ead8');line(c,[(850,1360),(880,1404),(910,1360)],8,'f3ead8');c.identity_matrix();text(c,'MILES UP',540,330,120,'ffa040','Special Elite',ez((q-4.6)/.2))
    elif i==16:
        c.set_source_rgba(*hx('1a120e'));c.paint();cam(c,1+.05*u,540,900);glow(c,540,800,700,'ffb050',.3);poly(c,[(150,640),(930,640),(960,1100),(120,1100)],'5a4028',13);poly(c,[(190,680),(890,680),(910,1060),(170,1060)],'2a1c16',9);rect(c,290,990,500,54,'e6dcc0',7);text(c,'LARGE PIECES: NONE',540,1030,38,'3a2a1e','Special Elite',1,0)
        z=(t*.35)%1;glow(c,250+600*z,860,160,'fff0c8',.35);oval(c,540,850,120,70,None,5,'8a7a62')
    elif i==17:
        cam(c,1.0+.035*u,540,1000)
        if q<2.0: flat(c,t,seed=9,n=110);fog(c,t,960,.3,'e0cfa4')
        else:
            sky(c,'1c0f1e','6a2a2a','e8803a');glow(c,540,980,700,'ffb040',.5);pines(c,t,1010,16,170,'2a1418',8,bare=1,w=5);c.rectangle(-60,1005,1240,950);c.set_source_rgba(*hx('1a0e10'));c.fill();pines(c,t,1200,8,640,'1c0f12',5,bare=1,w=8,sway=.004);pines(c,t,1480,5,1020,'100809',6,bare=1,w=10,sway=.004);r=random.Random(6);[oval(c,(r.uniform(0,1080)+30*math.sin(t+n))%1080,(r.uniform(0,1900)+t*r.uniform(30,80))%1900,r.uniform(3,7),r.uniform(3,6),'c8a080',0) for n in range(70)]
