from kit import *
from scipy.ndimage import gaussian_filter as gf
# ================= FOG LANDING: cinematic mist. Real perspective runway, drifting fog sheets, two glowing beams (teal = left/right, rose = slope).
INK,DP,MID,FOG,PALE,AMB,LOC,GS,GRN='07161c','0f2c35','4d7077','b7c9c9','e6eeec','ffb347','2ff3d0','ff6fa8','5dff9b'
def sheet(sd,lo,hi,tint,w=700,h=520):   # tileable fog
    r=np.random.default_rng(sd);n=sum(a*(lambda q:(q-q.mean())/q.std())(gf(r.normal(size=(h,w)),(s*.55,s),mode='wrap')) for s,a in((70,1),(28,.6),(11,.28)))
    a=np.clip((n-lo)/(hi-lo),0,1);a=a*a*(3-2*a);o=np.zeros((h,w,4),np.uint8);q=hx(tint)
    for i in range(3): o[...,i]=255*a*q[2-i]
    o[...,3]=255*a;return surf(o)
F1=sheet(1,-1.4,2.0,PALE);F2=sheet(2,-.6,2.2,'ffffff');F3=sheet(3,-.5,2.3,'8fb0b4')
def mist(c,s,t,v,al,sc=2.4,y=0,vy=0):
    if al<=0:return
    c.save();c.scale(sc,sc);p=C.SurfacePattern(s);p.set_extend(C.EXTEND_REPEAT);p.set_matrix(C.Matrix(x0=v*t/sc,y0=(y+vy*t)/sc));c.set_source(p);c.paint_with_alpha(min(1,al));c.restore()
def glow(c,x,y,r,col,a):
    if a<=0:return
    q=hx(col)[:3];g=C.RadialGradient(x,y,0,x,y,r)
    for p,k in((0,1),(.12,.75),(.35,.25),(1,0)): g.add_color_stop_rgba(p,*q,a*k)
    c.new_path();c.set_source(g);c.arc(x,y,r,0,7);c.fill()
def poly(c,P):
    c.new_path();c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path()
def tag(c,s,x,y,sz,bg,fg,k): pill(c,s,x,y,sz,bg,fg,ez(k))
def sky2(c,a,b,d): c.set_source(lin(0,0,0,H,(0,*hx(a)),(.55,*hx(b)),(1,*hx(d))));c.paint()
# --- perspective runway: camera X,h (ft) looking down the centreline, Z0 = distance to threshold
def runway(c,cx,hor,f,X,h,Z0,vis=1e9,L=9000,wid=75,ymax=9999):
    P=lambda x,z:(cx+f*(x-X)/z,hor+f*h/z)
    fa=lambda z:math.exp(-max(0,z)/vis*3) if vis<1e8 else 1
    a0=fa(max(Z0,40));n=max(Z0,26)
    if Z0+L>n:
        poly(c,[P(-wid,n),P(wid,n),P(wid,Z0+L),P(-wid,Z0+L)]);c.set_source_rgba(*hx('26363c',.95*a0));c.fill()
        for z in range(0,L,200):
            z0,z1=Z0+700+z,Z0+820+z
            if z0<26 or z0>6000: continue
            poly(c,[P(-2.2,z0),P(2.2,z0),P(2.2,z1),P(-2.2,z1)]);c.set_source_rgba(1,1,1,.85*fa(z0));c.fill()
        for k in range(-5,6):
            if k==0 or Z0+40<26: continue
            x=k*12;poly(c,[P(x-3.6,Z0+40),P(x+3.6,Z0+40),P(x+3.6,Z0+190),P(x-3.6,Z0+190)]);c.set_source_rgba(1,1,1,.85*a0);c.fill()
    def L_(x,z,col,s=1):
        if z<30 or fa(z)<.02 or hor+f*h/z>ymax: return
        q=P(x,z);r=min(46,max(5,f*3.2/z))*s;glow(c,*q,r*3.2,col,.75*fa(z));c.new_path();c.arc(*q,r*.42,0,7);c.set_source_rgba(1,1,1,fa(z));c.fill()
    for z in range(6000,-1,-200): L_(-wid-8,Z0+z,'fff0c8');L_(wid+8,Z0+z,'fff0c8')
    for k in range(-6,7): L_(k*12.5,Z0,GRN,.9)
    for z in range(200,2401,200):
        for k in(-1,0,1): L_(k*9,Z0-z,'ffffff',.9)
    for k in range(-5,6): L_(k*16,Z0-1000,'ffffff',.9)
