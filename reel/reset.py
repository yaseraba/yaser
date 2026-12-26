"""«Why does desire switch off after orgasm?»: 8 shots, 20 s. Told through metaphor only: a party in the
brain, a bouncer, a master switch, a police line-up. Nothing explicit is drawn."""
from coffee import *
GOLD=[OCH,GLD,GLD,CRM]; PROL=[PLM,MAG,ROS,PNK]; SERO=[TEA,GRN,GRN,CRM]
DIM=np.arange(16,dtype=np.uint8)
for a_,b_ in ((CRM,LAV),(GLD,BLU),(ORG,PLM),(PNK,BLU),(ROS,IND),(MAG,IND),(LAV,BLU),(BLU,IND),(IND,NVY),(PLM,NVY),(OCH,BRN),(GRN,TEA),(TEA,NVY),(NVY,K),(BRN,K)): DIM[a_]=b_
def dim(c): c.a=DIM[c.arr()]; c._im()
def dopa(c,x,y,r,f,seed=0,mood="happy"):
    """Dopamine. happy / shock / flat."""
    k=r/20; cell(c,x,y,r,r*.9,GOLD if mood!="flat" else [BRN,OCH,OCH,GLD],f=f,seed=seed); d=c.d; w=max(1,round(2*k))
    for s in (-1,1):
        ex=x+s*7*k; ey=y-3*k
        if mood=="happy": d.line([(ex-3*k,ey+2*k),(ex,ey-2*k),(ex+3*k,ey+2*k)],fill=K,width=w)
        elif mood=="shock": rbox(d,ex-4*k,ey-5*k,ex+4*k,ey+4*k,CRM,2); d.rectangle((ex-k,ey-k,ex+k,ey+k),fill=K)
        else: d.line((ex-3*k,ey,ex+3*k,ey),fill=K,width=w)
    if mood=="happy": d.pieslice((x-6*k,y-2*k,x+6*k,y+10*k),0,180,fill=K); d.rectangle((x-2*k,y+7*k,x+2*k,y+8*k),fill=ORG)
    elif mood=="shock": rbox(d,x-3*k,y+5*k,x+3*k,y+12*k,K,3)
    else: d.line([(x-4*k,y+8*k),(x,y+6*k),(x+4*k,y+8*k)],fill=K,width=w)
def boss(c,x,y,r,f,arm=None,step=0):
    """Prolactin: the bouncer. Suit, shades, ear-piece."""
    k=r/40; d=c.d
    for s in (-1,1): rbox(d,x+s*16*k-11*k,y+58*k-(s*step>0)*6*k,x+s*16*k+11*k,y+72*k-(s*step>0)*6*k,K,4)
    m=mask_poly(smooth([(x-30*k,y+18*k),(x-46*k,y+30*k),(x-44*k,y+64*k),(x+44*k,y+64*k),(x+46*k,y+30*k),(x+30*k,y+18*k)])); c.put(m,ramp(.75-(YY-y-18*k)/(70*k)+(XX-x)/(160*k),[K,NVY,NVY,IND])); c.put(edge(m),K)
    d=c.d; d.polygon([(x-12*k,y+26*k),(x+12*k,y+26*k),(x,y+56*k)],fill=CRM); d.polygon([(x-4*k,y+32*k),(x+4*k,y+32*k),(x+5*k,y+48*k),(x,y+55*k),(x-5*k,y+48*k)],fill=ORG)
    cell(c,x,y,38*k,35*k,PROL,f=0,seed=2); d=c.d
    d.polygon([(x-33*k,y-15*k),(x-26*k,y-34*k),(x,y-42*k),(x+26*k,y-34*k),(x+33*k,y-15*k),(x+14*k,y-22*k),(x-14*k,y-22*k)],fill=K); d.line([(x-22*k,y-32*k),(x-4*k,y-37*k)],fill=IND,width=max(1,round(3*k)))
    d.line((x-36*k,y-6*k,x+36*k,y-6*k),fill=K,width=max(2,round(4*k)))
    for s in (-1,1): rbox(d,x+s*15*k-13*k,y-8*k,x+s*15*k+13*k,y+7*k,K,4); d.line((x+s*15*k-6*k,y+4*k,x+s*15*k+2*k,y-4*k),fill=LAV,width=max(1,round(3*k)))
    d.line((x-9*k,y+19*k,x+9*k,y+17*k),fill=K,width=max(2,round(3*k))); d.line([(x+36*k,y+2*k),(x+40*k,y+12*k),(x+34*k,y+20*k),(x+38*k,y+28*k)],fill=CRM,width=max(1,round(2*k)))
    if arm:
        sd=1 if arm[0]>x else -1; p=[(x+sd*40*k,y+36*k),((x+sd*40*k+arm[0])/2+sd*6*k,max(y+36*k,arm[1])+8*k),arm]; d.line(p,fill=K,width=round(17*k),joint="curve"); d.line(p,fill=NVY,width=round(12*k),joint="curve"); q=8*k; rbox(d,arm[0]-q,arm[1]-q,arm[0]+q,arm[1]+q,K,5); rbox(d,arm[0]-q+2,arm[1]-q+2,arm[0]+q-2,arm[1]+q-2,ROS,4)
