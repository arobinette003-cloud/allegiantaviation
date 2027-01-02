"""Ink-and-shadow cartoon kit. 1080x1920, 30 fps. Everything is drawn in code with cairo."""
import cairocffi as C,math,random,json,os,numpy as np
W,H,F=1080,1920,30;L=os.path.dirname(os.path.abspath(__file__))
T=json.load(open(os.environ['TJ']));A=[x[0] for x in T];E=[x[1] for x in T]
S=[0]+[a-.18 for a in A[1:]];END=E[-1]+1.6      # S[i]: scene i starts. A[i],E[i]: line i is spoken from..to
INK='120d12';_b=0
def boil(t):
    global _b;_b=int(t*7)                          # outlines wobble 7 times a second, like hand-drawn film
def hx(h,a=1): return (int(h[:2],16)/255,int(h[2:4],16)/255,int(h[4:6],16)/255,a)
def ez(x): x=max(0,min(1,x));return x*x*(3-2*x)
def on(t,a,b,f=.25): return ez((t-a)/f)*(1-ez((t-b)/f))
def mix(a,b,k): return ''.join('%02x'%round(int(a[i:i+2],16)*(1-k)+int(b[i:i+2],16)*k) for i in(0,2,4))
def lin(x0,y0,x1,y1,*st):
    g=C.LinearGradient(x0,y0,x1,y1)
    for p,h in st: g.add_color_stop_rgba(p,*(hx(h) if isinstance(h,str) else h))
    return g
def glow(c,x,y,r,col,a=1):
    g=C.RadialGradient(x,y,0,x,y,r);q=hx(col);g.add_color_stop_rgba(0,*q[:3],a);g.add_color_stop_rgba(.4,*q[:3],a*.4);g.add_color_stop_rgba(1,*q[:3],0);c.set_source(g);c.rectangle(x-r,y-r,2*r,2*r);c.fill()
def ink(c,fill=None,w=9,col=INK):
    """fill the current path, then outline it"""
    if fill is not None:
        c.set_source_rgba(*hx(fill)) if isinstance(fill,str) else c.set_source(fill)
        c.fill_preserve() if w else c.fill()
    if w: c.set_line_join(1);c.set_line_cap(1);c.set_line_width(w);c.set_source_rgba(*hx(col));c.stroke()
def j(seed,a=2.5): return random.Random(seed*977+_b*31).uniform(-a,a)
def poly(c,P,fill=None,w=9,wob=2,col=INK):
    c.new_path()
    for k,(x,y) in enumerate(P): c.line_to(x+j(k+x,wob),y+j(k*3+y,wob))
    c.close_path();ink(c,fill,w,col)
def blob(c,P,close=True):
    """smooth path through points (Catmull-Rom)"""
    n=len(P);g=(lambda k:P[k%n]) if close else (lambda k:P[max(0,min(n-1,k))]);c.move_to(*P[0])
    for k in range(n if close else n-1):
        a,b,d,e=g(k-1),g(k),g(k+1),g(k+2);c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
    if close: c.close_path()
def line(c,P,w=6,col=INK,a=1):
    c.new_path();blob(c,P,False);c.set_line_width(w);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgba(*hx(col,a));c.stroke()
def oval(c,x,y,rx,ry,fill=None,w=8,col=INK,rot=0):
    c.new_path();c.save();c.translate(x,y);c.rotate(rot);c.scale(rx,ry);c.arc(0,0,1,0,7);c.restore();ink(c,fill,w,col)
def rect(c,x,y,w,h,fill=None,lw=9,wob=2): poly(c,[(x,y),(x+w,y),(x+w,y+h),(x,y+h)],fill,lw,wob)
def text(c,s,x,y,sz,col='f3ead8',font='IM FELL English',a=1,out=10,maxw=960,outcol='000000'):
    c.select_font_face(font,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_NORMAL);c.set_font_size(sz);w=c.text_extents(s)[4];q=min(1,maxw/max(w,1));c.save();c.translate(x,y);c.scale(q,q)
    c.new_path();c.move_to(-w/2,0);c.text_path(s);c.set_line_join(1)
    if out: c.set_line_width(out);c.set_source_rgba(*hx(outcol,.85*a));c.stroke_preserve()
    c.set_source_rgba(*hx(col,a));c.fill();c.restore()
