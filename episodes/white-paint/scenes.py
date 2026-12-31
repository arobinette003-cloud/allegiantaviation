from kit import *
# ================= WHITE PAINT: seen from straight above on a baking-hot day, crisp long shadows, and a heat camera that sweeps across the picture.
SAN,SA2,TAR,TEA,DEEP,COB,NVY,WHT,SUN,HOT,MIN,PIN='f3cf96','e6b673','6d7f92','19a7a0','0b5f78','1f4fd8','14213d','ffffff','ffcf33','ff4b2b','c9f2e4','ff8fb0'
IR=[(0,'10053a'),(.18,'3b0f86'),(.38,'a21a8c'),(.58,'ee4a3a'),(.78,'ffa322'),(.92,'ffe95c'),(1,'ffffff')]
def ir(v):
    v=cl(v)
    for (a,x),(b,y) in zip(IR,IR[1:]):
        if v<=b: u=(v-a)/(b-a);p,q=hx(x),hx(y);return tuple(p[i]+(q[i]-p[i])*u for i in range(3))
    return (1,1,1)
def col(c,v,a=1): c.set_source_rgba(*(ir(v) if not isinstance(v,str) else hx(v)[:3]),a)
def path(c,P,closed=True):
    c.new_path();c.move_to(*P[0])
    for p in P[1:]: (c.curve_to if len(p)==6 else c.line_to)(*p)
    if closed:c.close_path()
def shp(c,P,v,a=1): path(c,P);col(c,v,a);c.fill()
def mir(P): return [tuple(-q if i%2==0 else q for i,q in enumerate(p)) for p in P]
FUS=[(0,-230),(20,-228,27,-190,27,-150),(27,130),(24,190,10,232,0,240),(-10,232,-24,190,-27,130),(-27,-150),(-27,-190,-20,-228,0,-230)]
WNG=[(20,-60),(228,78),(236,104),(226,106),(92,62),(20,66)];TPL=[(12,170),(86,222),(88,240),(10,220)]
def sil(c):
    c.new_path()
    for P in(FUS,WNG,mir(WNG),TPL,mir(TPL)):
        c.move_to(*P[0])
        for p in P[1:]:(c.curve_to if len(p)==6 else c.line_to)(*p)
        c.close_path()
    for s in(-1,1): rr(c,s*92-15,-32,30,64,13)
def topjet(c,x,y,s,r=0,body='ffffff',tail=TEA,heat=None,sh=(34,46)):   # nose up; heat = 0..1 draws it as the heat camera sees it
    c.save();c.translate(x,y)
    if heat is None:
        c.save();c.translate(sh[0]*s,sh[1]*s);c.rotate(r);c.scale(s,s);sil(c);c.set_fill_rule(0);c.push_group();c.set_source_rgba(0,0,0,1);c.fill();c.pop_group_to_source();c.paint_with_alpha(.30);c.restore()
    c.rotate(r);c.scale(s,s);b=hx(body)[:3];dk='%02x%02x%02x'%tuple(int(255*q*.80) for q in b);md='%02x%02x%02x'%tuple(int(255*q*.92) for q in b)
    h=heat
    for m in(1,-1):
        f=(lambda P:P) if m==1 else mir
        rr(c,m*92-15,-32,30,64,13);col(c,'56657a' if h is None else h*.85);c.fill()
        shp(c,f(WNG),(md if m==1 else dk) if h is None else h*.88);shp(c,f(TPL),dk if h is None else h*.85)
        path(c,f([(40,50),(92,54),(222,98)]),False);c.set_line_width(3);c.set_source_rgba(0,0,0,.22);c.stroke()
    path(c,FUS);
    if h is None: c.set_source(lin(-27,0,27,0,(0,*hx(dk)),(.45,*hx(body)),(1,*hx(md))))
    else: c.set_source(lin(-27,0,27,0,(0,*ir(h*.85),1),(.5,*ir(h),1),(1,*ir(h*.85),1)))
    c.fill()
    shp(c,[(-14,-196),(0,-208),(14,-196),(12,-184),(-12,-184)],NVY if h is None else h*.5)
    shp(c,[(-5,140),(5,140),(7,238),(-7,238)],tail if h is None else h*.95);c.restore()