def rear(c,x,y,s,r=0):   # airliner seen from behind, gear down
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s)
    for m in(-1,1):
        poly(c,[(m*30,14),(m*330,-34),(m*352,-66),(m*346,-30),(m*330,-20),(m*30,42)]);c.set_source(lin(0,-60,0,44,(0,*hx('dfe9ea')),(1,*hx('7f989d'))));c.fill()
        poly(c,[(m*26,-22),(m*128,-38),(m*128,-30),(m*26,-4)]);c.set_source_rgba(*hx('a9bdc0'));c.fill()
        c.new_path();c.arc(m*126,34,27,0,7);c.set_source_rgba(*hx('c6d4d6'));c.fill();c.arc(m*126,34,18,0,7);c.set_source_rgba(*hx('1a2c33'));c.fill();c.arc(m*126,34,8,0,7);c.set_source_rgba(*hx('6d5a46'));c.fill()
        c.set_line_width(8);c.move_to(m*48,36);c.line_to(m*48,84);c.set_source_rgba(*hx('40565c'));c.stroke()
        for q in(-10,10): rr(c,m*48+q-7,74,14,32,5);c.set_source_rgba(*hx('10191d'));c.fill()
        glow(c,m*350,-64,34,'ff4d4d' if m<0 else '4dff88',.9)
    c.new_path();c.arc(0,0,48,0,7);g=C.RadialGradient(-14,-18,4,0,0,52);g.add_color_stop_rgba(0,*hx('ffffff'));g.add_color_stop_rgba(1,*hx('93a9ad'));c.set_source(g);c.fill()
    poly(c,[(-7,-34),(-4,-168),(4,-168),(7,-34)]);c.set_source_rgba(*hx('f08a3c'));c.fill();c.new_path();c.arc(0,4,11,0,7);c.set_source_rgba(*hx('52686e'));c.fill();glow(c,0,4,26,'ffffff',.8);c.restore()
def side(c,x,y,s,r=0,gear=1,lamp=1,pv=(0,0)):   # airliner from the side, nose right
    c.save();c.translate(x+pv[0]*s,y+pv[1]*s);c.rotate(r);c.translate(-pv[0]*s,-pv[1]*s);c.scale(s,s)
    if lamp:
        g=C.LinearGradient(200,0,900,0);g.add_color_stop_rgba(0,1,.97,.85,.55*lamp);g.add_color_stop_rgba(1,1,.97,.85,0);poly(c,[(215,20),(900,-50),(900,190)]);c.set_source(g);c.fill()
    poly(c,[(-250,-26),(-318,-142),(-276,-142),(-172,-36)]);c.set_source_rgba(*hx('f08a3c'));c.fill()
    if gear:
        for gx,l in((-34,98),(196,92)):
            c.set_line_width(8);c.set_source_rgba(*hx('40565c'));c.move_to(gx,20);c.line_to(gx,l);c.stroke()
            for q in((-13,13) if gx<0 else (0,)): c.new_path();c.arc(gx+q*.5,l,15 if gx<0 else 12,0,7);c.set_source_rgba(*hx('10191d'));c.fill()
    c.new_path();c.move_to(-290,-20);c.curve_to(-240,-38,-200,-38,-170,-38);c.line_to(200,-38);c.curve_to(250,-38,284,-14,290,4);c.curve_to(284,26,240,36,190,36);c.line_to(-150,36);c.curve_to(-210,34,-260,4,-290,-20);c.close_path()
    c.set_source(lin(0,-38,0,36,(0,*hx('ffffff')),(.55,*hx('dbe6e7')),(1,*hx('87a0a5'))));c.fill()
    for q in range(18): rr(c,-170+q*20,-16,9,13,4);c.set_source_rgba(*hx('ffd98a'));c.fill()
    poly(c,[(232,-28),(258,-20),(272,-6),(240,-8)]);c.set_source_rgba(*hx(INK));c.fill()
    poly(c,[(-226,-20),(-312,-8),(-314,0),(-204,-2)]);c.set_source_rgba(*hx('a9bdc0'));c.fill()
    rr(c,10,36,92,38,16);c.set_source(lin(0,36,0,74,(0,*hx('e6eeec')),(1,*hx('70898e'))));c.fill()
    poly(c,[(64,12),(-92,74),(-122,76),(-118,66),(-44,12)]);c.set_source(lin(0,10,0,76,(0,*hx('c4d2d4')),(1,*hx('7f989d'))));c.fill()
    poly(c,[(-92,74),(-122,76),(-142,92),(-132,94),(-98,82)]);c.set_source_rgba(*hx('a9bdc0'));c.fill();c.restore()
