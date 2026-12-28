"""«How does an antidepressant such as Asentra (sertraline) work?»: 28 s.
Shots 3-7 are one continuous synapse; its serotonin traffic is simulated once at import, so cause and effect stay honest on screen."""
from bruise import *
from bruise import _tape
LIGHT.update((10,14))
SLOW=1; T0=[0,3,6,9,12,15,18,21,24,28]; SHOTS=list(zip(T0[:-1],T0[1:]))
#            0      1      2      3      4      5      6      7      8      9      10     11     12     13     14     15
PSY=hexp("0b0f1e 14213c 2c1438 6a70ac 5c2a62 8c3c78 c4608c f09cae 1d4666 fbeed2 f0bc48 a8602c 2f7f8c 7accb4 90d050 ee4c4c")
DAY=hexp("171a26 35597c 93482f 5a66a4 1d5458 2f8478 c67050 e49c74 f5c89c fbeed2 ecc458 a86e3a 4c2c22 7cc0d4 7a9c4c ea5a3e")
def gloom(p,s):
    """Mood is told by the palette: grey-blue when low, full colour when recovered."""
    p=np.array(p,float).reshape(-1,3); l=(p@[.3,.59,.11])[:,None]; g=(p*.32+l*.68)*[.70,.80,1.0]*.86; q=g+(p-g)*s; q[[9,15]]=p[[9,15]]*.75+q[[9,15]]*.25; return [int(v) for v in np.clip(q,0,255).ravel()]   # caption colours stay readable
DK,OUT,P1,P2,P3,P4,Q1,Q2,Q3,GRE,RD=1,2,4,5,6,7,8,12,13,14,15
def brackets(d,x,y,hw,hh,L=13):
    for sx in (-1,1):
        for sy in (-1,1):
            a,b=x+sx*hw,y+sy*hh
            for o,cc,w in ((1,K,4),(0,CRM,2)): d.line((a+o,b+o,a-sx*L+o,b+o),fill=cc,width=w); d.line((a+o,b+o,a+o,b-sy*L+o),fill=cc,width=w)
def pill(d,x,y,a,r=9,L=9):
    """Oval white tablet with a score line."""
    p=[(x+(L+r)*math.cos(q)*math.cos(a)-r*math.sin(q)*math.sin(a),y+(L+r)*math.cos(q)*math.sin(a)+r*math.sin(q)*math.cos(a)) for q in np.arange(0,6.28,.35)]
    d.polygon([(u+1,v+2) for u,v in p],fill=K); d.polygon(p,fill=CRM,outline=K); d.line(p+[p[0]],fill=K,width=2); d.line((x-r*.8*-math.sin(a),y-r*.8*math.cos(a),x+r*.8*-math.sin(a),y+r*.8*math.cos(a)),fill=3,width=2)

# =============================== the synapse ===============================
def hw_(y): u=np.clip((y-70)/72,0,1); return 32+88*u*u*(3-2*u)
def bot(x): return 236+2.5*np.sin(x/24)-26*np.clip((np.abs(x-135)-92)/28,0,1)**2
def top2(x): return 296+3*np.sin(x/31+1)
def erode(m,n):
    for _ in range(n): q=np.pad(m,1,mode="edge"); m=m&q[:-2,1:-1]&q[2:,1:-1]&q[1:-1,:-2]&q[1:-1,2:]
    return m
PRE=(np.abs(XX-135-3*np.sin(YY/19))<hw_(YY))&(YY<bot(XX)); POST=YY>top2(XX)
def membrane(a,m,dark,mid,light):
    e=[m]; 
    for k in range(8): e.append(erode(e[-1],1))
    a[m&~e[8]]=dark; h=((XX*1.0+YY*1.0)%5<3); a[m&~e[1]]=K; a[e[1]&~e[3]]=mid; a[e[1]&~e[3]&h]=light; a[e[3]&~e[5]]=dark; a[e[3]&~e[5]&((XX-YY)%3<1)]=mid; a[e[5]&~e[7]]=mid; a[e[5]&~e[7]&h]=light; a[e[7]&~e[8]]=K
    return e[8]
