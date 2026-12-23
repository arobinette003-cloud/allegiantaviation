from kit import *
# ================= GLIDE
def fan(c,x,y,R,ang,sp):
    for r,col in((R*1.26,'c9d3e0'),(R*1.17,'f5f8fc'),(R*1.06,'6f8099'),(R,'0c1322')): c.arc(x,y,r,0,7);c.set_source_rgba(*hx(col));c.fill()
    n=22
    for b in range(n):
        c.save();c.translate(x,y);c.rotate(ang+b*2*math.pi/n);c.move_to(R*.24,-R*.03);c.curve_to(R*.5,-R*.16,R*.8,-R*.13,R*.97,-R*.02);c.line_to(R*.95,R*.13);c.curve_to(R*.75,R*.06,R*.5,R*.03,R*.24,R*.06);c.close_path()
        c.set_source(lin(R*.2,-R*.1,R*.9,R*.12,(0,*hx('4c5d78')),(.6,*hx('9fb0c8')),(1,*hx('33425c'))));c.fill();c.restore()
    if sp>.05: c.arc(x,y,R*.97,0,7);c.set_source_rgba(.5,.6,.74,.6*sp);c.fill()
    c.arc(x,y,R*.27,0,7);c.set_source(lin(x-R*.2,y-R*.2,x+R*.2,y+R*.2,(0,*hx('5b6c88')),(1,*hx('1a2438'))));c.fill()
    c.save();c.translate(x,y);c.rotate(ang);c.arc(0,0,R*.14,.2,4.2);c.set_line_width(R*.045);c.set_line_cap(1);c.set_source_rgba(1,1,1,.95);c.stroke();c.restore()
def fang(t): # decelerates 0.5..3.4
    u=max(0,min(t,3.6)-.4);return 9*min(t,.4)+9*(u-u*u/6.4)+.12*t