def beam(c,x,y,ang,w,L,col,a,t,pulses=1):   # glowing wedge from (x,y)
    if a<=0:return
    c.save();c.translate(x,y);c.rotate(ang);q=hx(col)[:3]
    for k,al in((1,.16),(.6,.2),(.25,.38)):
        g=C.LinearGradient(0,0,L,0);g.add_color_stop_rgba(0,*q,al*a);g.add_color_stop_rgba(1,*q,al*a*.25);poly(c,[(0,-3),(L,-w*k),(L,w*k),(0,3)]);c.set_source(g);c.fill()
    for j in range(7*pulses):
        u=((t*.35+j/7)%1);d=u*L;c.new_path();c.set_line_width(5);c.move_to(d,-w*u);c.curve_to(d+w*u*.3,-w*u*.4,d+w*u*.3,w*u*.4,d,w*u);c.set_source_rgba(*q,.75*a*(1-u)*min(1,u*6));c.stroke()
    c.restore()
def cockpit(c,t,g=1):   # dark flight deck around a bright windshield
    def post(P): poly(c,P);c.set_source_rgba(*hx(INK));c.fill()
    post([(0,0),(W,0),(W,190),(0,190)]);post([(500,150),(580,150),(566,1010),(514,1010)]);post([(0,150),(60,150),(0,620)]);post([(W,150),(1020,150),(W,620)])
    c.new_path();c.move_to(0,960);c.curve_to(200,905,880,905,W,960);c.line_to(W,H);c.line_to(0,H);c.close_path();c.set_source(lin(0,920,0,1300,(0,*hx('132a32')),(1,*hx(INK))));c.fill()
    for x in(70,560):   # two attitude displays
        rr(c,x,1000,450,262,24);c.set_source_rgba(*hx('02090c'));c.fill();c.save();rr(c,x+14,1014,422,234,16);c.clip();b=1131+5*math.sin(t*1.2)
        c.rectangle(x,1000,450,b-1000);c.set_source_rgba(*hx('2a7fc0'));c.fill();c.rectangle(x,b,450,300);c.set_source_rgba(*hx('7c5430'));c.fill();c.rectangle(x,b-2,450,4);c.set_source_rgba(1,1,1,1);c.fill()
        for q in(-60,-30,30,60): c.rectangle(x+195,b+q,60,4);c.set_source_rgba(1,1,1,.8);c.fill()
        for q in(x+130,x+258): c.rectangle(q,1127,62,10);c.set_source_rgba(*hx(AMB));c.fill()
        c.restore();glow(c,x+225,1131,360,'5ab0d8',.13*g)
    for x in(215,865):   # pilots from behind
        c.new_path();c.move_to(x-190,1330+70);c.curve_to(x-180,1250,x-70,1235,x,1235);c.curve_to(x+70,1235,x+180,1250,x+190,1400);c.line_to(x+190,H);c.line_to(x-190,H);c.close_path();c.set_source_rgba(*hx('040c10'));c.fill()
        c.new_path();c.arc(x,1150,82,0,7);c.fill();c.set_line_width(18);c.arc(x,1150,88,math.pi*1.05,math.pi*1.95);c.set_source_rgba(*hx('2b444c'));c.stroke()
        for m in(-1,1): rr(c,x+m*84-20,1122,40,62,16);c.set_source_rgba(*hx('2b444c'));c.fill()
