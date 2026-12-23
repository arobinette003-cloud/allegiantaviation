"""Reusable drawing pieces: skies, plane(), bolt(), fan-style helpers, headline, pills, arrows."""
from draw import *
OR='ffb020'
DK=[cloud(520,240,i+10,(.50,.36,.33)) for i in range(4)]
GO=[cloud(520,240,i+20,(.80,.88,1)) for i in range(4)]
def field(c,t,stops,cl_,rows,al=.95):
    c.set_source(lin(0,0,0,H,*[(p,*hx(h)) for p,h in stops]));c.paint()
    for i,(y,sc,v) in enumerate(rows):
        for j in(0,1,2):
            span=W+1900;px=(i*410+j*span/3-v*t)%span-1100
            c.save();c.translate(px,y);c.scale(sc,sc);c.set_source_surface(cl_[(i+j)%4]);c.paint_with_alpha(al);c.restore()
STORM=((0,'0c1024'),(.45,'27305a'),(.8,'4a4d7c'),(1,'2a2c4d'));SR=((120,1.6,60),(420,1.1,40),(1180,1.5,90),(1480,2.2,150))
DAY=((0,'1553a5'),(.5,'5ba7e6'),(1,'d9edfa'));DR=((330,.7,18),(980,.9,40),(1250,1.6,80),(1560,2.4,130))
def fus(c):
    c.move_to(-430,-30);c.curve_to(-380,-46,-330,-48,-280,-48);c.line_to(290,-48);c.curve_to(360,-48,398,-34,420,-10);c.curve_to(436,4,432,14,418,22)
    c.curve_to(390,42,340,48,290,48);c.line_to(-220,48);c.curve_to(-310,46,-390,8,-440,-14);c.curve_to(-446,-20,-440,-28,-430,-30);c.close_path()
def plane(c,x,y,s,rot=0,cut=0,flow=None,dim=0,t=0,wl=None):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    # fin
    c.move_to(-425,-32);c.line_to(-486,-196);c.curve_to(-484,-204,-476,-206,-462,-206);c.line_to(-416,-206);c.curve_to(-404,-206,-400,-202,-394,-192);c.line_to(-318,-70);c.curve_to(-306,-56,-290,-50,-262,-47);c.close_path()
    c.set_source(lin(-480,-200,-300,-40,(0,*hx('ff8a3c')),(1,*hx('d9531e'))));c.fill()
    # far wing
    c.move_to(60,-20);c.line_to(-60,-74);c.line_to(-92,-74);c.line_to(-40,-20);c.close_path();c.set_source_rgba(*hx('8fa0b8'));c.fill()
    fus(c);c.set_source(lin(0,-48,0,48,(0,*hx('ffffff')),(.55,*hx('e9eef5')),(1,*hx('9fb0c6'))));c.fill()
    c.save();fus(c);c.clip();c.rectangle(-460,18,920,9);c.set_source_rgba(*hx('d9531e'));c.fill()
    if cut<1:
        for k in range(24):
            xx=-270+k*24;rr(c,xx,-22,11,17,5);c.set_source_rgba(*hx('24344f',1-cut));c.fill()
    c.restore()
    c.move_to(362,-34);c.line_to(388,-26);c.line_to(404,-9);c.line_to(366,-12);c.close_path();c.set_source_rgba(*hx('1b2942'));c.fill()
    if cut>0:
        rr(c,-290,-36,620,56,14);c.set_source(lin(0,-36,0,20,(0,*hx('fff0cc',cut)),(1,*hx('f2c983',cut))));c.fill()
        for k in range(16):
            xx=-262+k*36;c.set_source_rgba(*hx('3c5a8c',cut));rr(c,xx-9,-12,9,30,4);c.fill();rr(c,xx-9,8,24,10,4);c.fill()
            c.set_source_rgba(*hx('4a3428',cut));c.arc(xx+7,-14,7,0,7);c.fill();rr(c,xx+1,-6,12,17,5);c.set_source_rgba(*hx(('c4502e','2e7d6b','7a4fa3')[k%3],cut));c.fill()
    # tailplane, engine, near wing
    c.move_to(-318,-20);c.line_to(-436,16);c.line_to(-470,16);c.line_to(-408,-20);c.close_path();c.set_source_rgba(*hx('b4c2d4'));c.fill()
    a=1-.72*cut
    c.push_group()
    rr(c,-6,58,118,50,22);c.set_source(lin(0,58,0,108,(0,*hx('f4f7fb')),(1,*hx('8496b0'))));c.fill();rr(c,96,60,16,46,8);c.set_source_rgba(*hx('33476a'));c.fill()
    c.move_to(-6,68);c.line_to(-34,78);c.line_to(-34,88);c.line_to(-6,98);c.close_path();c.set_source_rgba(*hx('5a6b84'));c.fill()
    c.move_to(112,28);c.line_to(-160,148);c.line_to(-196,150);c.line_to(-226,104);c.line_to(-214,102);c.line_to(-184,132);c.line_to(-92,28);c.close_path()
    c.set_source(lin(0,20,0,146,(0,*hx('c6d2e1')),(1,*hx('7f91ab'))));c.fill()
    c.pop_group_to_source();c.paint_with_alpha(a)
    if flow is not None and flow>0:
        for wd,al in((26,.14),(14,.3),(6,1)):
            fus(c);c.set_line_width(wd);c.set_line_cap(1);c.set_dash([70,46],-t*620*1);c.set_source_rgba(*hx('8fe3ff' if wd>6 else 'f2fdff',al*flow));c.stroke()
        c.set_dash([])
    if dim: 
        fus(c);c.set_source_rgba(.05,.07,.2,dim);c.fill()
    c.restore()