def light(c,x,y,r,v,a):
    g=C.RadialGradient(x,y,0,x,y,r);q=hx(v)[:3];g.add_color_stop_rgba(0,*q,a);g.add_color_stop_rgba(.4,*q,a*.35);g.add_color_stop_rgba(1,*q,0);c.new_path();c.set_source(g);c.arc(x,y,r,0,7);c.fill()
def sunb(c,x,y,r,t):
    light(c,x,y,r*2.6,'fff2b0',.8);c.save();c.translate(x,y);c.rotate(t*.35)
    for q in range(12): c.rotate(math.pi/6);shp(c,[(-r*.13,-r*1.18),(r*.13,-r*1.18),(0,-r*1.55)],SUN)
    c.restore();c.new_path();c.arc(x,y,r,0,7);col(c,SUN);c.fill();c.new_path();c.arc(x-r*.2,y-r*.2,r*.62,0,7);col(c,'ffe37a');c.fill()
def tg(c,s,x,y,sz,bg,fg,k): pill(c,s,x,y,sz,bg,fg,ez(k))
TL=(TEA,'ff7a59',COB,'8a5cd6','f2b705','e0457b')
def apron(c,t,heat):
    if heat: col(c,.30);c.paint()
    else: c.set_source(lin(0,0,W,H,(0,*hx(SAN)),(1,*hx(SA2))));c.paint()
    c.save();c.translate(0,-26*t);n=0
    for j in range(5):
        yy=560+330*j
        c.rectangle(-60,yy+150,1200,34);col(c,.38 if heat else 'd3a05e');c.fill()
        for i in range(3):
            x=190+350*i+(0 if j%2==0 else -20);y=yy;dark=(j==1 and i==1)
            c.rectangle(x-3,y+90,6,60);col(c,.5 if heat else 'fff3cf');c.fill()
            topjet(c,x,y,.60,0,'20242f' if dark else 'ffffff','ff4b2b' if dark else TL[n%6],(.93 if dark else .13) if heat else None);n+=1
    c.restore()
def cam_ui(c,x0,a):
    c.set_line_width(7);c.set_source_rgba(1,1,1,.9*a)
    for x,y,dx,dy in((60,500,1,1),(1020,500,-1,1),(60,1290,1,-1),(1020,1290,-1,-1)): c.move_to(x+70*dx,y);c.line_to(x,y);c.line_to(x,y+70*dy);c.stroke()
def scale(c,a,y=1255):
    if a<=0:return
    g=C.LinearGradient(250,0,830,0);[g.add_color_stop_rgba(p,*hx(h)[:3],a) for p,h in IR];rr(c,250,y-26,580,40,20);c.set_source(g);c.fill_preserve();c.set_source_rgba(1,1,1,a);c.set_line_width(4);c.stroke();txt(c,'COOL',232,y+8,40,(1,1,1,a),1);txt(c,'HOT',848,y+8,40,(1,1,1,a),0)
def s0(c,t):
    apron(c,t,0);u=ez((t-1.7)/1.0)
    if u>0:
        x=W*u;c.save();c.rectangle(0,0,x,H);c.clip();apron(c,t,1);c.restore();c.rectangle(x-6,0,12,H);c.set_source_rgba(1,1,1,.95 if u<1 else 0);c.fill();light(c,x,900,260,'ffffff',.25*(1-u))
    if u>=1: cam_ui(c,0,ez((t-2.7)/.2))
    if t>2.8:
        q=((t-2.8)*.8)%1;y=890-26*t;c.new_path();c.arc(520,y,165+40*q,0,7);c.set_line_width(9);c.set_source_rgba(1,1,1,1-q);c.stroke()
    scale(c,ez((t-2.7)/.2));head(c,'Why are planes','ALMOST ALL WHITE?',1)
