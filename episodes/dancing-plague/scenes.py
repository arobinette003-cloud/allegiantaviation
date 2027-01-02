from creepy import *
NOCAP=(0,1)
YOU=dict(age=9,hair='short',hc='7a4a28',skin='pale')
TRO=dict(age=36,hair='coif',skin='pale')                     # the neighbor
DAD=dict(age=52,hair='hat',cap='4a5a50',hc='4a3a30',beard=1)
def neighbor(c,t,x,y,s,wild=1,dark=0,**k):
    sh=k.pop('shoe','2c1c18');figure(c,x,y,s,dance(t,0,wild),top=mix('8c2f2f','0b0a18',dark),skirt=mix('a8453a','0b0a18',dark),shoe=sh,lid=0,look=(0,-.2),mouth='grim',**TRO)
def tapfoot(c,t,x,y,s,amt=1,leg='3c3a4a',shoe='3a241c',stain=0):
    """side view of a shoe tapping its toe"""
    a=-.34*amt*max(0,math.sin(t*math.pi*4.4))
    c.save();c.translate(x,y);c.scale(s,s);poly(c,[(-62,-900),(62,-900),(52,-110),(-52,-110)],leg,11);line(c,[(20,-860),(14,-500),(24,-160)],6,a=.6)
    c.translate(-50,0);c.rotate(a);c.new_path();c.move_to(-16,-140);c.line_to(106,-140);c.curve_to(120,-96,190,-84,246,-62);c.curve_to(286,-46,290,-8,270,0);c.line_to(-22,0);c.curve_to(-34,-40,-30,-100,-16,-140);c.close_path();ink(c,shoe,11)
    if stain: oval(c,200,-34,44,20,'7d1717',0);oval(c,120,-22,26,13,'7d1717',0)
    line(c,[(40,-112),(110,-96)],7);line(c,[(64,-84),(140,-70)],7);c.restore()
