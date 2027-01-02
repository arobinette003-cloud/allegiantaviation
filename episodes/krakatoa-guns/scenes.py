from creepy import *
NOCAP=(0,1)
WAL=dict(age=47,hair='hat',cap='e2dcc8',hc='5a4030',skin='pale',beard=1)
UNI='2c3a5a';NIGHT=('060c16','12283a','1e3c48');GREY=('3c5058','7f9696','b0b8a4')
def pin(c,x,y,s=1,col='ffc24a'):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(0,0);c.curve_to(-30,-90,-96,-130,-96,-210);c.curve_to(-96,-340,96,-340,96,-210);c.curve_to(96,-130,30,-90,0,0);c.close_path();ink(c,col,12);oval(c,0,-212,38,38,'120d12',0);c.restore()
def rings(c,x,y,t,n=3,r=900,col='f3ead8',a=.55,sp=.5,w=9,lo=3.3,hi=6.1):
    for k in range(n): z=(t*sp+k/n)%1;c.new_path();c.arc(x,y,30+z*r,lo,hi);c.set_line_width(w);c.set_source_rgba(*hx(col,a*(1-z)*min(1,z*6)));c.stroke()
def beach(c,y=1330,col='b8a888'):
    c.new_path();c.move_to(-80,y+40);c.curve_to(300,y-30,700,y-20,1160,y+50);c.line_to(1160,2300);c.line_to(-80,2300);c.close_path();ink(c,col,11)
def volcano(c,t,x,y,s,k=1,col='3a3440',cut=0):
    """k = eruption strength, cut 0..1 = northern two-thirds gone"""
    c.save();c.translate(x,y);c.scale(s,s)
    if k>0:
        glow(c,0,-420,620*k,'ff6a2a',.6*k)
        for n in range(16): z=(t*.16+n/16)%1;xx=math.sin(n*2.4)*(60+420*z)*k;yy=-400-z*780*k;rr=(70+190*z)*k;oval(c,xx,yy,rr,rr*.86,mix('6a4038','2a2630',min(1,z*1.7)),9)
        r=random.Random(int(t*1.5))
        for n in range(16): z=(t*1.1+n*.37)%1;a=-math.pi/2+(n/15-.5)*1.5;oval(c,math.cos(a)*520*z*k,-420+math.sin(a)*560*z*k+420*z*z,11,11,'ffb040',5)
    poly(c,[(-460,10),(-300,-120),(-170,-280),(-80,-420),(-20,-400),(40,-426),(150,-270),(290,-130),(460,10)],col,13)
    if k>0: 
        for q in(-50,0,44): line(c,[(q,-404),(q*1.6-10,-270),(q*2.4,-130)],13,'ff7a30',k)
    c.restore()