def s1(c,t):
    k=t-A[1];d=ez((k-2.35)/.45)
    for q,(y0,h,bg,b2) in enumerate(((0,800,'7fd4ea','c9f0f2'),(800,1120,'ffb26b','ffd9a0'))):
        c.rectangle(0,y0,W,h);c.set_source(lin(0,y0,0,y0+h*.7,(0,*hx(bg)),(1,*hx(b2))));c.fill()
    for q,(y0,body) in enumerate(((640,'ffffff'),(1130,'1c2130'))):   # big curved fuselage tops
        c.save();c.rectangle(0,0 if q==0 else 800,W,800 if q==0 else 520);c.clip()
        hv=ez((k-2.9)/1.3) if q else 0
        g=lin(0,y0-55,0,y0+190,(0,*hx(body)),(1,*hx('b9c8d8' if q==0 else '0b0e18')));path(c,[(-20,y0+20),(200,y0-50,880,y0-50,1100,y0+20),(1100,y0+210),(-20,y0+210)]);c.set_source(g);c.fill_preserve()
        if hv>0: c.set_source(lin(0,y0-55,0,y0+190,(0,*ir(.95),hv),(.5,*ir(.7),hv),(1,*ir(.45),hv)));c.fill()
        c.new_path()
        for i in range(9): rr(c,40+i*118,y0+52,54,74,24);c.set_source_rgba(*hx('243656' if q==0 else 'ffe9a8',.9));c.fill()
        c.restore()
    c.rectangle(0,1310,W,610);col(c,'5b2a1f');c.fill();c.rectangle(0,792,W,16);col(c,WHT);c.fill()
    # sunlight dots: most bounce off white, most vanish into dark
    r=random.Random(7)
    for q in range(110):
        ph=r.random();lane=r.randrange(2);x0=r.uniform(-160,900);keep=r.random();sp=.62;v=(t*sp+ph)%1
        if lane==1 and k<2.2: continue
        top,sur=(470,598) if lane==0 else (815,1088);b=keep<.81 if lane==0 else keep<.15
        if v<.5: u=v/.5;x=x0+240*u;y=top+(sur-top)*u;a=min(1,u*5)
        else:
            u=(v-.5)/.5
            if b: x=x0+240+240*u;y=sur-(sur-top)*u;a=1-u**3
            else: x=x0+240;y=sur+70*u;a=max(0,1-u*2.2)
        c.new_path();c.arc(x,y,11,0,7);c.set_source_rgba(*hx('ff9d00' if lane==0 else 'fff36b',a));c.fill_preserve();c.set_line_width(3);c.set_source_rgba(*hx(WHT,a));c.stroke()
    sunb(c,900,330,72,t)
    tg(c,'BOUNCES MOST',400,330,72,WHT,DEEP,(k-.35)/.2);txt(c,'of the sunlight away',400,420,44,hx(NVY,ez((k-.6)/.2)))
    tg(c,'SOAKS UP MOST',540,900,72,NVY,SUN,(k-2.9)/.2)
DF=[(0,-330),(9,-300,16,-250,19,-200),(22,-60),(22,190),(18,260,6,315,0,330),(-6,315,-18,260,-22,190),(-22,-60),(-19,-200),(-16,-250,-9,-300,0,-330)]
DW=[(16,-150),(36,-80,52,-20,76,40),(100,96,140,140,168,176),(172,214),(120,222),(16,236)]
def delta(c,x,y,s,r=0,body='ffffff',wing='ffffff',wipe=None,heat=None,wh=None,sh=(60,90),fuel=0,t=0):   # generic supersonic delta jet from above
    c.save();c.translate(x,y)
    if sh:
        c.save();c.translate(*sh);c.rotate(r);c.scale(s,s);c.push_group();c.set_source_rgba(0,0,0,1)
        for P in(DF,DW,mir(DW)): path(c,P);c.fill()
        c.pop_group_to_source();c.paint_with_alpha(.22);c.restore()
    c.rotate(r);c.scale(s,s)
    for m in(1,-1):
        f=(lambda P:P) if m==1 else mir
        path(c,f(DW));dk='f4f7fb' if m==1 else 'd3dde8'
        if wh is None: col(c,dk)
        else: col(c,wh)
        c.fill()
        for ex in(62,92): rr(c,m*ex-13,150,26,84,6);col(c,'a7b4c4' if wh is None else min(1,wh+.12));c.fill()
        if fuel>0:
            for P in([(30,-40),(50,14),(66,56),(30,56)],[(30,68),(72,68),(98,112),(30,112)],[(30,124),(108,124),(140,168),(136,140,120,136,126,146),(30,146)]):
                path(c,f([p for p in P if len(p)==2]));c.set_source_rgba(*hx('ffb21a',fuel));c.fill_preserve();c.set_line_width(3);c.set_source_rgba(*hx('b5620a',fuel));c.stroke()
    def fu(b):
        path(c,DF)
        if heat is None:
            q=hx(b)[:3];d_='%02x%02x%02x'%tuple(int(255*z*.72) for z in q);c.set_source(lin(-22,0,22,0,(0,*hx(d_)),(.6,*hx(b)),(1,*hx(d_))))
        else: c.set_source(lin(0,-330,0,330,(0,*ir(min(1,heat+.08)),1),(.3,*ir(heat*.92),1),(1,*ir(heat*.86),1)))
        c.fill()
    if wipe is None: fu(body)
    else:
        fu('ffffff');c.save();c.rectangle(-40,-340,80,680*wipe);c.clip();fu(body);c.restore()
    shp(c,[(-9,-268),(9,-268),(11,-252),(-11,-252)],NVY if heat is None else .4);shp(c,[(-3,140),(3,140),(4,322),(-4,322)],'8fa0b4' if heat is None else heat*.7);c.restore()