# ---------- people ----------
SK={'pale':'eadfc9','tan':'c99a6e','brown':'8c5a3c','dark':'5a3a2a','grey':'b9b6a8'}
def head(c,x,y,s,skin='pale',hair='short',hc='5b3520',look=(0,0),lid=.12,mouth='flat',talk=0,age=40,tilt=0,sweat=0,beard=0,cap='d8cfb8'):
    """x,y = middle of the face, s=1 is about 330 px wide. lid 0 wide open .. 1 shut. mouth flat|smile|o|grim"""
    sk=SK.get(skin,skin);sh=mix(sk,'2b2340',.42);kid=age<14
    c.save();c.translate(x,y);c.rotate(tilt);c.scale(s,s)
    if hair in('long','bun','scarf') : 
        if hair=='long': c.new_path();blob(c,[(-175,-90),(-190,90),(-165,270),(-60,300),(60,300),(165,270),(190,90),(175,-90),(0,-235)]);ink(c,mix(hc,'000000',.25),10)
        if hair=='bun': oval(c,0,-262,72,58,hc,10)
    for d in(-1,1): oval(c,d*158,18,30,46,sk if d<0 else sh,9);line(c,[(d*160,0),(d*168,18),(d*156,34)],5)
    def face(): 
        c.new_path();blob(c,[(0,-205),(112,-172),(156,-60),(146,60),(98,166) if not kid else (112,140),(0,214 if not kid else 184),(-98,166) if not kid else (-112,140),(-146,60),(-156,-60),(-112,-172)])
    face();ink(c,sk,11)
    c.save();face();c.clip()
    c.new_path();c.move_to(60,-230);c.line_to(96,-60);c.line_to(64,40);c.line_to(92,120);c.line_to(40,230);c.line_to(200,230);c.line_to(200,-230);c.close_path();c.set_source_rgba(*hx(sh,.75));c.fill()
    for d in(-1,1):
        g=C.RadialGradient(d*66,2,20,d*66,8,86);g.add_color_stop_rgba(0,*hx('3b2338',.75));g.add_color_stop_rgba(1,*hx('3b2338',0));c.set_source(g);c.rectangle(-170,-110,340,230);c.fill()
    c.restore()
    for d in(-1,1):
        ex=d*66;rx,ry=(48,50) if kid else (46,43)
        c.save();c.new_path();c.save();c.translate(ex,0);c.scale(rx,ry);c.arc(0,0,1,0,7);c.restore();c.clip_preserve();c.set_source_rgba(*hx('f7f2e4'));c.fill()
        px,py=ex+look[0]*20,look[1]*18
        c.arc(px,py,20,0,7);c.set_source_rgba(*hx('4b5b4a'));c.fill();c.arc(px,py,10.5,0,7);c.set_source_rgba(*hx('070507'));c.fill();c.arc(px-6,py-7,4.5,0,7);c.set_source_rgba(1,1,1,.95);c.fill()
        c.rectangle(ex-60,-60,120,10+lid*100);c.set_source_rgba(*hx(mix(sk,'3b2338',.4)));c.fill();c.restore()
        c.new_path();c.save();c.translate(ex,0);c.scale(rx,ry);c.arc(0,0,1,0,7);c.restore();ink(c,None,8)
        if lid>.05: yy=-50+lid*100;wx=rx*math.sqrt(max(0,1-(yy/ry)**2)) if abs(yy)<ry else 0;wx and line(c,[(ex-wx,yy),(ex,yy-3),(ex+wx,yy)],8)
        line(c,[(ex-34,ry+12),(ex,ry+20),(ex+34,ry+10)],5,a=.8)
        if age>50: line(c,[(ex-26,ry+28),(ex,ry+34),(ex+26,ry+26)],4,a=.7)
        by=-72-(10 if lid<.05 else 0);line(c,[(ex-d*38,by-6),(ex,by-16),(ex+d*44,by+6)],13 if not kid else 9,mix(hc,'000000',.35))
    line(c,[(-4,12),(-16,62),(-20,76),(4,84),(18,74)],6)
    my=126 if not kid else 122
    if age>30:
        for d in(-1,1): line(c,[(d*40,84),(d*60,112),(d*58,144)],5,a=.75)
    op=talk*26
    if op>4 or mouth=='o':
        oval(c,0,my+6,(30 if mouth=='o' else 46),max(op,24 if mouth=='o' else 0)+4,'2a0d12',7)
        if mouth!='o': c.rectangle(-28,my+6-op*.9,56,min(10,op*.6));c.set_source_rgba(*hx('e9e0c8'));c.fill()
    elif mouth=='smile':
        c.new_path();c.move_to(-74,my-22);c.curve_to(-40,my+34,40,my+34,74,my-22);c.curve_to(40,my-2,-40,my-2,-74,my-22);ink(c,'efe6cf',7)
        for q in(-36,-12,12,36): line(c,[(q,my-4),(q,my+14)],4)
    elif mouth=='grim': line(c,[(-50,my+12),(0,my-2),(50,my+12)],8)
    else: line(c,[(-46,my),(0,my+2),(46,my-1)],8)
    if beard:
        r=random.Random(3)
        for _ in range(60):
            a=r.uniform(.15,math.pi-.15);q=r.uniform(.84,1.0);bx,byy=math.cos(a)*128*q,60+math.sin(a)*140*q;line(c,[(bx,byy),(bx+r.uniform(-4,4),byy+14)],4,hc,.8)
    # hair on top
    if hair in('short','long','bun'):
        c.new_path();c.move_to(-164,-30);c.curve_to(-190,-180,-90,-238,6,-234);c.curve_to(110,-234,186,-170,164,-30);c.curve_to(150,-90,120,-120,84,-140)
        if hair=='short': c.curve_to(30,-110,-60,-100,-118,-128);c.curve_to(-146,-100,-154,-70,-164,-30)
        else: c.curve_to(40,-158,10,-166,0,-168);c.curve_to(-60,-160,-130,-120,-164,-30)
        ink(c,hc,10)
        for k in range(5): line(c,[(-90+k*36,-206+abs(k-2)*6),(-104+k*44,-170),(-112+k*50,-146)],4,mix(hc,'000000',.5),.7)
    if hair=='coif':      # white linen cap
        c.new_path();c.move_to(-178,70);c.curve_to(-206,-180,-100,-248,0,-248);c.curve_to(100,-248,206,-180,178,70);c.curve_to(160,-60,120,-128,0,-132);c.curve_to(-120,-128,-160,-60,-178,70);ink(c,cap,10)
        for k in(-1,0,1): line(c,[(k*60,-236+abs(k)*14),(k*76,-180),(k*84,-142+abs(k)*16)],4,a=.5)
    if hair=='hat':
        c.new_path();blob(c,[(-150,-150),(-130,-280),(20,-300),(150,-250),(160,-150)],False);c.close_path();ink(c,cap,10)
        c.new_path();blob(c,[(-214,-128),(-100,-172),(0,-180),(110,-172),(214,-128),(0,-112)]);ink(c,mix(cap,'000000',.2),10)
    if hair=='bald': line(c,[(-60,-176),(0,-188),(50,-178)],4,a=.5)
    if sweat:
        for k,(qx,qy) in enumerate(((-118,-60),(124,-20),(-96,70))): yy=qy+((_b*9+k*40)%60);c.new_path();c.move_to(qx,yy-20);c.curve_to(qx+16,yy+4,qx+10,yy+14,qx,yy+14);c.curve_to(qx-10,yy+14,qx-16,yy+4,qx,yy-20);ink(c,'bfe0e6',4)
    c.restore()