def hatback(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();blob(c,[(-66,-566),(-58,-634),(0,-646),(58,-634),(66,-566)],False);c.close_path();ink(c,'e2dcc8',8);c.new_path();blob(c,[(-96,-560),(0,-578),(96,-560),(0,-544)]);ink(c,'c8c2ae',8);c.restore()
def desk(c,t): c.set_source(lin(0,0,0,H,(0,'1a1612'),(1,'3e2c1e')));c.paint();glow(c,880,460,820,'f0b050',.42+.03*math.sin(t*9))
def dot(c,x,y,t,col='ffc24a'): ripples(c,x,y,t,col);oval(c,x,y,15,15,col,5)
def mapbg(c): c.set_source(lin(0,0,0,H,(0,'15303e'),(1,'0a1822')));c.paint();[line(c,[(-60,200+k*180),(1140,200+k*180)],3,'6aa0a8',.18) for k in range(10)];[line(c,[(k*180,-60),(k*180,1980)],3,'6aa0a8',.18) for k in range(7)]
def scene(c,t,i):
    u=t-S[i];q=t-A[i]
    if i==0:
        sky(c,'04141c','0e3a44','040c12');stars(c,t,80);sp=ez(u/2.5);cam(c,1+.05*u);globe(c,540,1090,400,-180+243.4*sp,30-35*sp);pin(c,540,700+14*math.sin(t*8)+50*ez((u-2.1)/.25),.8,'ff8a5a')
        r=random.Random(int(t*11));c.identity_matrix();text(c,'Where, and when,',540,250,92);text(c,'do you wake up tonight?',540,350,92,'5ad0c0');text(c,str(r.randint(900,1999)),540,1640,150,'f3ead8','Special Elite',.9)
    elif i==1:
        k=ez((u-3.4)/1.2);c.set_source_rgba(*hx('040c10'));c.paint();cam(c,1+.03*u+.5*k+.1*(1-ez(u/.2)),540,960+230*k,dx=8*math.sin(t*50)*(1-ez(u/.4)));globe(c,540,1090,400,63.4,-5,None,ez(u/.15));yy=1090+400*math.sin(math.radians(14.7));ripples(c,540,yy,t,'5ad0c0');oval(c,540,yy,9,9,'ff5a3a',3);pin(c,540,yy-8,.3,'ff8a5a');c.identity_matrix()
        text(c,'RODRIGUES ISLAND',540,270,112,'f3ead8','Special Elite',ez((u-.1)/.2));text(c,'Indian Ocean',540,350,60,'9fc0bc','Special Elite',ez((u-1.5)/.3));z=ez((q-3.1)/.12);text(c,'AUGUST 27, 1883',540,1660,125*(1.25-.25*z),'5ad0c0','Special Elite',z)
        if u<.14: c.set_source_rgba(.9,1,1,.7*(1-u/.14));c.paint()
    elif i==2:
        sky(c,*GREY);cam(c,1.02+.05*u,540,850);sea(c,t,930,'4a7070','24404a',amp=14,rows=4);beach(c,1180,'8a8468');palm(c,130,1340,640,t,.25);palm(c,985,1380,760,t,.25);bust(c,540,810,1.3,UNI,'e2dcc8',t=t,look=(.2*math.sin(t),-.05),lid=.2,**WAL)
        c.identity_matrix();text(c,'JAMES WALLIS',540,310,104,'f3ead8','Special Elite',ez((q-.5)/.2))
    elif i==3:
        cam(c,1.05+.03*u,540,1000,r=.006*math.sin(t*6));sky(c,*NIGHT);sea(c,t,1000,'1e3c48','08141c',amp=30,rows=4,sp=1.6);beach(c,1280,'3a3c38');house(c,360,1480,360,300,'5a5a54','2a2c34',1,2,'plank')
        for x,y,h in((110,1560,780),(250,1400,520),(850,1470,640),(1010,1640,900)): palm(c,x,y,h,t,1,'1c3a34')
        rain(c,t,.6,260,1.1);fog(c,t*6,1300,.15,'8aa0a8')
    elif i==4:
        room(c,'1c2a30','12181c',1400,(560,360,400,460));glow(c,760,590,500,'6a9aa8',.18);b=math.floor((q+.2)/1.1);z=((q+.2)%1.1);c.save();c.rectangle(560,360,400,460);c.clip();rain(c,t,.5,160,.9);rings(c,760,760,t,2,420,'f3ead8',.7,.9);c.restore()
        cam(c,1.0+.07*u,420,900);bust(c,370,900,1.1,'c8c4b0',t=t*.5,look=(.95,-.2) if q>.9 else (0,0),lid=.0 if q>.9 else .5,mouth='grim',age=47,hair='short',hc='5a4030',beard=1);c.set_source_rgba(0,.02,.05,.28);c.paint()
    elif i==5:
        sky(c,*NIGHT);cam(c,1.02+.05*u,540,980);glow(c,760,1000,420,'8ab0b0',.2);rings(c,760,1010,t,4,1000,'f3ead8',.6,.55,11);sea(c,t,1000,'1e3c48','08141c',amp=16,rows=5);beach(c,1420,'3a3c38');palm(c,80,1700,980,t,.5,'1c3a34');figure(c,400,1740,1.2,STAND,top=UNI,legs='1c2230',back=True,hc='4a3426');hatback(c,400,1740,1.2)
        c.identity_matrix();text(c,'EAST',760,620,120,'5ad0c0','Special Elite',ez((q-2.0)/.25));k=ez((q-2.0)/.25);line(c,[(760,660),(760,860)],10,'5ad0c0',k);line(c,[(725,815),(760,866),(795,815)],10,'5ad0c0',k)
    elif i==6:
        room(c,'1e2e34','12181c',1400);cam(c,1.02+.05*u,540,800);h=1+3.5*ez((q-.6)/1.4);clockface(c,540,800,300,h);k=ez((q-1.9)/.2)
        if q>1.9: rings(c,540,800,t,3,800,'ff8a5a',.7,1.0,12,0,7)
        c.identity_matrix();text(c,'3 TO 4 HOURS LATER',540,330,96,'5ad0c0','Special Elite',ez((q-.9)/.2))
    elif i==7:
        c.set_source_rgba(*hx('05080a'));c.paint();dx=260*math.sin(u*.9);c.save();c.new_path();c.arc(540,860,430,0,7);c.clip();c.translate(-dx,0);c.scale(1,1);sky(c,*GREY) if 0 else None;c.set_source(lin(0,300,0,900,(0,'5a7078'),(1,'c0c4ac')));c.paint();c.translate(dx,0);sea(c,t+dx*.01,900,'4a7070','24404a',amp=12,rows=6);line(c,[(540,430),(540,1290)],3,'05080a',.5);line(c,[(110,860),(970,860)],3,'05080a',.5);c.restore();oval(c,540,860,430,430,None,40,'3a2c20');oval(c,540,860,452,452,None,12,'b8863a')
        text(c,'NOTHING',540,330,120,'f3ead8','Special Elite',ez((q-1.9)/.2)) if 0 else text(c,'OPEN WATER',540,330,110,'5ad0c0','Special Elite',ez((q-1.9)/.2))
    elif i==8:
        if q<1.5:
            mapbg(c);cam(c,1.0+.06*u,620,800);dot(c,260,1080,t,'5ad0c0');dot(c,720,640,t+.4,'ff8a5a');text(c,'Rodrigues',270,1190,62,'f3ead8','IM FELL English',1);k=ez((q-.5)/.3);text(c,'Diego Garcia',690,560,76,'ff8a5a','IM FELL English',k)
        else:
            k=(q-1.5);sky(c,'0a1c24','1c4048','3a5c58');cam(c,1.0+.03*k,540,960);sea(c,t,980,'1e4450','08141c',amp=26,rows=6);c.save();c.push_group();steamer(c,540+20*math.sin(t*.7),960,1.25,t);c.pop_group_to_source();c.paint_with_alpha(.42+.18*math.sin(t*2.2));c.restore();fog(c,t,1000,.3,'8aa8a8');c.identity_matrix();text(c,'A SHIP IN DISTRESS?',540,380,100,'ff8a5a','Special Elite',ez((q-2.4)/.2))
    elif i==9:
        desk(c,t);cam(c,1.02+.05*u,540,880);c.save();c.translate(540,860);c.rotate(-.025);poly(c,[(-420,-470),(420,-480),(440,540),(-430,530)],'e8dcb8',13)
        for n in range(11): line(c,[(-380,-330+n*82),(390,-334+n*82)],3,'8aa0a8',.6)
        L=('\u201c...like the distant','roars of heavy guns.\u201d');T_=sum(map(len,L));m=int(T_*max(0,min(1,(q-.1)/1.7)));px=-340;py=-90
        text(c,'27 August 1883',-130,-360,58,'2a2c40','IM FELL English',1,0)
        for n,l in enumerate(L):
            z=l[:max(0,m)];m-=len(l)
            if z: c.select_font_face('IM FELL English',0,0);c.set_font_size(82);c.move_to(-370,-110+n*130);c.set_source_rgba(*hx('1e2238'));c.show_text(z);px=-370+c.text_extents(z)[4];py=-110+n*130
        c.save();c.translate(px+8,py);c.rotate(.5+.05*math.sin(t*22));poly(c,[(0,0),(-9,-36),(-9,-260),(9,-260),(9,-36)],'5a2f2a',7);c.restore();c.restore()
    elif i==10:
        if q<1.3: sky(c,*NIGHT);cam(c,1.02+.04*u,540,960);sea(c,t,980,'1e3c48','08141c',amp=20,rows=6);c.save();steamer(c,540,960,1.2,t);c.restore();z=ez((q-.5)/.2);line(c,[(200,640),(200+680*z,1120)],24,'e8442c',1 if z>0 else 0)
        else: k=ez((q-1.3)/.5);sky(c,'1a0c10','5a1c18','c8582a');cam(c,1.0+.06*(q-1.3),540,1000,dx=9*math.sin(t*41),dy=6*math.sin(t*37));volcano(c,t,540,1180,1.0,k);sea(c,t,1160,'3a2c34','0c0a10',amp=18,rows=5)
        c.identity_matrix();text(c,'KRAKATOA',540,330,150,'ffb040','Special Elite',ez((q-2.6)/.15))
    elif i==11:
        if q<2.4:
            c.set_source_rgba(*hx('040c10'));c.paint();cam(c,1.02+.04*u);globe(c,540,1000,430,84,-10,'Indonesia',1)
            def P(o,a): o,a,l=math.radians(o-84),math.radians(a),math.radians(-10);return 540+math.cos(a)*math.sin(o)*430,1000-430*(math.cos(l)*math.sin(a)-math.sin(l)*math.cos(a)*math.cos(o))
            a,b=P(63.4,-19.7),P(105.4,-6.1);k=ez((q-.2)/1.3);M=[(b[0]+(a[0]-b[0])*z/20,b[1]+(a[1]-b[1])*z/20-60*math.sin(math.pi*z/20)) for z in range(int(20*k)+1)];len(M)>1 and line(c,M,9,'ffc24a');dot(c,*b,t,'ff5a3a');dot(c,*a,t,'5ad0c0');c.identity_matrix();text(c,'~3,000 MILES',540,330,130,'ffb040','Special Elite',ez((q-.9)/.2))
        else:
            k=q-2.4;mapbg(c);cam(c,1.0+.03*k,540,850);z=ez(k/1.0);z2=ez((k-.9)/1.0)
            text(c,'Krakatoa to Rodrigues',540,600,62,'f3ead8','IM FELL English');line(c,[(130,690),(130+800*z,690)],34,'ffb040');text(c,'New York to Los Angeles',540,850,62,'f3ead8','IM FELL English',ez((k-.7)/.2))
            if z2>0: line(c,[(130,930),(130+800*2450/2968*z2,930)],34,'5ad0c0')
            text(c,'~2,970 mi',540,770,54,'ffb040','Special Elite',z);text(c,'~2,450 mi',540,1010,54,'5ad0c0','Special Elite',z2)
    elif i==12:
        sky(c,'0a1c24','1c4048','6a6a58');cam(c,1.0+.04*u,540,1000);z=(q+.2)/3.1;volcano(c,t,980,1010,.3,.7);sea(c,t,1000,'1e4450','08141c',amp=12,rows=6);x=980-900*z
        for n in range(4): c.new_path();c.arc(980,1010,max(1,(980-x)-n*46),2.72,3.68);c.set_line_width(12-n*2);c.set_source_rgba(*hx('fff0c8',.8-.18*n));c.stroke()
        c.identity_matrix();clockface(c,540,560,130,min(4,4.2*z));text(c,'~4 HOURS LATE',540,330,110,'ffb040','Special Elite',ez((q-1.5)/.2))
    elif i==13:
        k=ez((q-1.5)/.9);sky(c,'2a1a20','6a3a34','b8704a');cam(c,1.0+.05*u,540,1000,dx=10*math.sin(t*47)*on(q,1.5,2.4));c.save();c.translate(0,0)
        c.save();c.new_path();c.rectangle(-200,-200,2000,2400);c.clip();c.save();c.new_path();c.move_to(-100,0);c.line_to(640,0);c.line_to(600,620);c.line_to(660,800);c.line_to(620,1300);c.line_to(-100,1300);c.close_path();c.clip();c.translate(-30*k,520*k);volcano(c,t,540,1120,1.05,0);c.restore()
        c.save();c.new_path();c.move_to(1300,0);c.line_to(640,0);c.line_to(600,620);c.line_to(660,800);c.line_to(620,1300);c.line_to(1300,1300);c.close_path();c.clip();volcano(c,t,540,1120,1.05,0);c.restore();c.restore();c.restore()
        if k>0: line(c,[(634,800),(654,860),(636,950),(624,1120)],13,INK,k)
        sea(c,t,1100,'3a3c48','0c0e14',amp=14+22*on(q,1.5,2.6),rows=5);fog(c,t*3,1060,.35*k,'b09a88');c.identity_matrix();text(c,'MOST OF IT GONE',540,330,110,'ffb040','Special Elite',ez((q-2.3)/.2))
    elif i==14:
        if q<2.7: c.set_source(lin(0,0,0,H,(0,'10161c'),(1,'2a3438')));c.paint();cam(c,1.0+.03*u,540,900);sea(c,t,1120,'1c2c34','070c12',amp=10,rows=5,sp=.5);glow(c,540,1100,600,'8aa0a8',.2);c.identity_matrix();text(c,'36,000+',540,640,230,'f3ead8','Special Elite',ez((q-.6)/.4));text(c,'people killed',540,760,90,'9fb0b0','IM FELL English',ez((q-1.0)/.4))
        else:
            k=ez((q-2.7)/2.4);sky(c,'1a1c24','3a4048','6a6a64');cam(c,1.02+.03*k,540,1000);hh=1060-520*k
            c.new_path();c.move_to(-80,1500);c.line_to(-80,hh+60);P=[(x,hh+26*math.sin(x*.012+t*2)) for x in range(-60,1180,60)];[c.line_to(*p) for p in P];c.line_to(1160,1500);c.close_path();ink(c,lin(0,hh,0,1500,(0,'5a7a80'),(1,'0c1a22')),15);[line(c,[(40+n*170,hh+60),(70+n*170,hh+220),(50+n*170,1200)],7,'b9ccd0',.45) for n in range(7)];line(c,P,44);line(c,[(a,b+7*math.sin(a*.03+t*6)) for a,b in P],30,'dfe9e8')
            beach(c,1360,'4a463c');palm(c,200,1560,420,t,.3,'1c3a34');palm(c,860,1540,380,t,.3,'1c3a34')
    elif i==15:
        n=min(7,max(0,int((190*min(1,(q-1.2)/4.9)-12)/25)+1))
        if q<2.0:
            c.set_source_rgba(*hx('040c10'));c.paint();cam(c,1.02+.04*u);globe(c,540,1010,430,105+t*4,10,None,.6);z=(q*.55)%1;rr=430*math.sin(math.pi*min(.98,z+.02));yy=1010-430*math.cos(math.pi*z)*.5;c.save();c.new_path();c.arc(540,1010,430,0,7);c.clip();c.translate(540,yy);c.scale(1,.3)
            for m in range(3): c.new_path();c.arc(0,0,max(2,rr-m*26),0,7);c.set_line_width(12);c.set_source_rgba(*hx('ffc24a',.85-.25*m));c.stroke()
            c.restore()
        else:
            desk(c,t);cam(c,1.02+.02*u,540,900);rect(c,120,560,840,560,'6b4a30',14);rect(c,160,600,760,480,'e8dcb8',10)
            for m in range(8): line(c,[(160,650+m*56),(920,650+m*56)],3,'8aa0a8',.6)
            k=min(1,(q-1.2)/4.9);P=[]
            for m in range(int(190*k)+2):
                x=175+m*3.85;y=850+8*math.sin(m*.4)
                for b in range(7):
                    d=m-(12+b*25);y-=(150-14*b)*math.exp(-(d/2.6)**2)-(90-9*b)*math.exp(-((d-7)/2.8)**2)
                P.append((x,y))
            line(c,P,8,'2a2c60');x,y=P[-1];line(c,[(x,y),(x+60,y+190),(x+90,y+420)],12,'2a2220');oval(c,x,y,9,9,'c8381c',3)
        c.identity_matrix();text(c,'x'+str(max(1,n)),540,420,240,'ffb040','Special Elite',ez((q-1.6)/.2))
    elif i==16:
        sky(c,'6a8a94','c8c4a4','ecd8a8');cam(c,1.04+.06*ez(u/5),540,1250 if q<2.9 else 1250);sea(c,t,840,'4a8080','2c5a60',amp=12,rows=4,sp=.7);beach(c,1120,'d8c49a');palm(c,60,1240,760,t,.1);r=random.Random(7)
        w=1130+46*math.sin(t*1.1);c.new_path();c.move_to(-80,w-110);P=[(x,w+18*math.sin(x*.012+t)) for x in range(-60,1200,60)];[c.line_to(*p) for p in P];c.line_to(1180,w-110);c.close_path();c.set_source(lin(0,w-110,0,w,(0,hx('dfe9e4',0)),(.5,hx('dfe9e4',.5)),(1,hx('dfe9e4',.95))));c.fill()
        for n in range(34):
            x,y=r.uniform(-20,1100),1210+r.random()**1.3*620;s_=r.uniform(20,54)*(.7+(y-1200)/700);c.new_path();blob(c,[(x-s_,y),(x-s_*.5,y-s_*.7),(x+s_*.4,y-s_*.75),(x+s_,y-s_*.1),(x+s_*.5,y+s_*.4),(x-s_*.6,y+s_*.4)]);ink(c,r.choice(('b0aaa0','9c968e','c4beb0')),8)
            for m in range(4): oval(c,x+r.uniform(-.5,.5)*s_,y-r.uniform(-.1,.5)*s_,s_*.09,s_*.07,'5a5650',0)
        k=ez((q-3.0)/.5)
        for x,y,s_,a in((560,1560,1.0,-.18),(250,1700,.72,.3),(830,1740,.66,-.4)):
            if k>0:
                c.push_group();c.save();c.translate(x,y);c.rotate(a);c.scale(s_,s_);c.new_path();blob(c,[(0,-190),(110,-160),(140,-50),(104,30),(70,50),(62,110),(-62,110),(-70,50),(-104,30),(-140,-50),(-110,-160)]);ink(c,'efe6cc',12)
                for d in(-1,1): oval(c,d*54,-24,36,38,'1a1418',6)
                poly(c,[(0,16),(-16,48),(16,48)],'1a1418',4)
                for m in(-36,-12,12,36): line(c,[(m,76),(m,108)],5)
                c.restore();c.pop_group_to_source();c.paint_with_alpha(k)
        c.identity_matrix();text(c,'ZANZIBAR, 1884',540,330,110,'2a2c34' if 0 else 'f3ead8','Special Elite',ez((q-.3)/.2))
    elif i==17:
        if q<1.6: c.set_source_rgba(*hx('04080c'));c.paint();cam(c,1+.04*u);rings(c,540,900,t,4,900,'5ad0c0',.35,.5,8,0,7);z=ez((q-.35)/.15);text(c,'TRUE STORY',540,930,150*(1.15-.15*z),'ffb040','Special Elite',z)
        else:
            k=q-1.6;out=ez((t-E[17]-.2)/.3);sky(c,'10141e','3a2c38','a85a3a');cam(c,1.0+.05*k,540,1000);glow(c,700,1010,520,'ff8a4a',.35);rings(c,700,1010,t,4,1000,'f3ead8',.5*(1-out),.5,10);sea(c,t,1000,'2c3440','0a0c14',amp=12,rows=5,sp=.6);beach(c,1420,'2c2a2c');palm(c,70,1700,980,t,.2,'16282a');figure(c,400,1740,1.2,STAND,top=UNI,legs='1c2230',back=True,hc='4a3426');hatback(c,400,1740,1.2)
