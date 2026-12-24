from kit import *
import math
RED,GRN,WHT='ff3b3b','2ee66b','fff6e0'
_r=random.Random(21);STARS=[(_r.uniform(0,W),_r.uniform(0,1250),_r.uniform(1,3.2),_r.random()*7) for _ in range(170)]
TREES=[(_r.uniform(-20,W+20),_r.uniform(60,150)) for _ in range(46)]
def glow(c,x,y,r,col,a=1):
    if a<=0: return
    R_,G,B,_=hx(col)
    g=C.RadialGradient(x,y,0,x,y,r)
    for p,k,al in((0,1,1),(.09,.92,1),(.16,.25,.8),(.4,.05,.28),(1,0,0)): g.add_color_stop_rgba(p,R_+(1-R_)*k,G+(1-G)*k,B+(1-B)*k,al*a)
    c.set_source(g);c.arc(x,y,r,0,7);c.fill()
def night(c,t,top='060a1f',mid='14245a',low='3d4f8f',hills=1):
    c.set_source(lin(0,0,0,1300,(0,*hx(top)),(.6,*hx(mid)),(1,*hx(low))));c.paint()
    for x,y,r,p in STARS: c.arc(x,y,r,0,7);c.set_source_rgba(1,1,1,.45+.35*math.sin(t*1.3+p));c.fill()
    if hills:
        for (y0,amp,col) in((1190,60,'22305f'),(1265,45,'dfe8ff')):
            c.move_to(0,H)
            for q in range(0,W+31,30): c.line_to(q,y0+amp*math.sin(q*.006+y0)+amp*.4*math.sin(q*.013+1))
            c.line_to(W,H);c.close_path();c.set_source(lin(0,y0,0,H,(0,*hx(col)),(1,*hx('0c1433' if amp==60 else '51659f'))));c.fill()
        for x,h in TREES:
            b=1290+45*math.sin(x*.006+1265)+18*math.sin(x*.013+1);c.set_source_rgba(*hx('0b1534'))
            for q in range(3): w=h*(.2+.12*q);yy=b-h+h*.28*q;c.move_to(x,yy);c.line_to(x-w,yy+h*.45);c.line_to(x+w,yy+h*.45);c.close_path()
            c.fill()
def bodyc(c,x,y,r): 
    g=C.RadialGradient(x-r*.3,y-r*.45,r*.1,x,y,r*1.15);g.add_color_stop_rgba(0,*hx('9fb0dc'));g.add_color_stop_rgba(1,*hx('2c3a6e'));return g
def nose_on(c,x,y,s,rear=0,a=1,lights=1):
    """airliner seen from straight ahead (or from straight behind)"""
    c.save();c.translate(x,y);c.scale(s,s);c.push_group()
    c.move_to(-9,-60);c.line_to(-4,-232);c.line_to(4,-232);c.line_to(9,-60);c.close_path();c.set_source_rgba(*hx('5c6da8'));c.fill()
    for d in(-1,1):
        c.move_to(0,-44);c.line_to(d*165,-74);c.line_to(d*165,-67);c.line_to(0,-24);c.close_path();c.set_source_rgba(*hx('4a5a94'));c.fill()
        c.move_to(d*20,22);c.line_to(d*440,-46);c.line_to(d*456,-92);c.line_to(d*462,-92);c.line_to(d*449,-34);c.line_to(d*20,66);c.close_path();c.set_source(lin(0,-50,0,66,(0,*hx('8596cb')),(1,*hx('35457e'))));c.fill()
        ex,ey=d*172,62;c.arc(ex,ey,40,0,7);c.set_source(bodyc(c,ex,ey,40));c.fill();c.arc(ex,ey,30,0,7);c.set_source_rgba(*hx('0b1230'));c.fill()
        if not rear:
            for b in range(12): c.move_to(ex,ey);c.line_to(ex+29*math.cos(b*math.pi/6+.2),ey+29*math.sin(b*math.pi/6+.2))
            c.set_line_width(2.5);c.set_source_rgba(*hx('4a5a94'));c.stroke()
        c.arc(ex,ey,10,0,7);c.set_source_rgba(*hx('6f80ba'));c.fill()
    c.arc(0,10,74,0,7);c.set_source(bodyc(c,0,10,74));c.fill()
    if rear: c.arc(0,-12,34,0,7);c.set_source(bodyc(c,0,-12,34));c.fill()
    else:
        for d in(-1,1):
            c.move_to(d*3,-34);c.line_to(d*30,-31);c.line_to(d*36,-10);c.line_to(d*3,-12);c.close_path();c.move_to(d*34,-30);c.line_to(d*52,-22);c.line_to(d*56,-4);c.line_to(d*40,-9);c.close_path()
        c.set_source_rgba(*hx('ffdf9a'));c.fill()
    c.pop_group_to_source();c.paint_with_alpha(a);c.restore()
    if lights:
        if rear: glow(c,x,y-12*s,170*min(1,s+.25),WHT)
        else: glow(c,x-449*s,y-44*s,230*s,GRN);glow(c,x+449*s,y-44*s,230*s,RED)
