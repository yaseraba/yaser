"""«Why does a kiss feel so good?»: 8 shots, built on the drawing engine in scenes.py.
Shot functions take story time (real time / SLOW). Camera moves run at 30 fps; every character pose is quantised to 8 fps through f."""
from scenes import *
from scenes import _f
SLOW=2   # 1 = the 10 s cut, 2 = the 20 s cut. Stretches events and camera; poses stay at 8 fps.
SHOTS=[(a*SLOW,b*SLOW) for a,b in SHOTS]
def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def cap(d, lines, t, dur, y=338):
    """Caption chips; words light up one after another, all lit by 45% of the shot."""
    ft=font(21,"Black"); n=sum(len(l) for l in lines); k=0; y+=max(0,round(6-t*60))
    for j,segs in enumerate(lines):
        ws=[(s,h,ft.getlength(s,direction="rtl",mode="1")) for s,h in segs]; sp=6
        tot=sum(w for *_,w in ws)+sp*(len(ws)-1); cy=y+j*33
        rbox(d,W//2-tot//2-9,cy-16,W//2+tot//2+9,cy+15,K,5); x=W/2+tot/2
        for s,h,w in ws:
            on=t>=k*dur*.45/n-1e-6; k+=1
            d.text((round(x-w),cy+6),s,font=ft,fill=(ORG if h else CRM) if on else BLU,direction="rtl",anchor="ls"); x-=w+sp
def label(d,x,y,l1,l2,to):
    """Two-line callout on a dark chip, with a leader line to its target."""
    ft=font(16); w=max((lambda b:b[2]-b[0])(tw(l,ft)) for l in (l1,l2)); x=min(max(x,w//2+14),W-w//2-14)
    for o,col in ((-1,K),(1,K),(0,CRM)): d.line((x+o,y+20,to[0]+o,to[1]),fill=col)
    d.rectangle((to[0]-2,to[1]-2,to[0]+2,to[1]+2),fill=K); d.rectangle((to[0]-1,to[1]-1,to[0]+1,to[1]+1),fill=CRM)
    rbox(d,x-w//2-7,y-17,x+w//2+7,y+26,K,4); text(d,x,y,l1,16,CRM); text(d,x,y+19,l2,16,GLD)
_tape=tape
def tape(d,s,kind="ff",y=66):
    b=tw(s,font(16)); rbox(d,10,y-12,16+14+5+b[2]-b[0]+7,y+13,K,4); _tape(d,s,kind,y)
def heart_mask(cx,cy,r):
    x=(XX-cx)/r; y=-(YY-cy)/r+.15; return (x*x+y*y-1)**3-x*x*y**3*1.15<0
def heart(c,cx,cy,r,cols=(MAG,ROS,ORG,PNK),out=K):
    if r<1: return
    big=heart_mask(cx,cy,r+max(1.3,r*.07)); m=heart_mask(cx,cy,r)
    c.put(big,out); c.put(m,ramp(.62-((XX-cx)+(YY-cy)*1.2)/(r*3.4),list(cols)))
def ring(d,x,y,r,col,n=20,skip=2):
    for i in range(n):
        if i%skip==0: a,b=i*2*math.pi/n,(i+1)*2*math.pi/n; d.line((x+r*math.cos(a),y+r*math.sin(a),x+r*math.cos(b),y+r*math.sin(b)),fill=col,width=2)

# ---------- the couple (two adults, in profile). Local origin = point where the lips meet ----------
FACE=[(-18,-80),(-9,-62),(-7,-50),(-10,-42),(-3,-29),(9,-17),(7,-12),(-2,-10),(-4,-7),(0,-3),(-3,1),(-1,5),(-7,10),(-5,18),(-12,27),(-28,27),(-48,18),(-60,4),(-84,0),(-96,-34),(-84,-76),(-50,-94)]
NECK=[(-36,12),(-37,44),(-30,72),(-96,84),(-86,40),(-82,-4)]
def person(c, kind, ox, oy, z, rot, f, eye="closed", smile=False):
    g=kind=="g"; s=1 if g else -1; co,si=math.cos(rot),math.sin(rot)
    P=lambda x,y:(ox+s*z*(x*co-y*si), oy+z*(x*si+y*co)); S=lambda l:[P(*p) for p in l]
    Q=lambda x,y:(ox+s*z*x,oy+z*y)                      # body: not tilted with the head
    lx,ly=(XX-ox)*s/z,(YY-oy)/z
    skin=[MAG,ROS,PNK,PNK,CRM] if g else [PLM,MAG,ROS,PNK,PNK]
    hairc=[K,BRN,BRN,OCH] if g else [K,NVY,NVY,IND]
    if g:                                               # long hair behind the neck
        m=mask_poly(smooth([P(-40,-88),P(-92,-84),P(-112,-30),P(-114,20),Q(-122,76),Q(-112,128),Q(-70,126),Q(-52,84),P(-52,20),P(-46,-40)]))
        c.put(m,ramp(noise(lx*z,ly*z*.09,4,21)*.9+.12,hairc)); c.put(edge(m),K)
    # neck, clothes
    m=mask_poly(smooth([P(*NECK[0]),Q(-34,48),Q(-24,78),Q(-100,90),Q(-90,40),P(*NECK[5])])); c.put(m,ramp(.35+(lx+80)/130-np.clip(30-ly,0,30)/60,skin)); c.put(edge(m),K)
    m=mask_poly(smooth([Q(-34,62),Q(-14,82),Q(-4,130),Q(-2,240),Q(-190,240),Q(-176,120),Q(-140,92),Q(-94,66),Q(-64,76)],5))
    cols=[MAG,ORG,GLD,GLD] if g else [NVY,TEA,GRN,GRN]
    c.put(m,ramp(.3+(lx+120)/190+(noise(lx*z,ly*z,8,5)-.5)*.3-(ly-60)/420,cols)); 
    if g: c.put(m&((np.floor(ly*z)%9)==0)&(noise(lx*z,ly*z,5,2)>.3),ORG)
    c.put(edge(m),K)
    # head
    m=mask_poly(smooth(S(FACE),5)); v=.98+(lx+0)/105-np.clip(ly-8,0,40)/55+(noise(lx*z,ly*z,10,4)-.5)*.16
    c.put(m,ramp(v,skin)); 
    if not g:                                           # stubble
        st=m&(ly>4)&(lx>-54)&(lx<-3)&(((np.floor(lx*z)+2*np.floor(ly*z))%4)==0)&(noise(lx*z,ly*z,4,8)>.3); c.put(st,MAG)
    bx,by=P(-30,-17); r=np.hypot((XX-bx)/(13*z),(YY-by)/(8*z)); c.put(m&(r<1)&((1-r)*(1.3 if g else 1.0)>BAY),ROS if g else ORG)
    c.put(edge(m),K if z<2 else BRN)
    d=c.d; w=max(2,round(1.6*z))
    lip=(MAG,ORG) if g else (MAG,ROS)
    d.polygon(smooth(S([(-12,-1),(-6,-6),(-2,-7),(1,-3),(-2,0)]),4),fill=lip[0]); d.polygon(smooth(S([(-12,0),(-2,0),(0,4),(-5,8),(-9,5)]),4),fill=lip[1] if g else lip[1])
    d.line(S([(-14,-2 if smile else 0),(-9,0),(-1,0)]),fill=BRN,width=max(1,round(z*.9)))
    if g: d.line(S([(-5,4),(-3,4)]),fill=CRM,width=max(1,round(z*.8)))
    d.line(S([(-2,-12),(-5,-14),(-3,-18)]),fill=MAG,width=max(1,round(z*.8)))
    if eye=="open":
        d.polygon(S([(-15,-42),(-19,-47),(-28,-45),(-31,-40),(-22,-37)]),fill=CRM); d.polygon(S([(-17,-46),(-23,-46),(-24,-39),(-18,-39)]),fill=TEA if g else BRN)
        d.line(S([(-14,-43),(-20,-48),(-30,-45),(-33,-41)]),fill=K,width=w); 
    elif eye=="half":                                   # unimpressed, lids half down
        d.polygon(S([(-15,-41),(-31,-41),(-22,-36)]),fill=CRM); d.polygon(S([(-17,-41),(-24,-41),(-23,-38),(-18,-38)]),fill=TEA if g else BRN); d.line(S([(-13,-42),(-33,-42)]),fill=K,width=w+1)
    else:
        d.line(S([(-14,-41),(-18,-38),(-26,-37),(-32,-40)]),fill=K,width=w)
        if g:
            for a,b in ((-15,-34),(-20,-32),(-26,-32)): d.line(S([(a-1,-38),(a+1,b)]),fill=K,width=max(1,w//2))
    d.line(S([(-11,-54),(-20,-60),(-34,-56)]),fill=BRN if g else K,width=w+(0 if g else 1))
    if g:
        m=mask_poly(smooth(S([(-15,-78),(-20,-92),(-50,-106),(-88,-96),(-110,-56),(-112,0),(-104,30),(-78,34),(-64,8),(-60,-24),(-48,-52),(-30,-66)])))
    else:
        ear=mask_poly(smooth(S([(-58,-28),(-68,-32),(-74,-20),(-68,-6),(-60,-8)]))); c.put(ear,ramp(.7+(lx+66)/30,skin)); c.put(edge(ear),K)
        m=mask_poly(smooth(S([(-12,-72),(-2,-88),(-22,-106),(-62,-110),(-98,-86),(-104,-40),(-94,-4),(-80,-2),(-77,-30),(-64,-36),(-56,-18),(-51,-22),(-52,-48),(-38,-66)])))
    c.put(m,ramp(noise(lx*z*.75+ly*z*.55,(ly*.75-lx*.55)*z*.1,4,22)*.8+.25-(ly+100)/420,hairc)); c.put(edge(m),K)
    if g:
        x,y=P(-60,12); rbox(c.d,x-2,y-2,x+2,y+3,GLD,2); c.d.point((x,y),fill=CRM)
def couple(c,f,gap,z=1.2,oy=218,eye="closed",smile=False,sway=0):
    person(c,"b",135+gap*z,oy-1,z,-.10+sway,f,eye,smile); person(c,"g",135-gap*z,oy,z,-.10+sway,f,eye,smile)
def floaters(c,f,n,seed,y0=330):
    r=random.Random(seed)
    for i in range(n):
        x=r.choice((r.randrange(12,78),r.randrange(192,258))); p=(f*5+r.randrange(260))%260; y=y0-p; s=r.choice((5,7,9)); x+=round(4*math.sin(f*.6+i))
        if y>64: heart(c,x,y,s,(MAG,ROS,ORG,PNK))

# ---------- skin of two lips pressed together ----------
CORP=[(24,1),(70,1),(112,1),(158,1),(204,1),(250,1),(46,-1),(92,-1),(136,-1),(182,-1),(228,-1)]
VPS=np.random.default_rng(5).random((90,2))*[420,150]+[-75,0]
def skin(t,f,z,mid=212):
    X=(XX-135)/z+135; Y=(YY-mid)/z; open_=14*(1-ease(t/.12))
    w=3*np.sin(X/29)+1.5*np.sin(X/11); up=Y<w; e=np.abs(Y-w)-open_-1; a=np.full((H,W),K,np.uint8)
    e=e-(2.5*np.sin(X/14.6+np.where(up,2,0)))*np.clip((e-8)/18,0,1)
    row=np.floor((e-2)/9); jx=X+row*6+np.where(up,5,0); u=(jx/12)%1; v=((e-2)/9)%1; rr=np.hypot((u-.5)*1.1,v-.5)
    q=ramp(.95-rr*.95-e/75+(noise(X,Y,4,3)-.5)*.2,[MAG,ROS,ROS,PNK,CRM]); q[rr<.17]=MAG; q[(u<.09)|(v<.12)]=MAG
    m=(e>=2)&(e<30); a[m]=q[m]; m=(e>=0)&(e<2); a[m]=ORG; m=(e>=30)&(e<32.5); a[m]=CRM
    n=noise(X,Y*1.3,38,1); fib=np.abs(np.sin((n*7+Y/26)*math.pi)); m=(e>=32.5)&(e<118)
    a[m]=ramp(.7-(e-33)/190+(noise(X,Y,50,4)-.5)*.6+(noise(X,Y,5,5)-.5)*.16,[PLM,PLM,MAG,MAG,ROS])[m]
    a[m&(fib<.06)]=PLM; a[m&(fib>.06)&(fib<.12)&(noise(X,Y,17,6)>.55)]=ROS
    m=(e>=118)&(e<134); a[m]=ramp(np.sin((e-118)/16*math.pi)*.95,[BRN,MAG,ORG,ORG])[m]
    pk=np.hypot(((X+f*5)%30-15)/7,(e-126)/4); a[m&(pk<1.2)]=MAG; a[m&(pk<1)]=ROS; a[m&(pk<.45)]=PNK
    m=e>=134
    if m.any():
        px,py=X[m],np.minimum(e[m]-134,150); d2=(px[:,None]-VPS[:,0])**2+(py[:,None]-VPS[:,1])**2; dd=np.sqrt(np.partition(d2,1,1)[:,:2]); dd.sort(1); idx=d2.argmin(1)
        full=np.zeros((H,W)); full[m]=.6-((px-VPS[idx,0])+(py-VPS[idx,1])*1.4)/36; g=np.zeros((H,W)); g[m]=dd[:,1]-dd[:,0]
        q=ramp(full,[OCH,GLD,GLD,CRM]); q[g<2.6]=BRN; a[m]=q[m]
    return a,lambda x,y:((x-135)*z+135,y*z+mid)

# ---------- brain ----------
HEAD=smooth(FACE[:16]+[(-36,30),(-37,60),(-30,120),(-112,120),(-92,60),(-86,8),(-98,-34),(-86,-78),(-50,-96)],5)
BRAIN=smooth([(-26,-62),(-22,-50),(-32,-40),(-44,-36),(-54,-27),(-72,-27),(-84,-34),(-88,-52),(-80,-72),(-62,-85),(-42,-82)],5)
ROUTE=smooth([(-6,2),(-18,2),(-34,-2),(-48,-8),(-58,-16),(-61,-28),(-59,-44),(-55,-60),(-55,-60),(-6,2)],8)[8:-22]
def brain(c,P,z,ox,oy,f,glow=0):
    m=mask_poly([P(*p) for p in BRAIN]); lx,ly=(XX-ox)/z,(YY-oy)/z
    r=np.hypot(lx+55,(ly+56)*1.1)+7*noise(lx,ly,7,31)+4*np.sin(np.arctan2(ly+56,lx+55)*7); fold=np.abs(np.sin(r/4.3*math.pi/1.6))
    v=.75-((lx+55)*-.3+(ly+56))/70+(fold-.5)*.45
    c.put(m,ramp(v,[MAG,ROS,PNK,CRM])); c.put(m&(fold<.2),MAG)
    if glow: rr=np.hypot(lx+55,ly+58)/glow; c.put(m&(rr<1)&((1-rr)*1.5>BAY),GLD); c.put(m&(rr<.45)&((.5-rr)*3>BAY),CRM)
    cb=mask_poly(smooth([P(*p) for p in ((-84,-30),(-70,-28),(-66,-20),(-74,-13),(-86,-18))])); c.put(cb,ramp(.5+.5*np.sin(ly*2.6),[MAG,ROS,PNK])); c.put(edge(cb),K); c.put(edge(m),K)
def blob(c,cx,cy,r,cols,f,seed,name=None,mood="happy",size=17):
    """Round messenger molecule with a face."""
    cy+=(0,1,2,1)[(f+seed)%4]; cell(c,cx,cy,r,r*.9,cols,f=f,seed=seed); d=c.d; k=r/20
    for s in (-1,1):
        x=cx+s*7*k; y=cy-3*k
        if mood=="love": heart(c,x,y,4*k+1,(ORG,ORG),K); d=c.d
        else: d.line([(x-3*k,y+2*k),(x,y-2*k),(x+3*k,y+2*k)],fill=K,width=max(1,round(2*k)))
        d.rectangle((cx+s*12*k-2*k,cy+3*k,cx+s*12*k+1*k,cy+4*k),fill=ORG)
    d.line([(cx-4*k,cy+5*k),(cx-2*k,cy+8*k),(cx+2*k,cy+8*k),(cx+4*k,cy+5*k)],fill=K,width=max(1,round(2*k)))

# ---------- shots ----------
def k1(c,t,f):
    outside(c,f); tq=f/8/SLOW; gap=-3 if tq>=1 else 26*(1-ease(tq/1.0))-3*ease(tq/1.0)
    z=1.2+.06*ease(t/1.5); couple(c,f,gap,z,eye="open" if tq<.6 else "closed",sway=.02*math.sin(f*.8))
    if t>=1: 
        q=t-1; ring(c.d,135,216,8+q*150,CRM,24); ring(c.d,135,216,2+q*110,ORG,20)
        heart(c,135,128-q*24,min(17,5+q*70))
    cap(c.d,[[("وقتی",0),("همو",0),("می‌بوسین",1)],[("توی بدنتون",0),("چی میشه؟",1)]],t,1.5,344)
def k2(c,t,f):
    outside(c,f+12); z=1.7+.55*ease(t/1.5); oy=222; couple(c,f,-3-(f%4==1),z,oy)
    for i in range(12):                                 # touch sparks around the contact line
        a=i*math.pi/6+.2; r=(14+((f*4+i*7)%26))*z/2.6; x,y=135+r*math.cos(a)*.8,oy+r*math.sin(a); s=1+(i+f)%2
        c.d.rectangle((x-s-1,y-s-1,x+s+1,y+s+1),fill=K); c.d.rectangle((x-s,y-s,x+s,y+s),fill=GLD if i%2 else CRM)
    label(c.d,206,104,"نوک عصب‌ها","خیلی متراکم",(141,oy-6)); tape(c.d,"تماس لب‌ها","play")
    cap(c.d,[[("لب",1),("از",0),("حساس‌ترین",1)],[("جاهای",0),("پوسته",0)]],t,1.5,350)
def k3(c,t,f):
    z=1.05+.4*ease(t); a,scr=skin(t,f,z); c.a=a; c._im()
    for i,(x,s) in enumerate(CORP):                     # touch receptors and their nerve fibres
        on=t>.12+.05*((i*4+1)%11); y=s*46; pts=[]
        for k in range(13): kk=k/12; pts.append(scr(x+6*math.sin(kk*4+i)*kk,y+s*(8+kk*62)))
        c.d.line(pts,fill=K,width=round(5*z)); c.d.line(pts,fill=GLD if on else OCH,width=round(2*z))
        if on: px,py=pts[(f*3+i*5)%13]; c.d.rectangle((px-2,py-2,px+2,py+2),fill=CRM)
        px,py=scr(x,y); cell(c,px,py,8*z,11*z,[OCH,GLD,CRM] if on else [BRN,OCH,OCH],f=f,seed=i)
        for q in (-5,-1,3): c.d.line((px-5*z,py+q*z+1,px+5*z,py+q*z-1),fill=OCH if on else BRN)
        if on and (f+i)%3==0: ring(c.d,px,py,15*z,CRM,14)
    lx,ly=scr(158,46); lx2,ly2=scr(136,-46); label(c.d,200,104,"گیرنده‌ی لمس","فعال شد!",(lx2+3,ly2-3)); tape(c.d,"زیر پوست لب","play")
    cap(c.d,[[("گیرنده‌های لمس",1)],[("روشن میشن",0)]],t,1,350)
def k4(c,t,f):
    v=np.hypot(XX-150,YY-190)/330; a=ramp(1-v+(noise(XX,YY,30,3)-.5)*.2,[K,K,NVY,NVY]); a[(YY.astype(int)%18==0)&(XX.astype(int)%6==0)|((XX.astype(int)%18==0)&(YY.astype(int)%6==0))]=IND; c.a=a; c._im()
    z=1.95+.35*ease(t); ox=228+z*4; oy=278+14*ease(t); P=lambda x,y:(ox+x*z,oy+y*z)
    m=mask_poly([P(*p) for p in HEAD]); rim=np.zeros_like(m)
    e=m.copy(); 
    for _ in range(9): e=e&~edge(e); rim|=(m&~e)&(BAY>_/9)
    c.put(m,ramp(.25+(noise(XX,YY,26,7))*.5,[NVY,IND,IND])); c.put(rim,BLU); c.put(edge(m),LAV)
    p=min(1,t/.62); brain(c,P,z,ox,oy,f,glow=0 if p<1 else 12+3*(f%3)+(t-.62)*30)
    R=[P(*q) for q in ROUTE]; n=max(2,int(p*len(R))); d=c.d
    d.line(R,fill=K,width=9); d.line(R,fill=OCH,width=5); d.line(R[:n],fill=GLD,width=5); d.line(R[:n],fill=CRM,width=2)
    for br in ([(-34,-2),(-26,-14),(-14,-20)],[(-34,-2),(-26,10),(-14,16)]): q=[P(*b) for b in br]; d.line(q,fill=K,width=6); d.line(q,fill=GLD if p>.3 else OCH,width=2)
    x,y=R[n-1]; r=6+(f%2)*2
    if p<1: rbox(d,x-r-2,y-r-2,x+r+2,y+r+2,ORG,r+2); rbox(d,x-r+2,y-r+2,x+r-2,y+r-2,CRM,r-2)
    else: ring(d,x,y,16+(t-.62)*90,CRM,24)
    heart(c,*P(-2,1),7)
    label(c.d,216,112,"مغز","خبردار شد",P(-38,-70)); tape(c.d,"عصب سه‌قلو","ff")
    cap(c.d,[[("پیام",0),("با عصب",1)],[("میره به مغز",0)]],t,1,360)
def tissue(f,cols,seed=1,dx=0):
    n=noise(XX+dx,YY*1.2,42,seed); fib=np.abs(np.sin((n*7+YY/40)*math.pi)); a=ramp(.75-np.hypot(XX-135,YY-210)/330+(noise(XX+dx,YY,55,seed+3)-.5)*.7+(noise(XX,YY,5,5)-.5)*.15,cols)
    a[(fib<.05)&(noise(XX,YY,17,6)>.4)]=cols[0]; a[(fib>.05)&(fib<.1)&(noise(XX,YY,17,6)>.6)]=cols[-1]; return a
def k5(c,t,f):
    c.a=tissue(f,[NVY,PLM,PLM,MAG]); c._im(); u=round(4*math.sin(t*2))
    for x0,y0,x1,y1,w in ((-10,150,60,250,4),(280,120,220,240,4),(-10,420,90,330,5),(280,430,190,330,5)): c.d.line((x0,y0,(x0+x1)/2,(y0+y1)/2-14,x1,y1),fill=K,width=w+5); c.d.line((x0,y0,(x0+x1)/2,(y0+y1)/2-14,x1,y1),fill=OCH,width=w)
    ax=mask_poly(smooth([(122,-20),(150,-20),(150,60),(160,108),(212,128+u),(222,168),(196,196),(135,203),(74,196),(48,168),(58,128+u),(112,108),(122,60)]))
    c.put(ax,ramp(.72-((XX-135)*.6+(YY-140))/170+(noise(XX,YY,9,4)-.5)*.2,[NVY,IND,BLU,LAV,LAV])); e=edge(ax); c.put(e,K); c.put(edge(ax&~e),CRM)
    pk=(t*260)%200                                      # arriving impulse
    c.put(ax&(np.abs(YY-pk)<7)&(YY<125),GLD); c.put(ax&(np.abs(YY-pk)<3)&(YY<125),CRM)
    post=YY>272+7*np.cos((XX-135)/38)+4*np.sin(XX/17); c.put(post,ramp(1-(YY-262)/120+(noise(XX,YY,9,8)-.5)*.25,[PLM,MAG,ROS,PNK])); c.put(edge(post),K)
    for i in range(6):                                  # receptors
        x=30+i*42; y=272+7*math.cos((x-135)/38)+4*math.sin(x/17); hit=(f+i*2)%5<2 and t>.5
        for s in (-1,1): rbox(c.d,x+s*8-5,y-13,x+s*8+5,y+13,K,4); rbox(c.d,x+s*8-3,y-11,x+s*8+3,y+11,GLD if hit else GRN,3)
        if hit: ring(c.d,x,y-14,14,CRM,12)
    G=[OCH,GLD,GLD,CRM]
    for i,(x,y) in enumerate(((74,150),(104,140),(168,140),(198,152),(88,176),(184,177))): cell(c,x,y,10,9,[MAG,ROS,PNK],f=f,seed=i); rbox(c.d,x-4,y-4,x+4,y+4,GLD,3); c.d.point((x-1,y-2),fill=CRM)
    n=min(12,int(f*1.4)+2); r=random.Random(3)
    for i in range(n):
        x=r.randrange(24,246); p=(f*7+r.randrange(56))%56; y=207+p; rbox(c.d,x-4,y-4,x+4,y+4,K,4); rbox(c.d,x-3,y-3,x+3,y+3,GLD,3); c.d.rectangle((x-2,y-2,x-1,y-1),fill=CRM)
    k=ease((t-.15)/.35)
    if k>0: blob(c,135,172+66*k,8+22*k,G,f,1)
    label(c.d,214,82,"دوپامین","حس پاداش",(158,232)); tape(c.d,"داخل مغز","play")
    cap(c.d,[[("دوپامین",1),("آزاد میشه",0)],[("مغز میگه:",0),("بازم!",1)]],t,1.5,346)
def k6(c,t,f):
    dx=t*70; a=tissue(f,[NVY,PLM,MAG,MAG],7,dx); top=128+8*np.sin((XX+dx)/40); bot_=318+8*np.sin((XX+dx)/46+1)
    m=(YY>top)&(YY<bot_); q=(YY-top)/(bot_-top); a[m]=ramp(np.sin(q*math.pi)*.75+(noise(XX+dx*2,YY*2.4,24,5)-.5)*.45,[PLM,MAG,MAG,ROS])[m]
    for lo,hi in ((top-14,top),(bot_,bot_+14)):
        w=(YY>=lo)&(YY<hi); u=((XX+dx)/22)%1; vv=(YY-lo)/(hi-lo); rr=np.hypot((u-.5)*1.5,vv-.5); q=ramp(.95-rr*.9,[MAG,ROS,PNK,CRM]); q[u<.07]=K; q[rr<.18]=MAG; a[w]=q[w]; a[(np.abs(YY-lo)<1)|(np.abs(YY-hi)<1)]=K
    c.a=a; c._im(); r=random.Random(6)
    for i in range(9):                                  # red blood cells
        x=(r.randrange(330)+f*9*(1+i%2*.4))%330-30; y=r.randrange(150,300); cell(c,x,y,17,11,[MAG,MAG,ORG,ROS],f=f,seed=i); rbox(c.d,x-7,y-3,x+7,y+4,MAG,3)
    for i in range(5): x=(r.randrange(300)+f*7)%300-15; y=r.randrange(146,304); heart(c,x,y,6,(TEA,GRN,GRN,CRM))
    k=ease(t/.4); g=(1-k)*46; A,B=95-g,175+g; hy=226
    for x0,x1 in ((A+22,133),(B-22,137)): c.d.line((x0,hy+8,x1,hy+12),fill=K,width=11); c.d.line((x0,hy+8,x1,hy+12),fill=GRN if x0<135 else LAV,width=6)
    blob(c,A,hy,37,[TEA,GRN,GRN,CRM],f,2,mood="love"); blob(c,B,hy,37,[IND,BLU,LAV,CRM],f,2,mood="love")
    if k>=1: heart(c,135,176-(f%4),13+(f%2)*2)
    label(c.d,204,82,"اکسی‌توسین","هورمون صمیمیت",(B,192)); tape(c.d,"توی خون","ff")
    cap(c.d,[[("اکسی‌توسین",1)],[("حس نزدیکی میاره",0)]],t,1,352)
def k7(c,t,f):
    ph=(t*4)%1; b=max(0,1-ph*3.2); R=84+9*b                 # double-time beat: 4 per second
    an=np.arctan2(YY-206,XX-135); rd=np.hypot(XX-135,YY-206); a=ramp(.95-rd/300+.16*b+(noise(XX,YY,20,3)-.5)*.2,[K,K,PLM,PLM,MAG])
    a[(np.sin(an*12+f*.35)>.35)&(rd>98)&(BAY<.5)]=PLM
    for k in range(3): w=np.abs(rd-(105+k*48+ph*48)); a[(w<1.6)]=(ROS,MAG,PLM)[k]
    c.a=a; c._im()
    def tube(p,w,cols): 
        c.d.line(p,fill=K,width=w+5,joint="curve"); c.d.line(p,fill=cols[0],width=w,joint="curve"); c.d.line([(x-w*.2,y) for x,y in p],fill=cols[1],width=max(2,w//3),joint="curve")
    tube([(120,170),(118,132),(132,104),(158,102),(172,122),(170,150)],20,(MAG,ROS)); tube([(98,170),(92,128),(84,96)],16,(IND,BLU)); tube([(150,104),(152,74)],9,(MAG,ROS)); tube([(132,106),(128,80)],9,(MAG,ROS)); tube([(196,190),(238,170),(275,176)],12,(IND,BLU)); tube([(76,196),(36,178),(-6,186)],12,(IND,BLU))
    big=heart_mask(135,212,R+3); m=heart_mask(135,212,R); c.put(big,K); lx,ly=(XX-135)/R,(YY-212)/R
    c.put(m,ramp(.68-(lx*.45+ly*.75)*.62+(noise(lx*84,ly*84,13,6)-.5)*.3,[PLM,MAG,ROS,ORG,PNK]))
    for p in ([(.08,-.62),(.02,-.42),(.1,-.25)],[(-.92,-.2),(-.7,.02),(-.62,.2)],[(-.72,.0),(-.55,-.12)],[(.94,-.3),(.72,-.05),(.6,.2)],[(.74,-.05),(.55,-.2)],[(.02,.95),(.06,.7),(-.08,.5)],[(.05,.72),(.22,.52)]):
        q=[(135+x*R,212+y*R) for x,y in p]; c.d.line(q,fill=PLM,width=6,joint="curve"); c.d.line(q,fill=GLD,width=2,joint="curve")
    c.d.line([(135-R*.72,212-R*.42),(135-R*.6,212-R*.62),(135-R*.42,212-R*.7)],fill=CRM,width=5)
    d=c.d
    for s in (-1,1): x=135+s*22; d.line([(x-9,214),(x,205),(x+9,214)],fill=K,width=5); d.rectangle((x+s*13-5,221,x+s*13+4,224),fill=ORG)
    d.line([(122,226),(128,233),(142,233),(148,226)],fill=K,width=5)
    pts=[]                                              # ECG trace
    for x in range(0,W,2):
        u=((x+t*270*1)%68)/68; y=312; y+=-7*math.exp(-((u-.25)/.04)**2)+9*math.exp(-((u-.42)/.02)**2)-34*math.exp(-((u-.47)/.022)**2)+13*math.exp(-((u-.53)/.022)**2)-9*math.exp(-((u-.72)/.05)**2); pts.append((x,y))
    d.line(pts,fill=K,width=6); d.line(pts,fill=GRN,width=2)
    label(d,212,84,"ضربان","میره بالا",(178,150)); tape(d,"قلب","ff")
    cap(d,[[("قلبت",0),("تندتر",1),("می‌زنه",0)]],t,1,352)
def k8(c,t,f):
    outside(c,f+24); tq=f/8/SLOW; g=-3 if tq<.9 else -3+20*ease((tq-.9)/.5)
    z=1.32-.12*ease(t/1.5); floaters(c,f,7,9,300); couple(c,f,g,z,eye="closed" if tq<1.1 else "open",smile=tq>=.9,sway=.02*math.sin(f*.8)); floaters(c,f+9,5,4,330)
    if t<.35: ring(c.d,135,216,10+t*420,CRM,28)
    cap(c.d,[[("لمس +",0),("پاداش +",0),("صمیمیت",0)],[("واسه همینه",0),("انقدر خوبه!",1)]],t,1.5,344)
FN=[k1,k2,k3,k4,k5,k6,k7,k8]
def draw(i,t):
    c=C(); FN[i](c,t/SLOW,int(t*8+1e-6)); a=np.array(c.im)
    n=round(t*30)
    if i in (2,4,6) and n<3:                            # tape-style tear on the first frames after a cut
        r=random.Random(i*10+n)
        for _ in range(9): y=r.randrange(H-14); h=r.randrange(3,14); a[y:y+h]=np.roll(a[y:y+h],r.randrange(-26,27),1); a[y,::2]=CRM
    im=Image.fromarray(a); im.putpalette(PAL); return im
