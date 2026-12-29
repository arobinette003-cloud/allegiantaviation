from kit import *
# ================= CABIN LIGHTS: cinematic light and shadow. Every colour is mixed between a lit and a dark version.
GRN,AMB,INK,ICE,ROS='35f0a0','ffc766','070b1f','bcd4ff','ff5d73'
def mx(a,b,l): a,b=hx(a),hx(b);l=cl(l);return tuple(b[i]+(a[i]-b[i])*l for i in range(3))
def quad(c,P,col,a=1):
    c.new_path();[c.line_to(*p) for p in P];c.close_path();c.set_source_rgba(*(col if not isinstance(col,str) else hx(col)[:3]),a);c.fill_preserve();c.set_line_width(1.2);c.stroke()
def glow(c,x,y,r,col,a):
    if a<=0: return
    g=C.RadialGradient(x,y,0,x,y,r);R_,G_,B_=hx(col)[:3]
    for p,k in((0,1),(.2,.55),(.5,.18),(1,0)): g.add_color_stop_rgba(p,R_,G_,B_,a*k)
    c.new_path();c.set_source(g);c.arc(x,y,r,0,7);c.fill()
def bgd(c,a,b): c.set_source(lin(0,0,0,H,(0,*hx(a)),(1,*hx(b))));c.paint()
def exitsign(c,x,y,s,l,a=1):   # l: cabin brightness; the sign itself always shines
    glow(c,x,y,330*s,GRN,a*(.75*(1-l)+.05));c.save();c.translate(x,y);c.scale(s,s)
    c.new_path();rr(c,-92,-44,184,88,14);c.set_source_rgba(*mx('bfe8d2',GRN,l),a);c.fill();txt(c,'EXIT',0,24,68,(*mx('ffffff','04301d',l),a));c.restore()
SK=('c98f62','8a5a3c','f0c29a','5f3d2a');HR=('2b1b14','14100f','7a4a24','191417')
def aisle(c,t,L,VY=790,Z=1,path_=0,seat='4a63c9',signs=1):   # L(z) = light level at depth z
    c.save();c.translate(540,VY);c.scale(Z,Z);c.new_path()
    P=lambda x,y,z:(x/z,y/z);zs=[.4+.42*j for j in range(11)];zb=zs[-1]
    for a,b in zip(zs,zs[1:]):
        l=L((a+b)/2);f=1-.09*(a+b)/2*(1-l)
        for m in(-1,1):
            quad(c,[P(m*560,520,a),P(m*560,-300,a),P(m*560,-300,b),P(m*560,520,b)],mx('e9e2d6','141b40',l))
            quad(c,[P(m*560,-300,a),P(m*330,-250,a),P(m*330,-250,b),P(m*560,-300,b)],mx('c9c0b2','0e1433',l))
            quad(c,[P(m*330,-250,a),P(m*330,-500,a),P(m*330,-500,b),P(m*330,-250,b)],mx('fbf6ec','1b2350',l))
            quad(c,[P(m*330,-500,a),P(m*150,-560,a),P(m*150,-560,b),P(m*330,-500,b)],mx('e8dfcf','121943',l))
            quad(c,[P(m*110,520,a),P(m*560,520,a),P(m*560,520,b),P(m*110,520,b)],mx('5b6187','0a0f29',l))
            # window
            w0,w1=a+(b-a)*.28,a+(b-a)*.72;quad(c,[P(m*559,-210,w0),P(m*559,-210,w1),P(m*559,20,w1),P(m*559,20,w0)],mx('26376e','3a62b8',l))
        quad(c,[P(-150,-560,a),P(150,-560,a),P(150,-560,b),P(-150,-560,b)],mx('f3ead8','10163a',l))
        g0,g1=a+(b-a)*.1,a+(b-a)*.9;quad(c,[P(-105,-558,g0),P(105,-558,g0),P(105,-558,g1),P(-105,-558,g1)],mx('fffdf2','27306a',l))
        quad(c,[P(-110,520,a),P(110,520,a),P(110,520,b),P(-110,520,b)],mx('7d86b4','121a40',l))
    l=L(zb);quad(c,[P(-560,-560,zb),P(560,-560,zb),P(560,520,zb),P(-560,520,zb)],mx('d9d0c0','0c1230',l));quad(c,[P(-120,-240,zb),P(120,-240,zb),P(120,520,zb),P(-120,520,zb)],mx('b3aabb','182150',l))
    if path_>0:
        for m in(-1,1):
            for q in range(26):
                z=.62+.16*q;x,y=P(m*100,518,z);gl=path_*(.75+.25*math.sin(t*3-q*.5));glow(c,x,y,64/z,GRN,.8*gl);c.new_path();c.save();c.translate(x,y);c.scale(1,.45);c.arc(0,0,11/z,0,7);c.restore();c.set_source_rgba(*hx('d8ffee',path_));c.fill()
    for j in range(6,-1,-1):
        z=.86+.56*j;l=L(z);r=random.Random(j+3)
        for m in(-1,1):
            for q,x in enumerate((235,440)):
                if r.random()<.86:
                    i=r.randrange(4);X,Y=P(m*x,28+5*math.sin(t*1.3+j+q),z);c.new_path();c.arc(X,Y,56/z,0,7);c.set_source_rgba(*mx(HR[i],'060919',l*.9+.05));c.fill()
            for q,x in enumerate((235,440)):
                x0,y0=P(m*x-92,62,z);c.new_path();rr(c,x0,y0,184/z,480/z,34/z);c.set_source_rgba(*mx(seat,'141d4d',l));c.fill();c.new_path();rr(c,x0+10/z,y0+12/z,164/z,84/z,24/z);c.set_source_rgba(*mx('f4efe6','242f69',l));c.fill()
                c.new_path();rr(c,x0+22/z,y0+170/z,140/z,120/z,10/z);c.set_source_rgba(*mx('2f418f','0d143a',l));c.fill()
    if signs: x,y=P(0,-370,2.5);exitsign(c,x,y,.62,L(2.5))
    c.restore()