def s0(c,t):
    sky2(c,'9fb6b8','d3dfdd','a9bfc0')
    c.save();c.rectangle(0,0,W,1000);c.clip()
    g=ez((t-2.9)/.6)*(1-ez((t-4.3)/.5))*.85   # a ghost of the runway, gone again
    if g>0: c.push_group();runway(c,800,640,900,0,190,1500-120*(t-2.9),vis=9000);c.pop_group_to_source();c.paint_with_alpha(g)
    z=1+.05*t;c.translate(540,620);c.scale(z,z);c.translate(-540,-620)
    mist(c,F3,t,-50,.55,2.2,0,40);mist(c,F1,t,70,.75,2.6,300,90);mist(c,F2,t,-120,.6,3.2,500,150);c.restore()
    cockpit(c,t)
    k=ez((t-2.9)/.3)*(1-ez((t-4.6)/.3));
    if k>0:
        for x,y,s in((285,690,150),(790,690,150)): txt(c,'?',x,y+10*math.sin(t*3+x),s,hx('1d3a43',.75*k))
    c.save();c.translate(0,20);head(c,'Nothing but FOG.',"Where's the runway?",1);c.restore()
def groundfog(c,y,t,a=1):
    c.save();c.push_group();mist(c,F1,t,40,.95,2.2,0);mist(c,F2,t,-60,.7,3,200);c.pop_group_to_source();c.mask(lin(0,y-190,0,y+110,(0,0,0,0,0),(.5,0,0,0,.75*a),(1,0,0,0,a)));c.restore()
def s1(c,t):
    k=t-A[1];sky2(c,'0b2530','2b5661','9db8ba')
    r=random.Random(4)
    for q in range(40): c.new_path();c.arc(r.uniform(0,W),r.uniform(0,620),r.uniform(1,3),0,7);c.set_source_rgba(1,1,1,.5);c.fill()
    c.rectangle(0,1200,W,800);c.set_source_rgba(*hx('7d9899'));c.fill();poly(c,[(560,1200),(1080,1200),(1080,1232),(500,1232)]);c.set_source_rgba(*hx('3a4a4e'));c.fill()
    for q in range(9): c.rectangle(590+q*56,1213,30,6);c.set_source_rgba(1,1,1,.8);c.fill()
    b=ez((k-.9)/.5);an=math.atan2(600-1190,290-900)
    beam(c,985,1190,an-.035+.02,95,1150,LOC,ez((k-.9)/.5),t);beam(c,820,1190,an+.03,60,960,GS,ez((k-1.35)/.5),t)
    groundfog(c,1060,t,.9)
    for x,col,kk in((985,LOC,.9),(820,GS,1.35)):   # antennas, kept above the mist so they read
        c.set_source_rgba(*hx('e6eeec'));c.set_line_width(8);c.move_to(x,1215);c.line_to(x,1130);c.stroke()
        for q in range(3): c.rectangle(x-26,1134+q*20,52,8);c.fill()
        glow(c,x,1150,80,col,.9*ez((k-kk)/.3))
    u=ez(k/4.5);side(c,250+60*u,560+50*u,.72,.10)
    tag(c,'2 RADIO BEAMS',540,330,84,LOC,INK,(k-1.0)/.2);txt(c,'invisible in real life',540,425,46,(1,1,1,ez((k-1.5)/.2)))