def bolt(c,x0,y0,x1,y1,seed,a,w=1,br=3):
    r=random.Random(seed)
    def mk(p,q,d):
        L=[p,q]
        while d>5:
            M=[L[0]]
            for u,v in zip(L,L[1:]):
                l=math.hypot(v[0]-u[0],v[1]-u[1]);k=r.uniform(-1,1)*d/max(l,1)
                M+=[((u[0]+v[0])/2-(v[1]-u[1])*k,(u[1]+v[1])/2+(v[0]-u[0])*k),v]
            L=M;d*=.52
        return L
    m=mk((x0,y0),(x1,y1),math.hypot(x1-x0,y1-y0)*.14);P=[(m,1)]
    for _ in range(br):
        p=m[r.randrange(len(m)//6,len(m)*2//3)];P.append((mk(p,(p[0]+r.uniform(-260,260),p[1]+(1 if y1>y0 else -1)*r.uniform(140,300)),50),.45))
    for wd,al,col in((60,.07,'7f8cff'),(32,.13,'93a5ff'),(15,.4,'c3d2ff'),(6,1,'ffffff')):
        for L,k in P:
            c.move_to(*L[0])
            for q in L[1:]: c.line_to(*q)
            c.set_line_width(wd*w*k);c.set_line_join(1);c.set_line_cap(1);c.set_source_rgba(*hx(col,al*a));c.stroke()
def spark(c,x,y,r,a):
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,1,1,1,a);g.add_color_stop_rgba(.25,.75,.85,1,.6*a);g.add_color_stop_rgba(1,.5,.6,1,0);c.set_source(g);c.arc(x,y,r,0,7);c.fill()
def head(c,a,b,k,t0=0):
    if k<=0:return
    for s,y,col in((a,270,'ffffff'),(b,370,OR)):
        c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(92);w=c.text_extents(s)[4];q=min(1,960/w)
        c.save();c.translate(W/2,y);c.scale(q,q);c.move_to(-w/2,0);c.text_path(s);c.set_line_join(1);c.set_line_width(22);c.set_source_rgba(.03,.05,.12,.9*k);c.stroke_preserve();c.set_source_rgba(*hx(col,k));c.fill();c.restore()
def big(c,s,y,sz,col,k,sub=None):
    if k<=0:return
    c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(sz);w=c.text_extents(s)[4];c.save();c.translate(W/2,y);z=.85+.15*k;c.scale(z,z)
    c.move_to(-w/2,0);c.text_path(s);c.set_line_join(1);c.set_line_width(18);c.set_source_rgba(.03,.05,.12,.85*k);c.stroke_preserve();c.set_source_rgba(*hx(col,k));c.fill()
    c.restore()
    if sub: txt(c,sub,W/2,y+66,46,(1,1,1,k))
def on(t,a,b,f=.3): return ez((t-a)/f)*(1-ez((t-b)/f))
def rain(c,t,a):
    r=random.Random(1);c.set_line_width(3);c.set_source_rgba(.8,.86,1,.28*a)
    for _ in range(110):
        x=(r.random()*1500-t*900*(.7+.3*r.random()))%1500-200;y=(r.random()*2100+t*1500)%2100-100;c.move_to(x,y);c.line_to(x-22,y+58)
    c.stroke()
def arr(c,x,y,dx,dy,col,a,w=16):
    l=math.hypot(dx,dy);c.save();c.translate(x,y);c.rotate(math.atan2(dy,dx));c.set_source_rgba(*hx(col,a));c.set_line_cap(1);c.set_line_width(w);c.move_to(0,0);c.line_to(l-w*2,0);c.stroke();c.move_to(l,0);c.line_to(l-w*2.6,-w*1.7);c.line_to(l-w*2.6,w*1.7);c.close_path();c.fill();c.restore()
def pill(c,s,x,y,sz,bg,fg,k):
    if k<=0:return
    c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(sz);w=c.text_extents(s)[4]
    rr(c,x-w/2-28,y-sz*.95,w+56,sz*1.45,sz*.4);c.set_source_rgba(*hx(bg,k));c.fill();txt(c,s,x,y+sz*.1,sz,hx(fg,k))
A=[x[0] for x in T]   # start time of each narration line; S[i] = scene start