def side(c,x,y,s,flip,col,t,a=1):
    c.save();c.translate(x,y);c.scale(-1 if flip else 1,1);c.push_group();plane(c,0,0,s,0,0,None,0,t)
    c.set_operator(C.OPERATOR_ATOP);c.set_source_rgba(*hx('131f4d',.66));c.paint();c.set_operator(C.OPERATOR_OVER)
    for k in range(24): rr(c,(-270+k*24)*s,-22*s,11*s,17*s,5*s);c.set_source_rgba(*hx('ffdf9a'));c.fill()
    c.pop_group_to_source();c.paint_with_alpha(a);c.restore()
    lx=x+(-1 if flip else 1)*-196*s;glow(c,lx,y+136*s,190*s+20,col)
def top(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s)
    for d in(-1,1):
        c.move_to(d*14,-70);c.line_to(d*250,95);c.line_to(d*250,128);c.line_to(d*14,60);c.close_path();c.set_source(lin(0,-70,0,128,(0,*hx('e6ecfb')),(1,*hx('9aaad6'))));c.fill()
        rr(c,d*92-15,-52,30,66,13);c.set_source_rgba(*hx('6f80ba'));c.fill()
        c.move_to(d*8,196);c.line_to(d*88,246);c.line_to(d*88,266);c.line_to(d*6,246);c.close_path();c.set_source_rgba(*hx('b9c6ea'));c.fill()
    c.move_to(0,-290);c.curve_to(26,-270,32,-220,32,-180);c.line_to(32,120);c.curve_to(30,190,14,250,0,282);c.curve_to(-14,250,-30,190,-32,120);c.line_to(-32,-180);c.curve_to(-32,-220,-26,-270,0,-290);c.close_path()
    c.set_source(lin(-32,0,32,0,(0,*hx('c4d0ee')),(.5,*hx('ffffff')),(1,*hx('b3c1e6'))));c.fill()
    c.move_to(-20,-238);c.curve_to(-10,-254,10,-254,20,-238);c.line_to(17,-222);c.line_to(-17,-222);c.close_path();c.set_source_rgba(*hx('1b2942'));c.fill()
    c.move_to(-4,180);c.line_to(4,180);c.line_to(3,280);c.line_to(-3,280);c.close_path();c.set_source_rgba(*hx('6f80ba'));c.fill();c.restore()
def wedge(c,x,y,a0,a1,R_,col,k):
    if k<=0: return
    r,g,b,_=hx(col);G=C.RadialGradient(x,y,10,x,y,R_);G.add_color_stop_rgba(0,r,g,b,.62*k);G.add_color_stop_rgba(1,r,g,b,.04*k)
    c.move_to(x,y);c.arc(x,y,R_*(.5+.5*k),math.radians(a0),math.radians(a1));c.close_path();c.set_source(G);c.fill()
def yousee(c,k,cols,x=W/2,y=235):
    """quiz card: only what your eye sees"""
    if k<=0: return
    rr(c,x-300,y,600,200,34);c.set_source_rgba(.01,.02,.07,.9*k);c.fill_preserve();c.set_line_width(5);c.set_source_rgba(1,1,1,.75*k);c.stroke()
    txt(c,'YOU SEE',x,y+58,40,(1,1,1,k));n=len(cols)
    for j,q in enumerate(cols): glow(c,x+(j-(n-1)/2)*230,y+128,82,q,k)