def s2(c,t):
    k=t-A[2];m=ez((k-2.25)/.35)
    if m<1:
        sky2(c,'12333e','6f9297','a8bdbd');c.rectangle(0,700,W,1300);c.set_source(lin(0,700,0,1300,(0,*hx('86a3a5')),(1,*hx('2f4d50'))));c.fill()
        runway(c,540,700,900,0,480,1900,vis=12000,ymax=1280)
        c.push_group()   # localizer corridor down the centreline
        for w,al in((150,.14),(80,.2),(26,.5)):
            Q=lambda x,z:(540+900*x/z,700+900*480/z);poly(c,[Q(-w*.5,1900),Q(w*.5,1900),Q(w*1.3,740),Q(-w*1.3,740)]);c.set_source_rgba(*hx(LOC,al));c.fill()
        c.pop_group_to_source();c.paint_with_alpha(1)
        mist(c,F1,t,50,.38,2.6,100)
        off=-230*math.exp(-max(0,k-.2)*1.9)*math.cos(max(0,k-.2)*3.2);rear(c,540+off,1035,.85,-.0011*off)
        ok=ez((k-1.5)/.25)
        for s in(-1,1): arr(c,540+s*470,870,-s*120,0,LOC,.5+.5*math.sin(t*5)**2,20)
        tag(c,'BEAM 1: LEFT / RIGHT',540,330,74,LOC,INK,k/.2);tag(c,'LINED UP',540,1235,64,'ffffff',INK,(k-1.5)/.2)
    if m>0:
        c.push_group();sky2(c,'2a1f35','7d5f78','cdb7bd');c.rectangle(0,1180,W,800);c.set_source_rgba(*hx('3b3a45'));c.fill();c.rectangle(660,1180,420,16);c.set_source_rgba(*hx('8d8a96'));c.fill()
        x0,y0=800,1180;an=math.pi+.44;beam(c,x0,y0,an,60,1100,GS,1,t);mist(c,F1,t,40,.28,2.6,100)
        u=ez((k-2.3)/2.6);d=800-330*u;side(c,x0-math.cos(.44)*d+20,y0-math.sin(.44)*d-20,.66,.13)
        c.set_line_width(5);c.set_dash([16,14]);c.move_to(x0,y0-3);c.line_to(120,y0-3);c.set_source_rgba(1,1,1,.8);c.stroke();c.set_dash([])
        c.new_path();c.arc(x0,y0,330,math.pi,an);c.set_line_width(9);c.set_source_rgba(*hx('ffffff'));c.stroke()
        tag(c,'BEAM 2: THE WAY DOWN',540,330,74,GS,INK,(k-2.5)/.2);tag(c,'ABOUT 3°',270,1120,64,'ffffff',INK,(k-3.1)/.2);txt(c,'drawn steeper than real',540,1262,40,(1,1,1,ez((k-3.1)/.2)))
        c.pop_group_to_source();c.paint_with_alpha(m)
def s3(c,t):
    k=t-A[3];sky2(c,'34555d','86a3a6','c3d1cf');c.rectangle(0,1215,W,800);c.set_source_rgba(*hx('a5b8b7'));c.fill();c.rectangle(620,1215,460,18);c.set_source_rgba(*hx('20302f'));c.fill()
    for q in range(8): glow(c,650+q*58,1208,34,'fff0c8',.35)
    groundfog(c,960,t,1);groundfog(c,1120,t,1)
    yd=905;c.set_line_width(7);c.set_dash([30,20]);c.move_to(0,yd);c.line_to(W,yd);c.set_source_rgba(*hx('b3261e'));c.stroke();c.set_dash([])
    def P(k):
        u=cl(k/2.5)
        if k<2.5: return 150+330*u,540+290*u,.14
        v=k-2.5;e=ez(v/1.0);return 480+190*v+20*v*v,830+45*math.sin(min(1,v/.7)*math.pi)*.5-150*max(0,v-.25)**1.5,.14-.50*e
    n=[P(k-j*.05) for j in range(40) if k-j*.05>0]
    for j,(x,y,_) in enumerate(n[3:]): c.new_path();c.arc(x-150,y+6,6,0,7);c.set_source_rgba(1,1,1,.7*(1-j/38));c.fill()
    x,y,r=P(k);side(c,x,y,.66,r,1)
    tag(c,'DECISION HEIGHT',300,985,54,'b3261e','ffffff',(k-.5)/.2);txt(c,'often a few hundred feet up',330,1062,42,hx(INK,ez((k-.7)/.2)))
    if k<2.9: tag(c,'SEE THE LIGHTS?',540,330,84,'ffffff',INK,(k-.8)/.2)
    else: tag(c,'NO? CLIMB AWAY',540,330,84,AMB,INK,(k-2.9)/.2)