def build_syn():
    X,Y=XX,YY; a=np.full((H,W),K,np.uint8); n=noise(X,Y,34,2); a[n>.52]=DK; a[(n>.46)&(n<=.52)&(BAY<.5)]=DK
    m=(np.abs(((noise(X,Y,26,9)*5)%1)-.5)<.05)&~PRE; a[m&(Y<240)]=3; a[m&(Y<240)&(BAY<.55)]=DK                 # faint neighbouring processes
    a[(Y>232)&(Y<300)]=DK; a[(Y>232)&(Y<300)&(noise(X*.7,Y*2,8,4)>.6)&(BAY<.45)]=Q1
    c=C(); c.a=a; c._im(); d=c.d; r=np.random.default_rng(5)
    for i in range(22): x=r.integers(16,256); d.line(wob(x,238,x+r.integers(-9,9),298,3,2,8,i),fill=Q1)     # adhesion threads across the cleft
    a=c.arr()
    n=noise(X,Y,22,7); n2=noise(X*1.4,Y*1.2,11,3); a[PRE]=P1; a[PRE&(n>.5)]=P2; a[PRE&(n>.45)&(n<=.5)&(BAY<.5)]=P2; a[PRE&(np.abs(((n2*4)%1)-.5)<.05)]=OUT
    m=PRE&(Y<118)&(np.abs(X-135)<27)&((X.astype(int)%9)<2); a[m]=P3; a[m&((Y%6)<2)]=P4
    n=noise(X,Y,26,17); a[POST]=Q1; a[POST&(n>.52)]=Q2; a[POST&(n>.46)&(n<=.52)&(BAY<.5)]=Q2; a[POST&(np.abs(((n2*5)%1)-.5)<.05)]=DK
    g=Y-top2(X); a[POST&(g>8)&(g<17)&(noise(X*2,Y*2,5,3)>.42)]=OUT                                                   # postsynaptic density
    membrane(a,PRE,OUT,P2,P4); membrane(a,POST,DK,Q2,Q3)
    c=C(); c.a=a; c._im(); d=c.d
    for x0 in range(-10,280,34):                                                                                  # actin and smooth ER below
        d.line(wob(x0,318,x0+20,480,6,3,16,x0),fill=Q3); d.line(wob(x0+9,318,x0-6,480,5,2,16,x0+2),fill=DK,width=2)
    for x,y,l in ((44,450,58),(196,444,66),(118,466,50)):
        for w,cc in ((13,K),(11,Q2),(7,DK)): d.line(wob(x,y,x+l,y+6,0,1),fill=cc,width=w); d.ellipse((x-w//2,y-w//2,x+w//2,y+w//2),fill=cc); d.ellipse((x+l-w//2,y+6-w//2,x+l+w//2,y+6+w//2),fill=cc)
    for x,y,an in ((66,166,-.45),(206,158,.5)):                                                                   # mitochondria with cristae
        lx=(X-x)*math.cos(an)+(Y-y)*math.sin(an); ly=-(X-x)*math.sin(an)+(Y-y)*math.cos(an); rr=np.maximum(np.abs(lx)-15,0)**2+ly**2
        c.put(rr<14**2,K); c.put(rr<13**2,GLD); c.put((rr<13**2)&(ly>5),OCH); c.put(rr<10**2,OCH); q=np.abs(((lx+3*np.sin(ly/2.5))%8)-4); c.put((rr<9.5**2)&(q<1.7)&(np.abs(ly+4*np.sign(np.sin(lx/8*3.14)))<9),GLD); c.put((rr<9.5**2)&(q<.7)&(ly<4),CRM)
    return c.arr()
BGS=build_syn()
PUMP=(74,135,196); REL=(105,165); AUTO=(42,228); REC=(36,69,102,135,168,201,234); PLUG=(9.9,10.5,11.1)
SER=spr(["..ooo..",".ogcgo.","ogccggo","oggggbo","ogggbbo",".obbbo.","..ooo.."],{".":-1,"o":K,"g":GLD,"c":CRM,"b":OCH})
DRG=spr(["..ooo.ooo..",".occcorrro.","occ.corrrro","occcc.rrrro",".occcorrro.","..ooocooo..","....occo...","....ogco...",".....oo...."],{".":K,"o":K,"c":CRM,"r":RD,"g":GRE}); DRG[0,:2]=DRG[0,-2:]=DRG[6:,:3]=DRG[6:,-3:]=-1
def rel_times():
    out=[]; t=6.2; k=0
    while t<21.2: out.append((round(t*8)/8,REL[k%2])); k+=1; t+=.62 if t<15 else 1.35 if t<18 else .42
    return out
RELS=rel_times()
def simulate():
    """8 fps particle life: released -> drifts -> docks on a receptor -> pumped back, unless that pump is plugged."""
    r=np.random.default_rng(3); P=[]; F=[]; hit=[]; suck=[]
    for x in np.linspace(40,230,6): P.append(dict(x=x,y=266.,vx=0,vy=0,s="free",u=0,k=0,cd=0))
    for f in range(48,170):
        t=f/8; h=set(); sk=set()
        for rt,x in RELS:
            if rt==t: P+=[dict(x=x+r.uniform(-5,5),y=244.,vx=r.uniform(-3,3),vy=r.uniform(1.5,4),s="free",u=0,k=0,cd=0) for _ in range(5 if t<15 else 4 if t<18 else 6)]
        busy={p["k"] for p in P if p["s"]=="bound"}
        for p in P:
            p["cd"]-=1
            if p["s"]=="free":
                p["vx"]=p["vx"]*.8+r.uniform(-2.4,2.4); p["vy"]=p["vy"]*.7+r.uniform(-1.9,1.9); p["x"]+=p["vx"]; p["y"]+=p["vy"]
                if p["x"]<12 or p["x"]>258:
                    if t>12 and r.random()<.12: p["s"]="gone"
                    p["vx"]*=-1; p["x"]=min(258,max(12,p["x"]))
                p["y"]=min(285,max(250,p["y"]))
                for i,x in enumerate(REC):
                    if i not in busy and p["cd"]<0 and abs(p["x"]-x)<11 and p["y"]>268: p.update(s="bound",k=i,u=0,x=x,y=287.); busy.add(i); break
                for i,x in enumerate(PUMP):
                    if p["s"]=="free" and t<PLUG[i]-.3 and abs(p["x"]-x)<15 and p["y"]<266: p.update(s="pump",k=i,u=0)
            elif p["s"]=="bound":
                h.add(p["k"]); p["u"]+=1
                if p["u"]>7+r.integers(0,5): p.update(s="free",y=276.,vy=-5.,vx=r.uniform(-3,3),cd=10)
            elif p["s"]=="pump":
                sk.add(p["k"]); p["u"]+=1; p["x"]+=(PUMP[p["k"]]-p["x"])*.6; p["y"]-=9
                if p["u"]>7: p["s"]="gone"
        P=[p for p in P if p["s"]!="gone"]; F.append([(p["x"],p["y"]) for p in P]); hit.append(h); suck.append(sk)
    return F,hit,suck
SIM=simulate()
VES=[(x,y) for x,y in ((94,206),(118,212),(150,208),(178,206),(98,184),(126,190),(154,184),(180,180),(110,162),(140,164),(166,158),(132,140),(112,136),(154,134),(48,200),(224,198))]
def vesicle(d,x,y,r=9,n=5,seed=0):
    d.ellipse((x-r-1,y-r-1,x+r+1,y+r+1),fill=K); d.ellipse((x-r,y-r,x+r,y+r),fill=P4); d.ellipse((x-r+2,y-r+2,x+r-2,y+r-2),fill=OUT)
    for i in range(n): q=i*2.4+seed; w=(r-4)*math.sqrt((i+.3)/n); a,b=x+w*math.cos(q),y+w*math.sin(q); d.rectangle((a-1,b-1,a+1,b+1),fill=GLD); d.point((a-1,b-1),fill=CRM)
    d.arc((x-r,y-r,x+r,y+r),190,280,fill=CRM)
def pump_(d,x,state,f):
    """SERT: two halves of a rocking barrel. state 0 idle, 1 pumping, 2 plugged."""
    y=int(bot(x))-4; s=2 if state==1 and f%2 else 0; lo,hi=(9-s,4+s) if state!=2 else (9,3)
    for sg in (-1,1):
        p=[(x+sg*hi,y-17),(x+sg*(hi+9),y-14),(x+sg*(hi+10),y),(x+sg*(lo+7),y+14),(x+sg*lo,y+16),(x+sg*3,y)]; d.polygon(p,fill=GRE); d.line(p+[p[0]],fill=K,width=2)
        for k in range(3): xx=x+sg*(6+k*3); d.line((xx,y-10,xx+sg,y+9),fill=(CRM if sg<0 and k==1 else Q2))
    if state==1: 
        yy=y+24-(f%3)*4; d.line((x-5,yy+4,x,yy),fill=CRM,width=2); d.line((x,yy,x+5,yy+4),fill=CRM,width=2)
def receptor(d,x,on,f):
    y=int(top2(x)); cc=P4 if not on else GLD
    for sg in (-1,1): p=[(x+sg*2,y+12),(x+sg*7,y+11),(x+sg*8,y-2),(x+sg*11,y-12),(x+sg*7,y-14),(x+sg*3,y-5)]; d.polygon(p,fill=cc); d.line(p+[p[0]],fill=K,width=1); d.line((x+sg*6,y+8,x+sg*6,y-3),fill=CRM if on else P3)
    if on:
        for k in range(3): yy=y+18+((f*5+k*13)%42); d.rectangle((x-1+(k%2)*2,yy,x+(k%2)*2+1,yy+3),fill=GLD); d.point((x+(k%2)*2,yy),fill=CRM)
def auto_(d,x,on,f,off=0):
    y=int(bot(x))-3-off
    if off>3: d.ellipse((x-15,y-15,x+15,y+15),fill=OUT,outline=P4)
    d.rounded_rectangle((x-9,y-12,x+9,y+12),4,fill=K); d.rounded_rectangle((x-8,y-11,x+8,y+11),3,fill=3); d.line((x-5,y-8,x-5,y+8),fill=CRM); d.ellipse((x-5,y-5,x+5,y+5),fill=RD if on and f%4<3 else OUT,outline=K)
    if on: d.point((x-2,y-2),fill=CRM)
def lens(c,x,y,t0,t1,t,name):
    p=ease((t-t0)/.25)*(1-ease((t-t1)/.2)); 
    if p<=.05: return
    R=38*p; rr=np.hypot(XX-x,YY-y); c.put(rr<R+3.5,K); c.put(rr<R+2.2,CRM); c.put(rr<R,K); c.put((rr<R)&(noise(XX,YY,9,4)>.55),DK)
    if p<1: return
    d=c.d; ro=.05*math.sin(t*5); Hx=lambda cx,cy,r=9.5:[(cx+r*math.cos(math.pi/6+k*math.pi/3),cy+r*math.sin(math.pi/6+k*math.pi/3)) for k in range(6)]
    w=9.5*math.sqrt(3); g=lambda q:(x+(q[0]-x)*math.cos(ro)-(q[1]-y)*math.sin(ro),y+(q[0]-x)*math.sin(ro)+(q[1]-y)*math.cos(ro))
    A,B_=Hx(x-w/2-1,y-9),Hx(x+w/2-1,y-9); Cc=Hx(x+w/2-1,y+19.5)                       # tetralin + dichlorophenyl: the real skeleton
    ln=lambda a,b,cc=CRM,k=2:(d.line((*g(a),*g(b)),fill=cc,width=k))
    for h in (A,B_,Cc): [ln(h[k],h[(k+1)%6]) for k in range(6)]
    ln(B_[1],Cc[4])
    for h,m in ((A,(x-w/2-1,y-9)),(Cc,(x+w/2-1,y+19.5))): q=g(m); d.ellipse((q[0]-4,q[1]-4,q[0]+4,q[1]+4),outline=RD)
    n=(B_[4][0],B_[4][1]-9); ln(B_[4],n); q=g(n); d.ellipse((q[0]-4,q[1]-4,q[0]+4,q[1]+4),fill=3,outline=K)
    for k in (1,2):
        v=Cc[k]; e=(v[0]+(v[0]-(x+w/2-1))*.7,v[1]+(v[1]-(y+19.5))*.7); ln(v,e); q=g(e); d.ellipse((q[0]-3,q[1]-3,q[0]+3,q[1]+3),fill=GRE,outline=K)
    text(d,x,y+56,name,14,CRM,K)
def synapse(t):
    f=int(t*8+1e-6); tq=f/8; c=C(); a=BGS.copy(); k=min(max(f-48,0),len(SIM[0])-1); parts,hit,suck=SIM[0][k],SIM[1][k],SIM[2][k]; c.a=a; c._im(); d=c.d
    brake=15.5<=t<18.6; docked=[x for x in REL]
    for i,(x,y) in enumerate(VES):
        x+=1.2*math.sin(f*.5+i*2); y+=1.2*math.cos(f*.4+i)
        if brake: y-=8*ease((t-15.5)/.6)
        vesicle(d,x,y,9 if i%3 else 8,5,i)
    for rt,x in RELS:                                                                   # exocytosis: dock, open, melt into the membrane
        u=tq-rt; yb=int(bot(x))
        if -.5<=u<0: vesicle(d,x,yb-14-26*ease(-u/.5)**1,9,5,x)
        elif 0<=u<.4:
            r=9-int(u*8); d.ellipse((x-r,yb-8-r,x+r,yb-8+r),fill=P4,outline=K); d.ellipse((x-r+2,yb-8-r+2,x+r-2,yb-8+r-2),fill=DK); d.rectangle((x-r+3,yb-8,x+r-3,yb+1),fill=DK)
            for sg in (-1,1): d.line((x+sg*(r+4),yb+4,x+sg*(r+8),yb+9),fill=CRM)
    for i,x in enumerate(REC): receptor(d,x,i in hit,f)
    for i,x in enumerate(PUMP): pump_(d,x,2 if t>=PLUG[i] else 1 if i in suck else 0,f)
    back=24*ease((t-18.5)/1.2); fade=t>=20.2
    for i,x in enumerate(AUTO):
        if not (fade and f%2) and t<20.8: auto_(d,x+(back*.5 if i==0 else -back*.5),brake,f,back)
        if brake:
            for j in range(3): r=10+((f*3+j*9)%27); d.arc((x-r,212-r,x+r,212+r),200 if i==0 else 220,320 if i==0 else 340,fill=RD,width=2)
    a=c.arr()
    for x,y in parts: stamp(a,SER,x,y)
    for i,x in enumerate(PUMP):                                                          # the drug drifts in and lodges in the pump's mouth
        u=ease((tq-PLUG[i]+1.1)/1.1)
        if u>0: sx=(-14,284,284)[i]; stamp(a,DRG,sx+(x-sx)*u,(268,272,262)[i]+(bot(x)+9-(268,272,262)[i])*u**3+3*math.sin(f)*(1-u))
    if tq>10.2:
        for i in range(5): u=((tq*.16+i*.21)%1); stamp(a,DRG,-14+300*u,(246,284,262,250,278)[i]+5*math.sin(f*.4+i))
    c.a=a; c._im(); d=c.d
    for i,x in enumerate(PUMP):
        u=t-PLUG[i]
        if 0<=u<.35:
            for j in range(8): q=j*.785; r=15+u*36; d.line((x+r*math.cos(q),248+r*math.sin(q),x+(r+6)*math.cos(q),248+(r+6)*math.sin(q)),fill=CRM,width=2)
        if u>=.1 and t<15: X0,Y0=x,int(bot(x))-26; rbox(d,X0-8,Y0-8,X0+8,Y0+8,K,4); [d.line((X0-4,Y0-4*s,X0+4,Y0+4*s),fill=RD,width=3) for s in (-1,1)]
    lens(c,220,120,10.0,11.85,t,"سرترالین"); d=c.d; b0=int(bot(74))
    if 6.3<=t<7.5: lbl(d,218,112,"سروتونین","پیام‌رسان",tuple(int(v) for v in min(parts,key=lambda p:abs(p[0]-172)+abs(p[1]-258))),GLD,True)
    elif 7.5<=t<9: lbl(d,52,112,"پمپِ بازجذب","جمعش می‌کنه",(74,b0-12),GRE,True)
    elif 9.9<=t<12: lbl(d,48,112,"پمپ","بسته شد!",(74,b0+4),RD,True)
    elif 12.3<=t<15: lbl(d,218,112,"گیرنده‌ها","پیام بیشتر",(201,int(top2(201))-10),GLD,True)
    elif 15.5<=t<18: lbl(d,46,112,"گیرنده‌ی ترمز","ترشح رو کم می‌کنه",(42,206),RD,True)
    elif 18.4<=t<20.2: lbl(d,46,112,"گیرنده‌ی ترمز","کم‌کم جمع میشه",(int(42+back*.5),int(206-back)),GRE,True)
    return c

# =============================== growing neuron ===============================
def grow_tree():
    r=random.Random(12); segs=[]
    def br(x,y,a,l,w,s,d):
        pts=[(x,y)]
        for k in range(6): a+=r.uniform(-.2,.2); x+=l/6*math.cos(a); y+=l/6*math.sin(a); pts.append((x,y))
        segs.append((pts,w,s,d))
        if d<4:
            for g in (-1,1): br(x,y,a+g*r.uniform(.3,.62),l*r.uniform(.66,.85),max(1,w-2),s+.5 if d<1 else s+.45,d+1)
    for a in (-2.75,-2.05,-1.35,-.6,.1,3.05): br(135+24*math.cos(a),250+22*math.sin(a),a,52,8,0,0)
    return segs
TREE=grow_tree()
def neuron(t):
    f=int(t*8+1e-6); c=C(); a=c.arr(); n=noise(XX,YY,40,5); a[:]=K; a[n>.5]=DK; a[(n>.43)&(n<=.5)&(BAY<.5)]=DK; m=np.abs(((noise(XX,YY,48,12)*5)%1)-.5)<.03; a[m]=P1; c.a=a; c._im(); d=c.d
    g=t/3; lim=.75+2.0*ease(g*1.05)
    for ps,o in ((3,K),(0,None)):
        d.line(wob(135,262,150,490,7,3,18),fill=o or P2,width=13+ps)
        for pts,w,s,dp in TREE:
            u=min(1,max(0,(lim-s)/.5)); k=int(u*6)
            if k<1: continue
            new=s>.9; d.line(pts[:k+1],fill=o if o is not None else (P3 if not new else GLD if u<1 else P4),width=w+ps,joint="curve")
            if o is None:
                if w>3: d.line([(x-1,y-1) for x,y in pts[:k+1]],fill=P4,width=1)
                for j in range(1,k+1):
                    x,y=pts[j]; q=j*2.3+x; r=3+w/2; xx,yy=x+r*math.cos(q),y+r*math.sin(q); d.line((x,y,xx,yy),fill=P3); d.ellipse((xx-1,yy-1,xx+1,yy+1),fill=GLD if new else P4)
                if u<1: x,y=pts[k]; d.ellipse((x-3,y-3,x+3,y+3),fill=CRM,outline=GLD)
    for k in range(5): y0=282+k*42; d.line(wob(137+k*2.6,y0,140+k*2.6,y0+32,3,1),fill=K,width=21); d.line(wob(137+k*2.6,y0,140+k*2.6,y0+32,3,1),fill=Q3,width=17); d.line(wob(133+k*2.6,y0+1,136+k*2.6,y0+30,3,1),fill=CRM,width=3)
    lx,ly=XX-135,YY-250; an=np.arctan2(ly,lx); rr=np.hypot(lx,ly); R=31+4*np.sin(an*6+1)+2*np.sin(an*11); c.put(rr<R+2,K); c.put(rr<R,flat(.75-(lx+ly*1.4)/110+(noise(XX,YY,9,3)-.5)*.4,[P1,P2,P2,P3,P4])); c.put(np.hypot(lx,ly)<15,K); c.put(np.hypot(lx,ly)<13.5,flat(.7-(lx+ly)/45+(noise(XX,YY,5,8)-.5)*.5,[OUT,P1,3])); c.put(np.hypot(lx-3,ly-2)<5,GLD); c.put(np.hypot(lx-1.5,ly)<2,CRM); d=c.d
    for i,(pts,w,s,dp) in enumerate(TREE):                                                  # signals run toward the cell body
        if lim>s+.5: u=1-((f*.12+i*.37)%1.6); 
        else: continue
        if u>0: x,y=pts[min(6,int(u*6))]; d.rectangle((x-2,y-2,x+2,y+2),fill=GLD,outline=K); d.point((x-1,y-1),fill=CRM)
    if t>.5: q=next(p for p,w,s,dp in TREE if dp==2 and p[-1][0]>170 and p[-1][1]>110); lbl(d,216,100,"شاخه‌های تازه","اتصال بیشتر",(int(q[3][0]),int(q[3][1])),GLD,True)
    return c

# =============================== body ===============================
def body(t):
    f=int(t*8+1e-6); tq=f/8; c=C(); a=c.arr(); a[:]=K; a[(XX%18<1)|(YY%18<1)]=DK; c.a=a; c._im()
    half=[(0,18),(22,20),(38,34),(43,62),(40,88),(30,108),(20,118),(20,140),(46,150),(86,162),(108,190),(116,250),(122,490),(0,490)]; pts=[(135+x,y) for x,y in half]; pts=smooth(pts+[(270-x,y) for x,y in pts[::-1]],4); m=mask_poly(pts)
    n=noise(XX,YY,20,3); c.put(m,DK); c.put(m&(n>.5),Q1); c.put(m&(n>.43)&(n<=.5)&(BAY<.5),Q1); e=erode(m,3); c.put(m&~e,Q3); c.put(edge(m),K); d=c.d
    for k in range(6):                                                                  # ribs, spine
        for sg in (-1,1): y=176+k*21; d.arc((135+sg*42-44,y-16,135+sg*42+44,y+34),200 if sg<0 else 210,330 if sg<0 else 340,fill=3,width=4)
    for k in range(17): y=122+k*17; d.rounded_rectangle((129,y,141,y+12),3,fill=3,outline=K)
    for sg in (-1,1):                                                                   # lungs
        m=mask_poly(smooth([(135+sg*12,172),(135+sg*34,166),(135+sg*62,200),(135+sg*70,256),(135+sg*40,262),(135+sg*14,244)],5)); c.put(m,flat(.8-np.abs(XX-135)/110+(noise(XX,YY,8,6)-.5)*.6,[P1,P1,P2])); c.put(edge(m),OUT)
    d=c.d
    ves=[(168,350),(182,318),(176,280),(160,240),(154,200),(150,160),(149,124),(146,96)]
    for o,w in ((K,12),(OUT,10),(RD,6)): d.line(smooth_line(ves),fill=o,width=w,joint="curve")
    m=mask_poly(smooth([(118,232),(136,220),(158,226),(164,246),(148,268),(130,262)],5)); c.put(m,flat(.9-(XX+YY-340)/80,[OUT,P2,RD,P4])); c.put(edge(m),K)     # heart
    m=mask_poly(smooth([(58,272),(100,262),(150,272),(128,300),(86,318),(60,308)],5)); c.put(m,flat(.8-(YY-262)/70+(noise(XX,YY,7,2)-.5)*.4,[OUT,P1,OCH])); c.put(edge(m),K)     # liver
    d=c.d
    for o,w in ((K,13),(P2,11),(P4,4)): d.line([(135,112),(134,170),(136,230),(140,276),(150,288)],fill=o,width=w,joint="curve")     # gullet
    m=mask_poly(smooth([(140,276),(166,272),(188,292),(186,324),(160,344),(128,342),(116,330),(136,326),(150,312)],6)); c.put(m,flat(.85-(XX+YY*1.2-520)/110,[P1,P2,P3,P4])); c.put(m&(np.abs(((noise(XX,YY,12,8)*5)%1)-.5)<.08),P2); c.put(edge(m),K); d=c.d
    gut=[(118,334),(92,346),(94,362),(176,360),(184,376),(98,380),(92,398),(178,396),(186,414),(100,418),(94,436),(176,434),(182,452),(130,460)]
    for o,w in ((K,17),(P3,14),(P4,5)): d.line(smooth_line(gut),fill=o,width=w,joint="curve")
    lx,ly=np.abs(XX-135),YY-62; m=(lx/35)**2+(ly/34)**2<1; q=((noise(lx+60,YY,12,21)*5)%1); lit=ease((t-2.0)/.6); c.put(m,P3 if lit<.5 else P4); c.put(m&(np.abs(q-.5)<.13),P1 if lit<.5 else RD); c.put(m&(q>.75)&(BAY<.5),P4 if lit<.5 else CRM); c.put(m&(lx<1.2),OUT); c.put(edge(m),K); d=c.d
    if lit>.5:
        for j in range(12): q=j*.524+f*.1; r=42+(f%3)*3; d.line((135+r*math.cos(q),62+r*math.sin(q),135+(r+7)*math.cos(q),62+(r+7)*math.sin(q)),fill=GLD,width=2)
    # the tablet's journey
    if tq<.75: u=tq/.75; pill(d,135+5*u,112+170*u,.9+u,7,6)
    elif tq<1.25: u=(tq-.75)/.5; pill(d,156-34*u,306+24*u,1.9+u*2,7-3*u,6-4*u)
    if tq>=1:
        P=smooth_line(ves)
        for i in range(24):
            u=(tq-1.0-i*.05)/1.1
            if u<0: continue
            if u<.25: x,y=122+(168-122)*u*4,340+10*math.sin(i)+(10*u*4); col=CRM
            else: p=P[min(len(P)-1,int((min(u,1)-.25)/.75*(len(P)-1)))]; x,y=p[0]+(i%3-1)*2,p[1]; col=CRM if i%2 else RD
            if u>1: q=i*2.4; w=6+(i*7)%24; x,y=135+w*math.cos(q),62+w*math.sin(q)
            d.rectangle((x-2,y-2,x+1,y+1),fill=col,outline=K)
    if t<1: lbl(d,222,214,"مری",None,(141,230),GLD,True)
    elif t<2: lbl(d,222,256,"روده و خون","جذب میشه",(180,316),GLD,True)
    if t>2.2: z=ease((t-2.2)/.5); brackets(d,135,62,80-34*z,80-34*z)
    return c
def smooth_line(p,n=8):
    o=[]; p=[p[0]]+list(p)+[p[-1]]
    for i in range(1,len(p)-2):
        for k in range(n):
            u=k/n; o.append(tuple(.5*((2*p[i][j])+(-p[i-1][j]+p[i+1][j])*u+(2*p[i-1][j]-5*p[i][j]+4*p[i+1][j]-p[i+2][j])*u*u+(-p[i-1][j]+3*p[i][j]-3*p[i+1][j]+p[i+2][j])*u**3) for j in (0,1)))
    return o+[p[-1]]

# =============================== outside: same room, two moods ===============================
def room2(c,t,f,s,opening):
    """s: 0 low, 1 recovered. Lamp-lit kitchen table, window, plant and one person."""
    a=np.full((H,W),1,np.uint8); a[(XX%26<1)]=4; a[(noise(XX,YY,30,3)>.62)&(BAY<.4)]=4; c.a=a; c._im()
    wx=(XX>14)&(XX<256)&(YY>18)&(YY<222); sky=flat(.2+YY/250+(noise(XX+f*.6,YY*1.8,30,8)-.5)*(.9-.5*s),[3,13,13,CRM] if s<.5 else [13,13,13,CRM],.4); a=c.arr(); a[wx]=sky[wx]
    if s>.35: r=np.hypot(XX-212,YY-(120-66*ease((s-.35)/.5))); a[wx&(r<34)&(BAY<.5)]=GLD; a[wx&(r<22)]=GLD; a[wx&(r<17)]=CRM
    h=YY-(176+9*np.sin(XX/21)+5*np.sin(XX/9)); a[wx&(h>0)]=14; a[wx&(h>0)&(noise(XX,YY,7,2)>.55)]=4; a[wx&(h>26)]=4; a[wx&(h>26)&(BAY<.3)]=14
    if s<.6:
        for i in range(70): x=(i*53+f*3)%244+14; y=(i*31+f*23)%200+18; k=int(9*(1-s)); a[y:min(222,y+k),max(15,min(255,x))]=CRM if i%3 else 3
    fr=(wx&~((XX>21)&(XX<249)&(YY>25)&(YY<215)))|(wx&((np.abs(XX-135)<4)|(np.abs(YY-112)<3))); a[fr]=11; a[fr&((XX+YY)%11<2)]=12; c.a=a; c._im(); c.put(edge(wx),K); c.put(edge(fr),K); d=c.d
    d.rectangle((4,222,266,233),fill=CRM,outline=K); d.line((5,230,265,230),fill=3)
    px,py=38,222; d.polygon([(px-14,py-22),(px+14,py-22),(px+10,py),(px-10,py)],fill=RD,outline=K); d.rectangle((px-16,py-27,px+16,py-20),fill=RD,outline=K)
    for i in range(7):                                                                # the plant droops or stands
        an=-1.57+(i-3)*(.62-.3*s); L=34+(i%3)*7; bx=math.cos(an)*L*.6; by=math.sin(an)*L*(.45+.55*s); dr=(1-s)*26; P=[(px,py-26),(px+bx*.6,py-26+by),(px+bx*1.4,py-26+by*.9+dr)]; P=smooth_line(P,5); d.line(P,fill=K,width=6); d.line(P,fill=14,width=3); e=P[-1]; d.ellipse((e[0]-5,e[1]-6,e[0]+5,e[1]+6),fill=14,outline=K); d.line((e[0],e[1]-3,e[0],e[1]+3),fill=GLD)
        if s>.75 and i in (1,3,5): d.ellipse((e[0]-6,e[1]-12,e[0]+6,e[1]),fill=RD if i!=3 else GLD,outline=K); d.ellipse((e[0]-2,e[1]-8,e[0]+2,e[1]-4),fill=CRM)
    br=(0,0,1,1,2,2,1,1)[f%8]*.5; X0=140; dy=(1-s)*8+br
    m=mask_poly(smooth([(X0-26,232+dy),(X0-60,246+dy*1.4),(X0-88,274+dy),(X0-98,350),(X0+98,350),(X0+88,274+dy),(X0+60,246+dy*1.4),(X0+26,232+dy)],5)); n=noise(XX,YY*.6,18,6); c.put(m,flat(.82-np.abs(XX-X0+18)/150-(YY-235)/420+(n-.5)*.5,[4,4,5,5,13],.3)); c.put(m&(np.abs(((n*5)%1)-.5)<.05),4); c.put(edge(m),K); d=c.d
    m=mask_poly([(X0-15,214+dy),(X0+15,214+dy),(X0+19,250+dy),(X0-19,250+dy)]); c.put(m,flat(.8-(XX-X0+20)/60,[2,6,7])); c.put(m&(YY<228+dy),2); c.put(edge(m),K)
    m=(np.hypot((XX-X0)/36,(YY-250-dy)/14)<1)&~((np.hypot((XX-X0)/22,(YY-244-dy)/11)<1)); c.put(m,flat(.7-(XX-X0)/90,[4,5,13])); c.put(edge(m),K); d=c.d
    for sg in (-1,1): d.line((X0+sg*13,258+dy,X0+sg*15,290+dy),fill=K,width=4); d.line((X0+sg*13,258+dy,X0+sg*15,289+dy),fill=CRM,width=2)
    hx,hy=X0-(1-s)*3,164+dy*1.5
    for sg in (-1,1): m=np.hypot((XX-hx-sg*46)/8,(YY-hy-8)/12)<1; c.put(m,7 if sg<0 else 6); c.put(m&(np.hypot((XX-hx-sg*46)/4,(YY-hy-8)/7)<1),2); c.put(edge(m),K)
    m=mask_poly(smooth([(hx-44,hy-22),(hx-30,hy-50),(hx,hy-58),(hx+30,hy-50),(hx+44,hy-22),(hx+43,hy+16),(hx+30,hy+44),(hx+12,hy+57),(hx-12,hy+57),(hx-30,hy+44),(hx-43,hy+16)],5)); lx,ly=XX-hx,YY-hy
    c.put(m,flat(.92-np.hypot(lx+14,ly+6)/88+(noise(lx+99,ly+99,20,4)-.5)*.12,[2,6,7,7,8,8],.3))
    if s>.4:
        for sg in (-1,1): c.put(m&(np.hypot((lx-sg*27)/10,(ly-20)/6)<1)&(BAY<.55*s),RD)
    c.put(edge(m),K)
    hair=mask_poly(smooth([(hx-48,hy+2),(hx-54,hy-28),(hx-42,hy-62),(hx-14,hy-76),(hx+18,hy-76),(hx+46,hy-58),(hx+54,hy-26),(hx+47,hy+4),(hx+41,hy-18),(hx+30,hy-32),(hx+12,hy-26),(hx+2,hy-36),(hx-14,hy-22),(hx-28,hy-32),(hx-40,hy-16)],5)); q=np.sin(np.arctan2(ly+20,lx)*17+ly/14+2*noise(lx+99,ly+99,14,5)); c.put(hair,flat(.42+.3*q-(lx-0)/210-(ly+50)/200,[K,12,12,11],.3)); c.put(edge(hair),K); d=c.d
    for sg,l in ((-1,14),(1,-10),(1,20)): d.line([(hx+l,hy-66),(hx+l+sg*5,hy-80),(hx+l+sg*12,hy-84)],fill=K,width=4); d.line([(hx+l,hy-66),(hx+l+sg*5,hy-79)],fill=12,width=2)
    bl=f%22 in (9,10); gulp=opening and 2.25<=t<2.5
    for sg in (-1,1):                                                                 # eyes, lids, bags, brows
        ex,ey=hx+sg*20,hy-1; op=int(4+5*s)
        if bl or gulp: d.arc((ex-10,ey-5,ex+10,ey+7),10,170,fill=K,width=2)
        else:
            d.ellipse((ex-10,ey-8,ex+10,ey+8),fill=CRM,outline=K); gx,gy=(0,3) if s<.5 else (1,0)
            if opening and t>1.1: gx,gy=-2,3
            d.ellipse((ex-5+gx,ey-6+gy,ex+5+gx,ey+5+gy),fill=12); d.ellipse((ex-2+gx,ey-3+gy,ex+2+gx,ey+2+gy),fill=K); d.rectangle((ex-3+gx,ey-4+gy,ex-1+gx,ey-2+gy),fill=CRM)
            lid=ey-8+(9-op)*1.6
            if lid>ey-8: d.pieslice((ex-10,ey-8,ex+10,ey+8),180,360,fill=6) if lid>ey-1 else d.chord((ex-10,ey-8,ex+10,ey+8),205,335,fill=6)
            d.line((ex-10,max(lid,ey-7),ex+10,max(lid,ey-7)+(1-s)*sg*2),fill=K,width=2)
        if s<.7: d.arc((ex-9,ey+2,ex+9,ey+14),20,160,fill=6,width=2)
        t_=(1-s)*5; d.line((ex-sg*9,ey-15-t_,ex+sg*10,ey-15+t_*.5),fill=K,width=5); d.line((ex-sg*8,ey-15-t_,ex+sg*9,ey-15+t_*.5),fill=12,width=2)
    d.line([(hx+1,hy+6),(hx+5,hy+20),(hx-3,hy+22)],fill=2,width=2); d.point((hx-1,hy+16),fill=CRM)
    if gulp or (opening and 1.9<=t<2.25): r=7 if not gulp else 3; d.ellipse((hx-r,hy+36-r,hx+r,hy+36+r),fill=2,outline=K)
    elif s<.5: d.arc((hx-12,hy+35,hx+12,hy+47),205,335,fill=K,width=2)
    else: d.chord((hx-14,hy+24,hx+14,hy+43),10,170,fill=CRM if s>.8 else 2,outline=K); d.line((hx-15,hy+34,hx-12,hy+36),fill=K); 
    a=c.arr(); tb=YY>326; g=noise(XX*.3,YY*2.2,7,5); a[tb]=flat(.62+(g-.5)*1.0-(YY-326)/500,[12,11,11,11,GLD])[tb]; a[(YY>326)&(YY<331)]=GLD; a[(YY>=331)&(YY<333)]=12; a[(YY>325)&(YY<=326)]=K; c.a=a; c._im(); d=c.d
    gx=222; d.polygon([(gx-15,300),(gx+15,300),(gx+12,346),(gx-12,346)],fill=13,outline=K); d.rectangle((gx-13,300,gx+13,310),fill=3); d.line((gx-14,311,gx+13,311),fill=CRM,width=2); d.line((gx-8,315,gx-6,340),fill=CRM,width=2); d.line([(gx-15,300),(gx-12,346),(gx+12,346),(gx+15,300)],fill=K,width=2)
    d.polygon([(24,320),(104,320),(112,350),(16,350)],fill=3,outline=K); d.polygon([(26,321),(102,321),(104,326),(24,326)],fill=CRM)       # plain blister strip, no real packaging
    for r_ in range(2):
        for k in range(4):
            x=36+k*19-r_*1+(k-1.5)*r_*2; y=330+r_*12; gone=(k==2 and r_==0 and t>=1.1) or not opening and (k+r_)%2; d.ellipse((x-7,y-4,x+7,y+4),fill=K if gone else CRM,outline=K); d.line((x-4,y-2,x,y-3),fill=3 if gone else 13)
    if opening and 1.1<=t<2.3:
        u=ease((t-1.1)/1.1); x=74+(hx-74)*u; y=328+(hy+36-328)*u-46*math.sin(math.pi*u); pill(d,x,y,f*.9,10-4*u,9-4*u)
        if t<1.4:
            for j in range(7): q=-2.8+j*.42; d.line((74+14*math.cos(q),326+14*math.sin(q),74+25*math.cos(q),326+25*math.sin(q)),fill=GLD,width=3)
    return hx,hy
def p1(t):
    f=int(t*8+1e-6); c=C(); hx,hy=room2(c,t,f,0,True); d=c.d
    if .4<=t<1.1: lbl(d,66,270,"آسنترا","سرترالین",(74,328),GLD,True)
    cap(d,[[("قرصِ افسردگی",1),("مثل آسنترا",0)],[("چجوری کار می‌کنه؟",0)]],t,2); return c,gloom(DAY,.12)
def p9(t):
    f=int(t*8+1e-6); s=ease(t/2.2); c=C(); room2(c,t+10,f,s,False); d=c.d; tape(d,"کم‌کم","ff")
    if t<2.1: cap(d,[[("قرصِ شادی",1),("نیست",0)],[("کمک می‌کنه",0),("برگردی",1)]],t,2.2)
    else: cap(d,[[("شروع و قطعش",0)],[("فقط با",0),("پزشک",1)]],t-2.1,1.6)
    return c,gloom(DAY,.12+.88*s)
CAPS={1:([[("از روده میره توی",0),("خون",1)],[("و میرسه به",0),("مغز",1)]],3),2:([[("سروتونین",GLD),("پیام رو می‌رسونه",0)],[("ولی",0),("پمپ",GRE),("جمعش می‌کنه",0)]],3.6),3:([[("آسنترا",1),("میاد",0)],[("و دهنه‌ی پمپ رو",0),("می‌بنده",1)]],3),
 4:([[("سروتونین",GLD),("بیشتری",0)],[("بین سلول‌ها می‌مونه",0)]],3),5:([[("ولی حالت",0),("فوری",1),("خوب نمیشه",0)],[("سلول",0),("ترمز",1),("می‌گیره",0)]],3),6:([[("چند هفته طول می‌کشه",0)],[("تا این",0),("ترمز",1),("شل بشه",0)]],3),7:([[("احتمالاً مغز",0)],[("اتصال‌های تازه",1),("می‌سازه",0)]],3)}
TAPES={1:("چند ساعت","ff"),2:("داخل مغز","play"),3:("داخل مغز","play"),4:("همون روز","ff"),5:("هفته‌ی اول","ff"),6:("هفته‌ی ۲ تا ۶","ff"),7:("هفته‌ها بعد","ff")}
def draw(i,t):
    if i in (0,8): c,pal=(p1 if i==0 else p9)(t)
    else:
        c=body(t) if i==1 else neuron(t) if i==7 else synapse(T0[i]+t); pal=PSY; tape(c.d,*TAPES[i],**({"y":124} if i==1 else {})); cap(c.d,*[CAPS[i][0],t,CAPS[i][1]])
    a=np.array(c.im); n=round(t*30)
    if i in (2,8) and n<4:
        r=random.Random(n+i)
        for _ in range(9): y=r.randrange(H-14); h=r.randrange(3,14); a[y:y+h]=np.roll(a[y:y+h],r.randrange(-26,27),1); a[y,::2]=CRM
    im=Image.fromarray(a); im.putpalette(pal); return im