def bust(c,x,y,s,shirt='7a2f2b',collar=None,t=0,**k):
    """head plus neck and shoulders"""
    c.save();c.translate(x,y+math.sin(t*1.7+x)*5*s);c.scale(s,s);kid=k.get('age',40)<14;q=.82 if kid else 1
    sk=SK.get(k.get('skin','pale'),k.get('skin','pale'));dk=mix(shirt,'0a0614',.45)
    c.new_path();c.move_to(-90*q,330);c.curve_to(-240*q,360,-300*q,430,-320*q,980);c.line_to(320*q,980);c.curve_to(300*q,430,240*q,360,90*q,330);c.close_path();ink(c,shirt,11)
    c.new_path();c.move_to(120*q,345);c.line_to(150*q,520);c.line_to(110*q,980);c.line_to(312*q,980);c.curve_to(296*q,440,240*q,370,120*q,345);c.close_path();c.set_source_rgba(*hx(dk,.8));c.fill()
    for d in(-1,1): line(c,[(d*170*q,560),(d*186*q,700),(d*182*q,900)],6)
    poly(c,[(-58*q,150),(58*q,150),(64*q,352),(0,392),(-64*q,352)],mix(sk,'2b2340',.38),10)
    if collar: poly(c,[(-64*q,330),(-4,404),(-70*q,450),(-130*q,352)],collar,8);poly(c,[(64*q,330),(4,404),(70*q,450),(130*q,352)],mix(collar,'000000',.2),8)
    head(c,0,0,1,**k);c.restore()