def faller(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(-math.pi/2+.03);c.translate(0,300)
    figure(c,0,0,1,dict(la=-.9,la2=-.3,ra=.5,ra2=1.2,ll=-.2,ll2=.1,rl=.3,rl2=.1,tilt=-.2),top='4a5a6a',legs='3c3a4a',hair='short',lid=.97,mouth='flat');c.restore()
def drummer(c,t,x,y,s,top='3f5a52'):
    b=max(0,math.sin(t*math.pi*4.4));b2=max(0,-math.sin(t*math.pi*4.4))
    figure(c,x,y,s,dict(la=-.7,la2=.7-.9*b,ra=.7,ra2=-.7+.9*b2,hop=0),top=top,hair='hat',cap='6b3a30',lid=.45,mouth='flat',age=44)
    c.save();c.translate(x,y);c.scale(s,s);rect(c,-76,-262,152,104,'8a5a30',9);oval(c,0,-262,76,20,'e6dcc0',8);line(c,[(-70,-240),(-36,-166),(0,-240),(36,-166),(70,-240)],5);c.restore()
def scene(c,t,i):
    u=t-S[i]
    if i==0:
        sky(c,'0a0d1c','1a1f38','0a0812');stars(c,t,90)
        sp=ez(u/2.9);lon=-620+sp*627;cam(c,1+.05*u);globe(c,540,1090,400,lon,28+14*sp)
        bony(c,540,760+14*math.sin(t*9)+(60*ez((u-2.5)/.25)),.62,.03*math.sin(t*3))
        r=random.Random(int(t*11));c.identity_matrix();text(c,'Where, and when,',540,250,92);text(c,'do you wake up tonight?',540,350,92,'e8663c')
        text(c,str(r.randint(900,1999)),540,1640,150,'f3ead8','Special Elite',.9)
    elif i==1:
        c.set_source_rgba(*hx('0c070a'));c.paint();cam(c,1+.06*u+.1*(1-ez(u/.2)),dx=8*math.sin(t*50)*(1-ez(u/.4)));globe(c,540,1090,400,7.7,42,'France',ez(u/.15))
        ripples(c,540,1046,t);bony(c,540,1046,.62);c.identity_matrix()
        text(c,'STRASBOURG',540,270,124,'f3ead8','Special Elite',ez((u-.1)/.2));text(c,'on the edge of today\'s France',540,345,50,'b9aa95','Special Elite',ez((u-.5)/.3))
        k=ez((t-A[1]-1.15)/.12);text(c,'JULY 1518',540,1660,150*(1.25-.25*k),'e8442c','Special Elite',k)
        if u<.14: c.set_source_rgba(1,.95,.9,.8*(1-u/.14));c.paint()
    elif i==2:
        q=t-A[2]
        if q<1.35: street(c,t,'day');cam(c,1.02+.03*u);bust(c,540,800,1.35,'4f7a6a',t=t,look=(0,0),lid=.06,mouth='smile',**YOU)
        else:
            cam(c,1.0+.05*(q-1.35),540,1200);street(c,t,'day');neighbor(c,t,540,1560,1.35)
            figure(c,170,1800,1.0,STAND,top='4f7a6a',back=True,**YOU)
    elif i==3:
        street(c,t,'day');k=ez((t-A[3]-1)/1.4);cam(c,1.05+.35*k,540,880);b=math.sin(t*math.pi*2.2)
        bust(c,540+40*b,800-26*abs(b),1.4,'8c2f2f','d8cfb8',t=t,lid=0,look=(-.1*b,0),mouth='grim',tilt=.13*b,sweat=1,**TRO)
    elif i==4:
        q=t-A[4]
        if q<1.95: cam(c,1.03+.03*u,540,1100);street(c,t,'night');neighbor(c,t,540,1600,1.35,dark=.35)
        else:
            c.set_source(lin(0,0,0,H,(0,'1a1c33'),(1,'2b2a3e')));c.paint();r=random.Random(2)
            for _ in range(38): y=900+r.random()*1000;oval(c,r.uniform(-20,1100),y,60+y*.03,22,'34334a',4)
            cam(c,1+.05*(q-1.95),540,1000);k=math.sin(t*math.pi*2.2)
            for d,hop in((-1,max(0,k)),(1,max(0,-k))):
                oval(c,540+d*190,1130,150*(1-.3*hop),26,C.SolidPattern(0,0,0,.45),0)
                c.save();c.translate(540+d*190,1120-hop*170);c.rotate(d*.2*hop);poly(c,[(-46,-620),(46,-620),(40,-110),(-40,-110)],'cdbd9f',11)
                c.new_path();blob(c,[(-62,-130),(0,-118),(62,-130),(84,-20),(66,40),(0,58),(-66,40),(-84,-20)]);ink(c,'3a241c',11);oval(c,-16,16,44,24,'8a1a1a',0);oval(c,30,-18,22,14,'8a1a1a',0);line(c,[(-50,-74),(0,-58),(50,-74)],8);c.restore()
            c.new_path();blob(c,[(-60,-60),(1140,-60),(1100,430),(820,520),(540,470),(260,525),(-20,430)]);ink(c,'7a322e',12)
    elif i==5:
        cam(c,1.02+.04*u,540,1100);street(c,t,'dawn');neighbor(c,t,540,1600,1.35,wild=.9,dark=.1)
        figure(c,900,1740,1.0,STAND,top='4f7a6a',back=True,**YOU)
    elif i==6:
        cam(c,1.12-.1*ez(u/2.6),540,1200);street(c,t,'day');q=(t-A[6])
        rows=((1290,7,.62,11),(1400,7,.78,12),(1530,6,.98,13))
        for k,(y,n,s,sd) in enumerate(rows):
            m=ez((q-.15-k*.38)/.25)
            if m>0: c.save();c.translate(0,y);c.scale(1,m);c.translate(0,-y);crowd(c,t,y,n,s,sd);c.restore()
        neighbor(c,t,540,1680,1.25)
        k=ez((q-.55)/.15);c.identity_matrix();text(c,'30+',540,400,230,'e8663c','Special Elite',k)
    elif i==7:
        q=t-A[7]
        if q<2.0: room(c,win=(90,420,260,330));cam(c,1.02+.03*u);bust(c,640,760,1.25,'4a5a50','b9a98a',t=t,talk=talk(t,7),look=(-.7,.5),lid=.2,**DAD);bust(c,210,1230,.85,'4f7a6a',t=t,look=(.7,-.8),lid=.02,**YOU)
        else:
            c.set_source(lin(0,0,0,H,(0,'20141a'),(1,'3a1a1a')));c.paint();cam(c,1+.04*(q-2),540,900);z=1+.05*max(0,math.sin(t*math.pi*4.4))
            glow(c,540,820,620,'e23a22',.5);c.save();c.translate(540,820);c.scale(z,z)
            def body(): c.new_path();blob(c,[(0,-470),(86,-440),(104,-340),(64,-250),(190,-214),(250,-40),(236,230),(170,240),(150,20),(138,420),(0,440),(-138,420),(-150,20),(-170,240),(-236,230),(-250,-40),(-190,-214),(-64,-250),(-104,-340),(-86,-440)])
            body();ink(c,'d8c9a8',12);c.save();body();c.clip()
            h=430-760*ez((q-2.0)/1.6)
            c.new_path();c.move_to(-300,500)
            for k in range(13): c.line_to(-300+k*50,h+16*math.sin(k*1.1+t*9))
            c.line_to(300,500);c.close_path();c.set_source(lin(0,h,0,440,(0,'f0662c'),(1,'a51c1c')));c.fill()
            for k in range(9): y=420-((t*260+k*97)%max(60,420-h));oval(c,-120+k*30+8*math.sin(t*5+k),y,12,12,'ffb060',0)
            c.restore();body();ink(c,None,12)
            for d in(-1,1): oval(c,d*36,-356,15,17,INK,0)
            line(c,[(-26,-300),(0,-308),(26,-300)],8);c.restore()
            text(c,'"OVERHEATED BLOOD"',540,250,84,'f3ead8','Special Elite',ez((q-2.3)/.25))
    elif i==8:
        cam(c,1.1-.08*ez(u/3),540,1200);street(c,t,'dusk');k=ez((t-A[8]-.35)/.5)
        c.save();c.translate(0,(1-k)*500);poly(c,[(60,1420),(1020,1420),(1060,1500),(20,1500)],'9a6b3c',11);poly(c,[(20,1500),(1060,1500),(1040,1700),(40,1700)],'6b4526',11)
        for x in range(120,1040,120): line(c,[(x,1510),(x+2,1690)],6)
        m=ez((t-A[8]-1.5)/.3);crowd(c,t,1420,5,.9,21,spread=860,x0=110)
        if m>0: drummer(c,t,190,1470,1.15*m+.01);drummer(c,t+.11,890,1470,1.15*m+.01,'6b4a38')
        c.restore();crowd(c,t,1880,6,1.0,31,wild=.9,dark=.4)
    elif i==9:
        c.set_source_rgba(*hx('1a0d10'));c.paint();b=max(0,math.sin(t*math.pi*4.4));cam(c,1.05+.05*b+.08*u,540,960,dx=6*math.sin(t*60)*b);glow(c,540,960,900,'a02018',.45)
        poly(c,[(150,930),(930,930),(880,1560),(200,1560)],'8a5a30',13);oval(c,540,930,392,150,'e6dcc0',13);oval(c,540,930,330,118,None,4)
        for k in range(6): line(c,[(190+k*140,1060),(250+k*120,1540)],7)
        for d,a in((-1,b),(1,1-b)): c.save();c.translate(540+d*130,900-a*240);c.rotate(d*(.5+.2*a));c.rectangle(-16,-520,32,500);ink(c,'b98d62',10);oval(c,0,-10,42,42,'e8d9b8',10);c.restore()
    elif i==10:
        q=t-A[10]
        if q<1.15:
            cam(c,1.25-.2*ez(u/1.4),540,1250);street(c,t,'night')
            for y,n,s,sd in((1240,11,.45,41),(1310,10,.55,42),(1400,9,.7,43),(1520,8,.85,44),(1680,7,1.05,45)): crowd(c,t,y,n,s,sd,dark=.45)
        else:
            cam(c,1+.05*(q-1.15),540,1000);room(c,'2a2c44','1a1826',1200,(600,260,380,460));c.save();c.rectangle(606,266,368,448);c.clip();glow(c,790,520,420,'e08a3a',.7)
            for k in range(5): c.save();c.push_group();figure(c,620+k*85,760,.62,dance(t,k*1.3),hair='short');c.pop_group();c.restore();crowd(c,t,790,5,.62,51,dark=1,spread=420,x0=580) if k==0 else None
            c.restore();line(c,[(790,262),(790,718)],11);line(c,[(602,490),(978,490)],11)
            rect(c,-40,900,120,760,'4b3022',12);poly(c,[(60,1130),(600,1080),(640,1290),(60,1330)],'d9d2c0',12)
            head(c,330,1050,.85,lid=0,look=(.75,-.5),mouth='flat',tilt=-.12,**YOU)
            k=4*math.sin(t*2);poly(c,[(40,1230+k),(1140,1190+k),(1140,2060),(40,2060)],'4f5f78',12)
            for x in range(160,1100,150): line(c,[(x,1235),(x+20,1480),(x-6,2040)],6,a=.6)
            for d in(0,1): oval(c,230+d*200,1226+k,44,34,'eadfc9',9);[line(c,[(214+d*200+f*16,1214+k),(214+d*200+f*16,1240+k)],4) for f in range(3)]
    elif i==11:
        q=t-A[11];cam(c,1.05+.06*u,500,1350);street(c,t,'dusk');crowd(c,t,1330,7,.72,61,dark=.3);crowd(c,t,1450,6,.9,62,dark=.15)
        k=ez((q-.5)/.35)
        if k<1: c.save();c.translate(520,1660);c.rotate(-1.45*k);c.translate(-520,-1660);figure(c,520,1660,1.15,dance(t,2,1-k),top='4a5a6a',hair='short',lid=.3,mouth='o');c.restore()
        else: faller(c,620,1640,1.15)
        drummer(c,t,930,1760,1.15)
    elif i==12:
        q=t-A[12]
        if q<2.25:
            room(c,win=(700,330,260,330));cam(c,1+.03*u);glow(c,540,900,700,'e8a040',.35);bust(c,250,830,.95,'4f7a6a',t=t,look=(.3,.2+.7*ez((q-1.5)/.3)),lid=.02,**YOU);bust(c,800,800,1.05,'4a5a50','b9a98a',t=t,look=(-.2,.8),lid=.5,**DAD)
            poly(c,[(-60,1390),(1140,1390),(1140,1540),(-60,1540)],'6b4526',12);c.rectangle(-60,1540,1200,500);c.set_source_rgba(*hx('120c12'));c.fill()
            rect(c,510,1270,56,120,'e9e0c6',9);f=6*math.sin(t*13);c.new_path();c.move_to(538,1180);c.curve_to(572+f,1230,566,1262,538,1266);c.curve_to(510,1262,506+f,1230,538,1180);ink(c,'f6b03c',7);glow(c,538,1230,200,'f6b03c',.5)
            oval(c,250,1420,110,26,'b9a98a',9);oval(c,820,1420,110,26,'b9a98a',9)
        else:
            c.set_source(lin(0,0,0,H,(0,'0d090e'),(1,'2e2224')));c.paint();cam(c,1+.09*(q-2.25),540,1050);poly(c,[(-80,-80),(1160,-80),(1160,300),(-80,300)],'6b4526',12)
            for x in(40,960): poly(c,[(x,300),(x+90,300),(x+76,1180),(x+14,1180)],'4b3022',12)
            c.rectangle(-60,1060,1240,970);c.set_source_rgba(*hx('3a2a2a'));c.fill();line(c,[(-60,1060),(1140,1060)],9);glow(c,520,1180,560,'e8a040',.22)
            tapfoot(c,t,400,1150,1.05,0);tapfoot(c,t,640,1180,1.05,1)
    elif i==13:
        q=t-A[13]
        if q<1.5: room(c);cam(c,1.05+.05*u,540,1010);glow(c,540,1300,800,'e8a040',.3);bust(c,540,830,1.4,'4f7a6a',t=t,look=(.1,-.2),lid=0,talk=talk(t,13),**YOU)
        else:
            room(c,'2c2024','160f14');k=ez((q-1.5)/2.2);cam(c,1.05+.45*k,540,900,dx=3*math.sin(t*41),dy=3*math.sin(t*37));glow(c,540,1300,800,'e8a040',.2)
            bust(c,540,820,1.35,'4a5a50','b9a98a',t=t*3,look=(0,0),lid=0 if q>1.9 else .4,talk=talk(t,13)*(q>2.7),mouth='grim',sweat=1,**DAD)
    elif i==14:
        c.set_source_rgba(*hx('060408'));c.paint();cam(c,1+.05*u);k=ez(1-(t-A[14])/1.1) if t>A[14]+.2 else 1
        bust(c,540,800,1.3,'4f7a6a',t=t,look=(0,0),lid=0,mouth='flat',**YOU);c.identity_matrix();c.set_source_rgba(*hx('060408',1-k));c.paint()
        m=ez((t-A[14]-1.3)/.15);text(c,'THIS PART IS REAL',540,900,112*(1.15-.15*m),'e8442c','Special Elite',m)
    elif i==15:
        q=t-A[15];cam(c,1.03+.012*u,540,1200);street(c,t,'dusk')
        if q<3.6:
            for k,(y,n,s,sd) in enumerate(((1235,12,.42,71),(1300,11,.52,72),(1390,10,.64,73),(1500,8,.8,74),(1640,7,1,75))):
                if q>k*.3: crowd(c,t,y,n,s,sd,dark=.25)
            c.identity_matrix();n=int(400*ez((q-.9)/1.3));text(c,'~'+str(n),540,430,280,'f0b040','Special Elite',ez((q-.7)/.2));text(c,'PEOPLE',540,530,84,'f3ead8','Special Elite',ez((q-.9)/.2))
        else:
            fog(c,t,1350,.18,'6a5a70');faller(c,620,1560,1.1);crowd(c,t,1400,6,.8,77,wild=.7,dark=.6)
            r=random.Random(8)
            for k in range(4): x=(160,420,700,930)[k];y=(1780,1830,1790,1850)[k];c.save();c.translate(x,y);c.rotate(r.uniform(-.5,.5));oval(c,0,0,58,24,'3a241c',9);c.restore()
    elif i==16:
        cam(c,1.0+.03*u,540,1000);street(c,t,'night');poly(c,[(160,1440),(920,1440),(960,1510),(120,1510)],'5a4430',11);poly(c,[(120,1510),(960,1510),(940,1660),(140,1660)],'3c2c22',11)
        for x in range(200,940,110): line(c,[(x,1520),(x,1650)],6)
        for d in(-1,1): c.save();c.translate(540+d*52,1424);oval(c,0,0,46,20,'3a241c',8);oval(c,0,-8,24,8,'120a0a',0);c.restore()
        fog(c,t,1560,.2);k=ez((t-A[16]-1.6)/.4);c.identity_matrix();text(c,'WHY?',440,620,230,'e8663c','Special Elite',k)
    elif i==17:
        q=t-A[17];c.set_source(lin(0,0,0,H,(0,'0a070c'),(1,'241a20')));c.paint();cam(c,1.05+.07*u,540,1100);c.rectangle(-60,1060,1240,970);c.set_source_rgba(*hx('33262a'));c.fill();line(c,[(-60,1060),(1140,1060)],9);glow(c,560,1200,620,'c84a30',.3)
        stop=1 if t<E[17]+.45 else 0;tapfoot(c,t,400,1160,1.15,0,'33415e','e6e2d8');tapfoot(c,t,650,1190,1.15,stop,'33415e','e6e2d8')