def s0(c,t):
    f=(t-.38)*4.3+.2;L=lambda z:1-ez((f-z)/.5)
    Lm=L(1.5);aisle(c,t,L,790,1+.05*t,1-L(3.5))
    if Lm>.02: glow(c,540,300,900,'fff3cf',.25*Lm)
    head(c,'The cabin goes DARK.','On purpose?!',1)
def eye(c,x,y,s,op,pup):
    c.save();c.translate(x,y);c.scale(s,s);h=max(6,250*op)
    al=lambda:(c.new_path(),c.move_to(-430,10),c.curve_to(-200,-h*1.25,200,-h*1.25,430,10),c.curve_to(200,h*1.05,-200,h*1.05,-430,10),c.close_path())
    c.new_path();c.move_to(-470,30);c.curve_to(-220,-370,220,-370,470,30);c.curve_to(220,330,-220,330,-470,30);c.set_source_rgba(*hx('a9693f'));c.fill()
    c.new_path();c.move_to(-430,10);c.curve_to(-200,-h*1.25-30,200,-h*1.25-30,430,10);c.set_line_width(14);c.set_source_rgba(*hx('7d4a2b'));c.stroke()
    c.save();al() if op>.05 else c.rectangle(0,0,0,0);c.clip();c.set_source_rgba(*hx('f3f0ff'));c.paint()
    c.new_path();c.arc(0,-6,192,0,7);g=C.RadialGradient(0,-6,40,0,-6,192);g.add_color_stop_rgba(0,*hx('ffd37a'));g.add_color_stop_rgba(.7,*hx('c9762b'));g.add_color_stop_rgba(1,*hx('5a2d18'));c.set_source(g);c.fill()
    for q in range(40): a=q*math.pi/20;c.new_path();c.move_to(80*math.cos(a),-6+80*math.sin(a));c.line_to(178*math.cos(a+.04),-6+178*math.sin(a+.04));c.set_line_width(4);c.set_source_rgba(*hx('6b3a1c',.45));c.stroke()
    c.new_path();c.arc(0,-6,pup,0,7);c.set_source_rgba(*hx('05060f'));c.fill();c.new_path();c.arc(-66,-74,30,0,7);c.set_source_rgba(1,1,1,.92);c.fill()
    c.restore()
    c.new_path();c.move_to(-436,14);c.curve_to(-200,-h*1.25 if op>.05 else 190,200,-h*1.25 if op>.05 else 190,436,14);c.set_line_width(26);c.set_line_cap(1);c.set_source_rgba(*hx('1a0f12'));c.stroke()
    for q in range(9):
        u=.1+.1*q;yy=(1-u)**3*14+3*u*(1-u)*(-h*1.25 if op>.05 else 190)+u**3*14;xx=-436+872*(u*u*(3-2*u)*.35+u*.65);d=-1 if op>.05 else 1
        c.new_path();c.move_to(xx,yy);c.line_to(xx+(u-.5)*110,yy+d*62);c.set_line_width(13);c.stroke()
    c.restore()
