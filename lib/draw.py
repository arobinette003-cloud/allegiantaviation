import cairocffi as C, json, math, random, re, sys, subprocess, os, numpy as np, cv2
W,H,F=1080,1920,30
T=json.load(open(os.environ.get('TJ','t.json'))); END=T[-1][1]+.7
S=[t[0]-.14 for t in T]; S[0]=0
def cl(x,a=0,b=1): return max(a,min(b,x))
def ez(x): x=cl(x); return x*x*(3-2*x)
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def lin(x0,y0,x1,y1,*st):
    g=C.LinearGradient(x0,y0,x1,y1)
    for s in st: g.add_color_stop_rgba(*s)
    return g
def hx(h,a=1): return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))+(a,)
def txt(c,s,x,y,sz,col,al=.5,bold=True):
    c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL);c.set_font_size(sz)
    w=c.text_extents(s)[4];c.move_to(x-w*al,y);c.set_source_rgba(*col);c.show_text(s);c.new_path();return w
def surf(a):  # premultiplied BGRA uint8
    a=np.ascontiguousarray(a);return C.ImageSurface.create_for_data(bytearray(a.tobytes()),C.FORMAT_ARGB32,a.shape[1],a.shape[0])
rng=np.random.default_rng(4)
def cloud(w,h,sd,tint=(1,1,1)):
    r=np.random.default_rng(sd);m=np.zeros((h,w),np.uint8)
    for i in range(16):
        x=int(w*(.18+.64*r.random()));k=1-abs(x/w-.5)*1.7;R=int(h*.27*k*(.6+.5*r.random()))+8
        cv2.circle(m,(x,int(h*.68-R*.55)),R,255,-1)
    cv2.ellipse(m,(w//2,int(h*.68)),(int(w*.4),int(h*.1)),0,0,360,255,-1)
    m=cv2.GaussianBlur(m,(0,0),h*.045)
    sh=np.linspace(1,.80,h)[:,None]; o=np.zeros((h,w,4),np.uint8);f=m/255.
    o[...,3]=m;o[...,0]=f*255*np.minimum(1,sh+.06);o[...,1]=f*255*sh;o[...,2]=f*250*sh
    for i in range(3): o[...,i]=o[...,i]*tint[i]
    return surf(o)
CL=[cloud(520,240,i) for i in range(4)]
def frost():
    n=np.zeros((840,600),np.float32)
    for s,a in((60,1),(20,.5),(6,.25)): 
        q=cv2.GaussianBlur(rng.random((840,600)).astype(np.float32),(0,0),s);q=(q-q.min())/(q.max()-q.min());n+=a*q
    n=n/n.max();al=.62+.36*n;o=np.zeros((840,600,4),np.uint8)
    for i,v in enumerate((250,240,228)):o[...,i]=al*v
    o[...,3]=al*255;return surf(o)
FR=frost()
CX,CY=540,730; WX,WY,WW,WH=CX-270,CY-390,540,780; HX,HY=CX,CY+318
def sky(c,x,y,w,h,t,k=1):
    c.set_source(lin(0,y,0,y+h,(0,*hx('1c62b8')),(.55,*hx('6fb4ea')),(1,*hx('dcefFA'.lower()))));c.rectangle(x,y,w,h);c.fill()
    for i,(cy,sc,v) in enumerate(((.30,.55,14),(.52,.8,26),(.72,1.15,44),(.86,1.5,70))):
        for j in(0,1):
            span=w+900;px=(i*330+j*span/2-v*t)%span-700
            c.save();c.translate(x+px,y+h*cy-120*sc);c.scale(sc,sc);c.set_source_surface(CL[(i+j)%4]);c.paint_with_alpha(.92);c.restore()
def front(c,t,zoom,ring,fog):
    c.save();c.translate(HX,HY);c.scale(zoom,zoom);c.translate(-HX,-HY)
    c.set_source(lin(0,0,W,0,(0,*hx('17233a')),(.5,*hx('2a3b5a')),(1,*hx('17233a'))));c.rectangle(-W,-H,3*W,3*H);c.fill()
    for i,(d,col) in enumerate(((64,'33476a'),(50,'1d2b45'),(28,'3d5379'),(12,'0d1626'))):
        rr(c,WX-d,WY-d,WW+2*d,WH+2*d,205+d);c.set_source_rgba(*hx(col));c.fill()
    c.save();rr(c,WX,WY,WW,WH,205);c.clip();sky(c,WX,WY,WW,WH,t+3)
    # wing
    c.move_to(WX+WW+10,WY+590);c.line_to(WX+150,WY+470);c.line_to(WX+128,WY+418);c.line_to(WX+112,WY+420);c.line_to(WX+128,WY+484);c.line_to(WX+WW+10,WY+700);c.close_path()
    c.set_source(lin(0,WY+470,0,WY+690,(0,*hx('f4f7fb')),(1,*hx('8fa3bb'))));c.fill()
    c.move_to(WX+140,WY+481);c.line_to(WX+WW+10,WY+650);c.set_line_width(3);c.set_source_rgba(.3,.4,.52,.55);c.stroke()
    if fog<1:
        c.save();c.translate(WX-30,WY-30);R=fog*1000
        g=C.RadialGradient(HX-WX+30,HY-WY+30,max(0,R-190),HX-WX+30,HY-WY+30,R+1);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,0,0,0,1)
        c.set_source_surface(FR);c.mask(g);c.restore()
    c.move_to(WX+60,WY);c.line_to(WX+230,WY);c.line_to(WX-20,WY+520);c.line_to(WX-20,WY+260);c.close_path();c.set_source_rgba(1,1,1,.09);c.fill()
    c.restore()
    c.arc(HX,HY,11,0,7);c.set_source_rgba(*hx('0d1a2e'));c.fill();c.arc(HX,HY,11,0,7);c.set_line_width(3);c.set_source_rgba(1,1,1,.9);c.stroke()
    if ring>0:
        for p in(0,.5):
            q=(t*.8+p)%1;c.arc(HX,HY,18+62*q,0,7);c.set_line_width(7*(1-q)+1);c.set_source_rgba(*hx('ffb020',ring*(1-q)));c.stroke()
        c.arc(HX,HY,34,0,7);c.set_line_width(6);c.set_source_rgba(*hx('ffb020',ring));c.stroke()
    c.restore()
# ---- cross-section
PX=[300,520,740];PW=[16,40,48];Y0,Y1=430,1130;HoleY=1010
rnd=random.Random(3)
def pts(n,x0,x1,y0,y1): return [(rnd.uniform(x0,x1),rnd.uniform(y0,y1),rnd.random()*7,rnd.random()) for _ in range(n)]
D1=pts(95,20,280,450,1110);D2=pts(60,336,505,450,1110);D3=pts(48,578,722,450,1110)
def dot(c,x,y,a,r=8):
    c.arc(x,y,r,0,7);c.set_source_rgba(*hx('ffc45a',a));c.fill()
def arrow(c,x,y,L,a):
    c.set_source_rgba(1,1,1,a);c.set_line_width(12);c.set_line_cap(1);c.move_to(x,y);c.line_to(x+L-22,y);c.stroke();c.move_to(x+L,y);c.line_to(x+L-34,y-24);c.line_to(x+L-34,y+24);c.close_path();c.fill()
def cross(c,t):
    s2,s3,s4,s5=S[1],S[2],S[3],S[4]
    c.set_source_rgba(*hx('101b30'));c.paint()
    c.save();c.rectangle(0,Y0-20,W,Y1-Y0+40);c.clip()
    c.set_source(lin(0,0,PX[2],0,(0,*hx('33476a')),(1,*hx('24344f'))));c.rectangle(0,0,PX[2],H);c.fill()
    c.save();c.rectangle(PX[2],Y0-20,W-PX[2],Y1-Y0+40);c.clip();sky(c,PX[2],Y0-20,W-PX[2],Y1-Y0+40,t*2.5);c.restore();c.restore()
    fail=ez((t-(T[4][0]+1.75))/.5)
    on=ez((t-s3)/.6); wob=lambda p,q:(p[0]+9*math.sin(t*2.6+p[2]),p[1]+9*math.cos(t*2.2+p[2]*1.7))
    for p in D1: dot(c,*wob(p,0),on*.95)
    for p in D2: dot(c,*wob(p,0),on*.95)
    for p in D3:
        k=ez((t-(T[3][0]+2.0)-p[3]*1.3)/.7);x,y=wob(p,0);u=ez(k)
        x0,y0=PX[1]-10,HoleY;xx=x0+(x-x0)*u;yy=y0+(y-y0)*u**2
        if fail>0: xx+=fail**2*900*(.5+p[3])
        if k>0: dot(c,xx,yy,min(1,k*3)*(1 if xx<W+20 else 0))
    # hull structure
    for y,h in((Y0-90,90),(Y1,90)):
        c.set_source(lin(0,y,0,y+h,(0,*hx('8496b0')),(1,*hx('55677f'))));rr(c,PX[1]-26,y,PX[2]+PW[2]-PX[1]+52,h,18);c.fill()
    sep=[ez((t-s2-i*.16)/.55) for i in range(3)]
    load=ez((t-(T[3][0]+3.6))/.6)*(1-fail); mid=max(ez((t-(T[3][0]+.2))/.4)*(1-ez((t-(T[3][0]+2.4))/.5))*.6, ez((t-T[4][0])/.4)*.45, fail)
    cov=ez((t-(T[1][0]+2.3))/.3)*(1-ez((t-s3)/.3))
    glow=[cov,mid,load]
    for i in range(3):
        a=sep[i];x=PX[i]+(1-a)*260;w=PW[i];y0,y1=(Y0+34,Y1-34) if i==0 else (Y0,Y1)
        b=0
        if i==2 and fail>0: a*=1-ez((t-(T[4][0]+2.1))/.5)
        g=glow[i];col='ffb020'
        if g>.02:
            for q in(44,28,14): rr(c,x-q,y0-q*.3,w+2*q,y1-y0+q*.6,14+q*.5);c.set_source_rgba(*hx(col,.13*g*a));c.fill()
        c.set_source(lin(x,0,x+w,0,(0,.80,.92,1,.85*a),(.5,.62,.82,.96,.6*a),(1,.85,.95,1,.9*a)))
        if i==1:
            for ya,yb in((y0,HoleY-15),(HoleY+15,y1)): c.rectangle(x,ya,w,yb-ya)
        else: rr(c,x,y0,w,y1-y0,7)
        c.fill()
        if g>.02:
            c.set_source_rgba(*hx(col,.72*g*a))
            if i==1:
                for ya,yb in((y0,HoleY-15),(HoleY+15,y1)): c.rectangle(x,ya,w,yb-ya)
            else: rr(c,x,y0,w,y1-y0,7)
            c.fill()
        if i==2 and fail>0:
            c.set_source_rgba(.1,.12,.2,a);c.set_line_width(5);r=random.Random(9)
            for k in range(7):
                yy=y0+60+k*90;c.move_to(x,yy)
                for m in range(1,4): c.line_to(x+w*m/3,yy+r.uniform(-34,34))
            c.stroke()
        if a>0 or i==2:
            lab=('INNER','MIDDLE','OUTER')[i];hl=max(g,0);cc=[1+(hx('ffb020')[k]-1)*hl for k in range(3)]
            txt(c,lab,PX[i]+w/2,300,38,(*cc,sep[i]*(1 if i<2 else 1-.65*fail)))
            c.set_source_rgba(*cc,sep[i]*.5);c.set_line_width(3);c.move_to(PX[i]+w/2,316);c.line_to(PX[i]+w/2,334);c.stroke()
    # hole highlight
    h=ez((t-T[3][0]-.2)/.3)*(1-ez((t-T[3][0]-4)/.5))
    if h>0:
        c.arc(PX[1]+PW[1]/2,HoleY,42+4*math.sin(t*7),0,7);c.set_line_width(7);c.set_source_rgba(1,1,1,h);c.stroke()
    # arrows push
    pa=on*(1-ez((t-S[3])/.4))
    if pa>0:
        for y in(560,730,900): arrow(c,60+26*math.sin(t*5),y,170,pa)
    if load>.02:
        for y in(560,730,900): arrow(c,598+10*math.sin(t*6),y,125,load)
    if fail>.02:
        for y in(560,730,870): arrow(c,370+10*math.sin(t*6),y,130,fail)
    txt(c,'CABIN',44,Y1-6+70,40,(1,1,1,.85),0);txt(c,'OUTSIDE',W-44,Y1-6+70,40,(1,1,1,.85),1)
# captions
CAP=[]
for a,b,s in T:
    ch=[];cur=[]
    for w in s.split():
        if cur and len(' '.join(cur+[w]))>21: ch.append(' '.join(cur));cur=[]
        cur.append(w)
        if w[-1] in '.?!' or (w[-1]==',' and len(' '.join(cur))>9): ch.append(' '.join(cur));cur=[]
    if cur: ch.append(' '.join(cur))
    for j in range(len(ch)-1,0,-1):
        if len(ch[j])<8 and ch[j-1][-1] not in '.?!,' and len(ch[j-1]+ch[j])<27: ch[j-1]+=' '+ch.pop(j)
    n=[len(x)+(5 if x[-1] in'.?!' else 2 if x[-1]==',' else 0) for x in ch];tt=a
    for x,k in zip(ch,n): d=(b-a)*k/sum(n);CAP.append([tt,tt+d,x]);tt+=d
for i in range(len(CAP)-1): CAP[i][1]=CAP[i+1][0]
def caption(c,t):
    for a,b,s in CAP:
        if a<=t<b+(.5 if b==CAP[-1][1] else 0):
            k=ez((t-a)/.12);c.save();c.translate(W/2,1400);z=.9+.1*k;c.scale(z,z)
            c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(76);w=c.text_extents(s)[4];q=min(1,880/w);c.scale(q,q)
            c.move_to(-w/2,0);c.text_path(s);c.set_line_join(1);c.set_line_width(20);c.set_source_rgba(.03,.06,.12,.95);c.stroke_preserve();c.set_source_rgba(1,1,1,1);c.fill();c.restore()
def scene(c,t):
    if t<S[1]: front(c,t,1+.32*ez(t/S[1]),ez((t-.35)/.3),1)
    elif t<S[5]: cross(c,t)
    else:
        z=1.12-.12*ez((t-S[5])/(END-S[5])); front(c,t,z,ez((t-S[6])/.3),ez((t-S[5]-.7)/2.4))
def frame(t):
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H);c=C.Context(s);scene(c,t)
    for k in(1,5):   # short cross-dissolve at the two view changes
        d=(t-S[k])/.25
        if 0<=d<1:
            c.push_group();scene(c,S[k]-1e-3);c.pop_group_to_source();c.paint_with_alpha(1-d)
    caption(c,t);return s
if __name__=='__main__':
    if sys.argv[1]=='s':
        for t in map(float,sys.argv[2:]): frame(t).write_to_png(f's_{t:05.1f}.png')
    else:
        i,n=int(sys.argv[2]),int(sys.argv[3]);N=round(END*F);a,b=N*i//n,N*(i+1)//n
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgra -s {W}x{H} -r {F} -i - -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 18 -preset veryfast -threads 1 -pix_fmt yuv420p tmp{i}.mp4'.split(),stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(frame(f/F).get_data())
        p.stdin.close();sys.exit(p.wait() or os.rename(f'tmp{i}.mp4',f'part{i}.mp4'))