def limb(c,x,y,a1,a2,l,w,col,cuff=None,end='hand',sk='eadfc9',ecol='2c1c18'):
    """two-part limb; angles in radians, 0 = straight down, positive = to the right"""
    ex,ey=x+math.sin(a1)*l,y+math.cos(a1)*l;fx,fy=ex+math.sin(a2)*l,ey+math.cos(a2)*l
    def foot():
        if end=='shoe': oval(c,fx+(14 if math.sin(a2)>=-.05 else -14),fy+6,30,16,ecol,7)
    foot()
    for lw,q in((w+13,INK),(w,col)):
        c.new_path();c.move_to(x,y);c.line_to(ex,ey);c.line_to(fx,fy);c.set_line_width(lw);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgba(*hx(q));c.stroke()
    if end=='hand':
        hx_,hy_=fx+math.sin(a2)*w*.62,fy+math.cos(a2)*w*.62;oval(c,hx_,hy_,w*.56,w*.66,sk,7,rot=-a2)
        line(c,[(fx+math.sin(a2+1.5)*w*.5,fy+math.cos(a2+1.5)*w*.5),(fx-math.sin(a2+1.5)*w*.5,fy-math.cos(a2+1.5)*w*.5)],6)
    return fx,fy
def dance(t,seed=0,wild=1,bpm=132):
    """pose for figure(): limbs thrown about on the beat"""
    b=t*bpm/60+seed*.37;k=math.sin(b*math.pi);q=math.sin(b*math.pi/2+seed);r=math.sin(b*math.pi+1+seed)
    return dict(hop=abs(k)*34*wild,lean=.16*q*wild,la=-1.5-.9*r*wild,la2=-2.6+.8*k*wild,ra=1.5+.9*k*wild,ra2=2.5-.9*r*wild,ll=-.3-.45*max(0,k)*wild,ll2=.1+.9*max(0,k)*wild,rl=.3+.45*max(0,-k)*wild,rl2=-.1-.9*max(0,-k)*wild,tilt=.3*r*wild)
STAND=dict(hop=0,lean=0,la=-.14,la2=-.06,ra=.14,ra2=.06,ll=-.1,ll2=-.05,rl=.1,rl2=.05,tilt=0)
def figure(c,x,y,s,pose=STAND,top='7a2f2b',legs='3c3a4a',skirt=None,shoe='2c1c18',back=False,**k):
    """full body, x,y = ground between the feet; about 620 px tall at s=1"""
    p={**STAND,**pose};c.save();c.translate(x,y);c.scale(s,s);oval(c,0,8,110,16,(C.SolidPattern(0,0,0,.35)),0)
    c.translate(0,-p['hop']-245);sk=SK.get(k.get('skin','pale'),k.get('skin','pale'))
    limb(c,-26,-10,p['ll'],p['ll2'],118,38,legs,end='shoe',ecol=shoe);limb(c,26,-10,p['rl'],p['rl2'],118,38,mix(legs,'000000',.3),end='shoe',ecol=shoe)
    c.rotate(p['lean'])
    limb(c,58,-196,p['ra'],p['ra2'],92,32,mix(top,'000000',.3),sk=sk)
    if skirt:
        w=math.sin(p['hop']*.1)*20;c.new_path();c.move_to(-56,-60);c.curve_to(-90,30,-118+w,90,-128+w,150);c.curve_to(-60,172,60,172,128+w,150);c.curve_to(118+w,90,90,30,56,-60);c.close_path();ink(c,skirt,9)
        for q in(-50,0,50): line(c,[(q*.5,-30),(q*.9+w*.5,60),(q*1.3+w,145)],5,a=.6)
    c.new_path();c.move_to(-50,-214);c.curve_to(-84,-200,-76,-60,-62,-10);c.line_to(62,-10);c.curve_to(76,-60,84,-200,50,-214);c.close_path();ink(c,top,9)
    limb(c,-58,-196,p['la'],p['la2'],92,32,top,sk=sk)
    poly(c,[(-18,-240),(18,-240),(20,-205),(-20,-205)],mix(sk,'2b2340',.38),7)
    if back:
        hc=k.get('hc','5b3520');c.save();c.translate(0,-300);c.rotate(p['tilt'])
        for d in(-1,1): oval(c,d*62,6,11,18,sk,7)
        c.new_path();blob(c,[(0,-84),(50,-66),(64,-10),(50,48),(0,68),(-50,48),(-64,-10),(-50,-66)]);ink(c,hc,9)
        for q in(-26,0,26): line(c,[(q,-62),(q*1.3,0),(q*1.1,44)],4,a=.5)
        c.restore()
    else: head(c,0,-300,.41,tilt=p['tilt'],**k)
    c.restore()