def party(c,f,t,on=True):
    a=ramp(.62-np.hypot(XX-135,YY-150)/420+(noise(XX,YY,30,3)-.5)*.25,[K,NVY,PLM,PLM,MAG])
    if on:
        for k,col in enumerate((ORG,GLD,LAV,GRN,ROS)):
            an=math.pi*(.18+.16*k)+.16*math.sin(f*.55+k*1.7); u=np.arctan2(YY-118,XX-135)-an; m=(np.abs(u)<.075)&(YY<300)&(YY>118); a[m&(BAY<.42)]=col
    fl=YY>292; pz=np.maximum((YY-264)/28,.5); u=(XX-135)/pz/21+50.5; v=11/pz; h=np.sin(np.floor(u)*12.9+np.floor(v)*78.2+(f//2)*1.7*on)
    q=np.select([h>.55,h>.1,h>-.4],[ORG if (f//2)%2 else GLD,MAG,PLM] if on else [IND,NVY,NVY],IND if on else K).astype(np.uint8); a[fl]=q[fl]
    a[fl&((u%1<.05)|(v%1<.07))]=K; a[(YY>=290)&(YY<=292)]=GLD if on else BRN
    c.a=a; c._im(); d=c.d; d.line((135,0,135,92),fill=LAV,width=2)
    r=np.hypot(XX-135,YY-118); m=r<28; th=np.arcsin(np.clip((YY-118)/28,-1,1)); ph_=np.arcsin(np.clip((XX-135)/28/np.maximum(np.cos(th),.05),-1,1)); i=np.floor((ph_+f*.12)/.33); j=np.floor(th/.33); h=np.sin(i*17.3+j*31.7+(f//2 if on else 0))
    c.put(m,ramp(np.clip(.55-((XX-135)+(YY-118))/110+h*.3,0,1),[NVY,IND,BLU,LAV,CRM] if on else [K,NVY,IND,BLU])); c.put(m&((((ph_+f*.12)/.33)%1<.14)|((th/.33)%1<.14)),K); c.put((r>=28)&(r<29.6),K)
    if on:
        for k in range(5):
            x=135+34*math.cos(k*2.4+f*.4); y=118+30*math.sin(k*1.9+f*.3); c.d.line((x-4,y,x+4,y),fill=CRM); c.d.line((x,y-4,x,y+4),fill=CRM)
def split_heart(c,cx,cy,r,u):
    """A heart cracks in two and both halves drop. u: 0..1"""
    for sg in (-1,1):
        x,y=cx+sg*(3+u*16),cy+u*u*150; zig=3*np.sign(np.sin((YY-y)/3.2)); side=(XX-x)*sg>zig*sg
        c.put(heart_mask(x,y,r+2)&((XX-x)*sg>zig*sg-2),K); c.put(heart_mask(x,y,r)&side,ramp(.6-((XX-x)+(YY-y))/(r*3.4),[NVY,IND,BLU,LAV]))

# ---------- shots (t = story time) ----------
def r1(c,t,f):
    tq=f/8/SLOW; off=tq>=1; outside(c,f)
    if off: dim(c)
    if not off: floaters(c,f,9,9,330)
    g=13-4*ease(tq/.9)+(12*ease((tq-1)/.2) if off else 0); sw=.02*math.sin(f*.8)
    person(c,"b",135+g*1.2,217,1.2,-.10+sw,f,"half" if off else "open",not off); person(c,"g",135-g*1.2,218,1.2,-.10+sw,f,"open",not off)
    if off:
        if t<1.45: split_heart(c,135,120,19,(t-1)/.45)
        tape(c.d,"قطع شد!","play")
    else: heart(c,135,120,15+3*(f%4<2),(MAG,ROS,ORG,PNK))
    cap(c.d,[[("بعد ارگاسم",0),("چرا",0)],[("میل",1),("یهو",0),("قطع میشه؟",1)]],t,1.5,344)
def r2(c,t,f):
    party(c,f,t); P=[(135,262),(62,268),(208,268),(98,222),(172,222),(32,226),(238,226),(135,186)]
    for i in sorted(range(8),key=lambda k:P[k][1]):
        t0=i*.09-.02; p=min(1,(t-t0)/.12)
        if p>0: x,y=P[i]; hop=(0,-7,-11,-7)[(f+i*2)%4]; dopa(c,x+3*math.sin(f*.8+i),y+hop+(1-p)*90,27 if i<3 else 22,f,i)
    if t>=.3: label(c.d,212,92,"دوپامین","موتورِ میل",(142,246))
    tape(c.d,"قبل از اوج","play")
    cap(c.d,[[("اولش مغزت",0)],[("پارتیِ دوپامینه!",1)]],t,1.5,352)
def r3(c,t,f):
    a=ramp(.8-np.hypot(XX-120,YY-160)/300+(noise(XX,YY,30,3)-.5)*.2,[K,NVY,PLM,MAG] if t>=.5 else [K,K,NVY,PLM]); an=np.arctan2(YY-160,XX-122); 
    if t>=.5: a[(np.sin(an*14+f*.3)>.3)&(BAY<.55)]=ORG if t<.62 else MAG
    c.a=a; c._im(); z=1.95; ox,oy=232,284; sh=(3,-3,2,-1)[f%4] if t<.5 or t<.7 else 0
    P=lambda x,y:(ox+sh+x*z,oy+y*z); m=mask_poly([P(*p) for p in HEAD]); c.put(m,ramp(.25+noise(XX,YY,26,7)*.5,[NVY,IND,IND])); e=m.copy()
    for k in range(8): e2=edge(e); e=e&~e2; c.put(e2&(BAY>k/8),BLU if t<.5 else ORG)
    c.put(edge(m),LAV if t<.5 else GLD); brain(c,P,z,ox+sh,oy,f,glow=8+t*46 if t<.5 else 44+4*(f%2)); bx,by=P(-55,-57)
    if t>=.5:
        u=t-.5; ring(c.d,bx,by,20+u*420,CRM,36); ring(c.d,bx,by,8+u*300,GLD,30); r=random.Random(3)
        for i in range(46):
            q=r.random()*6.283; v=r.uniform(.35,1); R=v*230*(1-math.exp(-u*5)); x=bx+R*math.cos(q); y=by+R*math.sin(q)*.95+u*u*60; s=(5,4,3)[i%3]-int(u*4)
            if s>0: col=(GLD,ORG,GRN,ROS,CRM,LAV)[i%6]; rbox(c.d,x-s-1,y-s-1,x+s+1,y+s+1,K,3); rbox(c.d,x-s,y-s,x+s,y+s,col,2)
            if i%2: c.d.line((x-10*math.cos(q),y-10*math.sin(q),x-20*math.cos(q),y-20*math.sin(q)),fill=GLD)
    else:
        for i in range(6): q=i*1.05+f*.5; R=70*(1-(t*2+i*.17)%1)+26; x,y=bx+R*math.cos(q),by+R*math.sin(q); rbox(c.d,x-4,y-4,x+4,y+4,K,3); rbox(c.d,x-3,y-3,x+3,y+3,GLD,2)
    tape(c.d,"نقطه‌ی اوج","ff"); cap(c.d,[[("توی اوج",1)],[("مغز می‌ترکونه!",0)]],t,1,356)
def r4(c,t,f):
    party(c,f,t); q=ease(t/.6); x=330-q*142; st=1 if (f//2)%2 else -1
    c.put((np.abs(XX-x)<58+(YY-100)*.12)&(YY>84)&(YY<330)&(BAY<.4),CRM)
    for i,(px,py) in enumerate(((36,206),(82,214),(30,256),(74,264),(112,250))): dopa(c,px-8*q+(f+i)%2*2,py,23,f,i,"shock" if t>.15 else "happy")
    hit=t<.6 and (t*4)%1<.2; boss(c,x,206-(0 if hit else 3),52,f,step=st if t<.6 else 0)
    if t>=.35: label(c.d,206,88,"پرولاکتین","میره بالا",(x-8,176))
    tape(c.d,"چند لحظه بعد","ff"); cap(c.d,[[("بعد",0),("پرولاکتین",1)],[("از راه میرسه",0)]],t,1,356)
def r5(c,t,f):
    off=t>=.5; fl=.6<=t<.67; lit=not off or fl
    party(c,f,t,on=not off); d=c.d
    rbox(d,18,72,180,166,K,8); rbox(d,21,75,177,163,BRN if not lit else PLM,7); rbox(d,25,79,173,159,K,6)
    ft=font(62,"Black"); b=ft.getbbox("میل",mode="1",direction="rtl",anchor="ls"); X=99-(b[0]+b[2])//2; Y=119-(b[1]+b[3])//2
    if lit:
        for dx in range(-4,5,2):
            for dy in range(-4,5,2): d.text((X+dx,Y+dy),"میل",font=ft,fill=MAG,direction="rtl",anchor="ls")
    d.text((X,Y),"میل",font=ft,fill=ORG if lit else NVY,direction="rtl",anchor="ls")
    if lit: d.text((X-1,Y-1),"میل",font=font(62,"Black"),fill=GLD,direction="rtl",anchor="ls")
    else:
        for i in range(4): p=(t*2+i/4)%1; rbox(d,60+i*24-p*4,74-p*40-3,60+i*24+4+p*4,74-p*40+3+p*4,BLU if i%2 else IND,3)
    lx,ly=212,150; rbox(d,lx-19,ly-44,lx+19,ly+44,K,5); rbox(d,lx-16,ly-41,lx+16,ly+41,LAV,4); rbox(d,lx-5,ly-32,lx+5,ly+32,K,3)
    a=ease((t-.42)/.08); hy=ly-30+a*60; d.line((lx,ly,lx,hy),fill=K,width=11); d.line((lx,ly,lx,hy),fill=CRM,width=6); rbox(d,lx-12,hy-9,lx+12,hy+9,K,6); rbox(d,lx-10,hy-7,lx+10,hy+7,ORG if not off else MAG,5)
    d.rectangle((lx+8,ly-38,lx+12,ly-34),fill=GRN if not off else BRN); d.rectangle((lx+8,ly+34,lx+12,ly+38),fill=ORG if off else BRN)
    for i,x in enumerate((24,66,106)):
        s=1-.38*ease((t-.55)/.5); hop=0 if off else (0,-7,-11,-7)[(f+i*2)%4]; dopa(c,x,264+hop+(1-s)*22,21*s,f if not off else 0,i,"flat" if off else ("shock" if t>.3 else "happy"))
    boss(c,166,250,36,f,arm=(lx,hy+6))
    if off and t<.62: ring(c.d,lx,hy,16+(t-.5)*400,CRM,22)
    tape(c.d,"خاموش!" if off else "کلید اصلی","play",y=50); cap(c.d,[[("دوپامین",1),("میفته",0)],[("میل",1),("خاموش میشه",0)]],t,1.5,352)
def r6(c,t,f):
    a=ramp(.5-(YY-100)/600+(noise(XX,YY,24,3)-.5)*.2,[K,NVY,IND]); br=((XX+((YY//11)%2)*12)%24<1)|(YY%11<1); a[br]=K; c.a=a; c._im()
    solid(c,(XX>22)&(XX<248)&(YY>126)&(YY<300),[BRN,OCH,OCH],"y",True); c.put((XX>31)&(XX<239)&(YY>134)&(YY<300),ramp(.5+(noise(XX,YY,18,4)-.5)*.4,[PLM,MAG]))
    for i,x in enumerate((66,108,204)): dopa(c,x,262,23,0,i,"flat")
    s=134+166*ease(t/.3)+(0 if t>.36 or t<.3 else -3*(f%2)); m=(XX>31)&(XX<239)&(YY>134)&(YY<s); c.put(m,ramp(.5+.5*np.sin((YY-s)/9*2*math.pi)*.8-(XX-60)/600,[NVY,IND,BLU,LAV])); c.put(m&(YY>s-5),K); c.put(m&(YY>s-4)&(YY<s-2),GLD)
    u=np.floor((XX-14)/22)%2; w=(XX>14)&(XX<256)&(YY>104)&(YY<134+6*np.abs(np.sin((XX-14)/22*math.pi))); c.put(w,np.where(u>0,ramp(.8-(YY-104)/60,[MAG,ORG]),ramp(.9-(YY-104)/60,[LAV,CRM]))); c.put(edge(w),K)
    m=YY>300; c.put(m,ramp(.6-(YY-300)/220+(noise(XX*.4,YY*2,9,5)-.5)*.4,[K,NVY,IND])); c.d.rectangle((0,299,W,301),fill=BLU); d=c.d
    rbox(d,68,74,202,104,K,5); rbox(d,70,76,200,102,PLM,4); text(d,135,95,"کارخانه‌ی میل",18,GLD,K,w="Black")
    if t>=.34:
        q=.22*math.exp(-(t-.34)*5)*math.sin((t-.34)*34); co,si=math.cos(q),math.sin(q); R=lambda x,y:(118+x*co-y*si,160+x*si+y*co)
        d.line([R(-40,26),(118,150),R(40,26)],fill=GLD,width=2); d.polygon([R(-54,24),R(54,24),R(54,70),R(-54,70)],fill=K); d.polygon([R(-51,27),R(51,27),R(51,67),R(-51,67)],fill=ORG); x,y=R(0,56); text(d,x,y,"تعطیله!",28,CRM,K,w="Black")
        d.ellipse((190,150,232,192),fill=K); d.ellipse((193,153,229,189),fill=CRM)
        for k in range(12): b=k*math.pi/6; d.point((211+15*math.cos(b),171+15*math.sin(b)),fill=K)
        for L,sp in ((13,2.2),(8,.35)): b=f*sp*.6; d.line((211,171,211+L*math.sin(b),171-L*math.cos(b)),fill=ORG if L==13 else K,width=2)
    tape(d,"از چند دقیقه تا چند روز","ff",y=50); boss(c,214,268,29,f)
    cap(c.d,[[("مغز میره توی",0)],[("دوره‌ی استراحت",1)]],t,1,356)
def r7(c,t,f):
    a=ramp(.8-np.abs(XX-135)/260-(YY-80)/700+(noise(XX,YY,30,3)-.5)*.12,[IND,BLU,LAV]); 
    for k in range(9): a[(np.abs(YY-(92+k*24))<1)]=IND
    a[YY>296]=ramp(.6-(YY-296)/200,[K,NVY,IND])[YY>296]; a[(YY>=294)&(YY<=297)]=K; c.a=a; c._im(); d=c.d
    for k in range(9):
        if k%2==0: d.text((4,96+k*24),str(190-k*10).translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹")),font=font(12),fill=NVY,anchor="ls")
    boss(c,135,196,42,f); dopa(c,228,250-(0,1)[f//4%2],30,0,2,"flat")
    y=238-(0,1)[f//4%2]; cell(c,42,y,32,30,SERO,f=0,seed=3); d=c.d
    for s in (-1,1): d.line([(42+s*11-5,y-6),(42+s*11,y-3),(42+s*11+5,y-6)],fill=K,width=3)
    d.line([(36,y+9),(40,y+12),(46,y+12),(50,y+8)],fill=K,width=3)
    for x,n in ((44,"سروتونین"),(135,"پرولاکتین"),(226,"افت دوپامین")): rbox(d,x-43,274,x+43,298,K,3); rbox(d,x-41,276,x+41,296,CRM,2); fit(d,x,291,n,16,K,None,76,"Black")
    for k,t0 in enumerate((.25,.5)):                    # question marks pop on the beat
        if t>=t0: x=(88,182)[k]; text(d,x,140-(f+k*2)%4,"؟",40,GLD,K,w="Black")
    tape(d,"صف مظنون‌ها","play",y=62); cap(d,[[("مقصر اصلی کیه؟",0)],[("هنوز معماست!",1)]],t,1,356)
def r8(c,t,f):
    outside(c,f+24); g=17-13*ease(t/.7); sw=.015*math.sin(f*.5); couple(c,f,g,1.22,218,"closed" if t>.35 else "half",smile=t>.35,sway=sw)
    if t>.75: floaters(c,f,5,9,330)
    p=min(.99,.08+t*.68); d=c.d; rbox(d,54,66,216,116,K,6); text(d,135,84,"در حال ریست... ",17,CRM); d.rectangle((66,95,204,107),outline=LAV)
    n=int(p*17)
    for i in range(n): d.rectangle((68+i*8,97,73+i*8,105),fill=GRN if i<n-1 or f%2 else CRM)
    cap(d,[[("سرد نشده!",1)],[("مغزش داره",0),("ریست میشه",1)]],t,1.5,346)
FN=[r1,r2,r3,r4,r5,r6,r7,r8]
def draw(i,t):
    c=C(); FN[i](c,t/SLOW,int(t*8+1e-6)); a=np.array(c.im); n=round(t*30)
    if i in (1,3,6) and n<3:
        r=random.Random(i*10+n)
        for _ in range(9): y=r.randrange(H-14); h=r.randrange(3,14); a[y:y+h]=np.roll(a[y:y+h],r.randrange(-26,27),1); a[y,::2]=CRM
    im=Image.fromarray(a); im.putpalette(PAL); return im