def sea(c,t,a,b,v=260):
    c.set_source(lin(0,0,0,H,(0,*hx(a)),(1,*hx(b))));c.paint();r=random.Random(5)
    for q in range(46):
        x=r.uniform(-60,W);y=(r.random()*2100+t*v)%2100-90;l=r.uniform(50,150);c.set_line_cap(1);c.set_line_width(7);c.move_to(x,y);c.curve_to(x+l*.3,y-12,x+l*.6,y+12,x+l,y);c.set_source_rgba(1,1,1,.20);c.stroke()
    for q in range(5):
        c.save();c.translate(r.uniform(-240,760),(r.random()*2300+t*v*1.7)%2300-260);c.scale(1.1,1);c.set_source_surface(CL[q%4]);c.paint_with_alpha(.55);c.restore()
def s2(c,t):
    k=t-A[2];sea(c,t,'0fa3b1','0b6e8f');u=ez((k-1.9)/1.5);x,y=520,870+10*math.sin(t*1.7)
    delta(c,x,y,1.15,.12,COB,wipe=u)
    if 0<u<1:   # paint roller riding the edge
        yy=y+1.15*(-340+680*u);c.save();c.translate(x-.12*(yy-y),yy);c.rotate(.12);rr(c,-62,-24,124,48,16);col(c,COB);c.fill();c.set_line_width(12);c.move_to(66,0);c.line_to(96,0);c.line_to(96,60);c.line_to(150,60);c.set_source_rgba(*hx('dfe6ee'));c.stroke();rr(c,140,42,120,36,16);col(c,HOT);c.fill();c.restore()
    big(c,'1996',360,190,WHT,ez((k-.75)/.25));tg(c,'ONE JET PAINTED BLUE',540,470,60,WHT,COB,(k-1.9)/.2)
    z=ez((k-3.6)/.3)
    if z>0:   # plain, unbranded drink can
        c.save();c.translate(880,1040);c.rotate(.16+.04*math.sin(t*6));c.scale(z*1.15,z*1.15)
        rr(c,-70,-120,140,240,26);c.set_source(lin(-70,0,70,0,(0,*hx('c7362a')),(.35,*hx('ff7d5c')),(1,*hx('a82a20'))));c.fill();rr(c,-58,-138,116,26,10);col(c,'dfe6ee');c.fill();rr(c,-58,112,116,24,10);col(c,'b7c2ce');c.fill();txt(c,'SODA',0,16,46,hx(WHT));c.restore()
        for q in range(8):
            v=(t*.9+q/8)%1;c.new_path();c.arc(860+60*math.sin(q*2.3)+20*v,890-170*v,9+5*(q%3),0,7);c.set_source_rgba(1,1,1,.8*(1-v));c.fill()