def crowd(c,t,y,n,s,seed=0,wild=1,dark=0,spread=1200,x0=-60):
    """a row of dancers"""
    r=random.Random(seed);COL=('7a2f2b','3f5a52','8a6a34','4a4560','6b4a38','566b7a')
    for k in range(n):
        x=x0+spread*(k+.5)/n+r.uniform(-26,26);w=r.random()<.5;col=mix(r.choice(COL),'0b0a18',dark)
        figure(c,x,y+r.uniform(-16,16),s*r.uniform(.9,1.06),dance(t,k*1.7+seed,wild),top=col,legs=mix('3c3a4a','0b0a18',dark),skirt=mix(r.choice(COL),'0b0a18',dark) if w else None,skin=mix(SK['pale'],'0b0a18',dark*.8),hair='coif' if w else r.choice(('short','hat','bald')),hc=mix('5b3520','0b0a18',dark),cap=mix('d8cfb8','0b0a18',dark*.9),mouth=r.choice(('flat','grim','o')),lid=.02,look=(r.uniform(-.5,.5),-.3))
# ---------- places ----------
def sky(c,a,b,d=None): c.set_source(lin(0,0,0,H*.75,(0,a),(1,b)) if not d else lin(0,0,0,H*.75,(0,a),(.55,b),(1,d)));c.paint()
def moon(c,x,y,r): glow(c,x,y,r*3.4,'cfd8c8',.45);oval(c,x,y,r,r,'e6e4cf',8);oval(c,x-r*.3,y-r*.2,r*.2,r*.16,'c9c7b2',0);oval(c,x+r*.3,y+r*.25,r*.27,r*.22,'c9c7b2',0)
def stars(c,t,n=70,a=.8):
    r=random.Random(5)
    for _ in range(n): x,y,q,p=r.uniform(0,W),r.uniform(0,900),r.uniform(1,3.4),r.random()*6;c.arc(x,y,q,0,7);c.set_source_rgba(.9,.9,.8,a*(.55+.45*math.sin(t*2+p)));c.fill()