def s1(c,t):
    k=t-A[1];tt=A[1]+1.45;op=ez((t-tt)/.3);b=ez((t-tt-.35)/.75)
    bgd(c,'2a1b52','0c0b26');glow(c,540,760,760,AMB,.55*(1-b)*op+.12)
    eye(c,540,790,1.0,op,60+92*b)
    if op<1:
        for q in range(3): z=(k*.55+q/3)%1;txt(c,'Z',700+190*z+20*math.sin(t*3+q),620-230*z,70+80*z,hx(ICE,(1-op)*math.sin(math.pi*z)))
    a=ez((k-.15)/.2)*(1-op);pill(c,'NAP TIME?',540,330,84,ICE,INK,a)
    u=ez((k-.75)/.25)
    if a>0 and u>0: c.new_path();c.move_to(270,335);c.line_to(270+540*u,285);c.set_line_width(20);c.set_line_cap(1);c.set_source_rgba(*hx(ROS,a));c.stroke()
    pill(c,'PUPIL OPENS UP',540,330,80,AMB,INK,ez((t-tt-.35)/.2));pill(c,'to let in more light',540,1190,50,INK,ICE,ez((t-tt-.7)/.2))
def room(c,t,l,ad):   # l: lamp on, ad: how much of the dark room you can make out
    d=lambda a,q:mx(a,q,l)
    n=lambda q:tuple(v*(.25+.75*ad) for v in hx(q)[:3])
    def f(a,q): A_=hx(a)[:3];B_=n(q);return tuple(B_[i]+(A_[i]-B_[i])*l for i in range(3))
    quad(c,[(0,0),(W,0),(W,1010),(0,1010)],f('f7c98b','0b0f26'));quad(c,[(0,1010),(W,1010),(W,H),(0,H)],f('b06a43','070a1b'))
    quad(c,[(0,1000),(W,1000),(W,1024),(0,1024)],f('fff0d6','0e1430'))
    # picture frame, window
    c.new_path();rr(c,90,520,230,180,8);c.set_source_rgba(*f('7a3f2c','10163a'));c.fill();c.new_path();rr(c,110,540,190,140,4);c.set_source_rgba(*f('7ec4c1','131b45'));c.fill()
    # sofa
    for x,y,w,h,r in((250,800,600,260,50),(200,880,120,230,46),(780,880,120,230,46),(290,960,520,150,30)): c.new_path();rr(c,x,y,w,h,r);c.set_source_rgba(*f('d9534a' if h>240 else 'c0433f','141c4a' if h>240 else '10173e'));c.fill()
    for x in(330,570): c.new_path();rr(c,x,850,190,130,30);c.set_source_rgba(*f('f6e3c0','18215a'));c.fill()
    # plant
    c.new_path();rr(c,56,1040,130,150,18);c.set_source_rgba(*f('f2efe6','121a45'));c.fill()
    for q in range(7): a=-math.pi/2+(q-3)*.3;c.new_path();c.move_to(121,1050);c.curve_to(121+90*math.cos(a),1050+150*math.sin(a),121+190*math.cos(a),1050+210*math.sin(a),121+210*math.cos(a),1050+270*math.sin(a));c.curve_to(121+120*math.cos(a)+30,1050+200*math.sin(a),121+60*math.cos(a)+22,1050+80*math.sin(a),121,1050);c.set_source_rgba(*f('3d8f5a','101842'));c.fill()
    # lamp
    c.new_path();rr(c,938,700,16,430,6);c.set_source_rgba(*f('5b3524','10163a'));c.fill();c.new_path();rr(c,880,1120,130,22,10);c.fill();quad(c,[(880,720),(1012,720),(980,580),(912,580)],f('fff2c4','161f52'))
    if l>.01: glow(c,946,660,620,'fff0b8',.75*l)
    # toy blocks to trip on
    for q,(x,col) in enumerate(((400,'3f7fd0'),(480,'f2b632'),(440,'5fb06a'))): c.new_path();rr(c,x,1200 if q<2 else 1126,72,72,8);c.set_source_rgba(*f(col,'111943'));c.fill()
    # cat on the sofa back
    c.new_path();c.arc(600,770,46,0,7);c.set_source_rgba(*f('3b3340','0f1538'));c.fill();quad(c,[(560,750),(566,700),(596,730)],f('3b3340','0f1538'));quad(c,[(640,750),(634,700),(604,730)],f('3b3340','0f1538'));c.new_path();c.save();c.translate(690,790);c.scale(1.5,.7);c.arc(0,0,62,0,7);c.restore();c.fill()
