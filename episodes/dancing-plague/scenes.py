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
        if q<1.6: street(c,t,'day');cam(c,1.02+.03*u);bust(c,540,800,1.35,'4f7a6a',t=t,look=(0,0),lid=.06,mouth='smile',**YOU)
        else:
            cam(c,1.0+.05*(q-1.6),540,1200);street(c,t,'day');neighbor(c,t,540,1560,1.35)
            figure(c,170,1800,1.0,STAND,top='4f7a6a',back=True,**YOU)
    elif i==3:
        street(c,t,'day');k=ez((t-A[3]-1)/1.2);cam(c,1.05+.35*k,540,880);b=math.sin(t*math.pi*2.2)
        bust(c,540+40*b,800-26*abs(b),1.4,'8c2f2f','d8cfb8',t=t,lid=0,look=(-.1*b,0),mouth='grim',tilt=.13*b,sweat=1,**TRO)
    elif i==4:
        q=t-A[4];k=ez((q-2.75)/.5);cam(c,1.03+.03*u,540,1100);street(c,t,'dusk' if q<1.5 else 'night')
        if k<1: c.save();c.translate(540+505*k,1600-10*k);c.rotate(-1.54*k);c.translate(-540,-1600);neighbor(c,t,540,1600,1.35,wild=(1-.35*ez(q/2.5))*(1-k),dark=.3);c.restore()
        else: c.save();c.translate(640,1590);c.scale(1.35,1.35);c.rotate(-math.pi/2+.03);c.translate(0,300);figure(c,0,0,1,dict(la=-.9,la2=-.3,ra=.5,ra2=1.2,tilt=-.2),top='6a2530',skirt='7c3733',lid=.97,mouth='flat',**TRO);c.restore()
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
        if q<.9: room(c,'4a4438','2e2620');cam(c,1.02+.04*u);glow(c,540,900,800,'e8b060',.3);bust(c,540,790,1.3,'2c2a34','d8d2c0',t=t,talk=talk(t,7),look=(.1,0),lid=.3,age=64,hair='hat',cap='1e1c26',hc='bdb8ac',beard=1)
        else:
            c.set_source(lin(0,0,0,H,(0,'20141a'),(1,'3a1a1a')));c.paint();cam(c,1+.04*(q-.9),540,900);z=1+.05*max(0,math.sin(t*math.pi*4.4))
            glow(c,540,820,620,'e23a22',.5);c.save();c.translate(540,820);c.scale(z,z)
            def body(): c.new_path();blob(c,[(0,-470),(86,-440),(104,-340),(64,-250),(190,-214),(250,-40),(236,230),(170,240),(150,20),(138,420),(0,440),(-138,420),(-150,20),(-170,240),(-236,230),(-250,-40),(-190,-214),(-64,-250),(-104,-340),(-86,-440)])
            body();ink(c,'d8c9a8',12);c.save();body();c.clip()
            h=430-760*ez((q-.9)/2.4)
            c.new_path();c.move_to(-300,500)
            for k in range(13): c.line_to(-300+k*50,h+16*math.sin(k*1.1+t*9))
            c.line_to(300,500);c.close_path();c.set_source(lin(0,h,0,440,(0,'f0662c'),(1,'a51c1c')));c.fill()
            for k in range(9): y=420-((t*260+k*97)%max(60,420-h));oval(c,-120+k*30+8*math.sin(t*5+k),y,12,12,'ffb060',0)
            c.restore();body();ink(c,None,12)
            for d in(-1,1): oval(c,d*36,-356,15,17,INK,0)
            line(c,[(-26,-300),(0,-308),(26,-300)],8);c.restore()
            text(c,'"OVERHEATED BLOOD"',540,250,84,'f3ead8','Special Elite',ez((q-1.1)/.25))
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
        cam(c,1.25-.22*ez(u/3.6),540,1250);street(c,t,'night')
        for k,(y,n,s,sd) in enumerate(((1240,11,.45,41),(1310,10,.55,42),(1400,9,.7,43),(1520,8,.85,44),(1680,7,1.05,45))):
            if k<2 or u>.35*(k-1): crowd(c,t,y,n,s,sd,dark=.4)
        c.identity_matrix();n=int(400*ez((t-A[10]-1.5)/1.2));text(c,'~'+str(n),440,440,280,'f0b040','Special Elite',ez((t-A[10]-1.3)/.2))
    elif i==11:
        q=t-A[11];cam(c,1.05+.06*u,500,1350);street(c,t,'dusk');crowd(c,t,1330,7,.72,61,dark=.3);crowd(c,t,1450,6,.9,62,dark=.15)
        k=ez((q-.5)/.35)
        if k<1: c.save();c.translate(520+445*k,1660-20*k);c.rotate(-1.54*k);c.translate(-520,-1660);figure(c,520,1660,1.15,dance(t,2,1-k),top='4a5a6a',hair='short',lid=.3,mouth='o');c.restore()
        else: faller(c,620,1640,1.15)
        drummer(c,t,930,1760,1.15)
    elif i==12:
        q=t-A[12];k=ez((q-1.5)/.6)
        if q<2.7:
            cam(c,1.04+.02*u,540,1200,dx=7*math.sin(t*55)*on(q,1.5,2.0));street(c,t,'dawn');c.save();c.translate(540,1450);c.rotate(.13*k);c.translate(-540,-1450+190*k)
            poly(c,[(60,1420),(520,1420),(540,1500),(20,1500)],'9a6b3c',11);poly(c,[(20,1500),(540,1500),(530,1700),(40,1700)],'6b4526',11);c.restore()
            c.save();c.translate(540,1450);c.rotate(-.17*k);c.translate(-540,-1450+230*k);poly(c,[(530,1420),(1020,1420),(1060,1500),(545,1500)],'9a6b3c',11);poly(c,[(545,1500),(1060,1500),(1040,1700),(550,1700)],'6b4526',11);c.restore()
            fog(c,t,1640,.35*k,'c9b294')
            for d in(-1,1): figure(c,540+d*430,1800,1.05,dict(la=-1.9+.5*math.sin(t*6),la2=-2.4,ra=1.9+.5*math.sin(t*6),ra2=2.4),top='4a4560',hair='hat',cap='2c2a34',mouth='grim',lid=.2)
        else:
            c.set_source_rgba(*hx('1a0d10'));c.paint();cam(c,1.02+.05*(q-2.7));glow(c,540,960,900,'a02018',.35);poly(c,[(150,930),(930,930),(880,1500),(200,1500)],'8a5a30',13);oval(c,540,930,392,150,'e6dcc0',13);oval(c,540,930,330,118,None,4)
            for n in range(6): line(c,[(190+n*140,1060),(250+n*120,1480)],7)
            for d in(-1,1): c.save();c.translate(540,905);c.rotate(d*1.15);c.rectangle(-16,-300,32,560);ink(c,'b98d62',10);c.restore()
            z=ez((q-3.0)/.12);c.identity_matrix();text(c,'MUSIC BANNED',540,500,140*(1.2-.2*z),'e8442c','Special Elite',z)
    elif i==13:
        q=t-A[13]
        if q<2.3:
            sky(c,'3c4264','b27a6a','f0c078');cam(c,1.02+.03*u,540,1000);poly(c,[(-80,1300),(200,1080),(420,820),(620,690),(760,720),(900,960),(1180,1180),(1180,2000),(-80,2000)],'4c5248',12)
            poly(c,[(600,706),(600,560),(740,560),(740,712)],'c9c0a8',10);poly(c,[(580,566),(670,440),(760,566)],'5c2f2a',10);line(c,[(670,440),(670,360)],10);line(c,[(645,388),(695,388)],10);rect(c,648,630,44,80,'33211c',7)
            line(c,[(-40,1700),(360,1500),(700,1340),(420,1150),(560,960),(660,730)],46,'9a8a6a')
            for n in range(6): g=(n*.16+u*.05)%1;x=-20+720*g;y=1690-360*g;figure(c,x+60,y+20,.62-.18*g,{**dance(t,n*1.3,.7)},top=('7a2f2b','3f5a52','8a6a34')[n%3],skirt='6b4a38' if n%2 else None,hair='coif' if n%2 else 'short',lid=.05,mouth='grim')
        else:
            k=q-2.3;c.set_source(lin(0,0,0,H,(0,'120c10'),(1,'3a2c28')));c.paint();cam(c,1+.05*k,540,1000);glow(c,540,1000,760,'e8a040',.35);c.rectangle(-60,1100,1240,900);c.set_source_rgba(*hx('4a4038'));c.fill();line(c,[(-60,1100),(1140,1100)],9)
            tapfoot(c,t,380,1160,1.1,0,'cdbd9f','b3201c');tapfoot(c,t,650,1190,1.1,.35 if k<1.6 else 0,'cdbd9f','b3201c')
            for x in(90,980): rect(c,x-22,900,44,200,'e9e0c6',9);f=6*math.sin(t*13+x);c.new_path();c.move_to(x,800);c.curve_to(x+34+f,850,x+28,888,x,892);c.curve_to(x-28,888,x-32+f,850,x,800);ink(c,'f6b03c',7);glow(c,x,850,220,'f6b03c',.5)
    elif i==14:
        c.set_source_rgba(*hx('060408'));c.paint();cam(c,1+.05*u);m=ez((t-A[14]-1.35)/.15);z=ez((t-A[14]-.55)/.2)
        text(c,'legend',540,720,150,'8a8f90','Special Elite',1-.5*m)
        if z>0: line(c,[(250,680),(250+290*z,676),(250+580*z,680)],14,'e8442c')
        text(c,'TRUE STORY',540,960,150*(1.15-.15*m),'e8442c','Special Elite',m)
    elif i==15:
        q=t-A[15];c.set_source(lin(0,0,0,H,(0,'1c1410'),(1,'3a2a1e')));c.paint();cam(c,1.02+.03*u,540,900);glow(c,760,500,900,'e8a040',.35)
        c.save();c.translate(540,880);c.rotate(-.03);poly(c,[(-400,-520),(-6,-490),(-6,520),(-410,480)],'e3d5b2',13);poly(c,[(6,-490),(400,-520),(410,480),(6,520)],'d8c9a4',13);line(c,[(0,-500),(0,525)],14)
        r=random.Random(6)
        for side in(-1,1):
            for n in range(17):
                y=-420+n*50;x0=-350 if side<0 else 50;w=r.uniform(210,300);p=ez((q-.0-n*.06-(.5 if side>0 else 0))/.3)
                if side>0 and 7<=n<=10: continue
                if p>0: line(c,[(x0+v*w*p/12,y+r.uniform(-5,5)) for v in range(13)],5,'3a2a1e',.85)
        text(c,'1518',-200,-440,64,'7a1d17','IM FELL English',1,0);m=ez((q-2.2)/.3)
        if m>0: line(c,[(70,-40),(200,-44),(340,-40)],5,'7a1d17',m);text(c,'?',205,90,170,'7a1d17','IM FELL English',m,0)
        c.restore()
    elif i==16:
        cam(c,1.0+.03*u,540,1000);street(c,t,'night');poly(c,[(160,1440),(920,1440),(960,1510),(120,1510)],'5a4430',11);poly(c,[(120,1510),(960,1510),(940,1660),(140,1660)],'3c2c22',11)
        for x in range(200,940,110): line(c,[(x,1520),(x,1650)],6)
        for d in(-1,1): c.save();c.translate(540+d*52,1424);oval(c,0,0,46,20,'3a241c',8);oval(c,0,-8,24,8,'120a0a',0);c.restore()
        fog(c,t,1560,.2);k=ez((t-A[16]-1.6)/.4);c.identity_matrix();text(c,'WHY?',440,620,230,'e8663c','Special Elite',k)
    elif i==17:
        q=t-A[17];c.set_source(lin(0,0,0,H,(0,'0a070c'),(1,'241a20')));c.paint();cam(c,1.05+.07*u,540,1100);c.rectangle(-60,1060,1240,970);c.set_source_rgba(*hx('33262a'));c.fill();line(c,[(-60,1060),(1140,1060)],9);glow(c,560,1200,620,'c84a30',.3)
        stop=1 if t<E[17]+.45 else 0;tapfoot(c,t,400,1160,1.15,0,'33415e','e6e2d8');tapfoot(c,t,650,1190,1.15,stop,'33415e','e6e2d8')