def house(c,x,y,w,h,wall='c9b48c',roof='5c2f2a',lit=0,seed=0,style='timber'):
    """x,y = bottom left. style timber | plank | stone"""
    poly(c,[(x,y),(x,y-h),(x+w,y-h),(x+w,y)],wall,9);c.rectangle(x+w*.66,y-h,w*.34,h);c.set_source_rgba(.07,.04,.12,.28);c.fill()
    if style=='timber':
        B=mix(wall,'2a1712',.82)
        for q in(0,.5,1): line(c,[(x+w*q,y),(x+w*q,y-h)],13,B)
        for q in(.34,.68): line(c,[(x,y-h*q),(x+w,y-h*q)],13,B)
        line(c,[(x,y-h*.34),(x+w*.5,y-h*.68)],10,B);line(c,[(x+w,y-h*.34),(x+w*.5,y-h*.68)],10,B)
    elif style=='plank':
        for q in range(1,int(h/34)): line(c,[(x,y-q*34),(x+w,y-q*34)],3,a=.5)
    else:
        r=random.Random(seed)
        for _ in range(int(w*h/5200)): qx,qy=x+r.uniform(10,w-50),y-r.uniform(20,h-20);rect(c,qx,qy,r.uniform(26,44),20,None,3,1)
    wc='f2c35a' if lit else '1d1a2a'
    for qx,qy in((.16,.86),(.64,.86),(.16,.52),(.64,.52)):
        X,Y,ww,hh=x+w*qx,y-h*qy,w*.2,h*.14
        if lit: glow(c,X+ww/2,Y+hh/2,ww*1.9,'f2b84a',.4)
        rect(c,X,Y,ww,hh,wc,7);line(c,[(X+ww/2,Y),(X+ww/2,Y+hh)],4);line(c,[(X,Y+hh/2),(X+ww,Y+hh/2)],4)
    rect(c,x+w*.38,y-h*.24,w*.24,h*.24,'33211c',8)
    poly(c,[(x-w*.1,y-h+8),(x+w*.5,y-h-w*.62),(x+w*1.1,y-h+8)],roof,10);poly(c,[(x+w*.5,y-h-w*.62),(x+w*1.1,y-h+8),(x+w*.66,y-h+8)],mix(roof,'0a0614',.4),0)
def street(c,t,mode='day',style='timber',gy=1180):
    """a town street with houses; mode day | dusk | night | dawn"""
    P={'day':('7f9aa0','c9cdb4','e6dcb8','8b7a60',0),'dusk':('2f2745','8a4a4a','e08a4a','5c4a48',0),'night':('080b1c','161b38','2b2f52','2b2a3e',1),'dawn':('3c4264','b27a6a','f0c078','7a6656',0)}[mode]
    sky(c,*P[:3])
    if mode=='night': stars(c,t);moon(c,820,330,78)
    if mode=='dawn': glow(c,540,980-ez(t%9/3)*120,620,'ffd27a',.75)
    n=.62 if mode=='night' else .3 if mode=='dusk' else .12 if mode=='dawn' else 0
    for k,(x,w,h,wa,ro) in enumerate(((-90,250,430,'c9b48c','5c2f2a'),(176,210,350,'b98d62','4a2b34'),(404,236,470,'d2c4a2','5c2f2a'),(660,200,370,'a8977a','40303c'),(876,260,440,'c4a070','5c2f2a'))): house(c,x,gy,w,h,mix(wa,'14163a',n),mix(ro,'14163a',n),P[4] and k%2==0,k,style)
    c.rectangle(-60,gy,W+120,H);c.set_source(lin(0,gy,0,H,(0,P[3]),(1,mix(P[3],'0a0814',.55))));c.fill();line(c,[(-60,gy),(540,gy+3),(W+60,gy)],9)
    r=random.Random(9)
    for _ in range(46):
        y=gy+30+(r.random()**1.4)*680;q=.5+(y-gy)/500;x=r.uniform(-20,W+20);oval(c,x,y,34*q,12*q,None,3.5)
def room(c,wall='4a3b3a',floor='2e2224',y=1260,win=None):
    c.set_source(lin(0,0,0,y,(0,mix(wall,'000000',.5)),(1,wall)));c.paint();c.rectangle(-60,y,W+120,H);c.set_source(lin(0,y,0,H,(0,floor),(1,mix(floor,'000000',.6))));c.fill();line(c,[(-60,y),(540,y+2),(W+60,y)],9)
    for k in range(7): line(c,[(k*180-20,y),(k*260-250,H)],4,a=.6)
    if win:
        x,yy,w,h=win;rect(c,x,yy,w,h,'161b38',12);glow(c,x+w*.5,yy+h*.5,w*1.3,'8fa0c8',.25);line(c,[(x+w/2,yy),(x+w/2,yy+h)],9);line(c,[(x,yy+h/2),(x+w,yy+h/2)],9)
def sea(c,t,y,top='2f4a55',deep='0d1a24',amp=22,rows=6,sp=1):
    """rolling inked waves from y to the bottom"""
    for r in range(rows):
        yy=y+r*(H-y)/rows*.9;A_=amp*(1+r*.55);f=.011/(1+r*.35);k=r/(rows-1)
        c.new_path();c.move_to(-60,H+60);P=[(x,yy+math.sin(x*f*2+t*sp*(1.3+r*.2)+r*2)*A_+math.sin(x*f*5-t*sp*2+r)*A_*.3) for x in range(-60,W+90,30)]
        for p in P: c.line_to(*p)
        c.line_to(W+60,H+60);c.close_path();ink(c,mix(top,deep,k),8)
        for x in range(40+r*60,W,300): q=x+40*math.sin(t*.8+r);line(c,[(q,yy+A_+26),(q+45,yy+A_+14),(q+100,yy+A_+30)],5,'b9ccd0',.5)