def s2(c,t):
    k=t-A[2];off=A[2]+1.75;l=1-ez((t-off)/.12);ad=.0+.5*ez((t-off-1.2)/2.5)
    z=1+.10*ez(k/1.8);c.save();c.translate(540,900);c.scale(z,z);c.translate(-540,-900);room(c,t,l,ad)
    if l<1:
        bl=0 if 2.9<t-off<3.02 else 1
        for x in(584,617): glow(c,x,768,40,'ffe45c',.8*(1-l)*bl);c.new_path();c.arc(x,768,9*bl+.1,0,7);c.set_source_rgba(*hx('fff39a',1-l));c.fill();c.new_path();c.arc(x,768,3*bl+.1,0,7);c.set_source_rgba(*hx('111111'));c.fill()
    c.restore()
    pill(c,'BRIGHT ROOM',540,330,84,'8a3b22','fff2d8',ez((k-.1)/.2)*l);pill(c,'LIGHTS OUT',540,330,84,ICE,INK,ez((t-off-.15)/.2))
    pill(c,'your eyes, first few seconds',540,440,46,INK,ICE,ez((t-off-1.0)/.25))
def s3(c,t):
    k=t-A[3];u=cl((k-.1)/2.45);v=u**.8;bgd(c,'04050f','070a1c')
    c.push_group();bgd(c,'101a4c','3b4fa0')
    r=random.Random(5)
    c.save();c.translate(540,700);c.rotate(-.6)
    for q in range(190): x=r.uniform(-900,900);y=r.gauss(0,80);c.new_path();c.arc(x,y,r.uniform(30,90),0,7);c.set_source_rgba(*hx('a9b6ff',.028));c.fill()
    c.restore()
    c.pop_group_to_source();c.paint_with_alpha(.05+.9*v)
    r=random.Random(11)
    for q in range(330):
        th=q/330;x,y=r.random()*W,r.random()*1080;s=r.uniform(1.6,3.4)+(3 if q<16 else 0);a=ez((v-th*.85+.03)/.12)*(.75+.25*math.sin(t*2+q));c.new_path();c.arc(x,y,s,0,7);c.set_source_rgba(1,1,.95,a);c.fill()
    def ridge(y,am,sd,col,al):
        r=random.Random(sd);c.new_path();c.move_to(-20,H);x=-20
        while x<W+120: c.line_to(x,y-am*r.random());x+=60+90*r.random()
        c.line_to(W+20,H);c.close_path();a=hx(col);z=.10+.9*al;c.set_source_rgba(a[0]*z,a[1]*z,a[2]*z,1);c.fill()
    ridge(960,190,3,'4a5cae',v);ridge(1090,120,8,'2c3a80',v)
    r=random.Random(4);z=.1+.9*v
    for q in range(26):
        x=q*46-20;h=90+90*r.random();g=hx('16204f');c.set_source_rgba(g[0]*z,g[1]*z,g[2]*z,1)
        for j in range(3): c.new_path();c.move_to(x-34+j*7,1230-h*.28*j);c.line_to(x,1230-h*.28*j-h*.55);c.line_to(x+34-j*7,1230-h*.28*j);c.close_path();c.fill()
    g=hx('0f1738');c.rectangle(0,1222,W,H);c.set_source_rgba(g[0]*z,g[1]*z,g[2]*z,1);c.fill()
    # clock ring + minutes
    c.new_path();c.arc(540,470,210,0,7);c.set_line_width(26);c.set_source_rgba(1,1,1,.14);c.stroke();c.new_path();c.arc(540,470,210,-math.pi/2,-math.pi/2+math.pi*max(.01,u));c.set_line_cap(1);c.set_source_rgba(*hx(AMB));c.stroke()
    txt(c,f'{30*u:.0f}',540,510,170,hx('ffffff'));txt(c,'MINUTES',540,580,46,hx(AMB))
    pill(c,'UP TO 30 MIN',540,800,72,AMB,INK,ez((k-2.45)/.2))