def chk(c,x,y,s,a):
    c.set_line_width(s*.24);c.set_line_cap(1);c.set_line_join(1);c.move_to(x-s*.4,y);c.line_to(x-s*.08,y+s*.34);c.line_to(x+s*.48,y-s*.4);c.set_source_rgba(*hx(GRN,a));c.stroke()
def s4(c,t):
    k=t-A[4];c.set_source(lin(0,0,0,H,(0,*hx('10242b')),(1,*hx('050e12'))));c.paint()
    c.save();rr(c,60,440,960,330,40);c.clip();sky2(c,'a9bfc0','d3dfdd','a9bfc0');c.translate(0,300);mist(c,F1,t,90,.8,2,0,60);mist(c,F2,t,-130,.7,2.6,0,90);c.restore()
    poly(c,[(520,440),(560,440),(556,770),(524,770)]);c.set_source_rgba(*hx('0a181d'));c.fill()
    rr(c,40,800,1000,450,40);c.set_source(lin(0,800,0,1250,(0,*hx('2f4a52')),(1,*hx('1b3038'))));c.fill()
    for x,y in((70,830),(1010,830),(70,1220),(1010,1220)): c.new_path();c.arc(x,y,11,0,7);c.set_source_rgba(*hx('7f989d'));c.fill()
    for q,(s,tt) in enumerate((('JET',1.55),('CREW',2.1),('AIRPORT',2.6))):
        x=(205,500,825)[q];w=(240,270,310)[q];a=ez((k-tt)/.2);rr(c,x-w/2,845,w,110,18);c.set_source_rgba(*hx('071216'));c.fill();txt(c,s,x-30,920,50,hx('ffffff',.45+.55*a));chk(c,x+w/2-45,900,46,a)
    on_=ez((k-3.3)/.2)
    for q,x in enumerate((230,540)):
        rr(c,x-120,1000,240,200,26);c.set_source_rgba(*hx('0a181d'));c.fill();rr(c,x-106,1014,212,172,20);c.set_source(lin(0,1014,0,1186,(0,*hx('5b757c')),(1,*hx('39525a'))));c.fill()
        o=ez((k-3.1-q*.25)/.15);txt(c,f'AP {q+1}',x,1120,66,(1,1,1,1));rr(c,x-60,1142,120,18,8);c.set_source_rgba(*hx('12262c'));c.fill()
        if o>0: rr(c,x-60,1142,120,18,8);c.set_source_rgba(*hx(GRN,o));c.fill();glow(c,x,1150,120,GRN,.5*o)
    rr(c,690,1000,310,200,26);c.set_source_rgba(*hx('02090c'));c.fill();txt(c,'AUTOLAND',845,1085,50,hx(GRN,.25+.75*on_));txt(c,'READY' if on_>.5 else '- - -',845,1160,56,hx(GRN if on_>.5 else '4d7077'))
    tag(c,'AUTOPILOT CAN LAND',540,330,76,GRN,INK,(k-3.2)/.2)
    if k<3.2: tag(c,'IN THICK FOG',540,330,84,'ffffff',INK,min(k/.2,(3.2-k)/.15))
