from creepy import *
NOCAP=(0,1)
YOU=dict(age=29,hair='short',hc='1c1414',skin='brown')
M=(dict(skin='brown',hair='short',hc='1c1414',age=30),dict(skin='dark',hair='short',hc='120e0e',age=26),dict(skin='brown',hair='hat',cap='d8cfb8',hc='2a1e1a',age=44,beard=1),dict(skin='dark',hair='bald',hc='120e0e',age=38),dict(skin='brown',hair='hat',cap='a85a3a',hc='1c1414',age=34))
TOPS=('c9b48c','8a5a3c','d8cfb8','6a6a52','a8763c');NIGHT=('080c1c','141c36','2a2c44');DUSK=('3a2040','a8502e','f0a040')
def ground(c,y,a='8a6238',b='3a2618'): c.rectangle(-80,y,1280,1700);c.set_source(lin(0,y,0,H,(0,a),(1,b)));c.fill();line(c,[(-80,y),(540,y+4),(1180,y)],9)
def grass(c,t,y,h,col,seed=1,n=60,w=7):
    r=random.Random(seed)
    for k in range(n): x=-40+1160*(k+.5)/n+r.uniform(-14,14);L=h*r.uniform(.6,1.15);b=r.uniform(-30,30)+14*math.sin(t*1.5+x*.01);line(c,[(x,y+20),(x+b*.3,y-L*.5),(x+b,y-L)],w,mix(col,'000000',r.uniform(0,.3)))
