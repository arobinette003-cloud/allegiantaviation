from creepy import *
NOCAP=(0,1)
DEAD='a5a084';WH='e6dcc4';GOLD='d8a840'
STE=dict(age=58,hair='bald',hc='8a8478',beard=1)
DEA=dict(age=27,hair='short',hc='3a2a20')
def crossm(c,x,y,s,col='7a1d22'): line(c,[(x,y-s),(x,y+s)],s*.5,col);line(c,[(x-s*.75,y-s*.2),(x+s*.75,y-s*.2)],s*.5,col)
def cap(c,s=1):
    """plain early papal cap, drawn in head coordinates"""
    c.new_path();c.move_to(-158,-96);c.curve_to(-170,-260,-60,-360,0,-372);c.curve_to(60,-360,170,-260,158,-96);c.curve_to(80,-140,-80,-140,-158,-96);c.close_path();ink(c,WH,11);c.new_path();c.move_to(-160,-92);c.curve_to(-80,-138,80,-138,160,-92);c.line_to(158,-146);c.curve_to(80,-190,-80,-190,-158,-146);c.close_path();ink(c,GOLD,9)
def dead(c,x,y,s,tilt=0,hat=1):
    """the body's face: withered, eyes shut"""
    c.save();c.translate(x,y);c.rotate(tilt);c.scale(s,s);head(c,0,0,1,skin=DEAD,hair='bald',hc='c9c4b0',lid=1,mouth='flat',age=80)
    for d in(-1,1):
        g=C.RadialGradient(d*66,4,8,d*66,4,70);g.add_color_stop_rgba(0,*hx('1c1418',.75));g.add_color_stop_rgba(1,*hx('1c1418',0));c.set_source(g);c.rectangle(d*66-70,-66,140,140);c.fill();line(c,[(d*30,8),(d*66,20),(d*102,6)],8)
        c.new_path();blob(c,[(d*128,60),(d*84,96),(d*92,150),(d*112,130)]);c.set_source_rgba(*hx('3b3630',.5));c.fill()
    for q in((-70,-160,-40,-120),(40,-150,80,-110),(-20,160,10,196)): line(c,[(q[0],q[1]),((q[0]+q[2])/2+8,(q[1]+q[3])/2),(q[2],q[3])],4,a=.5)
    if hat: cap(c)
    c.restore()
def throned(c,t,x,y,s,tilt=.22,robe=1,slump=0):
    """the body propped on the throne; x,y = foot of the throne"""
    c.save();c.translate(x,y);c.scale(s,s)
    poly(c,[(-230,0),(-230,-420),(-200,-900),(0,-990),(200,-900),(230,-420),(230,0)],'8f8478',13);poly(c,[(-170,-420),(-150,-860),(0,-930),(150,-860),(170,-420)],'6e2428',10)
    rect(c,-280,-40,560,70,'7a7066',12)
    c.save();c.translate(slump*40,slump*26);c.rotate(slump*.08)
    c.new_path();blob(c,[(-90,-640),(-170,-560),(-180,-360),(-190,-60),(0,-30),(190,-60),(180,-360),(170,-560),(90,-640)]);ink(c,WH if robe else 'b9ae94',12)
    c.new_path();blob(c,[(-100,-640),(-190,-540),(-170,-330),(0,-210),(170,-330),(190,-540),(100,-640),(0,-600)]);ink(c,'8a2a30' if robe else 'a79c84',11)
    for q in(-110,-40,50,120): line(c,[(q,-230),(q*1.1,-140),(q*1.2,-60)],5,a=.5)
    if robe:
        poly(c,[(-130,-600),(0,-470),(130,-600),(110,-640),(0,-530),(-110,-640)],'efe8d4',8);rect(c,-24,-500,48,350,'efe8d4',8)
        for qy in(-440,-340,-240): crossm(c,0,qy,16)
        crossm(c,-84,-584,13);crossm(c,84,-584,13)
    for d in(-1,1): limb(c,d*150,-520,d*.45,-d*.12,130,50,'8a2a30' if robe else 'a79c84',sk=DEAD)
    dead(c,6+tilt*40,-720,.56,tilt,robe);c.restore()
    for d in(-1,1): rect(c,d*220-34,-330,68,50,'a3988a',11);rect(c,d*220-26,-290,52,260,'8f8478',11)
    c.restore()