def gplane(c,x,y,s,rot,t): plane(c,x,y,s,rot,0,None,0,t)
def glide(c,t,i):
    if i==0:
        field(c,t,DAY,CL,DR);fan(c,540,825,335,fang(t),1-ez((t-.4)/1.8));head(c,'What if BOTH','engines fail?',1)
        for q,x in((0,330),(1,750)):
            k=ez((t-.7-.35*q)/.15);pill(c,f'ENGINE {q+1} OFF',x,1255,42,'e23b3b','ffffff',k)
    elif i in(1,2,3):
        field(c,t,DAY,CL,DR);k3=ez((t-A[3]-.3)/1.0);y=800+12*math.sin(t*1.6)+50*k3
        if i>=2:
            for q in range(7):
                yy=(610,650,700,880,985,1040,1090)[q];a=ez((t-A[2])/.4)*.75*(1-.6*k3);u=(t*1.1+q*.37)%1;c.set_line_width(7);c.set_line_cap(1);c.set_source_rgba(1,1,1,a*math.sin(math.pi*u));xx=1150-u*1350;c.move_to(xx,yy+k3*50);c.line_to(xx+190,yy+k3*50);c.stroke()
        gplane(c,540,y,1.04,.03+.10*k3,t)
        if i==1: big(c,'GLIDER MODE',330,110,OR,ez((t-A[1]-.75)/.2))
        if i==2:
            k=on(t,A[2]+.3,S[3]-.2);
            for x in(400,540,680): arr(c,x,y-75,0,-190*ez((t-A[2]-.3)/.5)-20,'5be08a',k)
            pill(c,'LIFT',540,y-320,64,'5be08a','0f2a1a',k)
        if i==3:
            k=ez((t-A[3]-.5)/.3);arr(c,860,y+100,150,95,OR,k,18);pill(c,'NOSE DOWN = SPEED',540,450,54,OR,'16203a',k)
    elif i in(4,5):
        c.set_source(lin(0,0,0,1250,(0,*hx('1553a5')),(1,*hx('bfe0f7'))));c.paint()
        for q,(x,y,s) in enumerate(((60,480,.6),(560,420,.8),(700,800,.5))): c.save();c.translate(x-t*10+130,y);c.scale(s,s);c.set_source_surface(CL[q]);c.paint_with_alpha(.8);c.restore()
        c.rectangle(0,1120,W,H);c.set_source(lin(0,1120,0,1500,(0,*hx('4f9a5b')),(.5,*hx('1f4d3a')),(1,*hx('12281f'))));c.fill()
        x0,y0,x1,y1=130,600,950,1115
        if i==4:
            u=ez((t-A[4]-.2)/3.3);ya,yb=1010,1090;pw=820/15
            for q in range(15):
                kk=ez((u*15-q)/.6);rr(c,130+q*pw+3,1132,pw-6,46,8);c.set_source_rgba(*(hx(OR,kk) if kk>0 else (1,1,1,0)));c.fill()
            c.set_dash([18,16]);c.set_line_width(7);c.set_source_rgba(1,1,1,.9);c.move_to(130,1120-pw);c.line_to(130+820*u,1120-pw+pw*u);c.stroke();c.set_dash([])
            c.set_line_width(7);c.set_source_rgba(*hx('e23b3b'));c.move_to(130,1120-pw);c.line_to(130,1118);c.stroke();pill(c,'1 mile',130,1015,36,'e23b3b','ffffff',1)
            gplane(c,130+820*u,1120-pw+pw*u-42,.2,.066,t)
            big(c,f'{max(1,round(15*u))} miles forward',470,104,OR,ez((t-A[4]-.3)/.3),'for every 1 mile down')
        else:
            u=ez((t-A[5]-.2)/2.6);yy=1000
            c.set_dash([18,16]);c.set_line_width(7);c.set_source_rgba(1,1,1,.9);c.move_to(130,760);c.line_to(130+820*u,760+350*u);c.stroke();c.set_dash([])
            gplane(c,130+820*u,760+350*u-36,.24,.15,t);pill(c,'35,000 ft',185,690,40,'16203a','ffffff',1)
            big(c,f'~{round(100*u)} miles',470,150,OR,1,'with no engine power');txt(c,'Height not to scale',W/2,1225,32,(1,1,1,.8),bold=False)
    else:
        # chart-like sea
        c.set_source(lin(0,0,0,H,(0,*hx('0d3a63')),(1,*hx('0a2744'))));c.paint();c.set_line_width(2);c.set_source_rgba(.6,.85,1,.13)
        for q in range(-1,9): c.move_to(0,q*230+60);c.curve_to(360,q*230+20,720,q*230+20,W,q*230+60);c.move_to(q*160,0);c.line_to(q*160,H)
        c.stroke()
        isl=((770,900,120,46,.3),(610,1010,60,24,-.2),(930,1050,52,22,.5))
        for x,y,a,b,ro in isl:
            for g,col in((16,'2c6f95'),(0,'5a9a5e')):
                c.save();c.translate(x,y);c.rotate(ro);c.move_to(a+g,0)
                for q in range(1,41):
                    th=q*math.pi/20;m=1+.09*math.sin(3*th+x)+.06*math.sin(5*th);c.line_to((a+g)*m*math.cos(th),(b+g)*m*math.sin(th))
                c.close_path();c.restore();c.set_source_rgba(*hx(col));c.fill()
        c.save();c.translate(800,885);c.rotate(.3);rr(c,-52,-7,104,14,3);c.set_source_rgba(*hx('20262e'));c.fill();c.restore()
        pill(c,'AZORES',800,995,38,'16203a','ffffff',1)
        u0=ez((t-S[6])/5.6);u1=ez((t-A[7]-.2)/2.6);path=lambda v:((1-v)**2*-80+2*v*(1-v)*300+v*v*790,(1-v)**2*560+2*v*(1-v)*560+v*v*882)
        v=.58*u0+.42*u1
        for a,b,col in((0,min(v,.58),'ffffff'),(.58,v,OR)):
            if b>a:
                c.set_dash([20,16] if a==0 else []);c.set_line_width(8);c.set_source_rgba(*hx(col));c.move_to(*path(a))
                for q in range(1,31): c.line_to(*path(a+(b-a)*q/30))
                c.stroke();c.set_dash([])
        x,y=path(v);x2,y2=path(min(1,v+.01));x3,y3=path(max(0,v-.01));an=math.atan2(y2-y3,x2-x3);c.save();c.translate(x,y);c.rotate(an);z=.62-.2*ez((v-.75)/.25);c.scale(z,z)
        for off,al in((26,.25),(0,1)): # top view
            c.save();c.translate(-off*.3,off);c.set_source_rgba(*((0,0,0,al) if off else hx('f6f9fc')))
            c.move_to(110,0);c.curve_to(104,-14,90,-15,70,-15);c.line_to(35,-15);c.line_to(-30,-120);c.line_to(-52,-120);c.line_to(-18,-15);c.line_to(-80,-11);c.line_to(-112,-46);c.line_to(-126,-46);c.line_to(-110,0)
            c.line_to(-126,46);c.line_to(-112,46);c.line_to(-80,11);c.line_to(-18,15);c.line_to(-52,120);c.line_to(-30,120);c.line_to(35,15);c.line_to(70,15);c.curve_to(90,15,104,14,110,0);c.close_path();c.fill();c.restore()
        c.restore()
        if i==6: big(c,'2001',330,170,'ffffff',ez((t-A[6]-1)/.25),'Air Transat Flight 236');pill(c,'OUT OF FUEL',300,770,46,'e23b3b','ffffff',ez((t-A[6]-3.6)/.2))
        else:
            k2=ez((t-A[7]-4.1)/.25);big(c,f'{round(75*u1)} miles',330,160,OR,1-k2,'gliding, no engines');big(c,'306 of 306',330,160,'5be08a',k2,'survived')
scene=glide
GROUP=[0,1,1,1,4,5,6,6]