def rain(c,t,a=.4,n=120,ang=.25):
    r=random.Random(1);c.set_line_width(4);c.set_line_cap(1);c.set_source_rgba(.78,.85,.9,a)
    for _ in range(n): x,y=(r.random()*1500-t*700)%1500-200,(r.random()*2100+t*2100)%2100-100;c.move_to(x,y);c.line_to(x-70*ang,y+70)
    c.stroke()
def lighthouse(c,x,y,s,t=0,lit=0,wall='d8d2c2',band=None):
    """x,y = base centre; about 640 px tall at s=1"""
    c.save();c.translate(x,y);c.scale(s,s)
    if lit:
        a=t*.9;k=math.cos(a)
        for d in(-1,1): c.new_path();c.move_to(0,-560);c.line_to(d*k*1500,-560-170);c.line_to(d*k*1500,-560+170);c.close_path();c.set_source_rgba(*hx('ffe9a8',.22*lit));c.fill()
    poly(c,[(-190,0),(-190,-130),(-60,-130),(-60,0)],mix(wall,'000000',.12),9);poly(c,[(-206,-126),(-126,-190),(-46,-126)],'4a3a3a',9)
    poly(c,[(-80,0),(-52,-500),(52,-500),(80,0)],wall,10);c.new_path();c.move_to(18,-500);c.line_to(52,-500);c.line_to(80,0);c.line_to(26,0);c.close_path();c.set_source_rgba(.06,.04,.12,.35);c.fill()
    if band: poly(c,[(-68,-220),(-60,-340),(60,-340),(68,-220)],band,8)
    for q in(-400,-250): rect(c,-14,q,28,44,'1d1a2a',6,1)
    rect(c,-24,-84,48,84,'33211c',7,1);rect(c,-74,-522,148,24,'3a3238',8,1);rect(c,-44,-600,88,80,'ffe08a' if lit else '20222e',8,1);line(c,[(0,-600),(0,-522)],6)
    if lit: glow(c,0,-560,230,'ffe08a',.8*lit)
    poly(c,[(-56,-598),(0,-662),(56,-598)],'3a3238',9);c.restore()
_land=json.load(open(L+'/countries.json'))
def globe(c,x,y,r,lon,lat,hi=None,k=0):
    """k=1 drains the globe and lights up country `hi`"""
    glow(c,x,y,r*1.5,mix('3d6a78','a02018',k),.5);g=C.RadialGradient(x-r*.3,y-r*.35,r*.1,x,y,r);g.add_color_stop_rgba(0,*hx(mix('3f7f86','2c2428',k)));g.add_color_stop_rgba(1,*hx(mix('14303e','100b10',k)));oval(c,x,y,r,r,g,0)
    sl,cl=math.sin(math.radians(lat)),math.cos(math.radians(lat))
    def pr(o,a):
        o,a=math.radians(o-lon),math.radians(a);z=sl*math.sin(a)+cl*math.cos(a)*math.cos(o);px=math.cos(a)*math.sin(o);py=cl*math.sin(a)-sl*math.cos(a)*math.cos(o)
        if z<0: m=math.hypot(px,py) or 1;px/=m;py/=m
        return x+px*r,y-py*r,z
    for n,R_ in _land.items():
        for ring in R_:
            P=[pr(*p) for p in ring]
            if max(p[2] for p in P)<0: continue
            c.new_path()
            for p in P: c.line_to(p[0],p[1])
            c.close_path();h=n==hi;c.set_source_rgba(*hx(mix('b9a46c','e23a22' if h else '554a4a',k)));c.fill_preserve();c.set_line_width(3);c.set_source_rgba(*hx(INK,.35+.65*k));c.stroke()
    c.save();c.arc(x,y,r,0,7);c.clip();c.arc(x-r*.35,y-r*.3,r*1.15,0,7);c.rectangle(x+r*1.2,y-r*1.2,-r*2.4,r*2.4);c.set_fill_rule(1);c.set_source_rgba(.02,.01,.06,.45);c.fill();c.set_fill_rule(0);c.restore();oval(c,x,y,r,r,None,12)