def person(c,x,y,s,rot,col,sk,arms=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    c.set_line_cap(1);c.set_line_width(13);c.set_source_rgba(*hx('1b2350'))
    for d in(0,9): c.new_path();c.move_to(0,0);c.line_to(46,4+d*.6);c.stroke()
    c.set_line_width(24);c.set_source_rgba(*hx(col));c.new_path();c.move_to(0,-4);c.line_to(-6,-42);c.stroke();c.set_line_width(9);c.new_path();c.move_to(-6,-38);c.line_to(24,-26-20*arms);c.stroke()
    c.new_path();c.arc(-4,-70,17,0,7);c.set_source_rgba(*hx(sk));c.fill();c.restore()
def s4(c,t):
    k=t-A[4];bgd(c,'0a0f2c','1a2358');r=random.Random(3)
    for q in range(60): c.new_path();c.arc(r.random()*W,r.random()*900,r.uniform(1.5,3),0,7);c.set_source_rgba(1,1,1,.5);c.fill()
    c.rectangle(0,1230,W,H);c.set_source_rgba(*hx('0a0d20'));c.fill()
    # fuselage: long tube running off both edges, wing over the middle
    c.new_path();rr(c,-200,700,1480,290,145);c.set_source(lin(0,700,0,990,(0,*hx('5a6bb0')),(.5,*hx('3d4b8c')),(1,*hx('1c2454'))));c.fill();c.rectangle(-10,905,1100,14);c.set_source_rgba(*hx('8f7be0'));c.fill()
    for q in range(22):
        x=20+q*50
        if 170<x<300 or 750<x<880: continue
        c.new_path();rr(c,x,790,24,38,11);c.set_source_rgba(*hx('0b1030'));c.fill()
    quad(c,[(470,940),(640,940),(560,1090),(500,1090)],'2a356f');c.new_path();rr(c,430,1020,220,92,44);c.set_source_rgba(*hx('4a5aa4'));c.fill()
    for n,x in enumerate((190,770)):
        c.new_path();rr(c,x,766,92,170,16);c.set_source_rgba(*hx('eafff5'));c.fill();glow(c,x+46,850,230,GRN,.55);txt(c,'EXIT',x+46,752,34,hx(GRN))
        x0,y0,x1,y1=x+30,936,x+230,1226
        c.new_path();c.move_to(x0-20,y0);c.line_to(x0+56,y0);c.line_to(x1+44,y1);c.line_to(x1-56,y1);c.close_path();c.set_source_rgba(*hx('ffcf4a'));c.fill()
        c.new_path();c.move_to(x0+60,y0);c.line_to(x1+46,y1);c.set_line_width(16);c.set_line_cap(1);c.set_source_rgba(*hx('ffe79a'));c.stroke()
        if k>.55:
            for q in range(4):
                u=((k-.55)*.8+q/4)%1
                if (k-.55)*.8+q/4<.25+q/4 and u<q/4: continue
                i=int((k-.55)*.8+q/4)*4+q+n;px,py=x0+(x1-x0)*u,y0-6+(y1-y0)*u
                if u<.93: person(c,px+14,py-8,1.15,.55,('ff7b6b','6fd0ff','c79bff','8be08b')[i%4],SK[(i*3+n)%4],1)
    u=cl((k-.9)/2.0);s=int(90*u);c.new_path();rr(c,270,350,540,220,30);c.set_source_rgba(*hx('05070f'));c.fill_preserve();c.set_line_width(8);c.set_source_rgba(*hx(GRN));c.stroke();txt(c,f'{s//60}:{s%60:02d}',540,520,180,hx(GRN));glow(c,540,460,420,GRN,.18)
    pill(c,'CERTIFICATION TEST',540,290,60,ICE,INK,ez((k-.2)/.2));pill(c,'90 SECONDS',540,662,60,GRN,INK,ez((k-2.75)/.2))
    
def s5(c,t):
    k=t-A[5];w=ez((k-.5)/.9);X=W*(1-w);VY=900;Z=1.45
    aisle(c,t,lambda z:0,VY,Z,1,'4a63c9')
    if X>0:
        c.save();c.rectangle(0,0,X,H);c.clip();aisle(c,t,lambda z:1,VY,Z,.12,'4a63c9');glow(c,540,300,900,'fff3cf',.3);c.restore();c.rectangle(X-7,0,14,H);c.set_source_rgba(1,1,1,1);c.fill()
    pill(c,'LIGHTS ON',540,330,80,'8a3b22','fff2d8',1-ez((k-.55)/.3));pill(c,'LIGHTS DIM',540,330,80,ICE,INK,ez((k-1.2)/.2))
    a=ez((k-3.0)/.2)
    if a>0:
        sy=VY-370/2.5*Z;p=1+.06*math.sin(t*6);c.new_path();rr(c,540-110*p,sy-60*p,220*p,120*p,24);c.set_line_width(9);c.set_source_rgba(1,1,1,a);c.stroke();pill(c,'EXIT SIGN',540,sy-105,54,GRN,INK,a)
    b=ez((k-3.85)/.2);pill(c,'FLOOR LIGHTS',540,1215,58,GRN,INK,b)
def s6(c,t):
    k=t-A[6];g=1-ez((k-1.75)/.7);l=.25+.75*g
    c.set_source_rgba(*mx('e6d8c4','11183d',g));c.paint()
    X,Y,w,h=190,330,700,900
    for d,a,b in((56,'cbb99f','1a2355'),(26,'f7efe2','2a3676')): c.new_path();rr(c,X-d,Y-d,w+2*d,h+2*d,290+d);c.set_source_rgba(*mx(a,b,g));c.fill()
    c.save();c.new_path();rr(c,X,Y,w,h,290);c.clip()
    c.set_source(lin(0,Y,0,Y+h,(0,*hx('060a24')),(.55,*hx('233a86')),(.56,*hx('0b1330')),(1,*hx('060a1c'))));c.paint();HZ=Y+h*.55;r=random.Random(8)
    for q in range(50): c.new_path();c.arc(X+r.random()*w,Y+r.random()*h*.45,r.uniform(1.5,3),0,7);c.set_source_rgba(1,1,1,.7);c.fill()
    for q in range(90): x=(r.random()*1100-t*30)%1100+X-200;y=HZ+4+r.random()**2*120;c.new_path();c.arc(x,y,r.uniform(2,5),0,7);c.set_source_rgba(*hx(('ffc766','fff1c9','ff9d5c')[q%3],.9));c.fill()
    # airport: lit runway edge, terminal, fire truck lights stay out of it
    quad(c,[(X-20,HZ+330),(X+w+20,HZ+210),(X+w+20,HZ+300),(X-20,HZ+470)],'1b2140')
    for q in range(12):
        x=(q*110-t*260)%1320+X-300;y0=HZ+330-120*(x-X)/w;y1=HZ+470-170*(x-X)/w
        for y,s in((y0,1),(y1,1.5)): glow(c,x,y,52*s,'9fd0ff',.8);c.new_path();c.arc(x,y,6*s,0,7);c.set_source_rgba(1,1,1,1);c.fill()
    # wing with light
    quad(c,[(X+w+20,HZ+110),(X+250,HZ+20),(X+215,HZ-34),(X+200,HZ-32),(X+214,HZ+26),(X+w+20,HZ+190)],'5d6fae');glow(c,X+214,HZ-4,90,GRN,.9)
    if g>0:   # reflection of the bright cabin and of you
        c.push_group();c.set_source(lin(X,0,X+w,0,(0,*hx('ffe2ad',.75)),(1,*hx('fff6e0',.92))));c.paint()
        for q in range(3): c.new_path();rr(c,X+40+q*250,Y+60+q*10,200,46,20);c.set_source_rgba(1,1,1,1);c.fill()
        for q in range(3): c.new_path();rr(c,X-40+q*290,Y+520,240,460,50);c.set_source_rgba(*hx('6d7fd0',.8));c.fill()
        c.new_path();rr(c,390,Y+600,310,400,110);c.set_source_rgba(*hx('d9534a',.95));c.fill();c.new_path();rr(c,505,Y+520,80,120,30);c.set_source_rgba(*hx('a9693f'));c.fill();c.new_path();c.save();c.translate(545,Y+430);c.scale(1,1.2);c.arc(0,0,112,0,7);c.restore();c.set_source_rgba(*hx('c98f62'));c.fill()
        c.new_path();c.arc(545,Y+385,122,math.pi*.95,math.pi*2.05);c.close_path();c.set_source_rgba(*hx('2b1b14'));c.fill()
        for x in(505,585): c.new_path();c.arc(x,Y+430,11,0,7);c.fill()
        c.new_path();c.arc(545,Y+470,34,.25,math.pi-.25);c.set_line_width(8);c.set_line_cap(1);c.stroke()
        c.pop_group_to_source();c.paint_with_alpha(.8*g)
    c.restore()
    pill(c,'BRIGHT CABIN: GLARE',540,290,66,'8a3b22','fff2d8',ez((k-.2)/.2)*g);pill(c,'DIM CABIN: CLEAR VIEW',540,290,66,ICE,INK,ez((k-2.3)/.2))
def s7(c,t):
    k=t-A[7];bgd(c,'160f3a','07081c');X=540
    # seat map seen from above, nose up
    c.save();c.rectangle(0,430,W,860);c.clip()
    c.new_path();rr(c,230,300,620,1300,60);c.set_source_rgba(*hx('222b63'));c.fill_preserve();c.set_line_width(16);c.set_source_rgba(*hx('6f80cf'));c.stroke()
    ys=[480+92*j for j in range(9)];me=(2,1)
    for j,y in enumerate(ys):
        if j in(5,): continue
        for q in range(6):
            x=262+q*78+(88 if q>2 else 0);on_=(j,q)==me;c.new_path();rr(c,x,y,66,66,14);c.set_source_rgba(*hx(AMB if on_ else '3f4da0'));c.fill();c.new_path();rr(c,x+6,y+44,54,18,8);c.set_source_rgba(*hx('fff0c8' if on_ else '5868c4'));c.fill()
    yx=ys[5]+33
    for m in(0,1): x=(230,850)[m];glow(c,x,yx,210,GRN,.6);c.new_path();rr(c,x-12,yx-46,24,92,6);c.set_source_rgba(*hx(GRN));c.fill()
    sx,sy=262+78+33,ys[2]+33;u=ez((k-.9)/1.3);R_=[(sx,sy),(540,sy),(540,yx),(262,yx)];tot=[abs(b[0]-a[0])+abs(b[1]-a[1]) for a,b in zip(R_,R_[1:])];d=u*sum(tot)
    glow(c,sx,sy,130+14*math.sin(t*5),AMB,.55)
    if u>0:
        c.new_path();c.move_to(*R_[0])
        for a,b,n in zip(R_,R_[1:],tot):
            z=cl(d/n);d-=n;c.line_to(a[0]+(b[0]-a[0])*z,a[1]+(b[1]-a[1])*z)
            px,py=a[0]+(b[0]-a[0])*z,a[1]+(b[1]-a[1])*z
            if d<=0: break
        for wd,al in((34,.2),(12,1)): 
            c.set_line_width(wd);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgba(*hx(GRN if wd>20 else 'd8ffee',al));c.stroke_preserve()
        c.new_path();glow(c,px,py,80,GRN,1)
    c.restore()
    head(c,'Lights down?','Spot your exit.',1)
    pill(c,'YOU',sx,sy-52,40,AMB,INK,1);a=ez((k-1.9)/.2);pill(c,'EXIT',130,yx+14,50,GRN,INK,.35+.65*a);pill(c,'EXIT',950,yx+14,50,GRN,INK,.35+.65*a)
    pill(c,'it may be behind you',540,1265,48,ICE,INK,ez((k-2.0)/.2))
def scene(c,t,i):
    c.new_path();(s0,s1,s2,s3,s4,s5,s6,s7)[i](c,t)
GROUP=[0,1,2,3,4,5,6,7]