def paw(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.new_path();blob(c,[(-90,-120),(-100,-240),(-84,-520),(84,-520),(100,-240),(90,-120),(0,-70)]);ink(c,'b98a4e',12)
    for d in(-66,-22,22,66): c.new_path();c.move_to(d-13,-70);c.curve_to(d-12,-20,d-4,-6,d+4,4);c.curve_to(d+10,-20,d+14,-40,d+13,-70);ink(c,'efe6cf',7);oval(c,d,-96,27,42,'c4985c',9)
    c.restore()
def bridge(c,t,y=1000,done=3):
    for k in range(done): x=120+k*300;poly(c,[(x-46,y+330),(x-34,y),(x+34,y),(x+46,y+330)],'9a8a76',11);[line(c,[(x-38,y+q),(x+38,y+q)],4,a=.5) for q in(70,150,230)]
    L=120+(done-1)*300+70;rect(c,-80,y-46,L+80,46,'5a3a2a',11)
    for k in range(int((L+80)/80)): line(c,[(-70+k*80,y-4),(-30+k*80,y-44)],6,a=.7)
    line(c,[(-80,y-58),(L,y-58)],14,'6a6a72')
def worker(c,k,x,y,s,pose=STAND,**q): kw={**M[k%5],**q};figure(c,x,y,s,pose,top=TOPS[k%5],legs=('4a4038','d8cfb8')[k%2],**kw)
def camp(c,t,dark=.45,fire=1):
    sky(c,*NIGHT);stars(c,t,80);ground(c,1130,'3a2c2c','120c14');tent(c,250,1250,.9,dark=dark);tent(c,820,1230,.85,dark=dark);tent(c,540,1330,1.1,dark=dark*.7)
    if fire: campfire(c,540,1560,1.0,t)
def scene(c,t,i):
    u=t-S[i];q=t-A[i]
    if i==0:
        sky(c,'1c0e08','5a2c14','100806');stars(c,t,80);sp=ez(u/2.4);cam(c,1+.05*u);globe(c,540,1090,400,260-221.5*sp,-20+28*sp);paw(c,540,710+10*math.sin(t*6)+44*ez((u-2.0)/.2),.42,.04*math.sin(t*3))
        r=random.Random(int(t*11));c.identity_matrix();text(c,'Where, and when,',540,250,92);text(c,'do you wake up tonight?',540,350,92,'f0b040');text(c,str(r.randint(900,1999)),540,1640,150,'f3ead8','Special Elite',.9)
    elif i==1:
        c.set_source_rgba(*hx('0e0806'));c.paint();cam(c,1+.05*u+.1*(1-ez(u/.2)),dx=8*math.sin(t*50)*(1-ez(u/.4)));globe(c,540,1090,400,38.5,8,'Kenya',ez(u/.15));yy=1090+400*math.sin(math.radians(11));ripples(c,540,yy,t,'f0b040');paw(c,540,yy-70,.3);c.identity_matrix()
        text(c,'TSAVO',540,290,180,'f3ead8','Special Elite',ez((u-.1)/.2));text(c,'Kenya',540,370,60,'c9b48c','Special Elite',ez((u-.8)/.3));k=ez((q-1.5)/.12);text(c,'DECEMBER 1898',540,1660,130*(1.25-.25*k),'f0b040','Special Elite',k)
        if u<.14: c.set_source_rgba(1,.95,.85,.7*(1-u/.14));c.paint()
    elif i==2:
        sky(c,'b8a878','e8cc8a','f4dca0');glow(c,800,420,420,'fff0b0',.6);cam(c,1.02+.03*u,540,1000);ground(c,1010,'b08a4c','6a4a28')
        if q<1.6: acacia(c,920,1040,.7);bust(c,540,810,1.3,'c9b48c',t=t,look=(.2*math.sin(t*1.2),0),lid=.25,sweat=1,**YOU)
        else:
            c.new_path();c.move_to(-80,1240);c.line_to(1180,1180);c.line_to(1180,1400);c.line_to(-80,1480);c.close_path();ink(c,'5a8078',11);[line(c,[(60+k*200+30*math.sin(t+k),1330+10*k%40),(130+k*200+30*math.sin(t+k),1322+10*k%40)],5,'c8dcd0',.7) for k in range(6)];bridge(c,t,1000)
            for k,(x,y) in enumerate(((120,1850),(390,1910),(690,1870),(950,1930))): a=math.sin(t*5+k*1.4);worker(c,k,x,y,.85,dict(la=-.5-.8*max(0,a),la2=-.9-1.2*max(0,a),ra=.5+.8*max(0,a),ra2=-.5-.6*max(0,a),lean=.1))
            worker(c,1,300,956,.42,dict(la=-.3,ra=.5+.4*math.sin(t*6)));worker(c,2,560,956,.42,dict(la=-.5,ra=.3+.5*math.sin(t*6+1)))
    elif i==3:
        cam(c,1.16-.14*ez(u/3.2),540,1200);camp(c,t);thorns(c,-80,1160,1160,120,3,'2e2422');thorns(c,-120,1200,1860,330,1,'4a3628',10)
    elif i==4:
        cam(c,1.02+.06*u,540,1150);sky(c,*NIGHT);stars(c,t,60);ground(c,1130,'241c26','0c0810');k=ez((q-.3)/.4)
        for x,y,ph in((360,1010,0),(730,960,1.3)): c.save();c.translate(0,0);lionside(c,x+70,y+330,.72,t*.6,mix('a87c46','0a0c1c',.78),1,.5,8);c.restore();on_=0 if (t*.5+ph)%1.6<.09 else k;glow(c,x-207,y+92,60,'ffd050',.7*on_);oval(c,x-207,y+92,11,8*max(.1,on_),'fff0a8',0)
        thorns(c,-80,330,1560,420,1,'4a3628',11);thorns(c,760,1180,1560,420,5,'4a3628',11);r=random.Random(2)
        for n in range(9): x=370+n*44;line(c,[(x,1570),(x+r.uniform(-60,60),1550-r.uniform(0,40))],9,'4a3628')
    elif i==5:
        if q<1.5: sky(c,*DUSK);glow(c,540,1000,620,'ffc060',.6);ground(c,1160,'5a3418','1c100c');cam(c,1.03+.05*u,540,1100);acacia(c,870,1180,.9,'2a2a1c');lionside(c,640-60*q,1560,1.0,t,'a87c46');c.identity_matrix();text(c,'9 MONTHS',540,350,150,'f3ead8','Special Elite',ez((q-.6)/.2))
        else: c.set_source(lin(0,0,0,H,(0,'1c0e0c'),(1,'5a2c14')));c.paint();glow(c,540,860,700,'f0a040',.3);cam(c,1.0+.07*(q-1.5),540,860);lionface(c,540,760,1.3);c.identity_matrix();text(c,'NO MANES',540,330,150,'f3ead8','Special Elite',ez((q-1.9)/.2))
    elif i==6:
        if q<1.7: cam(c,1.25-.06*u,540,1420);camp(c,t);campfire(c,540,1560,1.35,t)
        elif q<2.55:
            sky(c,*NIGHT);ground(c,1180,'3a2420','120c14');campfire(c,540,1900,1.8,t);cam(c,1.05,540,1000,dx=5*math.sin(t*40))
            for k,x in enumerate((180,440,700,930)): worker(c,k,x,1540+20*(k%2),1.15,dict(la=-2.5+.35*math.sin(t*9+k),la2=-2.8,ra=2.5+.35*math.sin(t*9+k+1),ra2=2.8,hop=8*abs(math.sin(t*9+k))),mouth='o',lid=0)
        else: k=ez((q-2.55)/.9);c.set_source_rgba(*hx('060408'));c.paint();glow(c,540,1900,900,'ff8a3a',.35);cam(c,1+.25*k,540,800);eyes(c,540,800,2.6);c.rectangle(-200,1290,1500,900);c.set_source_rgba(*hx('0c0808'));c.fill();grass(c,t,1300,420,'1c1414',4,50,9);grass(c,t,1700,560,'140e0e',6,44,12);grass(c,t,2050,600,'0e0a0a',7,40,14)
    elif i==7:
        c.set_source(lin(0,0,0,H,(0,'c9b080'),(1,'8a6a40')));c.paint();cam(c,1.02+.03*u,540,900);P=[(190,620),(450,760),(700,620),(900,800),(260,960),(560,1040),(820,1100)];line(c,[(-60,900),(300,840),(640,880),(1140,700)],20,'3a2c24');[line(c,[(-40+k*60,912-k*4 if k<6 else 880-k*1),(-30+k*60,872-k*4 if k<6 else 840-k*1)],6) for k in range(20)];line(c,[(520,400),(470,700),(540,960),(470,1300)],26,'6a9a98')
        o=(2,5,0,3,6,1,4);n=int(max(0,q-.2)/.52)
        for k,(x,y) in enumerate(P):
            hit=n<7 and o[n]==k and q>.2
            if hit: glow(c,x,y-20,150,'c8281c',.7)
            tent(c,x,y+30,.34 if not hit else .4,'e8dcb8' if not hit else 'e8442c')
        c.identity_matrix();text(c,'WHO\'S NEXT?',540,350,140,'f3ead8','Special Elite',ez((q-2.5)/.2))
    elif i==8:
        if q<1.7:
            sky(c,*NIGHT);stars(c,t,80);moon(c,250,420,64);ground(c,1160,'241c26','0c0810');cam(c,1+.04*u,700,1100)
            for k in range(3): z=(t*.7+k/3)%1;c.new_path();c.arc(800,1130,30+z*900,3.3,6.1);c.set_line_width(12);c.set_source_rgba(*hx('f0b040',.7*(1-z)));c.stroke()
            acacia(c,800,1180,.5,'141a16');acacia(c,240,1240,.8,'10140f')
        else:
            k=q-1.7;sky(c,*NIGHT);stars(c,t,80);ground(c,1180,'241c26','0c0810');cam(c,1.02+.06*k,540,850);bust(c,540,830,1.3,mix('c9b48c','0a0c1c',.35),t=t*.3,look=(.9*(1 if k<.9 else -1),-.1),lid=0,mouth='grim',sweat=1,**YOU);c.identity_matrix();text(c,'SILENCE',540,330,150,'f3ead8','Special Elite',.9*ez((q-2.3)/.5))
    elif i==9:
        c.set_source(lin(0,0,0,H,(0,'04060e'),(1,'14141c')));c.paint();stars(c,t,50,.5);cam(c,1.02+.16*ez(u/2.6),540,960);grass(c,t,1200,520,'1c2420',7,54,9);x=330+110*u;eyes(c,x,1010+6*math.sin(t*5),1.25,1,blink=0 if 1.2<q<1.3 else 1);eyes(c,960-60*u,930,.7,.8);grass(c,t,1500,640,'121814',9,44,12);grass(c,t,1950,700,'0a0e0c',3,36,15)
    elif i==10:
        k=min(1,u/5);sky(c,'8a7a68','d8b888','f0d4a0');ground(c,1080,'a07a46','5a3e24');cam(c,1.03+.03*u,540,1050,dx=4*math.sin(t*23))
        for d in(-1,1): line(c,[(540+d*34,1084),(540+d*420,2000)],22,'5a5a64')
        for n in range(11): z=(n/11)**1.7;y=1095+z*860;w=60+z*440;line(c,[(540-w,y),(540+w,y)],12+z*26,'4a3222')
        s_=.5+.3*ez(min(1,q/3.2));b=3*math.sin(t*30) if q<3.2 else 0;c.save();c.translate(540,1230+70*ez(q/3.2)+b);c.scale(s_,s_)
        for n in range(8): z=(t*.45+n/8)%1;oval(c,40*math.sin(n*2)+z*160,-800-z*420,50+110*z,44+90*z,mix('5a5250','a89a8c',z),8)
        rect(c,-46,-800,92,190,'2a2428',12);oval(c,0,-440,240,240,'2e2a30',14);oval(c,0,-440,176,176,'3e3840',10);glow(c,0,-650,260,'ffe08a',.6);oval(c,0,-640,56,56,'ffe9a8',11);rect(c,-280,-230,560,70,'7a2f2b',12);poly(c,[(-240,-160),(240,-160),(160,-20),(-160,-20)],'2a2428',12)
        for d in(-1,1): oval(c,d*190,-214,30,30,'8a8a92',8)
        c.restore()
        for n,(x,y,s2) in enumerate(((330,1440,.66),(760,1450,.66),(470,1560,.8),(640,1590,.82))):
            z=ez((q-.9-n*.25)/.4)
            if z<1: worker(c,n,x,y,s2,dict(la=-2.3,la2=-2.6,ra=2.3,ra2=2.6,ll=.4*math.sin(t*12+n),rl=-.4*math.sin(t*12+n)),back=True) 
            else: c.save();c.translate(x+(300*s2 if n%2==0 else -300*s2),y+20);c.rotate(-1.5 if n%2==0 else 1.5);worker(c,n,0,0,s2,dict(la=-2.7,la2=-2.9,ra=2.7,ra2=2.9),lid=.0,mouth='o');c.restore()
        for n,x in enumerate((90,985)): worker(c,n+3,x,1760,1.0,dict(la=-2.4+.3*math.sin(t*8),la2=-2.8,ra=2.4+.3*math.sin(t*8+1),ra2=2.8),back=True)
        c.identity_matrix();text(c,'DECEMBER 1',540,330,120,'f3ead8','Special Elite',ez((q-.3)/.2))
    elif i==11:
        sky(c,'b8a878','e0c488','ecd49a');cam(c,1.0+.05*u,540,1000);ground(c,1010,'b08a4c','6a4a28');c.new_path();c.move_to(-80,1240);c.line_to(1180,1180);c.line_to(1180,1400);c.line_to(-80,1480);c.close_path();ink(c,'5a8078',11);bridge(c,t,1000);line(c,[(250,1690),(520,1640)],22,'8a5f3a');poly(c,[(500,1600),(600,1620),(580,1690),(486,1670)],'6a6a72',10);rect(c,700,1600,170,90,'8a5f3a',11);line(c,[(700,1645),(870,1645)],6);z=(t*60)%1300;c.new_path();blob(c,[(z-100,1560),(z-76,1534),(z-50,1556),(z-74,1580)]);ink(c,'a8854a',5)
        c.identity_matrix();text(c,'DAY '+str(1+int(20*ez(q/1.7))),540,400,170,'e8442c','Special Elite')
    elif i==12:
        sky(c,*NIGHT);stars(c,t,80);ground(c,1380,'2e2426','0e0a10')
        if q<1.5:
            moon(c,900,300,56);cam(c,1.02+.04*u,540,900);line(c,[(540,1480),(560,1000),(530,620)],120,INK);line(c,[(540,1480),(560,1000),(530,620)],92,'4a3628')
            for P in([(550,1000),(300,860),(120,800)],[(556,900),(800,760),(1000,720)],[(540,720),(360,560),(200,520)]): line(c,P,54,INK);line(c,P,34,'4a3628')
            for a,b,w in((180,440,250),(560,380,300),(920,560,240)): c.new_path();blob(c,[(a-w,b+40),(a-w*.6,b-80),(a,b-110),(a+w*.6,b-80),(a+w,b+40),(a,b+70)]);ink(c,'1c2a1c',12)
            for n,(x,y,a) in enumerate(((240,800,.08),(850,690,-.06),(340,520,.05),(700,930,-.03))):
                c.save();c.translate(x,y+3*math.sin(t*2+n));c.rotate(a);rect(c,-130,0,260,22,'8a5f3a',9);c.new_path();blob(c,[(-90,0),(-60,-44),(40,-48),(110,-26),(118,0)]);ink(c,('8a8478','7a4a34','6a6a52','a8763c')[n],9);oval(c,-108,-26,28,28,SK[('brown','dark')[n%2]],8);line(c,[(-118,-26),(-106,-22),(-98,-27)],4)
                for d in(-90,90): line(c,[(d-16,-10),(d,34),(d+16,-10)],7,'d8c89a')
                c.restore()
        elif q<3.3:
            cam(c,1.02+.04*(q-1.5),540,1000)
            for x in(320,760): line(c,[(x,1400),(x+(20 if x<500 else -20),900)],40,INK);line(c,[(x,1400),(x+(20 if x<500 else -20),900)],22,'5a4430')
            line(c,[(330,1340),(745,960)],14,'5a4430');line(c,[(750,1340),(335,960)],14,'5a4430');rect(c,250,620,580,290,'6a6a72',13);[line(c,[(262,620+k*58),(820,620+k*58)],4,a=.5) for k in range(1,5)];[oval(c,270+k*60,640,6,6,INK,0) for k in range(10)]
            for n,x in enumerate((330,480,620,750)): c.save();c.rectangle(-100,-100,1400,722);c.clip();worker(c,n,x,800,.68,look=(.8*math.sin(t*1.5+n),.5),lid=.02,mouth='grim');c.restore()
            line(c,[(245,620),(835,620)],13);eyes(c,960,1330,.6);eyes(c,120,1310,.5)
        else:
            cam(c,1.04,540,1000);c.rectangle(-80,1180,1280,1500);c.set_source(lin(0,1180,0,1900,(0,'5a4030'),(1,'2a1a14')));c.fill();line(c,[(-80,1180),(1180,1180)],10);tent(c,540,1180,1.75,dark=.45);c.new_path();blob(c,[(330,1180),(750,1180),(730,1560),(540,1620),(350,1560)]);ink(c,'120c10',13);r=random.Random(4);[oval(c,r.uniform(-20,1100),r.uniform(1230,1880),r.uniform(8,22),r.uniform(6,14),'6a4c38',5) for _ in range(26) if 1]
            c.new_path();blob(c,[(335,1185),(745,1185),(728,1556),(540,1616),(352,1556)]);ink(c,'120c10',0)
            for x in(450,630): c.save();c.rectangle(300,1180,480,410);c.clip();head(c,x,1420,.44,skin='brown' if x<500 else 'dark',hair='short',hc='1c1414',look=(0,-.9),lid=0,mouth='grim',age=30);c.restore()
            for k in range(6): rect(c,330+k*72,1168-4*(k%2),66,22,'8a5f3a',7)
    elif i==13:
        k=ez((u)/6);sky(c,'04060e','0e1428','1c2034');stars(c,t,70);ground(c,1330,'1e1a20','0a080c');cam(c,1.0+.06*k,540,1000);a=t*1.15;back_=math.cos(a)>0;X=540+330*math.sin(a)
        if back_: lionside(c,X,1420,.55,t,mix('a87c46','0a0c1c',.55),-1 if math.cos(a)>0 else 1);
        for x in(400,680): line(c,[(x-(40 if x<500 else -40),1560),(x,860)],36,INK);line(c,[(x-(40 if x<500 else -40),1560),(x,860)],20,'6b4a30')
        rect(c,340,840,400,34,'6b4a30',11);line(c,[(380,1440),(690,1000)],12,'6b4a30');c.save();c.rectangle(-100,-100,1400,942);c.clip();figure(c,540,1040,.84,dict(la=-.9,la2=1.3,ra=.5,ra2=-1.5),top='c9b48c',legs='8a7a58',skin='pale',hair='hat',cap='b8a478',hc='5a3a24',age=32,lid=.0,look=(max(-1,min(1,(X-540)/260)),.8),mouth='grim');c.restore();c.save();c.translate(540,800);c.rotate(-.35);line(c,[(-60,0),(170,0)],22,INK);line(c,[(-60,0),(170,0)],10,'5a5a64');c.restore()
        if not back_: lionside(c,X,1690,.85,t,mix('a87c46','0a0c1c',.35),1)
        grass(c,t,1900,170,'161818',5,50,9);c.identity_matrix();text(c,'JOHN PATTERSON',540,300,92,'f3ead8','Special Elite',on(q,.8,2.4));text(c,'ABOUT 2 HOURS',540,300,110,'f0b040','Special Elite',ez((q-4.6)/.2))
    elif i==14:
        c.set_source_rgba(*hx('05060c'));c.paint();stars(c,t,50,.5);h=.55;s1=ez((q-h)/.04);s2=ez((q-2.1)/.04);cam(c,1.02+.03*u);c.rectangle(-200,1240,1500,900);c.set_source_rgba(*hx('080a10'));c.fill();grass(c,t,1250,420,'141a18',4,54,9)
        if s1<1: eyes(c,330,950,1.2)
        if s2<1 : eyes(c,760,900,1.2,1 if q>.0 else 0)
        for z in(q-h,q-2.1):
            if 0<z<.4: glow(c,540,1500,1500,'ffe0a0',.75*(1-z/.4))
        grass(c,t,1700,560,'0c100e',9,44,13);grass(c,t,2050,560,'090c0b',3,40,14);c.identity_matrix();text(c,'ONE',330,760,120,'f3ead8','Special Elite',ez((q-h-.2)/.2));text(c,'TWO',760,760,120,'f3ead8','Special Elite',ez((q-2.3)/.2));text(c,'20 DAYS LATER',540,400,120,'f0b040','Special Elite',ez((q-1.3)/.2))
    elif i==15:
        if q<2.6:
            c.set_source(lin(0,0,0,H,(0,'1a1210'),(1,'3e2a1c')));c.paint();glow(c,540,760,800,'e8a040',.3);cam(c,1.02+.03*u,540,800);poly(c,[(150,480),(530,510),(530,1130),(140,1090)],'e0d0a6',12);poly(c,[(550,510),(930,480),(940,1090),(550,1130)],'d4c398',12);r=random.Random(3);[line(c,[(190 if k<12 else 600,560+(k%12)*44),((190 if k<12 else 600)+r.uniform(230,290),562+(k%12)*44)],5,'3a2a1e',.55) for k in range(24)];c.identity_matrix();text(c,'135',540,420,280,'f3ead8','Special Elite',ez((q-.9)/.2));text(c,'claimed',540,1400,90,'f0b040','IM FELL English',ez((q-.9)/.2))
        else:
            k=q-2.6;c.set_source(lin(0,0,0,H,(0,'0e1c20'),(1,'1e3a3c')));c.paint();cam(c,1.0+.03*k,540,900);glow(c,540,820,640,'8ad0c0',.3);c.save();c.new_path();c.arc(540,840,330,0,7);c.clip();c.set_source_rgba(*hx('dfe6cc'));c.paint();r=random.Random(5)
            for n in range(9): y=560+n*70;P=[(x,y+40*math.sin(x*.01+n*1.7)+10*math.sin(t+n)) for x in range(180,920,60)];line(c,P,17,INK);line(c,P,9,('8a5f3a','b98a4e','5a4028')[n%3])
            c.restore();oval(c,540,840,330,330,None,34,'2a2a30');c.identity_matrix();z=ez((q-3.9)/.3);text(c,'135',540,420,200,'8a8f90','Special Elite',1-z);text(c,'AROUND 35',540,420,170,'f0b040','Special Elite',z)
    elif i==16:
        c.set_source(lin(0,0,0,H,(0,'0e1216'),(1,'2c2420')));c.paint();cam(c,1.02+.12*ez(u/5.5),540,900);glow(c,540,800,700,'c8d8c8',.25);c.new_path();blob(c,[(-160,430),(260,350),(820,350),(1240,430),(1240,600),(540,690),(-160,600)]);ink(c,'8a4a44',14)
        c.new_path();c.move_to(400,600);c.curve_to(390,820,430,960,470,1060);c.line_to(520,1010);c.line_to(550,1080);c.line_to(600,1000);c.curve_to(660,860,690,760,680,600);c.close_path();ink(c,'e6dab4',15);c.new_path();blob(c,[(500,1000),(480,860),(540,780),(600,860),(590,980),(550,1050)]);ink(c,'3a2420',10)
        for x in(170,860): c.new_path();c.move_to(x-50,600);c.curve_to(x-50,740,x-10,800,x,840);c.curve_to(x+20,790,x+54,730,x+54,600);c.close_path();ink(c,'e6dab4',12)
        r=random.Random(4);k=ez((q-1.5)/.8)
        for n in range(13): x=r.uniform(505,580);a=r.uniform(-.8,.8);hum=n==6;L=r.uniform(90,160);P=[(x,930),(x+math.sin(a)*L*.5,930+L*.5),(x+math.sin(a)*L+8*math.sin(t*2+n),930+L*.9)];line(c,P,7,('b98a4e','d8c49a','8a5f3a')[n%3],k)
        z=ez((q-3.9)/.3)
        if z>0: P=[(545,900),(600,1020),(720,1080),(800,1050)];line(c,P,15,'e8442c',z);line(c,P,6,'1a1214',z)
        c.identity_matrix();text(c,'2024',540,290,150,'f0b040','Special Elite',ez((q-.2)/.2)*(1-ez((q-3.7)/.2)));text(c,'HUMAN',540,290,170,'e8442c','Special Elite',z)
    elif i==17:
        if q<1.5: c.set_source_rgba(*hx('0a0604'));c.paint();cam(c,1+.05*u);z=ez((q-.35)/.15);text(c,'TRUE STORY',540,900,150*(1.15-.15*z),'f0b040','Special Elite',z)
        elif q<4.2:
            k=q-1.5;c.set_source(lin(0,0,0,H,(0,'1c1a20'),(1,'2e2a30')));c.paint();cam(c,1.0+.05*k,540,900);rect(c,70,480,940,760,'d8b878',0);c.set_source(lin(0,480,0,1240,(0,'9ab0b0'),(.6,'e8d4a0'),(.61,'b08a4c'),(1,'8a6234')));c.rectangle(70,480,940,760);c.fill();acacia(c,830,960,.42,'6a7a4a');lionside(c,390,1180,.62,0,'b98a4e',1,0,8);lionside(c,720,1100,.5,0,'b08248',-1,0,8);rect(c,60,470,960,780,None,26);line(c,[(150,540),(330,1160)],26,'ffffff',.13);line(c,[(230,540),(380,1060)],12,'ffffff',.13);c.rectangle(-60,1250,1240,900);c.set_source_rgba(*hx('3a3438'));c.fill();line(c,[(-60,1250),(1140,1250)],10)
            for n,x in enumerate((240,520,860)): figure(c,x,1760,.95 if n!=1 else .72,STAND,top=('3a4a6a','7a3a3a','4a5a4a')[n],legs='22222a',back=True,hc=('4a3020','1c1414','8a6a3a')[n])
            c.identity_matrix();text(c,'CHICAGO',540,350,130,'f3ead8','Special Elite',ez((q-3.0)/.2))
        else:
            k=q-4.2;out=ez((t-E[17]-.25)/.25);c.set_source(lin(0,0,0,H,(0,'14100e'),(1,'4a2c16')));c.paint();cam(c,1.0+.1*ez(k/3),540,850);glow(c,540,850,760,'f0a040',.3);lionface(c,540,770,1.3,'b98a4e',lit=0);line(c,[(90,300),(330,1300)],34,'ffffff',.1);line(c,[(200,300),(400,1200)],14,'ffffff',.1);c.identity_matrix();text(c,'WHY?',540,330,190,'f3ead8','Special Elite',ez((q-5.2)/.25))
            if out>0: c.set_source_rgba(0,0,0,.95*out);c.paint()