def bony(c,x,y,s=1,rot=0):
    """a skeletal finger pointing down; x,y = fingertip"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);B='e9e0c6'
    for a,b,w in((-8,-120,26),(-128,-262,34),(-272,-450,42)):
        c.new_path();blob(c,[(-w*.55,a-6),(0,a),(w*.55,a-6),(w*.36,(a+b)/2),(w*.66,b+8),(0,b),(-w*.66,b+8),(-w*.36,(a+b)/2)]);ink(c,B,9);line(c,[(w*.2,a-22),(w*.14,(a+b)/2),(w*.3,b+24)],5,'8d8268',.8)
    c.new_path();blob(c,[(-90,-440),(-20,-470),(70,-450),(130,-560),(140,-1200),(-140,-1200),(-120,-560)]);ink(c,'1b1420',11)
    for q in(-60,0,60): line(c,[(q*.6,-500),(q,-700),(q*1.2,-1100)],5,'000000',.7)
    c.restore()
def ripples(c,x,y,t,col='ff5a3a'):
    for k in range(3): q=(t*.7+k/3)%1;c.new_path();c.arc(x,y,20+q*240,0,7);c.set_line_width(7);c.set_source_rgba(*hx(col,(1-q)*.9));c.stroke()
def fog(c,t,y,a=.3,col='b9bcc0'):
    for k in range(6): x=(k*320+t*34*(1+k%3*.4))%(W+900)-450;glow(c,x,y+(k%3)*60,380,col,a)
# ---------- finish ----------
_v={};_gr=[]
def _grain():
    R=np.random.default_rng(4)
    for _ in range(4):
        n=R.integers(0,18,(H//2,W//2)).astype(np.uint8);a=np.zeros((H//2,W//2,4),np.uint8);a[...,3]=n;lt=R.random(n.shape)>.5;a[...,:3]=np.where(lt,n,0)[...,None];_gr.append((C.ImageSurface.create_for_data(bytearray(a.tobytes()),C.FORMAT_ARGB32,W//2,H//2),a))
def finish(c,t,v=.62):
    if not _gr:_grain()
    c.save();c.scale(2,2);c.set_source_surface(_gr[int(t*12)%4][0]);c.get_source().set_filter(C.FILTER_NEAREST);c.paint();c.restore()
    c.save();c.translate(W/2,H*.47);c.scale(1,1.7);g=C.RadialGradient(0,0,300,0,0,760);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,0,0,.02,v);c.set_source(g);c.paint();c.restore()
    if t<.25: c.set_source_rgba(0,0,0,0);c.paint()
    if t>END-.5: c.set_source_rgba(0,0,0,ez((t-END+.5)/.45));c.paint()
def chunks(s,n=19):
    out=[];cur=''
    for w in s.split():
        if cur and len(cur)+1+len(w)>n: out.append(cur);cur=w
        else: cur=(cur+' '+w).strip()
        if w[-1] in '.?!:,' : out.append(cur);cur=''
    return out+([cur] if cur else [])
def caption(c,t,skip=()):
    for i,(a,b,s) in enumerate(T):
        if i in skip or not a-.02<=t<b+.3: continue
        P=chunks(s);w=[len(p)+(5 if p[-1] in '.?!:,' else 0) for p in P];u=a
        for p,q in zip(P,w):
            d=(b-a)*q/sum(w)
            if u<=t<u+d or (p is P[-1] and t>=u): z=.94+.06*ez((t-u)/.1);c.save();c.translate(W/2,1270);c.scale(z,z);text(c,p.rstrip(',.:'),0,0,84,'fff8e6',out=16);c.restore();break
            u+=d
def cam(c,z=1,x=540,y=960,dx=0,dy=0,r=0): c.translate(540+dx,960+dy);c.rotate(r);c.scale(z,z);c.translate(-x,-y)
def talk(t,i):
    """mouth opening 0..1 while line i is spoken"""
    return abs(math.sin(t*15)*math.sin(t*6.3+1)) if A[i]<t<E[i] else 0