def s3(c,t):
    k=t-A[3];col(c,.10);c.paint();r=random.Random(9)
    for q in range(34):
        x=r.uniform(0,W);y=(r.random()*2200+t*900)%2200-140;c.set_line_width(8);c.set_line_cap(1);c.move_to(x,y);c.line_to(x,y+130);col(c,.24,.8);c.stroke()
    h=.42+.50*ez(k/1.9);light(c,330,860,430,'ff5a2a',.42*ez(k/1.6));delta(c,330,860,1.22,0,heat=h,wh=.22,sh=None);cam_ui(c,0,1)
    tg(c,'HEAT CAMERA VIEW',540,330,66,WHT,NVY,k/.2)if k<2.4 else tg(c,'MACH 2 TIME LIMIT',540,330,76,SUN,NVY,(k-2.4)/.2)
    a=ez((k-2.1)/.3)
    if a>0:   # stopwatch: 20-minute slice of a 60-minute dial
        cx,cy,R_=775,800,205*(.8+.2*a);c.new_path();rr(c,cx-26,cy-R_-62,52,56,10);c.set_source_rgba(*hx('dfe6ee',a));c.fill();c.arc(cx,cy,R_+18,0,7);c.set_source_rgba(*hx('dfe6ee',a));c.fill();c.arc(cx,cy,R_,0,7);c.set_source_rgba(*hx(NVY,a));c.fill()
        u=ez((k-2.5)/1.3);c.move_to(cx,cy);c.arc(cx,cy,R_-14,-math.pi/2,-math.pi/2+u*2*math.pi/3);c.close_path();c.set_source_rgba(*hx(HOT,a));c.fill()
        for q in range(12):
            z=q*math.pi/6;c.set_line_width(8);c.move_to(cx+(R_-34)*math.cos(z),cy+(R_-34)*math.sin(z));c.line_to(cx+(R_-14)*math.cos(z),cy+(R_-14)*math.sin(z));c.set_source_rgba(1,1,1,a);c.stroke()
        z=-math.pi/2+u*2*math.pi/3;c.set_line_width(13);c.move_to(cx,cy);c.line_to(cx+(R_-30)*math.cos(z),cy+(R_-30)*math.sin(z));c.set_source_rgba(*hx(SUN,a));c.stroke();c.arc(cx,cy,16,0,7);c.set_source_rgba(*hx(SUN,a));c.fill()
        txt(c,'ABOUT',775,1095,46,(1,1,1,a));txt(c,'20 MIN MAX',775,1165,66,hx(SUN,a))
def s4(c,t):
    k=t-A[4];sea(c,t,'f7b267','e76f51',120);delta(c,540,885,1.28,0,'1f4fd8',fuel=ez((k-1.5)/.4)*.95)
    r=random.Random(3)
    for q in range(26):   # rays bouncing off the white wings
        s=-1 if q%2 else 1;ph=r.random();v=(t*.8+ph)%1;x=540+s*r.uniform(80,170);y=r.uniform(960,1110)
        if v<.5: u=v/.5;p=(x+s*260*(1-u),y-300*(1-u));a=u
        else: u=(v-.5)*2;p=(x+s*300*u,y-140*u);a=1-u
        c.new_path();c.arc(*p,12,0,7);c.set_source_rgba(*hx('fff36b',a));c.fill_preserve();c.set_line_width(3);c.set_source_rgba(1,1,1,a);c.stroke()
    tg(c,'WINGS STAYED WHITE',540,325,72,WHT,NVY,k/.2)
    z=ez((k-1.9)/.25);tg(c,'FUEL INSIDE',820,720,56,'b5620a',WHT,(k-1.9)/.2)
    if z>0: arr(c,790,755,-140,190,'b5620a',z,16)