def backs(c,t,y,n=5,s=1.05,seed=3):
    r=random.Random(seed)
    for k in range(n): robed(c,-20+1120*(k+.5)/n+r.uniform(-20,20),y+r.uniform(-20,20)+5*math.sin(t*1.3+k),s*r.uniform(.94,1.05),r.choice(('3a2430','4a3038','2e2a3c','54343a')),back=True,hc=r.choice(('4a3426','8a8478','2c2220')))
def shovel(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.new_path();blob(c,[(0,0),(-58,-60),(-66,-210),(0,-226),(66,-210),(58,-60)]);ink(c,'8a8f96',10);line(c,[(0,-30),(0,-190)],6);rect(c,-15,-900,30,690,'8a5f3a',10);rect(c,-70,-930,140,34,'8a5f3a',10);c.restore()
def river(c,t,y=980):
    sky(c,'0c0f20','2c2440','6a3a44');moon(c,820,420,70)
    for n,(x,w,h) in enumerate(((-60,260,200),(210,200,290),(640,240,230),(880,260,310))): house(c,x,y-30,w,h,'4a3440','2c1c28',n%2,n,'stone')
    sea(c,t,y,'2c3c4c','0a101c',amp=9,rows=7,sp=.6)
def grave(c,y,open_=1):
    poly(c,[(250,y),(830,y),(930,y+330),(150,y+330)],'0c080a',14)
    if not open_: c.new_path();blob(c,[(130,y+320),(260,y-40),(540,y-130),(820,y-40),(950,y+320),(540,y+380)]);ink(c,'5a4030',13)
def scene(c,t,i):
    u=t-S[i];q=t-A[i]
    if i==0:
        sky(c,'1a0c18','4a1c2c','0c060c');stars(c,t,80);sp=ez(u/2.5);cam(c,1+.05*u);globe(c,540,1090,400,300-287.5*sp,34-4*sp);shovel(c,560,730+8*math.sin(t*9)+30*ez((u-2.1)/.25),.34,.12+.03*math.sin(t*3))
        r=random.Random(int(t*11));c.identity_matrix();text(c,'Where, and when,',540,250,92);text(c,'do you wake up tonight?',540,350,92,'e0a83c');text(c,str(r.randint(800,1999)),540,1640,150,'f3ead8','Special Elite',.9)
    elif i==1:
        c.set_source_rgba(*hx('0e060a'));c.paint();cam(c,1+.06*u+.1*(1-ez(u/.2)),dx=8*math.sin(t*50)*(1-ez(u/.4)));globe(c,540,1090,400,12.5,34,'Italy',ez(u/.15));yy=1090-400*math.sin(math.radians(7.9));ripples(c,540,yy,t,'e0a83c');shovel(c,546,yy-30,.45,.1);c.identity_matrix()
        text(c,'ROME',540,290,190,'f3ead8','Special Elite',ez((u-.1)/.2));k=ez((q-.95)/.12);text(c,'JANUARY 897',540,1660,140*(1.25-.25*k),'e0a83c','Special Elite',k)
        if u<.14: c.set_source_rgba(1,.95,.9,.7*(1-u/.14));c.paint()
    elif i==2:
        if q<1.9: cam(c,1.0+.05*u,540,900);nave(c,t);backs(c,t,1900,5,1.25)
        else: nave(c,t,'3a2228');cam(c,1.02+.04*(q-1.9),540,800);backs(c,t,1500,4,.8,7);bust(c,540,820,1.25,'4a4560',t=t,look=(.3,-.15),lid=.1,age=35,hair='short',hc='4a3426');candle(c,110,1900,420,t,44);candle(c,985,1900,330,t,44)
    elif i==3:
        if q<1.5:
            nave(c,t,'3a2228');cam(c,1.04,540,1050);X=900-420*q;b=8*abs(math.sin(t*7))
            for d in(-1,1): robed(c,X+d*390,1700-b,1.15,'2e2a3c','4a4560',sway=.03*math.sin(t*7),age=40+d*10,hair='short',hc='2c2220',look=(-.5,.2),lid=.25,mouth='grim')
            rect(c,X-400,1330-b,800,30,'6b4526',10);c.new_path();blob(c,[(X-330,1330-b),(X-250,1230-b),(X,1210-b),(X+210,1240-b),(X+320,1290-b),(X+330,1330-b)]);ink(c,'8a2a30',12);rect(c,X-60,1216-b,46,112,'efe8d4',8);crossm(c,X-37,1272-b,16);c.save();c.translate(X-290,1236-b);c.rotate(-1.3);c.scale(.36,.36);dead(c,0,0,1);c.restore()
        else:
            k=ez((q-1.5)/1.9);c.set_source_rgba(*hx('2c1418'));c.paint();cam(c,1.1,540,1700-620*k);c.new_path();blob(c,[(-100,2900),(-60,1500),(300,1120),(780,1120),(1140,1500),(1180,2900)]);ink(c,'8a2a30',16);poly(c,[(130,1230),(540,1560),(950,1230),(860,1130),(540,1400),(220,1130)],'efe8d4',13);rect(c,470,1480,140,1500,'efe8d4',13)
            for y in(1660,1900,2140): crossm(c,540,y,46)
            crossm(c,290,1250,34);crossm(c,790,1250,34);poly(c,[(440,980),(640,980),(670,1200),(540,1290),(410,1200)],mix(DEAD,'2b2340',.4),12)
            for x in(200,330,760,900): line(c,[(x,1500),(x-20,1900),(x-40,2600)],9,a=.5)
    elif i==4:
        nave(c,t,'2c181e','6a4a2a');cam(c,1.02+.13*ez(u/3),540,820,r=.02*math.sin(t*.7));c.new_path();blob(c,[(120,2100),(200,1360),(420,1180),(660,1180),(880,1360),(960,2100)]);ink(c,'8a2a30',13);poly(c,[(250,1300),(540,1500),(830,1300),(760,1210),(540,1370),(320,1210)],'efe8d4',11);crossm(c,350,1310,26);crossm(c,730,1310,26);poly(c,[(470,960),(610,960),(630,1180),(540,1240),(450,1180)],mix(DEAD,'2b2340',.38),11);dead(c,540,800,1.35,.05)
        c.save();c.rectangle(-300,-300,1700,2600);c.set_source_rgba(0,0,0,.25+.1*math.sin(t*5.3));c.fill();c.restore();text(c,'DEAD FOR MONTHS',540,255,100,'e8442c','Special Elite',ez((q-1.5)/.2))
    elif i==5:
        sky(c,'120c18','2c2034','4a3038');cam(c,1+.05*u,540,1100)
        for n,x in enumerate((90,300,790,990)): rect(c,x-44,960-20*(n%2),88,150,'6a6470',10);crossm(c,x,1020-20*(n%2),22,'3a3440')
        c.rectangle(-60,1090,1240,1400);c.set_source_rgba(*hx('3a2c28'));c.fill();line(c,[(-60,1090),(1140,1090)],9);grave(c,1330);c.new_path();blob(c,[(760,1420),(840,1260),(960,1230),(1100,1300),(1160,1440),(960,1480)]);ink(c,'5a4030',12)
        k=abs(math.sin(t*2.6));shovel(c,470+230*k,1500-300*k,.62,.5+.6*k);r=random.Random(int(t*.83))
        for _ in range(14): oval(c,700+r.uniform(0,300)*k,1260-260*k+r.uniform(-60,120),r.uniform(7,18),r.uniform(6,14),'5a4030',5)
        candle(c,190,1420,70,t,34,.7);c.identity_matrix();text(c,'FORMOSUS',540,400,170,'e0a83c','Special Elite',ez((q-.7)/.2))
    elif i==6:
        k=ez((q-.1)/1.2);nave(c,t);cam(c,1.0+.07*u,540,1000);throned(c,t,540,1560,1.05,.05+.3*ez((q-1.3)/.35),1,ez((q-1.3)/.35));d=1-ez((q-1.0)/.6)
        for s_ in(-1,1): robed(c,540+s_*(300+700*(1-d)),1640,1.1,'2e2a3c','4a4560',arm=-s_*1.7 if s_<0 else None,age=40,hair='short',hc='2c2220',look=(-s_*.6,0),lid=.2,mouth='grim')
    elif i==7:
        nave(c,t);cam(c,1.02+.05*u,600,900)
        if q<1.7: throned(c,t,390,1560,1.0,.34,1,1);robed(c,800,1620,1.12,'d8cfb8','8a2a30',look=(-.8,0),lid=.02,mouth='grim',sweat=1,sway=.01*math.sin(t*9),**DEA)
        else: c.save();c.translate(-130,0);dead(c,300,980,.72,.34);c.restore();bust(c,660,830,1.2,'d8cfb8','8a2a30',t=t*2,look=(-.9+.9*ez((q-2.5)/.2),.1),lid=.02,mouth='o' if q>2.6 else 'grim',sweat=1,**DEA)
    elif i==8:
        nave(c,t,'5a1c20','d8a040');glow(c,540,900,900,'e8442c',.25);cam(c,1.0+.1*ez(u/2.6),540,820);bust(c,540,840,1.3,'8a2a30','efe8d4',t=t,talk=talk(t,8),look=(0,0),lid=.22,tilt=.04*math.sin(t*5),**STE);c.save();c.translate(540,840+math.sin(t*1.7+540)*6.5);c.rotate(.04*math.sin(t*5));c.scale(1.3,1.3);cap(c);c.restore();c.identity_matrix();text(c,'STEPHEN VI',540,330,120,'e0a83c','Special Elite',ez((q-1.5)/.2))
    elif i==9:
        if q<2.0:
            nave(c,t,'5a1c20');cam(c,1.0+.05*u,540,1000);throned(c,t,720,1540,.95,.32,1,1);robed(c,240,1700,1.25,'8a2a30','efe8d4',arm=1.75+.1*math.sin(t*12),look=(.8,-.1),lid=.15,mouth='o',**STE);c.save();c.translate(240,1700);c.scale(1.25,1.25);c.translate(0,-560);c.scale(.43,.43);cap(c);c.restore()
        else:
            k=(q-2)/2.2;c.set_source(lin(0,0,0,H,(0,'1c1014'),(1,'3a2422')));c.paint();cam(c,1.02+.03*k,540,900);glow(c,180,500,800,'e8a040',.4);c.save();c.translate(540,880);c.rotate(.03);poly(c,[(-370,-500),(360,-520),(390,500),(-380,520)],'e0d0a6',13);r=random.Random(5)
            for n in range(15):
                y=-410+n*60;p=max(0,min(1,k*15-n+1));w=r.uniform(520,620)
                if p>0: line(c,[(-310+v*w*p/16,y+r.uniform(-7,7)) for v in range(17)],6,'3a241a',.85)
                if 0<p<1: px,py=-310+w*p,y
                elif p>=1: px,py=-310+w,y
            line(c,[(-330,-440),(-330,-370),(-290,-370)],12,'8a2a30');c.save();c.translate(px,py);c.rotate(.55);c.new_path();c.move_to(0,0);c.curve_to(-60,-140,-50,-320,20,-420);c.curve_to(70,-320,50,-140,0,0);ink(c,'efe8d4',8);line(c,[(0,0),(8,-200),(18,-400)],5);c.restore();c.restore()
    elif i==10:
        nave(c,t,'3a1418');z=ez((q-1.0)/.12);cam(c,1.08+.1*u,540,900,dx=12*math.sin(t*55)*on(q,1.0,1.2));throned(c,t,540,1560,1.1,.36,1,1);c.identity_matrix();c.translate(540,430);c.rotate(-.06);text(c,'GUILTY',0,0,230*(1.3-.3*z),'e8442c','Special Elite',z)
    elif i==11:
        if q<1.5:
            k=ez(q/1.2);c.set_source_rgba(*hx('241418'));c.paint();cam(c,1+.05*u);c.rectangle(-60,1250,1240,900);c.set_source_rgba(*hx('3a2428'));c.fill();line(c,[(-60,1250),(1140,1250)],9);yy=1480-700*(1-k);c.new_path();blob(c,[(230,yy+60),(300,yy-120+80*k),(460,yy-240+120*k),(620,yy-160+60*k),(780,yy-190+110*k),(880,yy+50),(700,yy+110),(420,yy+120)]);ink(c,'8a2a30',13);poly(c,[(380,yy-60),(560,yy+40),(740,yy-70),(700,yy-120),(560,yy-30),(420,yy-120)],'efe8d4',10);crossm(c,560,yy+4,22)
            for x in(330,480,680,800): line(c,[(x,yy-60),(x+20,yy+10),(x+8,yy+90)],6,a=.6)
            c.save();c.translate(880,yy+50);c.rotate(.5*k);c.scale(.6,.6);c.translate(0,140);cap(c);c.restore()
        else:
            k=ez((q-2.9)/.5);c.set_source(lin(0,0,0,H,(0,'1a0e14'),(1,'3a1c20')));c.paint();cam(c,1.0+.03*u,540,900);glow(c,540,760,620,'e0a83c',.35)
            F=[(-96,-250,-.2,60),(-20,-300,-.03,60),(58,-280,.12,58)]
            c.save();c.translate(540,1010)
            for n,(x,y,a,w) in enumerate(F):
                c.save();c.translate(x,-60);c.rotate(a);g=1-k
                def fing(): c.new_path();c.move_to(-w/2,20);c.line_to(-w/2,y);c.curve_to(-w/2,y-46,w/2,y-46,w/2,y);c.line_to(w/2,20);c.close_path()
                if g>0: fing();c.push_group();ink(c,DEAD,11);line(c,[(-w*.3,y*.45),(w*.3,y*.45)],5);line(c,[(-w*.25,y),(0,y-24),(w*.25,y)],5);c.pop_group_to_source();c.paint_with_alpha(g)
                if k>0: fing();c.set_dash([16,18]);c.set_line_width(7);c.set_source_rgba(*hx('e8442c',k));c.stroke();c.set_dash([])
                c.restore()
            c.new_path();blob(c,[(-130,-70),(-60,-96),(40,-96),(112,-64),(140,60),(104,210),(-96,210),(-140,60)]);ink(c,DEAD,12)
            for x in(66,110): c.new_path();blob(c,[(x-30,-50),(x+8,-70),(x+34,-30),(x+24,50),(x-16,60)]);ink(c,mix(DEAD,'2b2340',.15),9)
            limb(c,-120,90,2.2,1.5,90,52,DEAD,end=None);rect(c,-120,200,240,420,WH,12);rect(c,-134,200,268,70,GOLD,11);crossm(c,0,400,40);c.restore()
    elif i==12:
        if q<1.15:
            sky(c,'120c18','2c2034','4a3038');cam(c,1.1,540,1300);c.rectangle(-60,1060,1240,1500);c.set_source_rgba(*hx('3a2c28'));c.fill();grave(c,1250,0);shovel(c,800,1240-20*abs(math.sin(t*9)),.6,.3)
        elif q<2.1:
            sky(c,'120c18','2c2034','4a3038');cam(c,1.1,540,1300,dx=6*math.sin(t*40));c.rectangle(-60,1060,1240,1500);c.set_source_rgba(*hx('3a2c28'));c.fill();grave(c,1250,1);k=abs(math.sin(t*5));shovel(c,400+260*k,1480-340*k,.6,.4+.7*k);r=random.Random(int(t*1.6))
            for _ in range(18): oval(c,620+r.uniform(0,360)*k,1230-260*k+r.uniform(-60,160),r.uniform(7,20),r.uniform(6,15),'5a4030',5)
        else:
            k=q-2.1;cam(c,1.02+.03*k,540,1000);river(c,t);z=min(1,k/.75);yy=560+470*z*z
            if z<1: c.save();c.translate(300+240*z,yy);c.rotate(1.1*z);c.new_path();blob(c,[(-150,-20),(-60,-52),(90,-40),(170,0),(90,40),(-60,46)]);ink(c,'c9bd9f',12);[line(c,[(x,-44),(x+8,0),(x,42)],8,'5a4030') for x in(-80,0,80)];c.restore()
            else:
                v=k-.75
                r=random.Random(4)
                for n in range(26): a=-math.pi*r.uniform(.2,.8);d=r.uniform(260,820)*v;yy=1040+math.sin(a)*d+620*v*v;yy<1050 and oval(c,540+math.cos(a)*d*.8,yy,r.uniform(6,16),r.uniform(8,20),'b9ccd0',5)
                for n in range(3): w=(v*.8+n*.2);c.save();c.translate(540,1050);c.scale(1,.22);c.new_path();c.arc(0,0,60+w*380,0,7);c.restore();c.set_line_width(8);c.set_source_rgba(*hx('b9ccd0',max(0,.9-w*.6)));c.stroke()
    elif i==13:
        if q<1.7:
            street(c,t,'night','stone');cam(c,1.04+.05*u,540,1200)
            for k in range(6):
                x=60+k*190;y=1560+40*(k%2);figure(c,x,y,.95,dict(la=-2.6+.25*math.sin(t*6+k),la2=-2.9,ra=.4,ra2=.9,hop=10*abs(math.sin(t*6+k))),top=('5a3a34','3f4a52','6b4a38')[k%3],legs='2b2a33',hair=('short','coif','bald')[k%3],cap='8a7a66',hc='3a2a20',mouth='o',lid=.1)
                tx=x-58-math.sin(.5)*190;line(c,[(x-150,y-560),(x-156,y-680)],16,'6b4526');glow(c,x-156,y-700,190,'f08a2c',.6);c.new_path();f=10*math.sin(t*13+k);c.move_to(x-156+f,y-800);c.curve_to(x-110,y-730,x-120,y-670,x-156,y-668);c.curve_to(x-192,y-670,x-200,y-730,x-156+f,y-800);ink(c,'f6a03c',7)
        else:
            k=q-1.7;c.set_source(lin(0,0,0,H,(0,'1a161c'),(1,'2e2630')));c.paint();cam(c,1+.03*k,540,900);r=random.Random(3)
            for a in range(16):
                for b in range(8): rect(c,b*160-90+(a%2)*80,a*120-20,158,118,None,4,1)
            glow(c,540,420,500,'8fa0c8',.3*(1-.7*ez((k-1.3)/.5)))
            if k<1.55: bust(c,540,900,1.05,'c9bd9f',t=t,look=(.5*math.sin(t*3),-.3),lid=.05,mouth='grim',sweat=1,**STE)
            else: c.rectangle(-60,1400,1240,600);c.set_source_rgba(*hx('1c161c'));c.fill();line(c,[(-60,1400),(1140,1400)],8);c.save();c.translate(540,1400);c.rotate(1.2);c.scale(.8,.8);c.translate(0,170);cap(c);c.restore()
            for x in range(40,1100,160): rect(c,x,-40,30,2000,'3a3c44',9)
            rect(c,-60,560,1240,34,'3a3c44',9)
    elif i==14:
        sky(c,'0c1020','26304a','5a5a70');cam(c,1+.05*u,540,1050);moon(c,170,690,62);sea(c,t,900,'2c3c4c','16202c',amp=9,rows=4,sp=.6);c.new_path();c.move_to(-80,1420);c.curve_to(260,1250,640,1180,1160,1210);c.line_to(1160,2100);c.line_to(-80,2100);c.close_path();ink(c,'4a4238',13);b=5*math.sin(t*1.4)
        c.save();c.translate(560,1400+b);c.rotate(-.12);c.new_path();blob(c,[(-270,20),(-220,-60),(-90,-90),(120,-80),(260,-30),(280,30),(120,70),(-120,80)]);ink(c,'c9bd9f',13)
        for x in(-170,-50,80,190): line(c,[(x,-78),(x+14,0),(x,70)],9,'5a4030')
        c.restore();fog(c,t,1150,.18);c.identity_matrix()
        for n,(s_,y) in enumerate((('FISHERMEN?',300),('A MONK?',410),('A HERMIT?',520))): text(c,s_,540,y,92,'e0a83c','Special Elite',ez((q-.9-n*.55)/.2))
    elif i==15:
        k=u/3.8;cam(c,1.0+.05*u,540,900);nave(c,t,'5a4438','e0b050','3a2c28')
        for x in(120,960): candle(c,x,1780,520,t,46,.6)
        rect(c,290,1230,500,210,'a3988a',13);rect(c,250,1180,580,70,'b8ad9c',13);crossm(c,540,1335,54);y=1180;c.new_path();blob(c,[(320,y),(380,y-90),(560,y-110),(700,y-70),(770,y)]);ink(c,'8a2a30',12);rect(c,480,y-108,50,104,'efe8d4',8);crossm(c,505,y-58,16)
        backs(c,t,1950,4,1.0,9)
    elif i==16:
        c.set_source_rgba(*hx('0a0508'));c.paint();cam(c,1+.03*u);candle(c,540,1180,150,t,44,.6);z=ez((q-.35)/.15);text(c,'TRUE STORY',540,500,140*(1.15-.15*z),'e0a83c','Special Elite',z);z=ez((q-2.3)/.2);text(c,'THE CADAVER SYNOD',540,690,92,'f3ead8','Special Elite',z)
    elif i==17:
        if q<2.3:
            c.set_source(lin(0,0,0,H,(0,'1c1014'),(1,'3a2422')));c.paint();cam(c,1.02+.04*u,540,850);glow(c,850,500,800,'e8a040',.35);poly(c,[(200,430),(880,410),(900,1180),(180,1190)],'e0d0a6',13);text(c,'898',540,600,150,'8a2a30','IM FELL English',1,0);r=random.Random(4)
            for n in range(7):
                y=690+n*60;p=ez((q-.1-n*.16)/.3);w=r.uniform(480,580)
                if p>0: line(c,[(255+v*w*p/14,y+r.uniform(-6,6)) for v in range(15)],6,'3a241a',.85)
            k=ez((q-1.3)/.15)
            if k>0: c.save();c.translate(760,1130);c.scale(1.6-.6*k,1.6-.6*k);c.new_path();blob(c,[(math.cos(a*.7)*(92+9*math.sin(a*5)),math.sin(a*.7)*(92+9*math.cos(a*4))) for a in range(9)]);ink(c,'a82424',11);crossm(c,0,4,40,'6a1216');c.restore()
        else:
            k=q-2.3;out=ez((t-E[17]-.15)/.2);nave(c,t,'2c181e','7a5428');cam(c,1.0+.06*k,540,1050);x,y=540,1560;c.save();c.translate(x,y);c.scale(1.05,1.05)
            poly(c,[(-230,0),(-230,-420),(-200,-900),(0,-990),(200,-900),(230,-420),(230,0)],'8f8478',13);poly(c,[(-170,-420),(-150,-860),(0,-930),(150,-860),(170,-420)],'6e2428',10);poly(c,[(-190,-330),(190,-330),(230,-250),(-230,-250)],'a3988a',11);rect(c,-210,-250,420,220,'7a7066',11);rect(c,-280,-40,560,70,'7a7066',12)
            for d in(-1,1): rect(c,d*220-34,-470,68,50,'a3988a',11);rect(c,d*220-26,-430,52,400,'8f8478',11)
            c.restore();c.identity_matrix();text(c,'NO MORE TRIALS OF THE DEAD',540,245,74,'f3ead8','Special Elite',ez((q-2.7)/.25));
            if out>0: c.set_source_rgba(0,0,0,.9*out);c.paint()
