from creepy import *
NOCAP=(0,1)
YOU=dict(age=34,hair='hat',cap='26354a',hc='3a2a20',beard=1)
CAP=dict(age=60,hair='hat',cap='1c1f2a',hc='c9c4b8',beard=1)
GREY=('39424e','7f8a8c','a9aa9c')
def rock(c,t,x,y,s,lit=0):
    c.save();c.translate(x,y);c.scale(s,s);lighthouse(c,20,-330,.62,t,lit)
    poly(c,[(-430,40),(-390,-150),(-300,-210),(-250,-320),(-90,-335),(120,-330),(230,-300),(280,-190),(380,-130),(420,40)],'4a4a48',12)
    c.new_path();c.move_to(120,-330);c.line_to(230,-300);c.line_to(280,-190);c.line_to(380,-130);c.line_to(420,40);c.line_to(160,40);c.line_to(200,-120);c.close_path();c.set_source_rgba(.05,.04,.1,.45);c.fill()
    line(c,[(-250,-318),(-90,-333),(120,-328),(228,-298)],16,'5f7350')
    for q in((-330,-160,-300,-40),(-180,-260,-200,-120),(-60,-240,-30,-60),(60,-280,40,-150)): line(c,[(q[0],q[1]),((q[0]+q[2])/2+14,(q[1]+q[3])/2),(q[2],q[3])],6)
    c.restore()
def clock(c,x,y,r,t=None):
    oval(c,x,y,r*1.16,r*1.16,'5a3a26',12);oval(c,x,y,r,r,'e6dcc0',8)
    for k in range(12): a=k*math.pi/6;line(c,[(x+math.sin(a)*r*.82,y-math.cos(a)*r*.82),(x+math.sin(a)*r*.94,y-math.cos(a)*r*.94)],6)
    for a,l,w in((5.1,.5,12),(1.9,.74,8)): line(c,[(x,y),(x+math.sin(a)*r*l,y-math.cos(a)*r*l)],w)
    oval(c,x,y,r*.07,r*.07,INK,0)
def coat(c,x,y,s,sw=0):
    c.save();c.translate(x,y);c.rotate(sw);c.scale(s,s)
    c.new_path();c.move_to(-50,10);c.curve_to(-140,40,-150,120,-170,400);c.line_to(-100,410);c.line_to(-112,620);c.line_to(112,620);c.line_to(100,410);c.line_to(170,400);c.curve_to(150,120,140,40,50,10);c.curve_to(20,40,-20,40,-50,10);c.close_path();ink(c,'c9962c',12)
    line(c,[(0,40),(4,330),(0,615)],8);line(c,[(-104,150),(-98,300),(-102,410)],7);line(c,[(104,150),(98,300),(102,410)],7)
    for q in(130,260,390,520): oval(c,24,q,9,9,'3a2a18',0)
    c.restore();oval(c,x,y,14,14,'2a2220',6)
def bunk(c,x,y,w):
    rect(c,x,y,w,40,'4b3022',10);rect(c,x-16,y-110,26,260,'4b3022',10);rect(c,x+w-10,y-70,26,220,'4b3022',10)
    c.new_path();blob(c,[(x+18,y),(x+40,y-50),(x+w*.3,y-62),(x+w*.45,y-26),(x+w*.6,y-84),(x+w*.78,y-40),(x+w-20,y-52),(x+w-14,y+6),(x+w*.7,y+66),(x+w*.55,y+10)]);ink(c,'8d98a0',10)
    for q in(.35,.55,.7): line(c,[(x+w*q,y-46),(x+w*q+18,y-14)],5)
    c.new_path();blob(c,[(x+20,y-44),(x+90,y-62),(x+124,y-30),(x+70,y-8),(x+22,y-12)]);ink(c,'e0d9c6',9)
