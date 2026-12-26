"""«Coffee does not remove tiredness, it only hides it»: 8 shots, 20 s. Same engine and timing grid as kiss.py."""
from kiss import *
SLEEPY=[NVY,IND,BLU,LAV]; BEAN=[K,BRN,OCH,GLD]
def zed(d,x,y,s,col=CRM):
    for o,c,w in ((0,K,5),(0,col,2)): d.line([(x-s,y-s),(x+s,y-s),(x-s,y+s),(x+s,y+s)],fill=c,width=w)
def ado(c,x,y,r,f,seed=0,eye="half",cap_=True):
    """Adenosine: the sleepy 'you are tired' messenger."""
    y+=(0,1,1,2,2,1,1,0)[(f+seed)%8]; cell(c,x,y,r,r*.88,SLEEPY,f=f//2,seed=seed); d=c.d; k=r/20; w=max(1,round(2*k))
    for s in (-1,1):
        ex=x+s*7.5*k; ey=y-1*k
        if eye=="half":
            rbox(d,ex-4.5*k,ey-3*k,ex+4.5*k,ey+4*k,CRM,2); d.rectangle((ex-1.5*k,ey+k,ex+1.5*k,ey+4*k),fill=K); d.rectangle((ex-5*k,ey-4*k,ex+5*k,ey+.3*k),fill=BLU); d.line((ex-5*k,ey+.5*k,ex+5*k,ey+.5*k),fill=K,width=w)
        elif eye=="wide": rbox(d,ex-4.5*k,ey-5*k,ex+4.5*k,ey+4*k,CRM,2); d.rectangle((ex-1.5*k,ey-1.5*k,ex+1.5*k,ey+1.5*k),fill=K)
        else: d.line([(ex-4*k,ey),(ex,ey+2.5*k),(ex+4*k,ey)],fill=K,width=w)
    if eye=="wide" or (f+seed*3)%24<5: rbox(d,x-3*k,y+6*k,x+3*k,y+12*k,K,3)
    else: d.line((x-3*k,y+8*k,x+3*k,y+8*k),fill=K,width=w)
    if cap_:
        p=[(x-13*k,y-11*k),(x-6*k,y-24*k),(x+10*k,y-30*k),(x+23*k,y-19*k),(x+12*k,y-20*k),(x+13*k,y-11*k)]
        d.polygon(p,fill=TEA); d.line(p+[p[0]],fill=K,width=w); d.line([(x-3*k,y-22*k),(x+3*k,y-13*k)],fill=GLD,width=max(1,round(3*k)))
        rbox(d,x-15*k,y-15*k,x+15*k,y-9*k,K,3); rbox(d,x-14*k,y-14*k,x+14*k,y-10*k,GRN,2); q=4*k+1; rbox(d,x+23*k-q,y-18*k-q,x+23*k+q,y-18*k+q,K,4); rbox(d,x+23*k-q+1,y-18*k-q+1,x+23*k+q-1,y-18*k+q-1,GLD,3)
def caf(c,x,y,r,f,seed=0,run=False):
    """Caffeine: a coffee bean in sunglasses."""
    y+=(0,2,0,1)[(f+seed)%4]; k=r/20; d=c.d
    if run:
        for s,p in ((-1,(f%4)/3),(1,((f+2)%4)/3)): xx=x+s*6*k+(p-.5)*14*k; d.line((x+s*6*k,y+12*k,xx,y+25*k),fill=K,width=round(5*k)); rbox(d,xx-5*k,y+23*k,xx+6*k,y+28*k,ORG,2)
    cell(c,x,y,r*.92,r*1.04,BEAN,f=0,seed=seed); d=c.d
    d.line([(x+1*k,y-19*k),(x-3*k,y-12*k),(x+2*k,y-7*k)],fill=BRN,width=max(2,round(3*k))); d.line([(x+2*k,y+13*k),(x-1*k,y+19*k)],fill=BRN,width=max(2,round(3*k)))
    d.line((x-18*k,y-4*k,x+18*k,y-4*k),fill=K,width=max(2,round(3*k)))
    for s in (-1,1): rbox(d,x+s*8*k-7*k,y-5*k,x+s*8*k+7*k,y+4*k,K,3); d.line((x+s*8*k-3*k,y+2*k,x+s*8*k+1*k,y-3*k),fill=SKYC,width=max(1,round(2*k)))
    d.line([(x-5*k,y+8*k),(x-1*k,y+11*k),(x+4*k,y+10*k),(x+7*k,y+7*k)],fill=CRM,width=max(1,round(2*k)))
SKYC=LAV
def cup(c,x,y,r,state="idle",f=0,stem=70):
    """Receptor: a seat for one molecule. y is the seated molecule's centre."""
    rr=np.hypot(XX-x,(YY-y)/.95); m=(rr<r+10)&(rr>r)&(YY>y-r*.15)|((np.abs(XX-x)<9)&(YY>y+r)&(YY<y+r+stem))
    tip=((np.hypot(np.abs(XX-x)-(r+5),YY-(y-r*.15))<7)); m|=tip
    cols={"idle":[TEA,GRN,GRN],"tired":[IND,BLU,LAV,CRM],"blocked":[BRN,OCH,ORG]}[state]
    c.put(m,ramp(.9-(XX-x+r)/(3.2*r)+(noise(XX,YY,5,3)-.5)*.2,cols)); c.put(edge(m),K)
def membrane(c,y,f,amp=4):
    s=y+amp*np.sin(XX/44+.5); e=YY-s; a=c.arr(); below=e>40; a[below]=ramp(.6-(e-40)/170+(noise(XX,YY*1.4,34,6)-.5)*.6,[NVY,PLM,PLM,MAG])[below]
    m=(e>=0)&(e<=40); a[m]=ramp(.35+.25*np.sin(XX*1.05),[PLM,MAG,ROS])[m]; a[m&(np.abs(e-20)<2)]=PLM
    for cy in (6,34):
        u=((XX+3*(cy>9))%13)-6.5; r=np.hypot(u,e-cy); a[r<6.6]=K; q=ramp(.85-(u+e-cy)/16,[MAG,ROS,PNK,CRM]); a[r<5.5]=q[r<5.5]
    c._im()
def night(c,f,glow=(215,120),gr=170):
    """Room at night: wall, moonlit window, lamp light."""
    g=np.hypot(XX-glow[0],YY-glow[1])/gr; a=ramp(1-g*.75+(noise(XX,YY,24,3)-.5)*.12,[K,NVY,IND,PLM,MAG,ORG])
    a[(((XX+((YY//26)%2)*13)%26)<1)&(YY<392)&(g>.7)]=NVY
    wx0,wy0,wx1,wy1=14,74,112,222; m=(XX>=wx0)&(XX<=wx1)&(YY>=wy0)&(YY<=wy1); s=ramp((YY-wy0)/150+(noise(XX+f*.4,YY*3,30,5)-.5)*.3,[K,NVY,IND,BLU]); a[m]=s[m]
    r=np.hypot(XX-82,YY-106); a[m&(r<15)]=CRM; a[m&(np.hypot(XX-76,YY-102)<12)&(r<15)]=GLD; rnd=random.Random(5)
    for i in range(16): x,y=rnd.randrange(18,108),rnd.randrange(78,165); a[y,x]=CRM if (i+f)%6 else BLU
    x=14
    while x<112:
        w=rnd.randrange(12,24); h=rnd.randrange(18,58); x1=min(x+w,112); a[222-h:222,x:x1]=NVY; a[222-h,x:x1]=BLU
        for yy in range(222-h+5,218,8):
            for xx in range(x+3,x1-3,6):
                if rnd.random()<.45: a[yy:yy+3,xx:xx+2]=GLD
        x=x1
    c.a=a; c._im(); d=c.d
    for o,col in ((5,K),(4,OCH),(1,BRN)): d.rectangle((wx0-o,wy0-o,wx1+o,wy1+o),outline=col,width=1 if o!=4 else 3)
    d.line((63,wy0,63,wy1),fill=OCH,width=4); d.line((wx0,150,wx1,150),fill=OCH,width=4); d.rectangle((6,226,120,233),fill=OCH,outline=K)
def mug(c,x,y,f,steam=True):
    d=c.d
    if steam:
        for i in (-9,0,9):
            p=[(x+i+3*math.sin((k+f)*.9+i),y-26-k*5) for k in range(8)]; d.line(p,fill=LAV if i else CRM,width=2)
    d.ellipse((x+14,y-14,x+36,y+12),outline=K,width=8); d.ellipse((x+16,y-12,x+34,y+10),outline=CRM,width=4)
    m=(np.abs(XX-x)<=22)&(YY>=y-22)&(YY<=y+24-(np.abs(XX-x)>18)*3); solid(c,m,[MAG,PNK,CRM,CRM],grain=.05); d=c.d
    d.ellipse((x-22,y-27,x+22,y-16),fill=CRM,outline=K); d.ellipse((x-17,y-25,x+17,y-18),fill=BRN); d.line((x-9,y-23,x+2,y-23),fill=OCH)
    d.ellipse((x-9,y-8,x+7,y+13),fill=BRN,outline=K); d.line([(x+1,y-6),(x-3,y+1),(x+1,y+5),(x-2,y+11)],fill=OCH,width=2)
SK=[PLM,MAG,ROS,PNK,PNK]
def guy(c,cx,cy,f,eye="tired",mouth="flat",lift=0,body=True,mugon=True):
    P=lambda x,y:(cx+x,cy+y); S=lambda l:[P(*p) for p in l]; lx,ly=XX-cx,YY-cy
    if body:
        m=mask_poly(smooth(S([(-20,44),(-52,66),(-92,86),(-108,150),(-112,320),(112,320),(108,150),(92,86),(52,66),(20,44)]),5)); c.put(m,ramp(.45+lx/210-(ly-60)/420+(noise(lx,ly,9,4)-.5)*.3,[NVY,TEA,GRN,GRN])); c.put(edge(m),K)
        m=mask_poly(smooth(S([(-46,40),(-56,66),(-26,92),(0,98),(26,92),(56,66),(46,40)]))); c.put(m,ramp(.35+lx/130,[NVY,TEA,GRN])); c.put(edge(m),K)
        m=mask_poly(smooth(S([(-19,30),(-22,68),(0,84),(22,68),(19,30)]))); c.put(m,ramp(.45+lx/70-(ly<56)*.25,SK)); c.put(edge(m),K); c.d.line(S([(-20,90),(-22,122)]),fill=CRM,width=2); c.d.line(S([(20,90),(22,116)]),fill=CRM,width=2)
    for s in (-1,1): m=mask_poly(smooth(S([(s*38,-14),(s*49,-18),(s*51,0),(s*44,14),(s*37,10)]))); c.put(m,ramp(.5+s*.2,SK)); c.put(edge(m),K)
    m=mask_poly(smooth(S([(-41,-30),(-40,8),(-31,36),(-12,53),(12,53),(31,36),(40,8),(41,-30),(28,-60),(0,-68),(-28,-60)]),5))
    c.put(m,ramp(.62+lx/125-np.clip(ly-22,0,40)/110+(noise(lx,ly,10,4)-.5)*.14,SK)); st=m&(ly>24)&(((lx.astype(int)+2*ly.astype(int))%4)==0)&(noise(lx+99,ly+99,4,8)>.3); c.put(st,MAG)
    for s in (-1,1): r=np.hypot((lx-s*26)/10,(ly-17)/6); c.put(m&(r<1)&((1-r)>BAY),ROS)
    c.put(edge(m),K); d=c.d
    b={"tired":0,"wide":-7,"closed":1}[eye]
    for s in (-1,1):
        ex=s*17
        if eye=="tired":
            d.ellipse((*P(ex-10,-10),*P(ex+10,6)),fill=CRM,outline=K); d.rectangle((*P(ex-3,-2),*P(ex+3,4)),fill=BRN); d.rectangle((*P(ex-1,0),*P(ex+1,3)),fill=K); d.pieslice((*P(ex-11,-13),*P(ex+11,9)),180,360,fill=PNK if s>0 else ROS); d.line(S([(ex-11,-2),(ex+11,-2)]),fill=K,width=2)
            d.line(S([(ex-9,9),(ex,13),(ex+9,9)]),fill=MAG,width=2); d.line(S([(ex-6,14),(ex,17),(ex+6,14)]),fill=MAG)
        elif eye=="wide":
            d.ellipse((*P(ex-12,-14),*P(ex+12,9)),fill=CRM,outline=K,width=2); d.ellipse((*P(ex-5,-8),*P(ex+5,3)),fill=BRN,outline=K); d.rectangle((*P(ex-1,-6),*P(ex+2,-3)),fill=CRM); d.line(S([(ex-7,12),(ex,14),(ex+7,12)]),fill=MAG)
        else: d.line(S([(ex-10,0),(ex-4,4),(ex+4,4),(ex+10,0)]),fill=K,width=3)
        d.line(S([(ex-11,-19+b+(4 if s<0 and eye=="tired" else 0)),(ex,-22+b),(ex+11,-19+b+(4 if s>0 and eye=="tired" else 0))]),fill=BRN,width=4)
    d.line(S([(2,-2),(5,14),(-3,17)]),fill=MAG,width=2)
    if mouth=="yawn": d.ellipse((*P(-10,23),*P(10,44)),fill=PLM,outline=K,width=2); d.ellipse((*P(-6,35),*P(6,43)),fill=ROS)
    elif mouth=="grin": d.pieslice((*P(-16,16),*P(16,42)),0,180,fill=CRM,outline=K); d.line(S([(-15,30),(15,30)]),fill=K,width=2)
    elif mouth=="smile": d.line(S([(-10,29),(-5,33),(5,33),(10,29)]),fill=K,width=2)
    else: d.line(S([(-9,32),(-3,30),(3,31),(9,33)]),fill=K,width=2)
    m=mask_poly(S([(-44,-12),(-49,-38),(-58,-44),(-46,-56),(-50,-72),(-33,-72),(-28,-88),(-12,-78),(2,-93),(12,-79),(31,-86),(33,-70),(50,-68),(45,-52),(56,-40),(47,-34),(43,-12),(38,-34),(27,-44),(18,-34),(8,-47),(-6,-35),(-16,-47),(-28,-36),(-37,-34)]))
    c.put(m,ramp(noise(lx*.9+ly*.3,ly*.2,4,22)*.7+.15+lx/260-ly/400,[K,BRN,BRN,OCH])); c.put(edge(m),K)
    if mugon:
        mx,my=cx+6-4*lift,cy+124-86*lift                    # mug rises from the chest to the mouth
        p=[(cx+84,cy+150),(cx+72-10*lift,cy+176-70*lift),(mx+30,my+8)]
        c.d.line(p,fill=K,width=36,joint="curve"); c.d.line(p,fill=TEA,width=32,joint="curve"); c.d.line([(x-5,y-7) for x,y in p],fill=GRN,width=10,joint="curve")
        mug(c,mx,my,f,steam=lift<.6)
        for i in range(4): yy=my-13+i*9; rbox(c.d,mx+9,yy-5,mx+34,yy+5,K,5); rbox(c.d,mx+10,yy-4,mx+33,yy+4,PNK,4); c.d.line((mx+13,yy+3,mx+31,yy+3),fill=ROS)
def desk(c):
    m=YY>410; c.put(m,ramp(.7-(YY-410)/110+(noise(XX*.3,YY*2,9,5)-.5)*.5,[K,BRN,OCH,OCH])); c.d.rectangle((0,408,W,411),fill=GLD)
def vessel(c,f,dx):
    a=tissue(f,[NVY,PLM,MAG,MAG],7,dx); top=116+8*np.sin((XX+dx)/40); bo=316+8*np.sin((XX+dx)/46+1); q=(YY-top)/(bo-top); m=(q>0)&(q<1)
    a[m]=ramp(np.sin(np.clip(q,0,1)*math.pi)*.75+(noise(XX+dx*2,YY*2.4,24,5)-.5)*.45,[PLM,MAG,MAG,ROS])[m]
    for lo in (top-14,bo):
        w=(YY>=lo)&(YY<lo+14); u=((XX+dx)/22)%1; v=(YY-lo)/14; rr=np.hypot((u-.5)*1.5,v-.5); q=ramp(.95-rr*.9,[MAG,ROS,PNK,CRM]); q[u<.07]=K; q[rr<.18]=MAG; a[w]=q[w]; a[(np.abs(YY-lo)<1)|(np.abs(YY-lo-14)<1)]=K
    c.a=a; c._im()
def waves(d,x,y,t,col):
    for k in range(3):
        p=(t*2+k/3)%1; yy=y+p*70; w=10+p*16; d.arc((x-w,yy-w*.6,x+w,yy+w*.6),20,160,fill=col,width=3)

# ---------- shots (t = story time) ----------
def c1(c,t,f):
    tq=f/8/SLOW; night(c,f); hide=ease((tq-1.05)/.2)
    if hide>0:
        for x,y,r,s in ((222,214,27,2),(40,232,24,5)): ado(c,x+(135-x)*(1-hide)*.7,y+(1-hide)*40,r,f,s,"half")
    up=ease((tq-.35)/.25)*(1-ease((tq-1.0)/.25)); awake=tq>=1
    guy(c,135,186+(0,1,1,0)[f//2%4]-(4 if 0<=tq-1<.1 else 0),f,"wide" if awake else ("closed" if tq>.55 or f%14 in(12,13) else "tired"),"grin" if awake else ("yawn" if .0<tq<.3 else "flat"),up)
    desk(c)
    if t>=1:
        for i in range(10): a=i*math.pi/5+.3; r0=66+(t-1)*190; r0=min(r0,104); c.d.line((135+r0*math.cos(a),178+r0*math.sin(a),135+(r0+12)*math.cos(a),178+(r0+12)*math.sin(a)),fill=GLD if i%2 else CRM,width=3) if t<1.25 else None
    if t<.75: cap(c.d,[[("قهوه",1),("خستگی رو",0)],[("از بین",0),("نمی‌بره!",1)]],t,1.0,346)
    else: cap(c.d,[[("فقط",0),("قایمش",1),("می‌کنه!",0)]],t-.75,.75,358)
PILE=[(135,276),(92,277),(178,277),(49,278),(221,278),(114,243),(157,243),(70,244),(200,244),(92,210),(178,210),(135,209),(48,212),(222,212),(114,176),(157,176)]
def c2(c,t,f):
    c.a=tissue(f,[NVY,PLM,PLM,MAG],3); c._im(); id_=lambda x,y:(x,y-70); neurons(c,id_,1,f); membrane(c,296,f)
    n=0
    for i,(x,y) in enumerate(PILE):
        t0=.06+i*.075; p=(t-t0)/.16
        if p>0: yy=y if p>=1 else 40+(y-40)*p*p; ado(c,x,yy,21,f,i,cap_=i%3==0 or i==0); n+=1
    clock=("۸ صبح","۱۲ ظهر","۵ عصر","۱۱ شب")[min(3,int(t/.36))]; tape(c.d,clock,"ff")
    if t>=.25: label(c.d,206,88,"آدنوزین","پیامِ خستگی",(150,262))
    cap(c.d,[[("هرچی بیدارتری",0)],[("خستگی",1),("جمع میشه",0)]],t,1.5,356)
def c3(c,t,f):
    c.a=tissue(f,[NVY,PLM,PLM,MAG],5,40); c._im(); membrane(c,272,f); on=t>=.4
    for x,s in ((32,3),(238,6)): cup(c,x,234,26,"tired",f,40); ado(c,x,230,25,f,s)
    cup(c,135,206,46,"tired" if on else "idle",f,60); y=206 if on else 96+110*ease(t/.4)
    ado(c,135,y-2,44,f,1,"half")
    if on:
        waves(c.d,135,290,t,LAV)
        for i in range(4): p=((t-.4)*1.3+i/4)%1; zed(c.d,182+i*9+6*math.sin(p*6),170-p*70,4+p*4)
        if t<.55: ring(c.d,135,206,50+(t-.4)*260,CRM,28)
    label(c.d,60,118,"گیرنده‌ی مغز","جای آدنوزین",(94,214)); tape(c.d,"روی نورون","play")
    cap(c.d,[[("میشینه روی گیرنده",0)],[("خوابت می‌گیره",1)]],t,1,356)
def c4(c,t,f):
    dx=t*170; vessel(c,f,dx); r=random.Random(6)
    for i in range(8): x=(r.randrange(330)-int(f*7*(1+i%2*.4)))%330-30; y=r.randrange(138,298); cell(c,x,y,17,11,[MAG,MAG,ORG,ROS],f=f,seed=i); rbox(c.d,x-7,y-3,x+7,y+4,MAG,3)
    for i,(x,y,s) in enumerate(((54,176,22),(48,258,24),(212,262,22),(206,174,20),(134,216,36))):
        q=ease(t/.35); xx=x-(1-q)*230+4*math.sin(f*.8+i*2)
        for k in range(3): c.d.line((xx-s-10-k*3-(f%2)*5,y-10+k*10,xx-s-28-k*5,y-10+k*10),fill=CRM if k==1 else GLD,width=2)
        caf(c,xx,y,s,f,i,run=True)
    if t>=.3: label(c.d,206,88,"کافئین","شبیه آدنوزین",(150,186)); tape(c.d,"۳۰ دقیقه بعد","ff")
    cap(c.d,[[("کافئین",1),("با خون",0)],[("میرسه به مغز",0)]],t,1,356)
SEATS=((48,.25),(222,.5),(135,.75))
def c5(c,t,f):
    c.a=tissue(f,[NVY,PLM,PLM,MAG],5,40); c._im(); membrane(c,276,f)
    for x,t0 in SEATS:
        on=t>=t0; r=32; cup(c,x,222,r,"blocked" if on else "idle",f,54)
        if t>t0-.16: p=min(1,(t-t0+.16)/.16); caf(c,x,220-(1-p*p)*200,31,f,int(x))
        if 0<=t-t0<.12: ring(c.d,x,222,36+(t-t0)*240,CRM,24)
    if t>.62:                                           # tired messenger tries, bounces off
        h=((t-.62)%.5)/.5; yy=108+52*(1-abs(2*h-1)**2); hit=abs(h-.5)<.12; ado(c,135+30*math.sin(t*5),yy,24,f,1,"wide" if hit else "half")
        if hit: ring(c.d,135,184,16,ORG,10)
    for x,s,t0 in ((40,4,.8),(232,7,.95)):
        if t>t0: q=ease((t-t0)/.2); ado(c,x+(1-q)*(-60 if x<100 else 60),146,21,f,s)
    if t>=.25: tape(c.d,"جا اشغاله!","play")
    label(c.d,204,92,"پیام خستگی","نمی‌رسه!",(142,204)) if t>.8 else None
    cap(c.d,[[("کافئین",1),("جاشو می‌گیره",0)],[("مغز",0),("خستگی رو نمی‌بینه",1)]],t,1.5,356)
def c6(c,t,f):
    a=ramp(.5-np.hypot(XX-135,YY-200)/420+(noise(XX,YY,30,3)-.5)*.2,[K,NVY,IND]); c.a=a; c._im()
    pts=[(135,206),(90,214),(180,214),(112,168),(158,168),(68,174),(202,174),(46,220),(224,220),(135,130),(90,134),(180,134),(112,250),(158,250),(70,254),(200,254)]
    for i in sorted(range(len(pts)),key=lambda k:pts[k][1]): 
        if t>i*.04-.1: ado(c,*pts[i],24,f,i,"half",cap_=i%2==0)
    op=ease((t-.12)/.38)*96+3*math.sin(f*.7)*(t>.5); u=np.abs(XX-135)-op
    wav=np.sin((np.abs(XX-135)-op*.35)/5.2+np.sin(YY/40)*.8); m=(u>0)&(YY>84)&(YY<296+3*wav); c.put(m,ramp(.5+.42*wav-(YY-84)/900,[PLM,MAG,RED_,ORG])); c.put(m&(u<3),K); c.put(m&(YY>286)&(YY<292),GLD)
    v=(XX%54)-27; m=(YY>=76)&(YY<104+12*np.sqrt(np.clip(1-(v/27)**2,0,1))); c.put(m,ramp(.6+.35*np.sin(v/5)-(YY-76)/90,[PLM,MAG,ORG])); c.put(edge(m),K); c.d.rectangle((0,72,W,78),fill=GLD,outline=K)
    m=YY>296; c.put(m,ramp(.75-(YY-296)/200+(noise(XX*.35,YY*2,9,5)-.5)*.4,[K,BRN,OCH,OCH])); c.d.rectangle((0,296,W,299),fill=GLD)
    for x,s in ((30,1),(240,2)): caf(c,x,294,23,f,s,run=False)
    tape(c.d,"پشت پرده","play",y=54)
    cap(c.d,[[("خستگی نرفته!",1)],[("پشت پرده جمع شده",0)]],t,1,356)
RED_=ROS
def c7(c,t,f):
    sh=(4,-4,3,-2)[f%4] if .5<=t<.68 else 0
    c.a=tissue(f,[NVY,PLM,PLM,MAG],5,40); c._im(); membrane(c,276,f)
    for x,s in ((48,3),(135,5),(222,6)):
        g=t>=.5; cup(c,x,222,32,"tired" if g else "idle",f,54); p=(t-.06-s*.015)/.3
        if p<1.2: caf(c,x+(x-135)*.5*max(0,p),220-max(0,p)**1.6*250,31,f,s)
    if t>.3:
        q=[(48,220),(135,220),(222,220)]+[(92,190),(178,190),(48,164),(135,162),(222,164),(92,136),(178,136),(135,112),(50,112),(222,112),(14,196),(256,196)]
        for i in reversed(range(len(q))):
            x,y=q[i]; t0=.3+i*.012+(i>2)*.06; p=(t-t0)/.2
            if p>0: ado(c,x,y if p>=1 else -30+(y+30)*p*p,30 if i<3 else 25,f,i,"wide" if p<1 else "half",cap_=i%3!=1)
    if t>=.5:
        for x in (48,135,222): waves(c.d,x,296,t+x*.01,LAV)
    if sh: a=np.roll(c.arr(),(sh,sh),(0,1)); c.a=a; c._im()
    tape(c.d,"چند ساعت بعد","ff")
    cap(c.d,[[("کافئین",1),("که بره",0)],[("همه با هم",1),("می‌ریزن!",0)]],t,1,356)
def c8(c,t,f):
    a=ramp(.75-np.hypot(XX-60,YY-80)/520+(noise(XX,YY,30,3)-.5)*.15,[K,NVY,NVY,IND,BLU]); beam=np.abs((XX-40)-(YY-60)*.42)<46+YY*.1; a[beam&(BAY<.28)]=BLU; c.a=a; c._im()
    solid(c,(YY>96)&(YY<330)&(XX>8)&(XX<262),[BRN,OCH,OCH],"y",True); m=mask_poly(smooth([(26,140),(135,126),(244,140),(252,200),(244,268),(135,280),(26,268),(18,200)],6)); c.put(m,ramp(.86-np.hypot((XX-110)/190,(YY-180)/130)*.75+(noise(XX,YY,16,4)-.5)*.3,[IND,BLU,LAV,CRM])); c.put(edge(m),K)
    br=(0,1,2,2,1,0,0,0)[f//2%8]; guy(c,135,206,f,"closed","smile",body=False,mugon=False)
    s=262+br+5*np.sin(XX/30); m=YY>s; X=XX+YY*.0; q=((X//34+(YY-s)//34)%2); c.put(m,np.where(q>0,ramp(.75-(YY-262)/420+(noise(XX,YY,12,5)-.5)*.3,[NVY,TEA,GRN,GRN]),ramp(.7-(YY-262)/420+(noise(XX,YY,12,5)-.5)*.3,[NVY,IND,BLU,LAV]))); c.put(m&(YY<s+15),ramp(.8-(YY-s)/40,[LAV,CRM,CRM])); c.put((np.abs(YY-s)<1.2)|(np.abs(YY-s-15)<1),K)
    for x in (92,178):                                   # hands over the blanket
        for k in range(4): rbox(c.d,x-15+k*8,266+br,x-7+k*8,284+br,K,4); rbox(c.d,x-14+k*8,267+br,x-8+k*8,283+br,PNK,3)
    for i in range(9):                                   # tiredness really leaves now
        r=random.Random(i+40); t0=i*.13; p=(t-t0)/.55
        if 0<p<1: x=(44 if i%2 else 226)+r.randrange(-18,19); y=196-p*120+r.randrange(0,30); rr=22*(1-p*.6); ado(c,x+5*math.sin(p*8),y,rr,f,i,"sleep",cap_=p<.5)
        elif 1<=p<1.18:
            x=(44 if i%2 else 226)+r.randrange(-18,19); y=76+r.randrange(0,30)
            for k in range(6): b=k*math.pi/3; q=5+(p-1)*70; c.d.rectangle((x+q*math.cos(b)-1,y+q*math.sin(b)-1,x+q*math.cos(b)+1,y+q*math.sin(b)+1),fill=CRM)
    for i in range(3): p=(t*.9+i/3)%1; zed(c.d,188+p*34,150-p*74,4+p*6,GLD)
    cap(c.d,[[("خستگی رو",0),("فقط",0)],[("خواب",1),("پاک می‌کنه",0)]],t,1.5,346)
FN=[c1,c2,c3,c4,c5,c6,c7,c8]
def draw(i,t):
    c=C(); FN[i](c,t/SLOW,int(t*8+1e-6)); a=np.array(c.im); n=round(t*30)
    if i in (1,3,6) and n<3:
        r=random.Random(i*10+n)
        for _ in range(9): y=r.randrange(H-14); h=r.randrange(3,14); a[y:y+h]=np.roll(a[y:y+h],r.randrange(-26,27),1); a[y,::2]=CRM
    im=Image.fromarray(a); im.putpalette(PAL); return im