def top(c,x,y,s):   # from above, nose up; 123 units long, nose at 0
    c.save();c.translate(x,y);c.scale(s,s)
    for m in(-1,1):
        poly(c,[(m*5,42),(m*57,74),(m*58,80),(m*5,66)]);c.set_source_rgba(*hx('dfe9ea' if m<0 else 'b9cacc'));c.fill();poly(c,[(m*3,106),(m*20,116),(m*20,121),(m*3,118)]);c.fill();rr(c,m*19-4,38,8,17,3);c.set_source_rgba(*hx('7f989d'));c.fill()
    c.new_path();c.move_to(0,0);c.curve_to(5,2,6.5,10,6.5,18);c.line_to(6.5,92);c.curve_to(6,108,3,120,0,123);c.curve_to(-3,120,-6,108,-6.5,92);c.line_to(-6.5,18);c.curve_to(-6.5,10,-5,2,0,0);c.close_path();c.set_source_rgba(*hx('ffffff'));c.fill()
    poly(c,[(-1.2,98),(1.2,98),(1.4,122),(-1.4,122)]);c.set_source_rgba(*hx('f08a3c'));c.fill();poly(c,[(-4,8),(4,8),(4.6,12),(-4.6,12)]);c.set_source_rgba(*hx(INK));c.fill();c.restore()
def s5(c,t):
    k=t-A[5];s=590/300;y1=1050;y0=y1-590;c.set_source_rgba(*hx('4f6f5d'));c.paint()
    cx=290;w=150*s;c.rectangle(cx-w/2,0,w,H);c.set_source_rgba(*hx('2b3a3f'));c.fill()
    for q in range(-2,14): c.rectangle(cx-5,(q*200*s*.5+t*120)%2300-200,10,120*s*.5);c.set_source_rgba(1,1,1,.8);c.fill()
    for q in range(12):
        y=(q*200+t*120)%2400-200
        for m in(-1,1): glow(c,cx+m*(w/2+12),y,44,'fff0c8',.9)
    f=ez((k-2.55)/.4)   # football field at the same scale
    fx0=790-160*s/2;fw=160*s
    top(c,cx,y1,s*.98)
    def wall(a,b):
        c.save();c.rectangle(a,0,b-a,H);c.clip();c.push_group();c.set_source_rgba(*hx(FOG));c.paint();mist(c,F1,t,40,.8,2.2,0,120);mist(c,F2,t,-60,.7,3,0,120);c.pop_group_to_source();c.mask(lin(0,y0-50,0,y0+110,(0,0,0,0,1),(1,0,0,0,0)));c.restore()
    wall(0,W)
    c.save();c.push_group();c.rectangle(fx0-14,y0-14,fw+28,618);c.set_source_rgba(1,1,1,1);c.fill()
    for q in range(10): c.rectangle(fx0,y0+q*59,fw,59);c.set_source_rgba(*hx('2f9e4f' if q%2 else '38b25b'));c.fill()
    for q in range(1,10): c.rectangle(fx0,y0+q*59-2,fw,4);c.set_source_rgba(1,1,1,.9);c.fill();n=min(q,10-q)*10;txt(c,str(n),fx0+50,y0+q*59+14,38,(1,1,1,1));txt(c,str(n),fx0+fw-50,y0+q*59+14,38,(1,1,1,1))
    c.pop_group_to_source();c.paint_with_alpha(f);c.restore()
    a=ez((k-.9)/.3);c.set_source_rgba(*hx(AMB,a));c.set_line_width(12);x=505
    c.move_to(x,y1);c.line_to(x,y1-(y1-y0)*a);c.stroke();[(c.move_to(x-34,y),c.line_to(x+34,y),c.stroke()) for y in(y1,y1-(y1-y0)*a)]
    big(c,'300 FEET',330,130,AMB,ez((k-1.1)/.2),None);txt(c,'of visibility, on some jets and runways',540,410,42,hx(INK,ez((k-1.3)/.2)))
    tag(c,'= 1 FOOTBALL FIELD',790,1145,44,'ffffff',INK,(k-2.9)/.2)