def scene(c,t,i):
    u=t-S[i];q=t-A[i]
    if i==0:
        sky(c,'06121a','12303a','0a0a10');stars(c,t,80);sp=ez(u/2.7);lon=560-sp*567.6;cam(c,1+.05*u);globe(c,540,1090,400,lon,24+18*sp)
        bony(c,540,760+14*math.sin(t*9)+60*ez((u-2.3)/.25),.62,.03*math.sin(t*3));r=random.Random(int(t*11));c.identity_matrix()
        text(c,'Where, and when,',540,250,92);text(c,'do you wake up tonight?',540,350,92,'7fc0c4');text(c,str(r.randint(900,1999)),540,1640,150,'f3ead8','Special Elite',.9)
    elif i==1:
        c.set_source_rgba(*hx('060a0e'));c.paint();cam(c,1+.05*u+.1*(1-ez(u/.2)),dx=8*math.sin(t*50)*(1-ez(u/.4)));globe(c,540,1090,400,-7.6,50,'United Kingdom',ez(u/.15))
        yy=1090-400*math.sin(math.radians(8.3));ripples(c,540,yy,t);bony(c,540,yy,.55);c.identity_matrix()
        text(c,'FLANNAN ISLES',540,270,116,'f3ead8','Special Elite',ez((u-.1)/.2));text(c,'Scotland',540,345,56,'b9aa95','Special Elite',ez((u-.9)/.3))
        k=ez((q-1.9)/.12);text(c,'DEC 26, 1900',540,1660,140*(1.25-.25*k),'e8442c','Special Elite',k)
        if u<.14: c.set_source_rgba(.9,.97,1,.8*(1-u/.14));c.paint()
    elif i==2:
        sky(c,*GREY)
        if q<1.7: cam(c,1.02+.03*u,r=.018*math.sin(t*1.5));fog(c,t,900,.25);sea(c,t,1040,rows=5);bust(c,540,790,1.3,'26354a','39424e',t=t*1.6,look=(.1,-.1),lid=.12,**YOU)
        else: fog(c,t,760,.3);cam(c,1+.07*(q-1.7),540,900);rock(c,t,540,1120,1.15);sea(c,t,1090,rows=6)
    elif i==3:
        sky(c,'050810','101c2c','1b2b3a');cam(c,1+.04*u,600,900);rock(c,t,700,1100,.9,lit=1-ez((q-2.3)/.15) if q<2.5 else 0);sea(c,t,1080,'1c3040','060c14',rows=6)
        b=14*math.sin(t*1.6);c.save();c.translate(250,1210+b);c.rotate(.05*math.sin(t*1.3));poly(c,[(-190,0),(190,-10),(150,80),(-150,80)],'2a2024',11);rect(c,-70,-70,110,66,'5b5048',9);poly(c,[(-10,-72),(40,-72),(36,-170),(-4,-170)],'7a2f2b',9)
        for w in(-50,-10): rect(c,w,-52,26,26,'f2c35a',5)
        glow(c,-30,-40,160,'f2b84a',.4);c.restore();rain(c,t,.25);c.identity_matrix();k=ez((q-.2)/.2);text(c,'11 NIGHTS EARLIER',540,300,92,'f3ead8','Special Elite',k)
    elif i==4:
        sky(c,*GREY)
        if q<1.45:
            cam(c,1.02+.04*u,r=.018*math.sin(t*1.5));sea(c,t,1040,rows=5);bust(c,420,800,1.15,'1c1f2a','39424e',t=t*1.5,look=(.6,-.2),lid=.3,mouth='o' if .3<q<1.3 else 'flat',**CAP)
            poly(c,[(620,960),(700,910),(990,760),(1040,1060),(720,1000),(640,1010)],'c49a3a',11)
            for k in range(3): z=(t*1.3+k/3)%1;c.new_path();c.arc(1000,910,60+z*260,-.7,.7);c.set_line_width(9);c.set_source_rgba(*hx('f3ead8',(1-z)*.8));c.stroke()
        else:
            k=min(1,(q-1.5)/.9);fx,fy=250+190*k,1100-720*ez(k);rock(c,t,660,1130,1.0);sea(c,t,1090,rows=6)
            line(c,[(250,1120),((250+fx)/2-10,(1120+fy)/2),(fx,fy)],8,'e8d9c0',.6);glow(c,fx,fy,420+50*math.sin(t*17),'ff5a3a',.9*(1-.6*ez((q-3)/.9)));oval(c,fx,fy,18,18,'fff0d8',0)
    elif i==5:
        sky(c,*GREY);cam(c,1.06-.05*ez(u/2),540,960);lighthouse(c,800,560,.72,t)
        poly(c,[(-80,1960),(-80,1560),(140,1480),(260,1180),(420,1060),(520,760),(640,560),(1180,540),(1180,1960)],'55554f',12);line(c,[(640,558),(900,552),(1180,540)],22,'5f7350')
        for k in range(26): x,y=70+k*25.5,1640-k*42;rect(c,x-46,y,110-k*1.7,26,'a7a294',6,1)
        k=min(1,u/2.4);x,y=90+k*330,1610-k*545;figure(c,x+10,y,.66-.16*k,dict(la=.5*math.sin(t*8),la2=.3,ra=-.5*math.sin(t*8),ra2=.3,ll=.5*math.sin(t*8+1.5),ll2=.1,rl=-.5*math.sin(t*8+1.5),rl2=-.2),top='26354a',legs='1c2230',back=True,**{**YOU,'hc':'26354a'});rain(c,t,.35)
        c.identity_matrix();text(c,'160 STEPS',330,330,90,'f3ead8','Special Elite',ez((q-.6)/.2))
    elif i==6:
        k=ez((q-1.9)/1.6);cam(c,1+.16*k,540,1000);c.set_source(lin(0,0,0,H,(0,'8d8a80'),(1,'4f4c4a')));c.paint();r=random.Random(3)
        for a in range(16):
            for b in range(8): rect(c,b*160-90+(a%2)*80,a*112-20,158,110,None,3.5,1)
        c.new_path();c.move_to(250,1500);c.line_to(250,640);c.curve_to(250,330,830,330,830,640);c.line_to(830,1500);c.close_path();ink(c,'2c3a34',16)
        for x in(366,482,598,714): line(c,[(x,440 if 400<x<700 else 480),(x+2,1000),(x,1496)],7)
        for y in(760,1220): rect(c,262,y,360,34,'1c1a1c',7)
        oval(c,742,1010,34,34,'b08a3a',9);c.rectangle(-60,1500,1240,500);c.set_source_rgba(*hx('3c3a38'));c.fill();line(c,[(-60,1500),(1140,1500)],11)
        if q<1.9:
            for x in range(-20,1140,92): rect(c,x,980,26,620,'2a2c30',8)
            rect(c,-60,1040,1240,30,'2a2c30',8);rect(c,-60,1420,1240,30,'2a2c30',8)
        rain(c,t,.3);figure(c,540,1860,1.15,top='26354a',legs='1c2230',back=True,**{**YOU,'hc':'26354a'})
    elif i==7:
        if q<1.75: room(c,'3c4648','22262a',1240,(420,300,240,260));cam(c,1+.05*u);bunk(c,70,840,420);bunk(c,590,840,420);bunk(c,250,1150,560)
        else: room(c,'3c4648');cam(c,1.02+.14*(q-1.75)/1.6,540,800);glow(c,540,760,640,'c9d2c0',.25);clock(c,540,770,300);text(c,'...',540,360,120,'f3ead8','Special Elite',ez((q-2.4)/.3))
    elif i==8:
        sky(c,'1b2733','5a6a70','8b9490');cam(c,1+.05*u,540,800)
        for x in range(0,1200,216): line(c,[(x,-40),(x,1180)],15)
        line(c,[(-60,520),(1140,520)],13);rect(c,-60,1180,1240,800,'2b2a2e',12);poly(c,[(360,1180),(720,1180),(660,1040),(420,1040)],'b08a3a',12)
        c.new_path();blob(c,[(330,760),(380,500),(540,400),(700,500),(750,760),(690,980),(540,1060),(390,980)]);ink(c,lin(330,400,750,1060,(0,'dfeeee'),(1,'6f8a90')),13)
        for y,w in((560,170),(660,200),(760,208),(860,200),(950,160)): line(c,[(540-w,y),(540,y+22),(540+w,y)],7)
        poly(c,[(500,880),(580,880),(570,720),(510,720)],'e9e0c6',8);z=(t*.8)%2;line(c,[(400+z*160,470),(440+z*160,560),(430+z*160,680)],18,'ffffff',.6)
        text(c,'READY TO LIGHT',540,290,92,'f3ead8','Special Elite',ez((q-2.0)/.25))
    elif i==9:
        room(c,'33302f','1c1a1c',1420);k=ez((q-1.3)/1.4);cam(c,1+.28*k,540+230*k,900);rect(c,110,500,860,60,'4b3022',11)
        glow(c,790,800,520,'e8c070',.35*k)
        for x in(290,540): oval(c,x,548,15,15,'2a2220',6);line(c,[(x-90,600),(x-110,800),(x-120,1060)],4,'000000',.3);line(c,[(x+90,600),(x+110,800),(x+120,1060)],4,'000000',.3)
        coat(c,790,552,.92,.025*math.sin(t*1.5))
    elif i==10:
        sky(c,'0a0f18','26333e','39464c');fl=1 if 1.1<q<1.2 else 0
        cam(c,1+.03*u,540,1100);poly(c,[(-60,1300),(300,1240),(760,1230),(1160,1290),(1160,2000),(-60,2000)],'2c352c',12);k=min(1,u/3)
        figure(c,500+120*k,1470-60*k,1.1-.25*k,dict(lean=.2,la=-.9+.2*math.sin(t*9),la2=-1.2,ra=.7,ra2=.9,ll=.45*math.sin(t*9),ll2=.1,rl=-.45*math.sin(t*9),rl2=-.3),top='e0d9c6',legs='2b2a33',back=True,hair='short',hc='4a3020');fog(c,t*6,1500,.12);rain(c,t,.6,220,.7)
        if fl: c.set_source_rgba(.8,.9,1,.35);c.paint()
    elif i==11:
        sky(c,*GREY);cam(c,1.02+.05*u,540,1000)
        if q<1.95:
            sea(c,t,900,rows=3,amp=30);poly(c,[(-60,1180),(1140,1120),(1140,2000),(-60,2000)],'6f6c64',12)
            for k in range(7): x=60+k*160;b=(k-2.5)*26;line(c,[(x,1400-k*6),(x+b*.4,1200),(x+b*2.4,1000+abs(k-3)*26)],30);line(c,[(x,1400-k*6),(x+b*.4,1200),(x+b*2.4,1000+abs(k-3)*26)],15,'5a3a30')
            for yy in(0,120): P=[(60+k*160+(k-2.5)*26*(2.3-yy/85),1010+abs(k-3)*26+yy+18*math.sin(k*2)) for k in range(7)];line(c,P,28);line(c,P,13,'5a3a30')
        else:
            z=ez((q-2.3)/1.6);sea(c,t,900,rows=3,amp=30);poly(c,[(-60,1400),(1140,1380),(1140,2000),(-60,2000)],'6f6c64',12);line(c,[(200,1440),(500,1430),(300+380*z,1432)],26,'3a3632',.7)
            c.save();c.translate(330+310*z,1180);c.rotate(.5*z);c.new_path();blob(c,[(-250,120),(-230,-120),(-60,-240),(150,-200),(250,-20),(230,170),(0,230)]);ink(c,'4c4a48',14);line(c,[(-120,-90),(-40,-20),(-70,90)],8);line(c,[(90,-130),(130,-20),(60,60)],8);c.restore();text(c,'OVER 1 TON',540,420,130,'f0b040','Special Elite',ez((q-2.5)/.2))
    elif i==12:
        sky(c,*GREY);k=ez((q-.2)/2.2);c.save();cam(c,1.0,540,960,dy=(k-.5)*520)
        poly(c,[(-80,2500),(-80,690),(640,680),(700,820),(660,1040),(740,1300),(700,1600),(790,2500)],'55554f',13);line(c,[(-80,686),(200,690),(420,684)],30,'5f7350')
        r=random.Random(4)
        for _ in range(16): x,y=r.uniform(430,620),r.uniform(650,690);poly(c,[(x,y+20),(x+14,y-14),(x+34,y+18)],'4a3424',6)
        for _ in range(20): x,y=r.uniform(-20,620),r.uniform(800,2300);line(c,[(x,y),(x+30,y+50),(x+20,y+120)],7,a=.7)
        lighthouse(c,150,684,.5,t);sea(c,t,2020,rows=3,amp=36)
        line(c,[(880,1990),(880,1300),(880,720)],9,'e8442c');line(c,[(840,760),(880,712),(920,760)],9,'e8442c');c.restore();text(c,'200 FEET UP',720,330,120,'f0b040','Special Elite',ez((q-.5)/.2),maxw=600)
    elif i==13:
        sky(c,'050810','101c2c','1b2b3a');stars(c,t,50);k=ez((q-1.2)/.5);cam(c,1+.05*u,540,900);rock(c,t,540,1150,1.2,lit=k);sea(c,t,1120,'1c3040','060c14',rows=6)
    elif i==14:
        if q<1.6:
            room(c,'1e2634','12151c',1240,(700,300,220,260));cam(c,1+.05*u);rect(c,-40,900,120,760,'3b2618',12);poly(c,[(60,1130),(620,1090),(650,1290),(60,1330)],'b9b4a6',12);head(c,350,1030,.85,**{**YOU,'hair':'short'},lid=0,look=(.8,-.2),mouth='flat',tilt=-.12);poly(c,[(40,1230),(1140,1200),(1140,2060),(40,2060)],'46505c',12)
        else:
            k=(q-1.6);c.set_source_rgba(*hx('0a0c12'));c.paint();cam(c,1+.03*k,540,900);glow(c,540,420,760,'8f9a88',.4)
            for n in range(9): y=560+n*150;w=230+n*62;poly(c,[(540-w,y),(540+w,y),(540+w+34,y+104),(540-w-34,y+104)],mix('5a5a56','0a0c12',n/10),10)
            for n in range(3):
                m=ez((k-.35-n*.75)/.12)
                if m>0: c.save();c.push_group();figure(c,(540,350,735)[n],(770,930,1000)[n],(.62,.72,.76)[n],top='0c0d13',legs='0c0d13',skin='2a2c34',hair='hat' if n!=1 else 'short',cap='0c0d13',hc='0c0d13',lid=0,mouth='flat');c.pop_group_to_source();c.paint_with_alpha(m);c.restore()
    elif i==15:
        c.set_source_rgba(*hx('04070a'));c.paint();m=ez((q-1.45)/.15);text(c,'footsteps',540,760,110,'8a8f90','Special Elite',1-.55*m)
        if q>.9: z=ez((q-.9)/.2);line(c,[(230,728),(540,722),(230+620*z,726)] if z>.5 else [(230,728),(300,726),(230+620*z,726)],12,'e8442c')
        text(c,'THE REST IS REAL',540,960,112*(1.15-.15*m),'e8442c','Special Elite',m)
    elif i==16:
        sky(c,'1a2630','4c5c62','6c7872')
        if q<2.2:
            k=ez(u/2.3);rock(c,t,800,1240,.75);hh=1250-1030*k;c.new_path();c.move_to(-80,2000);c.line_to(-80,hh+60);c.curve_to(160,hh-60,430,hh-20,560+80*k,hh+230);c.curve_to(480,hh+150,400,hh+190,420,hh+360);c.curve_to(450,1180,700,1300,1160,1330);c.line_to(1160,2000);c.close_path();ink(c,lin(0,hh,0,1700,(0,'5f8790'),(1,'10202b')),15)
            for n in range(5): line(c,[(-40+n*70,hh+130+n*30),(60+n*70,hh+110+n*55),(110+n*72,1400)],7,'b9ccd0',.6)
            r=random.Random(_s(t))
            for _ in range(26): oval(c,r.uniform(200,680),hh+r.uniform(-20,260),r.uniform(8,26),r.uniform(8,22),'dfe9e8',5)
            sea(c,t,1330,rows=4);rain(c,t,.4)
        else: k=q-2.2;fog(c,t,860,.3);sea(c,t,900,amp=12,rows=7,sp=.5);c.save();c.translate(540+30*math.sin(t*.7),1180+10*math.sin(t*1.1));c.rotate(.1*math.sin(t));oval(c,0,20,190,44,'26354a',11);c.new_path();blob(c,[(-110,10),(-96,-84),(0,-104),(100,-80),(110,10)],False);c.close_path();ink(c,'34465e',11);c.restore()
    elif i==17:
        z=1-ez((t-E[17]-.1)/.15);room(c,'2a2a2c','151417',1420);cam(c,1+.07*u,540,900);glow(c,540,820,620,'e8c070',.38*z);rect(c,110,420,860,60,'4b3022',11)
        for x in(270,810): oval(c,x,468,15,15,'2a2220',6)
        coat(c,540,472,1.05,.02*math.sin(t*1.5))
        if z<1: c.set_source_rgba(0,0,0,.93*(1-z));c.rectangle(-500,-500,2200,3000);c.fill();[oval(c,x,y,9,9,'dfe6e0',0) for x0 in(300,540,780) for x,y in((x0-22,760),(x0+22,760))]
def _s(t): return int(t*9)
