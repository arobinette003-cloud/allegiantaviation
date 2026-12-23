from kit import *
# ================= LIGHTNING
def light(c,t,i):
    if i in(0,1,2,3,4):
        field(c,t,STORM,DK,SR);rain(c,t,1)
        px,py=540+8*math.sin(t*1.7),800+10*math.sin(t*2.3);s=1.05
        z=1+.0*t;cutk=ez((t-A[3]+.1)/.5)*(1-ez((t-A[4])/.5));fl=ez((t-A[3]-.1)/.5)*(1-ez((t-A[4]-2.3)/.3))
        nose=(px+428*s,py+4);tail=(px-470*s,py-200*s);tip=(px-205*s,py+130*s)
        b0=0
        if i==0: b0=1-ez((t-1.7)/.5);
        # strike behind plane
        if b0>0: bolt(c,1010,-40,*nose,int(t*4)%5+3,b0,1.25);bolt(c,*tail,40,1960,int(t*4)%5+30,b0,1.05)
        if i==4:
            k=ez((t-A[4]-.7)/.15)*(1-ez((t-A[4]-2.2)/.3))
            if k>0: bolt(c,*tail,60,-40,int(t*4)%5+30,k,1.1)
        plane(c,px,py,s,0,cutk,max(fl,b0*ez((t-.1)/.2)),0 if b0 or fl else .0,t)
        if b0>0: spark(c,*nose,150,b0);spark(c,*tail,120,b0)
        if i==0:
            f=(1-ez(t/.45))*.75
            if f>0: c.set_source_rgba(.93,.95,1,f);c.paint()
            head(c,'Can lightning','take down a plane?',1)
        if i==1:
            k=on(t,A[1]+.2,S[2]-.25);big(c,'~1 strike a year',330,104,OR,k,'per airliner, on average')
            for q in range(12):
                x=125+q*75.5;kk=k*ez((t-A[1]-.5-q*.1)/.2);hit=q==6;c.arc(x,1120,25,0,7);c.set_source_rgba(*(hx(OR,kk) if hit else (1,1,1,.32*kk)));c.fill()
                if hit:
                    c.move_to(x+5,1098);c.line_to(x-11,1124);c.line_to(x-1,1124);c.line_to(x-5,1143);c.line_to(x+11,1116);c.line_to(x+1,1116);c.close_path();c.set_source_rgba(*hx('16203a',kk));c.fill()
                txt(c,'JFMAMJJASOND'[q],x,1185,32,(1,1,1,.8*kk))
        if i==2:
            for (x,y),n,d in((nose,'NOSE',1.6),(tip,'WINGTIP',2.35)):
                k=ez((t-A[2]-d)/.25)*(1-ez((t-S[3]+.25)/.25))
                if k>0:
                    c.arc(x,y,36+50*((t*1.1)%1),0,7);c.set_line_width(6);c.set_source_rgba(*hx(OR,k*(1-(t*1.1)%1)));c.stroke();c.arc(x,y,34,0,7);c.set_line_width(8);c.set_source_rgba(*hx(OR,k));c.stroke()
                    pill(c,n,min(x,930) if n=='NOSE' else x,y+(130 if n!='NOSE' else -90),46,OR,'16203a',k)
        if i==3:
            pill(c,'CURRENT STAYS OUTSIDE',540,480,46,'8fe3ff','10203a',on(t,A[3]+.6,S[4]-.25));pill(c,'CABIN',540,py+95,42,'fff0cc','4a3428',on(t,A[3]+1.9,S[4]-.25))
        if i==4:
            k=ez((t-A[4]-.7)/.15);spark(c,*tail,130,k*(1-ez((t-A[4]-2.2)/.3)));pill(c,'OUT THROUGH THE TAIL',540,1120,46,OR,'16203a',k)
    elif i==5:
        # inside: window view, one flash
        c.save();fl=ez((t-A[5]-1.0)/.08)*(1-ez((t-A[5]-1.25)/.9));sh=0
        if t>A[5]+1.6: q=t-A[5]-1.6;sh=16*math.exp(-q*4)*math.sin(q*55)
        c.translate(sh,sh*.6)
        c.set_source(lin(0,0,W,0,(0,*hx('111a2e')),(.5,*hx('22304c')),(1,*hx('111a2e'))));c.rectangle(-50,-50,W+100,H+100);c.fill()
        for d,col in((64,'2b3c5c'),(50,'18243a'),(28,'33466a'),(12,'0a111f')): rr(c,WX-d,WY-d,WW+2*d,WH+2*d,205+d);c.set_source_rgba(*hx(col));c.fill()
        c.save();rr(c,WX,WY,WW,WH,205);c.clip();field(c,t,STORM,DK,((300,.9,50),(560,.8,40),(820,1.2,80)));
        if fl>0: bolt(c,CX+140,WY-20,CX-60,WY+560,5,fl,1.1);c.set_source_rgba(.85,.9,1,.45*fl);c.paint()
        c.move_to(WX+WW+10,WY+590);c.line_to(WX+150,WY+470);c.line_to(WX+128,WY+418);c.line_to(WX+112,WY+420);c.line_to(WX+128,WY+484);c.line_to(WX+WW+10,WY+700);c.close_path();c.set_source_rgba(*hx('55617d'));c.fill()
        rain(c,t,1);c.restore()
        if fl>0:
            g=C.RadialGradient(CX,CY,250,CX,CY,900);g.add_color_stop_rgba(0,.8,.87,1,.35*fl);g.add_color_stop_rgba(1,.8,.87,1,0);c.set_source(g);c.paint()
        c.restore();k=ez((t-A[5]-1.65)/.12);
        big(c,'BANG!',270,150,OR,k)
    elif i==6:
        c.set_source(lin(0,0,0,H,(0,*hx('0d1830')),(1,*hx('16294d'))));c.paint();c.set_line_width(2);c.set_source_rgba(.5,.7,1,.13)
        for q in range(0,H,90): c.move_to(0,q);c.line_to(W,q)
        for q in range(0,W+1,90): c.move_to(q,0);c.line_to(q,H)
        c.stroke();k=ez((t-A[6]-.8)/.15)*(1-ez((t-A[6]-2.6)/.3));nx=540+428*.9
        c.move_to(nx-40,430);c.line_to(nx+40,430);c.line_to(nx,540);c.close_path();c.set_source_rgba(*hx('9fb0c6'));c.fill();c.rectangle(nx-9,-10,18,445);c.fill()
        if k>0: bolt(c,nx,540,nx,790,int(t*4)%5,k,.8,1)
        plane(c,540,800,.9,0,0,k,0,t)
        if k>0: spark(c,nx,795,110,k)
        c.rectangle(530,960,20,160);c.rectangle(430,1115,220,18);c.set_source_rgba(*hx('55677f'));c.fill()
        txt(c,'LIGHTNING TEST',70,270,56,(1,1,1,1),0);kk=ez((t-A[6]-2.6)/.2)
        if kk>0: c.save();c.translate(330,520);c.rotate(-.12);c.scale(1.4-.4*kk,1.4-.4*kk);rr(c,-215,-75,430,140,20);c.set_line_width(10);c.set_source_rgba(*hx('5be08a',kk));c.stroke();txt(c,'PASSED',0,30,92,hx('5be08a',kk));c.restore()
    else:
        field(c,t,((0,'2b3f86'),(.45,'e58a6b'),(.62,'ffd79a'),(1,'f3a878')),GO,DR)
        g=C.RadialGradient(760,1000,30,760,1000,520);g.add_color_stop_rgba(0,1,.97,.82,1);g.add_color_stop_rgba(.15,1,.9,.6,.7);g.add_color_stop_rgba(1,1,.8,.5,0);c.set_source(g);c.paint()
        k=t-S[7];plane(c,440+60*k,860-34*k,.98,-.07,0,None,0,t);head(c,'Built to','take the hit',ez((k-.4)/.3))
scene=light
GROUP=[0,0,0,0,0,5,6,7]  # lines sharing a number share a continuous view