def scene(c,t,i):
    k=t-S[i]
    if i==0:
        night(c,t);u=t/S[1];s=.50+.52*u**1.5
        for d,col in((-1,GRN),(1,RED)): glow(c,540+d*449*s,820-44*s,(560)*s,col,.55)
        nose_on(c,540,820,s,0,.35+.65*ez(t/1.6));head(c,'Is that plane','coming at you?',1)
    elif i==1:
        c.set_source(lin(0,0,0,H,(0,*hx('0a1238')),(1,*hx('1a2b6b'))));c.paint();c.set_line_width(2);c.set_source_rgba(.6,.75,1,.10)
        for R_ in range(120,1300,120): c.arc(540,770,R_,0,7);c.stroke()
        x,y=540,770;a=[ez((t-A[1]-d)/.35) for d in(1.35,2.5,3.6)]
        wedge(c,x-20,y,160,270,520,RED,a[0]);wedge(c,x+20,y,-90,20,520,GRN,a[1]);wedge(c,x,y+30,20,160,500,WHT,a[2])
        top(c,x,y,1.12)
        glow(c,x-280,y+118,120,RED,a[0]);glow(c,x+280,y+118,120,GRN,a[1]);glow(c,x,y+314,120,WHT,a[2])
        pill(c,'LEFT',215,520,50,RED,'ffffff',a[0]);pill(c,'RIGHT',865,520,50,GRN,'06270f',a[1]);pill(c,'BACK',540,1215,50,WHT,'16203a',a[2])
        txt(c,'THE COLOR CODE',W/2,320,74,(1,1,1,ez((k-.1)/.3)))
    elif i in(2,3):
        fl=i==2;night(c,t,*(('0a0a22','2b2158','6b4a86') if fl else ('04121c','0d3b4d','2f7a80')));d=S[i+1]-S[i];u=k/d
        x=(650-220*u) if fl else (430+220*u);col=RED if fl else GRN;dk=ez((t-A[i]-(1.0 if fl else .75))/.5)
        side(c,x,820,.92,fl,col,t,dk);yousee(c,ez(k/.2),[col])
        kk=ez((t-A[i]-(2.6 if fl else 1.4))/.25);sg=-1 if fl else 1
        pill(c,'CROSSING RIGHT TO LEFT' if fl else 'CROSSING LEFT TO RIGHT',540,545,48,'ffffff','16203a',kk);arr(c,540-sg*190,1080,sg*380,0,col,kk,24)
    elif i==4:
        night(c,t,'020617','0c1a44','26356e');u=k/(S[5]-S[4]);s=.95*(1-u)**1.3+.22
        nose_on(c,540+60*u,850-90*u,s,1,ez((t-A[4]-1.0)/.5));yousee(c,ez(k/.2),[WHT]);pill(c,'FLYING AWAY',540,545,54,WHT,'16203a',ez((t-A[4]-1.7)/.25))
    elif i==5:
        night(c,t,'12051f','3b1245','8a3a55');u=k/(S[6]-S[5]);s=.24+.80*u**1.8;x,y=540,790+40*u
        nose_on(c,x,y,s,0,1);yousee(c,ez(k/.2),[GRN,RED]);pill(c,'COMING TOWARD YOU',540,545,54,'ffb020','16203a',ez((t-A[5]-2.35)/.25))
        q=ez((t-A[5]-1.1)/.25);
        pill(c,'YOUR LEFT',245,1130,42,GRN,'06270f',q);pill(c,'YOUR RIGHT',825,1130,42,RED,'ffffff',q)
    elif i==6:
        c.set_source(lin(0,0,0,1000,(0,*hx('102a3a')),(.7,*hx('3f7280')),(1,*hx('d9b98a'))));c.paint()
        g=C.RadialGradient(850,590,60,850,590,420);g.add_color_stop_rgba(0,1,.95,.8,.5);g.add_color_stop_rgba(1,1,.95,.8,0);c.set_source(g);c.paint();c.arc(850,590,66,0,7);c.set_source_rgba(*hx('fff3d6'));c.fill()
        bob=9*math.sin(t*1.6);c.save();c.translate(540,975+bob);c.rotate(.018*math.sin(t*1.2));c.scale(1.0,1.0)
        for q in range(9):
            v=((t*.22+q/9)%1);c.arc(-30-230*v,-430-170*v,30+66*v,0,7);c.set_source_rgba(.13,.15,.19,.5*(1-v));c.fill()
        c.rectangle(-5,-500,10,330);c.set_source_rgba(*hx('4a3020'));c.fill();c.rectangle(-130,-400,260,9);c.fill()
        c.set_line_width(2.5);c.set_source_rgba(.12,.1,.1,.8)
        for d in(-1,1): c.move_to(0,-490);c.line_to(d*215,-95);c.stroke()
        rr(c,-46,-420,40,300,6);c.set_source(lin(-46,0,-6,0,(0,*hx('4b4f57')),(1,*hx('15181d'))));c.fill();rr(c,-52,-424,52,26,5);c.set_source_rgba(*hx('b5372c'));c.fill()
        for d in(-1,1):  # paddle boxes
            c.move_to(d*140,90);c.line_to(d*140,-60);c.curve_to(d*150,-130,d*255,-130,d*262,-60);c.line_to(d*262,90);c.close_path();c.set_source(lin(0,-130,0,90,(0,*hx('e9dcc0')),(1,*hx('8d7a5c'))));c.fill()
            for q in range(5): c.rectangle(d*201-54,-44+q*27,108,7);c.set_source_rgba(*hx('5b4630'));c.fill()
        c.move_to(-165,-90);c.curve_to(-150,30,-80,130,0,170);c.curve_to(80,130,150,30,165,-90);c.curve_to(80,-122,-80,-122,-165,-90);c.close_path();c.set_source(lin(-165,0,165,0,(0,*hx('15181d')),(.5,*hx('4d535e')),(1,*hx('15181d'))));c.fill()
        c.move_to(-165,-90);c.curve_to(-80,-122,80,-122,165,-90);c.set_line_width(12);c.set_source_rgba(*hx('e9dcc0'));c.stroke();c.move_to(0,-112);c.line_to(0,165);c.set_line_width(7);c.set_source_rgba(*hx('0d0f13'));c.stroke()
        q=ez((t-A[6]-1.9)/.4)*(.9+.1*math.sin(t*9));glow(c,-201,-132,150,GRN,q);glow(c,201,-132,150,RED,q);glow(c,0,-470,110,WHT,q);c.restore()
        for j,(yy,col) in enumerate(((1000,'2c5a66'),(1050,'1f4653'),(1115,'15333f'))):
            c.move_to(0,H)
            for q in range(0,W+21,20): c.line_to(q,yy+14*math.sin(q*.014+t*(1.6+.4*j)+j*2))
            c.line_to(W,H);c.close_path();c.set_source_rgba(*hx(col));c.fill()
        big(c,'1840s',330,170,'fff3d6',ez((t-A[6]-3.9)/.25),'steamships, red and green')
    else:
        night(c,t,'070b24','1b2a63','5a5f9d',0)
        for q in range(4): c.save();c.translate((q*330-k*26)%1500-350,900+40*(q%2));c.scale(1.2,1);c.set_source_surface(DK[q]);c.paint_with_alpha(.55);c.restore()
        x,y=300+100*k,740-10*k;side(c,x,y,.42,0,GRN,t);p=((t-A[7]-.35)%1.0);f=math.exp(-p*9) if t>A[7]+.35 else 0
        for lx,ly in((x-205*.42,y+128*.42),(x-470*.42,y-30*.42)): glow(c,lx,ly,210,'ffffff',f)
        # our cockpit
        c.set_source_rgba(*hx('0a0d1c'));c.rectangle(0,0,W,200);c.fill()
        for pts_ in(((0,180),(1080,180),(1080,235),(0,235)),((0,0),(70,0),(40,1130),(0,1130)),((1080,0),(1010,0),(1040,1130),(1080,1130))):
            c.move_to(*pts_[0]);[c.line_to(*p_) for p_ in pts_[1:]];c.close_path();c.set_source_rgba(*hx('0a0d1c'));c.fill()
        c.move_to(0,1080);c.curve_to(250,1000,830,1000,1080,1080);c.line_to(W,H);c.line_to(0,H);c.close_path();c.set_source(lin(0,1020,0,1500,(0,*hx('1a2038')),(1,*hx('080a16'))));c.fill()
        for q in range(3):
            sx=130+q*290;rr(c,sx,1115,240,165,16);c.set_source_rgba(*hx('03060f'));c.fill_preserve();c.set_line_width(4);c.set_source_rgba(*hx('46507a'));c.stroke()
            if q==0:
                c.save();rr(c,sx+8,1123,224,149,12);c.clip();c.rectangle(sx,1115,240,85);c.set_source_rgba(*hx('2f7fd0'));c.fill();c.rectangle(sx,1200,240,90);c.set_source_rgba(*hx('8a5a34'));c.fill();c.restore();c.rectangle(sx+60,1196,120,7);c.set_source_rgba(1,1,1,1);c.fill()
            elif q==1:
                for R_ in(40,75): c.arc(sx+120,1255,R_,math.pi,2*math.pi);c.set_line_width(3);c.set_source_rgba(*hx('5be08a',.8));c.stroke()
                c.arc(sx+150,1190,7,0,7);c.set_source_rgba(*hx('8fe3ff'));c.fill()
            else:
                for m in range(4): rr(c,sx+30+m*48,1255-60-14*math.sin(m*2+t),26,60+14*math.sin(m*2+t),4);c.set_source_rgba(*hx('5be08a'));c.fill()
        pill(c,'STROBES',540,330,64,'ffffff','16203a',ez((t-A[7]-1.3)/.25))
        kk=ez((t-A[7]-2.6)/.3);c.arc(x-20,y,230,0,7);c.set_line_width(6);c.set_dash([24,16],-t*40);c.set_source_rgba(*hx('ffb020',kk));c.stroke();c.set_dash([])
        pill(c,'SPOTTED',x-20,y-260,44,'ffb020','16203a',kk)
GROUP=[0,1,2,3,4,5,6,7]