def s5(c,t):
    k=t-A[5]
    c.set_source(lin(0,0,0,H,(0,*hx('ffe7ef')),(1,*hx('ffb7c9'))));c.paint();u=ez((k-1.3)/1.6);lk=ez((k-3.0)/.35)
    if lk<1:
        for q,(y,v,nm) in enumerate(((640,'ffffff','WHITE'),(1000,'d61f4f','COLOR'))):
            f=u*(.12 if q==0 else .72);a,b=hx(v),hx('f2e3d8');m=''.join('%02x'%int(255*(a[i]+(b[i]-a[i])*f)) for i in range(3))
            x=285+510*q;topjet(c,x,830,1.03,0,m,m if q else TEA,None,(20,28));tg(c,nm,x,500,60,NVY,WHT,(k-.3)/.2)
        tg(c,'YEARS IN THE SUN',540,330,72,SUN,NVY,(k-.9)/.2);tg(c,'FADES SLOWER',285,1190,50,TEA,WHT,(k-2.2)/.2);tg(c,'FADES FASTER',795,1190,50,HOT,WHT,(k-2.2)/.2)
    if lk>0:
        c.push_group();c.set_source_rgba(*hx(DEEP));c.paint()
        for q,(y,v,d2,nm) in enumerate(((450,'ffffff','c3d0dd','WHITE'),(870,'1a1f2c','0b0e16','DARK'))):
            c.save();rr(c,60,y,960,390,40);c.clip();c.set_source(lin(0,y,0,y+390,(0,*hx(v)),(1,*hx(d2))));c.paint()
            for i in range(5): c.set_line_width(3);c.move_to(160+190*i,y);c.line_to(160+190*i,y+390);c.set_source_rgba(.5,.6,.7,.35);c.stroke();[(c.new_path(),c.arc(160+190*i+14,y+20+32*j,4,0,7),c.set_source_rgba(.5,.6,.7,.4),c.fill()) for j in range(12)]
            g=ez((k-3.3)/.9)   # a dark fluid streak
            c.new_path();c.arc(480,y+100,15,0,7);col(c,'2a1608');c.fill();c.set_line_cap(1)
            for dx,w,l in((0,26,230),(-20,12,150),(22,14,180)): c.set_line_width(w);c.move_to(480+dx,y+104);c.curve_to(480+dx+6,y+104+l*g*.4,480+dx-8,y+104+l*g*.7,480+dx,y+104+l*g);col(c,'2a1608');c.stroke()
            c.restore();txt(c,nm,95,y+350,50,hx(NVY if q==0 else WHT),0)
            z=ez((k-3.75)/.2)
            if q==0: c.new_path();c.arc(480,y+190,165,0,7);c.set_line_width(12);c.set_source_rgba(*hx(HOT,z));c.stroke();txt(c,'LEAK!',830,y+215,80,hx(HOT,z))
            else: txt(c,'LEAK?',830,y+215,80,hx('8494a8',z))
        head_(c,'WHICH LEAK DO YOU SEE?');c.pop_group_to_source();c.paint_with_alpha(lk)
def head_(c,s): txt(c,s,540,350,62,hx(WHT))
def side(c,x,y,s,tail,wp=1,tail0=None,flip=1):   # white airliner from the side with a colored fin
    c.save();c.translate(x,y);c.scale(s*flip,s)
    F_=[(-300,-46),(-340,-176),(-284,-176),(-196,-50)]
    shp(c,F_,tail0 or tail)
    if wp>0: c.save();c.rectangle(-350,-180,170,136*wp);c.clip();shp(c,F_,tail);c.restore()
    P=[(-330,-26),(-280,-48,-240,-50,-200,-50),(230,-50),(300,-50,336,-22,344,2),(336,34,270,48,210,48),(-180,48),(-250,42,-310,10,-330,-26)];path(c,P);c.set_source(lin(0,-50,0,50,(0,*hx(WHT)),(.6,*hx('edf2f7')),(1,*hx('9fb0c4'))));c.fill()
    for q in range(17): rr(c,-190+q*24,-20,11,16,5);col(c,NVY);c.fill()
    shp(c,[(272,-34),(302,-24),(318,-8),(282,-8)],NVY);shp(c,[(-262,-26),(-370,-8),(-372,2),(-240,-6)],'b9c6d6')
    rr(c,18,52,112,48,20);col(c,'8393a8');c.fill();shp(c,[(80,18),(-110,108),(-148,108),(-50,18)],'a9b8ca')
    for q in(-60,-30,232): c.new_path();c.arc(q,122,17,0,7);col(c,NVY);c.fill()
    c.set_line_width(9);col(c,NVY);c.move_to(-45,60);c.line_to(-45,120);c.move_to(232,46);c.line_to(232,120);c.stroke();c.restore()
