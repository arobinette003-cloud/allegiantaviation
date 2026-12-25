from kit import *
# ================= RUNWAY NUMBERS: one perspective camera, top-down charts, a compass that drifts
INK,PAP,GRN,SIG='1d2433','f7f3e8','3f7d4e','e8442e'
ASP='3a3f4a'
def face(): return ('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD)
def fillr(c,x,y,w,h,col,a=1): c.rectangle(x,y,w,h);c.set_source_rgba(*hx(col,a));c.fill()
def poly(c,P,col,a=1):
    c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path();c.set_source_rgba(*hx(col,a));c.fill()
# --- perspective ground: X across, Z along the runway, camera at height h
class Cam:
    def __init__(s,cz,h,hor,f=1050,cx=0): s.cz,s.h,s.hor,s.f,s.cx=cz,h,hor,f,cx
    def p(s,X,Z,Y=0):
        d=max(.6,Z-s.cz);return 540+s.f*(X-s.cx)/d,s.hor+s.f*(s.h-Y)/d
    def quad(s,c,x0,x1,z0,z1,col,a=1):
        z0=max(z0,s.cz+1.2)
        if z1>z0: poly(c,(s.p(x0,z0),s.p(x1,z0),s.p(x1,z1),s.p(x0,z1)),col,a)
def gtext(c,cam,s,X,Z,h,col,a=1,sx=1):   # text painted on the ground, bottom edge at Z
    t=C.Context(C.ImageSurface(C.FORMAT_A8,8,8));t.select_font_face(*face());t.set_font_size(100);t.set_tolerance(.4);w=t.text_extents(s)[4];t.move_to(0,0);t.text_path(s)
    k=h/72;start=last=None
    def seg(p,q):
        n=max(1,int(math.hypot(q[0]-p[0],q[1]-p[1])/8))
        for m in range(1,n+1): u=m/n;c.line_to(*cam.p(X+((p[0]+(q[0]-p[0])*u)-w/2)*k*sx,Z-(p[1]+(q[1]-p[1])*u)*k))
    for ty,pt in t.copy_path_flat():
        if ty==0: c.move_to(*cam.p(X+(pt[0]-w/2)*k*sx,Z-pt[1]*k));start=last=pt
        elif ty==1: seg(last,pt);last=pt
        else: seg(last,start);c.close_path();last=start
    c.set_source_rgba(*hx(col,a));c.fill()
def strip(c,cam,num,white='ffffff',asp=ASP,edge='ffffff',let=None,numcol=None,num_a=1):
    cam.quad(c,-26,26,-40,3000,asp)
    for x in(-24,23): cam.quad(c,x,x+1,-10,3000,edge)
    for q in range(8):                                    # threshold bars
        x=-20+q*5.1+(1.4 if q>3 else 0);cam.quad(c,x,x+2.9,2,30,white,.42)
    gtext(c,cam,num,0,42,58,numcol or white,num_a,.46)
    if let: gtext(c,cam,let,0,35,24,white,1,.62)
    for q in range(30): z=118+q*50;cam.quad(c,-.8,.8,z,z+30,white)
    for z in(160,): 
        for s in(-1,1): cam.quad(c,s*10-3,s*10+3,z,z+42,white)
def dusk(c,hor):
    c.set_source(lin(0,0,0,hor,(0,*hx('3b2a63')),(.45,*hx('c2517a')),(.8,*hx('ff9a5a')),(1,*hx('ffd98a'))));c.rectangle(0,0,W,hor+4);c.fill()
def topplane(c,x,y,rot,s,col='f6f9fc',sh=(10,16)):
    for ox,oy,al in((*sh,.28),(0,0,1)):
        c.save();c.translate(x+ox,y+oy);c.rotate(rot);c.scale(s,s);c.set_source_rgba(*((0,0,0,al) if al<1 else hx(col)))
        c.move_to(0,-112);c.curve_to(12,-106,15,-92,15,-72);c.line_to(15,-36);c.line_to(120,30);c.line_to(120,52);c.line_to(15,18);c.line_to(11,80);c.line_to(46,112);c.line_to(46,126);c.line_to(0,112)
        c.line_to(-46,126);c.line_to(-46,112);c.line_to(-11,80);c.line_to(-15,18);c.line_to(-120,52);c.line_to(-120,30);c.line_to(-15,-36);c.line_to(-15,-72);c.curve_to(-15,-92,-12,-106,0,-112);c.close_path();c.fill()
        for e in(-52,52): rr(c,e-8,-22,16,34,6);c.fill()
        if al==1: c.move_to(-9,-94);c.line_to(9,-94);c.line_to(7,-84);c.line_to(-7,-84);c.close_path();c.set_source_rgba(*hx('24344f'));c.fill()
        c.restore()
def grass(c,a,b,rot=0):
    c.set_source_rgba(*hx(a));c.paint();c.save();c.translate(540,800);c.rotate(rot);c.set_source_rgba(*hx(b))
    for q in range(-12,12,2): c.rectangle(-1600,q*110,3200,110)
    c.fill();c.restore()
def tr(c,s,x,y,sz,col,rot,a=1):    # centred, rotated text
    c.save();c.translate(x,y);c.rotate(rot);txt(c,s,0,sz*.36,sz,hx(col,a));c.restore()
def runway2d(c,x,y,rot,L,wd,na,nb,sz,la=None):    # na is read by a pilot starting at the bottom end (rot 0), nb at the top end
    c.save();c.translate(x,y);c.rotate(rot);fillr(c,-wd/2-6,-L/2-6,wd+12,L+12,'d9dccf');fillr(c,-wd/2,-L/2,wd,L,ASP)
    for sg in(1,-1):
        c.save();c.rotate(0 if sg==1 else math.pi)
        for q in range(6): fillr(c,-wd*.4+q*wd*.143,L/2-wd*.42,wd*.085,wd*.34,'ffffff')
        c.restore()
    off=L/2-wd*.42-sz*.62
    tr(c,na,0,off,sz,'ffffff',0)
    if la: tr(c,la,0,off,sz,'ffffff',0)
    if nb: tr(c,nb,0,-off,sz,'ffffff',math.pi)
    n=max(1,int((L-2*(wd*.42+sz*1.5))/60))
    for q in range(n): fillr(c,-3,-(n*60-26)/2+q*60,6,34,'ffffff')
    c.restore()
def rose(c,x,y,R,ink=INK,pap=PAP,a=1,need=None):
    c.push_group();c.arc(x,y,R,0,7);c.set_source_rgba(*hx(pap));c.fill_preserve();c.set_line_width(R*.05);c.set_source_rgba(*hx(ink));c.stroke()
    for q in range(36):
        an=q*math.pi/18;l=.16 if q%9==0 else .09;c.move_to(x+R*.93*math.sin(an),y-R*.93*math.cos(an));c.line_to(x+R*(.93-l)*math.sin(an),y-R*(.93-l)*math.cos(an));c.set_line_width(R*.022);c.stroke()
    for s,an in(('N',0),('E',1),('S',2),('W',3)): an*=math.pi/2;txt(c,s,x+R*.62*math.sin(an),y-R*.62*math.cos(an)+R*.09,R*.25,hx(SIG if s=='N' else ink))
    c.pop_group_to_source();c.paint_with_alpha(a)
def needle(c,x,y,R,an,a=1):
    c.save();c.translate(x,y);c.rotate(an);poly(c,((0,-R),(R*.13,0),(-R*.13,0)),SIG,a);poly(c,((0,R),(R*.13,0),(-R*.13,0)),'8a94a6',a);c.arc(0,0,R*.08,0,7);c.set_source_rgba(*hx(INK,a));c.fill();c.restore()
def approach(c,t,i):
    hor=640;dusk(c,hor);sx=540+0
    g=C.RadialGradient(sx,hor-20,20,sx,hor-20,520);g.add_color_stop_rgba(0,1,.97,.8,1);g.add_color_stop_rgba(.14,1,.93,.65,.95);g.add_color_stop_rgba(.2,1,.8,.5,.45);g.add_color_stop_rgba(1,1,.6,.4,0);c.set_source(g);c.rectangle(0,0,W,hor);c.fill()
    r=random.Random(8)
    for col,h,sd in(('8d4a6e',70,1),('5f3a5c',42,2)):
        c.move_to(0,hor+2);r.seed(sd)
        for q in range(13): c.line_to(q*90,hor-h*r.uniform(.25,1))
        c.line_to(W,hor+2);c.close_path();c.set_source_rgba(*hx(col));c.fill()
    c.set_source(lin(0,hor,0,1500,(0,*hx('c98a55')),(.25,*hx('8c6a48')),(1,*hx('4d4334'))));c.rectangle(0,hor,W,H);c.fill()
    u=cl(t/S[2]);cam=Cam(-46+14*(1-(1-u)**2),41,hor,1050)
    for q in range(26): z=-40+q*46;cam.quad(c,-900,900,z,z+20,'3b2f28',.13)
    strip(c,cam,'27',white='fff6e6',asp='38353f')
    for q in range(40):
        for s in(-29,29):
            x,y=cam.p(s,-20+q*28)
            if 0<x<W and y<H: c.arc(x,y,max(2.2,190/(-20+q*28-cam.cz+30)),0,7);c.set_source_rgba(1,.92,.6,.95);c.fill()
    k=1-ez((t-A[1]+.15)/.25);head(c,'Why does it','say 27?',k)
    t1=t-A[1]
    if t1>-.2:
        # heading tape
        a=ez((t1+.1)/.3);v=230+40*ez((t1-.5)/2.4);c.save();rr(c,90,215,900,150,28);c.set_source_rgba(*hx(INK,.93*a));c.fill_preserve();c.clip()
        for q in range(180,331,5):
            x=540+(q-v)*13
            c.rectangle(x-2.5,215,5,34 if q%10==0 else 18);c.set_source_rgba(1,1,1,.9*a);c.fill()
            if q%30==0: txt(c,{180:'S',210:'210',240:'240',270:'W',300:'300',330:'330'}[q],x,320,58 if q in(180,270) else 44,hx(OR if q==270 else 'ffffff',a))
        c.restore();poly(c,((540,352),(512,392),(568,392)),SIG,a)
        k2=ez((t1-3.0)/.25);d=ez((t1-5.75)/.6)
        if k2>0:
            c.select_font_face(*face());c.set_font_size(190);w2=c.text_extents('27')[4];w0=c.text_extents('0')[4];wd=c.text_extents('°')[4]
            x0=540-(w2+w0+wd)/2*(1-d)-w2/2*d;y=555
            for s,x,dy,al,ro in(('27',x0,0,1,0),('0',x0+w2,620*d*d,1-d,d*1.4),('°',x0+w2+w0,0,1-ez(d*3),0)):
                if al<=0: continue
                c.save();c.translate(x,y+dy);c.rotate(ro);c.select_font_face(*face());c.set_font_size(190);c.move_to(0,0);c.text_path(s);c.set_line_join(1);c.set_line_width(24);c.set_source_rgba(.05,.05,.12,.9*k2*al);c.stroke_preserve();c.set_source_rgba(*hx('ffffff' if s=='27' else OR,k2*al));c.fill();c.restore()
def otherend(c,t):
    k=t-S[2];grass(c,'8fbf6a','87b762');fillr(c,-10,960,W+20,60,'b9b6a6')
    runway2d(c,540,800,math.pi/2,960,170,'9','27',104)
    u=ez(k/2.2);x=-140+u*360;topplane(c,-150+720*ez(k/4.2),800,math.pi/2,1.0)
    if k>2.0: pass
    rose(c,540,390,150);needle(c,540,390,80,math.pi/2*ez((k-.9)/.9))
    kk=ez((k-2.2)/.25);pill(c,'EAST = 90°',540,1120,72,INK,'ffffff',kk*(1-ez((k-3.75)/.2)));pill(c,'RUNWAY 9',540,1120,84,OR,INK,ez((k-3.9)/.2))
    arr(c,330,680,330,0,SIG,ez((k-1.2)/.3),20)
PAIRS=((27,9),(36,18),(4,22))
def halves(c,t):
    k=t-S[3];c.set_source_rgba(*hx('123a5a'));c.paint();c.set_line_width(2);c.set_source_rgba(1,1,1,.07)
    for q in range(0,H,72): c.move_to(0,q);c.line_to(W,q)
    for q in range(0,W+1,72): c.move_to(q,0);c.line_to(q,H)
    c.stroke();x,y,R=540,830,400
    c.arc(x,y,R,0,7);c.set_source_rgba(*hx(PAP));c.fill()
    seg=ez((k-2.4)/1.0);n=0 if k<1.7 else 1 if k<3.0 else 2
    hd=[270,360,400];a=hd[0]+(hd[1]-hd[0])*ez((k-1.15)/.55)+(hd[2]-hd[1])*ez((k-2.75)/.5);ra=math.radians(a)
    c.move_to(x,y);c.arc(x,y,R,ra-math.pi/2,ra+math.pi/2);c.close_path();c.set_source_rgba(*hx(OR,.55*ez((k-.2)/.4)));c.fill()
    for q in range(36):
        an=q*math.pi/18;l=.09 if q%9==0 else .05;c.move_to(x+R*math.sin(an),y-R*math.cos(an));c.line_to(x+R*(1-l)*math.sin(an),y-R*(1-l)*math.cos(an));c.set_line_width(6);c.set_source_rgba(*hx(INK));c.stroke()
    num=round(a/10);na=(num-1)%36+1;nb=(na+17)%36+1
    runway2d(c,x,y,ra,640,140,str(na),str(nb),84)
    lo,hi=sorted((na,nb));big(c,f'{lo} + 18 = {hi}',350,128,'ffffff',ez((k-.35)/.25))
def sides(c,t):
    k=t-S[4];grass(c,'d8b46a','d2ad61',.0)
    for q,(x,l,at) in enumerate(((200,'L',2.0),(540,'C',2.5),(880,'R',3.1))):
        fillr(c,x-108,-20,216,H+40,'c39a50');fillr(c,x-100,-20,200,H+40,ASP)
        for m in range(6): fillr(c,x-82+m*29,1130,18,110,'ffffff')
        txt(c,'27',x,900,120,(1,1,1,1));kk=ez((t-A[4]-at+.15)/.2)
        for m in range(8): fillr(c,x-5,700-m*130,10,76,'ffffff')
        if kk>0: c.save();c.translate(x,1040);z=1.7-.7*kk;c.scale(z,z);txt(c,l,0,42,130,hx(OR,kk));c.restore()
        topplane(c,x,1420-q*60-k*(300+22*q)+ (0 if q!=1 else 90),0,.72)
    for x,s,at in((200,'LEFT',2.0),(540,'CENTER',2.5),(880,'RIGHT',3.1)): pill(c,s,x,440,54,INK,'ffffff',ez((t-A[4]-at)/.2))
def drift(c,t):
    k=t-S[5];c.set_source(lin(0,0,0,H,(0,*hx('2b1e4f')),(1,*hx('5a2f7a'))));c.paint();x,y=540,800;R=350
    d=ez((k-.4)/2.6);an=math.radians(-13+26*d)
    # field lines
    c.save();c.translate(x,y);c.rotate(an)
    for q in(1,2,3,4):
        for s in(-1,1):
            c.save();c.scale(s*(.34+.24*q),.72+.17*q);c.new_sub_path();c.arc(R*.62,0,R*.98,math.pi*.68,math.pi*1.32) if 0 else c.arc(0,0,R*1.12,-math.pi/2,math.pi/2);c.restore();c.set_line_width(5);c.set_dash([26,22],-t*60);c.set_source_rgba(*hx('b79bff',.55-.09*q));c.stroke()
    c.set_dash([]);c.restore()
    rose(c,x,y,R*.86)
    c.arc(x,y,R*.98,-math.pi/2-.23,-math.pi/2-.23+max(.01,.46*d));c.set_line_width(20);c.set_line_cap(1);c.set_source_rgba(*hx(OR));c.stroke()
    needle(c,x,y,R*.7,an)
    txt(c,'MAGNETIC NORTH',540,290,72,(1,1,1,1));txt(c,'IS MOVING',540,375,72,hx(OR))
    txt(c,'Drift exaggerated',540,1255,36,(1,1,1,.8),bold=False)
def fairbanks(c,t):
    k=t-A[6];hor=600;c.set_source(lin(0,0,0,hor,(0,*hx('071427')),(1,*hx('1d4a63'))));c.rectangle(0,0,W,hor+3);c.fill()
    r=random.Random(3)
    for q in range(70): c.arc(r.random()*W,r.random()*hor*.8,1.2+2*r.random(),0,7);c.set_source_rgba(1,1,1,.7);c.fill()
    for b,(col,y0) in enumerate((('4dffb0',470),('7be8ff',400),('b07bff',520))):   # aurora curtains
        for q in range(0,W,12):
            y=y0+46*math.sin(q*.006+t*.5+b*2)+20*math.sin(q*.017-t*.4+b);h=230+60*math.sin(q*.011+b+t*.3)
            c.set_source(lin(0,y-h,0,y,(0,*hx(col,0)),(.85,*hx(col,.26)),(1,*hx(col,0))));c.rectangle(q,y-h,12.5,h);c.fill()
    for col,h,sd in(('8fb0c9',120,4),('c9dcea',60,9)):
        c.move_to(0,hor+2);r.seed(sd)
        for q in range(17): c.line_to(q*70,hor-h*(r.uniform(.6,1) if q%2 else r.uniform(.15,.45)))
        c.line_to(W,hor+2);c.close_path();c.set_source_rgba(*hx(col));c.fill()
    c.set_source(lin(0,hor,0,1500,(0,*hx('dcebf5')),(1,*hx('9fbdd4'))));c.rectangle(0,hor,W,H);c.fill()
    cam=Cam(-42,40,hor,1050);u=cl((k-3.1)/.95)
    strip(c,cam,' ',asp='2d3340',let='L')
    if u<1: gtext(c,cam,'1',0,65,44,'ffffff',1-ez(u*2),.5)
    if u>.4: gtext(c,cam,'2',0,65,44,OR,ez((u-.4)/.6),.5)
    if 0<u<1 or k<3.1:       # paint roller
        px,py=cam.p(-14+28*u,65+20+14*math.sin(u*20));a=ez((k-2.4)/.3)
        c.set_line_cap(1);c.set_line_width(16);c.set_source_rgba(*hx('e8442e',a));c.move_to(px+150,py-190);c.line_to(px+66,py-70);c.stroke()
        c.set_line_width(9);c.set_source_rgba(*hx('c9d5e4',a));c.move_to(px+66,py-70);c.line_to(px+66,py);c.line_to(px+45,py);c.stroke();rr(c,px-60,py-22,108,44,18);c.set_source_rgba(*hx(OR,a));c.fill()
    big(c,'2009',330,150,'ffffff',ez((k-.35)/.25),'Fairbanks, Alaska')
    kk=ez((k-4.0)/.25);pill(c,'1L is now 2L',540,1250,60,OR,INK,kk)
def finale(c,t):
    k=t-S[7];hor=640;c.set_source(lin(0,0,0,hor,(0,*hx('060a18')),(1,*hx('23365f'))));c.rectangle(0,0,W,hor+3);c.fill();c.set_source_rgba(*hx('0c1220'));c.rectangle(0,hor,W,H);c.fill()
    cam=Cam(-48+5*k,40,hor,1050);strip(c,cam,'36',asp='1b2130',white='dfe8f5')
    for q in range(60):
        z=-20+q*22-0
        for s,col in((-29,'ffe9b0'),(29,'ffe9b0'),(0,'ffffff')):
            if s==0 and z<100: continue
            x,y=cam.p(s,z)
            if 0<x<W and y<H: rad=max(2.4,260/(z-cam.cz+30));c.arc(x,y,rad*2.4,0,7);c.set_source_rgba(*hx(col,.18));c.fill();c.arc(x,y,rad,0,7);c.set_source_rgba(*hx(col));c.fill()
    m=ez((t-A[7]-1.35)/.25);c.save();q=1.15-.15*m
    pill(c,'36 = ?',540,370,110,SIG,'ffffff',1-m)
    pill(c,'36 = NORTH',540,370,96,OR,INK,m);c.restore()
    rose(c,860,560,120,a=1);needle(c,860,560,64,2.2*math.exp(-k*2.2)*math.cos(k*7))
def scene(c,t,i):
    (approach(c,t,i) if i<2 else (otherend,halves,sides,drift,fairbanks,finale)[i-2](c,t))
GROUP=[0,0,2,3,4,5,6,7]