def s6(c,t):
    k=t-A[6];sky2(c,'3c3350','b98d8f','f0cdb0');mist(c,F1,t,120,.45,2.6,0)
    gy=1215;c.rectangle(0,gy,W,800);c.set_source(lin(0,gy,0,H,(0,*hx('4b4a55')),(1,*hx('23232c'))));c.fill();c.rectangle(0,gy,W,8);c.set_source_rgba(*hx('e6eeec'));c.fill()
    for q in range(6): c.rectangle((q*260-t*520)%1560-240,gy+40,130,14);c.set_source_rgba(1,1,1,.7);c.fill()
    for q in range(5): glow(c,(q*330-t*520)%1650-200,gy-6,50,'fff0c8',.9)
    TD=4.25;ft=max(0,100*(1-cl(k/TD))**1.25) if k<TD else 0
    fl=ez((k-2.5)/1.2)*(1-.35*ez((k-TD)/.6));r=.03-.13*fl;s=1.28;hgt=ft*3.1
    X,Y=500,gy-113*s-hgt;side(c,X,Y,s,r,1,.7,(-34,98))
    wa=1-ez((k-3.9)/.4)
    if wa>0:   # waves go down, bounce, come back up
        xb=X+70;yb=Y+80*s*.9;gap=gy-yb
        if gap>30:
            for j in range(4):
                v=(t*.9+j/4)%1;down=v<.5;u=v*2 if down else 2-v*2;yy=yb+gap*u;wd=30+52*(u if down else 1-u+.35);c.new_path();c.set_line_width(9);c.set_line_cap(1);d=1 if down else -1
                c.move_to(xb-wd,yy-14*d);c.curve_to(xb-wd*.4,yy+14*d,xb+wd*.4,yy+14*d,xb+wd,yy-14*d);c.set_source_rgba(*hx(LOC if down else '0b2530',wa));c.stroke()
    if k>TD:
        for j in range(9): v=k-TD;rad=(18+j*7)*min(1,v*3+.2);c.new_path();c.arc(X-60-j*36-v*220,gy-14-j*2-v*30,rad,0,7);c.set_source_rgba(1,1,1,.5*max(0,1-v/1.0));c.fill()
    big(c,f'{int(round(ft))} FT',340,150,'ffffff',1,None)
    if k<2.5: tag(c,'RADIO HEIGHT',540,455,58,LOC,INK,min(1,(k-.3)/.2))
    elif k<TD: tag(c,'NOSE UP',540,455,64,AMB,INK,(k-2.6)/.2)
    else: tag(c,'TOUCHDOWN',540,455,64,GRN,INK,(k-TD)/.15)
def mini(c,x,y,s,col,a):
    c.save();c.translate(x,y);c.scale(s,s);c.set_source_rgba(*hx(col,a));c.new_path()
    for P in([(0,-34),(5,-26),(5,-8),(34,10),(34,16),(5,8),(4,24),(13,31),(13,35),(0,32),(-13,35),(-13,31),(-4,24),(-5,8),(-34,16),(-34,10),(-5,-8),(-5,-26)],): c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path()
    c.fill();c.restore()
def s7(c,t):
    k=t-A[7];sky2(c,'1b4a63','e8a06a','ffe0b0');glow(c,540,1330,900,'fff0c8',.7);mist(c,F2,t,60,.35*(1-ez(k/2.5))+.12,2.8,0)
    au=63
    for q in range(100):
        i,j=q%10,q//10;x=540+(i-4.5)*88;y=505+j*76;a=ez((k-.1-q*.008)/.2);m=ez((k-.7)/.3) if q==au else 0
        z=1+.0*m;mini(c,x,y,.98*z,'12303a' if q!=au else LOC,a)
        if q==au and m>0: glow(c,x,y,85,LOC,.55*m);mini(c,x,y,1.25,'ffffff',m);c.new_path();c.arc(x,y,54+5*math.sin(t*5),0,7);c.set_line_width(8);c.set_source_rgba(*hx('0b2530',m));c.stroke()
    h=ez((k-1.6)/.3)
    if h<1: tag(c,'AUTOLAND IS RARE',540,330,80,LOC,INK,min((k-.5)/.2,(1.7-k)/.15))
    if h>0: big(c,'AROUND 99%',320,118,'ffffff',h,None);tag(c,'FLOWN BY HAND',540,420,62,'ffffff',INK,h)
def scene(c,t,i): [s0,s1,s2,s3,s4,s5,s6,s7][i](c,t);c.new_path()
GROUP=list(range(8))