def s6(c,t):
    k=t-A[6];c.set_source(lin(0,0,0,1290,(0,*hx('8ee3d6')),(1,*hx('e9fff6'))));c.paint();c.rectangle(0,1130,W,800);col(c,'3a4a5e');c.fill();c.rectangle(0,1130,W,14);col(c,'56677d');c.fill()
    b=ez((k-3.05)/.4)
    if b<1:   # full repaint bill
        path(c,[(40,1130),(40,640),(540,520),(1040,640),(1040,1130)]);col(c,'d8e6ea');c.fill();path(c,[(110,1130),(110,690),(540,590),(970,690),(970,1130)]);col(c,'2c3a52');c.fill()
        light(c,540,860,430,'fff2b0',.5);side(c,540,985,1.12,COB)
        for q,x in enumerate((420,770)): c.rectangle(x-6,690,12,150);col(c,'8393a8');c.fill();c.new_path();yy=860+18*math.sin(t*5+q);rr(c,x-60,yy-16,120,34,12);col(c,COB);c.fill()
        n=int(300*ez((k-.5)/1.8));big(c,f'${n},000',430,150,WHT,ez((k-.4)/.2)*(1-b));tg(c,'BIG-JET REPAINT: UP TO',540,275,56,NVY,WHT,min(k/.2,1-b))
    if b>0:
        c.push_group();c.set_source(lin(0,0,0,1290,(0,*hx('8ee3d6')),(1,*hx('e9fff6'))));c.paint();c.rectangle(0,1130,W,800);col(c,'3a4a5e');c.fill()
        for q in range(7): c.rectangle(-80+((q*200-t*260)%1400),1210,110,14);col(c,SUN);c.fill()
        w=ez((k-3.7)/.8);side(c,540,975,1.3,'e0457b',w,COB);tg(c,'PLAIN WHITE BODY',540,330,76,WHT,NVY,(k-3.1)/.2);tg(c,'NEXT OWNER, NEW TAIL',540,460,60,'e0457b',WHT,(k-3.9)/.2)
        if .02<w<.99: c.save();c.translate(190,975-1.3*180+1.3*136*w);rr(c,-80,-20,160,40,14);col(c,'e0457b');c.fill();c.restore()
        c.pop_group_to_source();c.paint_with_alpha(b)
def s7(c,t):
    k=t-A[7];c.set_source(lin(0,0,W,H,(0,*hx('ffe3a6')),(1,*hx('f5c069'))));c.paint();r=random.Random(2)
    for q in range(160): c.new_path();c.arc(r.uniform(0,W),r.uniform(0,H),r.uniform(2,5),0,7);c.set_source_rgba(*hx('d9994a',.4));c.fill()
    yy=lambda x:260+0*x   # surf at the top edge
    c.new_path();c.move_to(0,0);c.line_to(W,0);c.line_to(W,175);[c.line_to(W-q*30,175+18*math.sin(q*.5+t*2)) for q in range(37)];c.close_path();col(c,WHT);c.fill();c.new_path();c.move_to(0,0);c.line_to(W,0);c.line_to(W,145);[c.line_to(W-q*30,145+18*math.sin(q*.5+t*2+.3)) for q in range(37)];c.close_path();col(c,TEA);c.fill()
    c.save();c.translate(440,850);c.rotate(-.10);rr(c,-326,-390+18,652,800,24);c.set_source_rgba(0,0,0,.15);c.fill();rr(c,-335,-400,670,800,24);c.clip()
    for q in range(10): c.rectangle(-335,-400+80*q,670,80);col(c,'ff7a59' if q%2 else 'fff4e0');c.fill()
    c.restore();topjet(c,440,860,1.42,-.10,sh=(18,26))
    g=ez((k-1.5)/.3)   # sunglasses drop onto the nose
    c.save();c.translate(440-.10*265,860-265-160*(1-g));c.rotate(-.10);c.push_group()
    for s in(-1,1): rr(c,s*46-38,-24,76,52,22);col(c,NVY);c.fill();c.set_line_width(7);c.move_to(s*46-16,10);c.line_to(s*46+8,-12);c.set_source_rgba(1,1,1,.7);c.stroke()
    c.rectangle(-14,-14,28,10);col(c,NVY);c.fill();c.pop_group_to_source();c.paint_with_alpha(g);c.restore()
    z=ez((k-1.7)/.3)
    if z>0:   # sunscreen bottle
        c.save();c.translate(900,930);c.rotate(.12);c.scale(z,z);rr(c,-98,-186,220,420,46);c.set_source_rgba(0,0,0,.16);c.fill();rr(c,-110,-200,220,420,46);col(c,'ff9f1c');c.fill();rr(c,-62,-272,124,86,18);col(c,WHT);c.fill();rr(c,-110,-90,220,200,0.1);col(c,WHT);c.fill();txt(c,'JET',0,-12,74,hx('ff9f1c'));txt(c,'SUNSCREEN',0,58,31,hx(NVY));c.restore()
    sunb(c,945,545,60,t);head(c,'White paint =','JET SUNSCREEN',ez((k-1.5)/.25))
def scene(c,t,i): [s0,s1,s2,s3,s4,s5,s6,s7][i](c,t);c.new_path()
GROUP=list(range(8))
