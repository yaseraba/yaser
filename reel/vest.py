"""Why a soft vest stops a bullet and a T-shirt does not. 42 s, no text. 120 BPM: 1 bar = 2 s.
Man in a T-shirt is hit and falls; time runs back; a vest drops on him; same bullet again. Before the long look inside the vest, two controls show
that it is the MATERIAL, not the number of sheets: one yarn against one yarn under equal weights (and why: short tangled fibres slide apart,
long straight chains are locked together by cross-bonds), then 18 sheets of cotton against 18 of aramid with two identical bullets.
Scenes keep their own inner clocks; draw() maps film time T to them: cotton t=T+3, man with vest t=T-1, vest from T=22 and the ending t=T-8."""
from nozzle import *
from nozzle import E_
SHOTS=[(0,42)]; IY=272.; XS,XB=-36.,44.; XM=375.; MX=420.; LG,RED=14,15; S_IN0,S_IN1,HITS,V_IN0,V_IN1,STOP,REB=5.5,8.,10.,11.5,24.,22.,23.2
N_,SPC,NBRK=18,9.,7
VN=[(11.5,-64),(13.7,-48),(14,0),(14.25,9),(14.5,18),(14.75,27),(15,36),(15.5,46),(16,58),(16.5,70),(17,80),(18,93),(19,104),(20,111),(22,118)]; BEATS=[14,14.25,14.5,14.75,15,15.5,16,16.5,17,18,19,20]
def vnose(t):
    for (a,p),(b,q) in zip(VN,VN[1:]):
        if a<=t<b: u=(t-a)/(b-a); return p+(q-p)*(u if t<14 else 1-(1-u)**2.2)
    if t<VN[0][0]: return VN[0][1]
    return 118.-(2.2*math.exp(-(t-22)*5)*math.sin((t-22)*34) if t<REB else 0)
def vbul(t):                                                                               # bullet nose x, drop y
    if t<REB: return vnose(t),0.
    u=t-REB; return 118-88*(1-max(0,1-u/.8)**1.8),0.
mush=lambda t:float(np.interp(t,[14.2,15,16,17,18,20,22],[0,.10,.32,.55,.72,.92,1])) if t<V_IN1 else 1.
RF=lambda m:11+17*m
_g=np.arange(14,22,1/120); _vn=np.array([vnose(x) for x in _g]); TB=[float(_g[np.argmax(_vn>i*SPC+6)]) for i in range(NBRK)]; HB=[RF(mush(x))+3.5 for x in TB]

# ---------------------------------------------------------------- the bullet (length 70, calibre 28 in section units)
_sb,_sr=[0,.04,.11,.21,.34,.94,1],[1.5,5,9,12,14,14,12]; _mb,_mr=[0,.04,.15,.28,.39,.44,.5,.88,1],[12,20,28,30,25,16,14,14,12]
def bullet(v,x,y,s=1.,a=0.,m=0.,clip=None,hot=0.):
    """Nose at (x,y), flying along angle a. m: 0 whole .. 1 mushroomed. Copper jacket, rifling marks that turn."""
    c=v.c; ca,sa=math.cos(a),math.sin(a); b=-((v.X-x)*ca+(v.Y-y)*sa)/s; h=(-(v.X-x)*sa+(v.Y-y)*ca)/s; L_=70-24*m; n=b/L_; r=(1-m)*np.interp(n,_sb,_sr)+m*np.interp(n,_mb,_mr); k=(n>=0)&(n<=1)&(np.abs(h)<r)
    if clip is not None: k&=clip
    q=h/np.maximum(r,1); val=.78-.62*np.abs(q+.38)-.12*(q>.5); c.put(k,flat(val+.05*np.sin(b*.9),[12,11,11,7,8,CRM],.25)); c.put(k&(np.abs(n-.86)<.022),12); sp=v.t*5
    for j in range(4):
        ph_=sp+j*1.571; z=math.cos(ph_); 
        if z>0: c.put(k&(np.abs(q-np.sin(ph_+(n-.5)*.7))<.07)&(n>.36+.1*m)&(n<.84),12 if j%2 else 11)
    if m>.12: f=k&(n<.42*min(1,m*1.6)); c.put(f,flat(.95-.7*np.abs(q+.3)-.25*(np.abs(np.sin(q*9))<.25),[4,3,13,13,CRM],.3)); c.put(f&(np.abs(np.sin(q*6.5))<.16),4)
    if hot>0: c.put(k&(n<.30)&(BAY<hot*(1-n*3)),RED); c.put(k&(n<.13)&(BAY<hot*.8),LG)
    c.put(edge(k),K)
def wake(v,x,y,s,f=1.):
    """Slow-motion air: shock lines off the nose and a ripple trail."""
    d=v.c.d
    for g_ in (-1,1):
        d.line([v.p(x+6*s,y),v.p(x-70*s*f,y+g_*40*s*f)],fill=13,width=1); d.line([v.p(x-22*s,y+g_*18*s),v.p(x-110*s*f,y+g_*60*s*f)],fill=3,width=1)
    for k in range(4):
        u=(v.t*1.6+k/4)%1; X=x-78*s-u*95*s*f; h=(6+15*u)*s; a=v.p(X-4*s,y-h); b=v.p(X+4*s,y+h); d.arc((min(a[0],b[0]),a[1],max(a[0],b[0]),b[1]),95,265,fill=13 if u<.5 else 3,width=1)
    for k in range(3): q=(k-1)*8*s; L0=(40+20*((k*7+v.g)%3))*s*f; d.line([v.p(x-74*s,y+q),v.p(x-74*s-L0,y+q)],fill=CRM if k==1 else 13,width=max(1,round(1.4*s*v.z)))

# ---------------------------------------------------------------- the room
CAMO=[(0,385,240,1.),(1.5,388,241,1.03),(2.0,-30,240,1.),(4.,-28,242,1.03),(5.02,-28,242,1.03),(5.5,-36,IY,9.),(8.,0,0,1),(24.,0,0,1)]
BS=.5
def ocam(t):
    if t<5.5: return track(t,CAMO)
    if t<11.5:
        x=nose(t); q=ease((t-8)/.9); z=2+(1-2)*q; cam=[x-22+(385-x+22)*q,IY+(240-IY)*q,z]
        if t>=HITS: u=1-math.exp(-(t-HITS)*7); cam[0]+=5*u; cam[2]+=.10*u; cam[0]+=5*math.exp(-(t-HITS)*9)*math.sin((t-HITS)*60)
        if t>11: u=ease((t-11)/.5)**1.5; cam=[cam[0]+(XM+34-cam[0])*min(1,u*1.6),cam[1]+(IY-cam[1])*min(1,u*1.6),cam[2]*(9/cam[2])**u]
        return cam
    u=ease((t-24)/.7); return [XM+10+(385-XM-10)*u,IY+(240-IY)*u,7*(1/7)**u]
def nose(t):
    K_=[(0,XM-64),(1.5,XM-44),(1.95,-260),(2.2,-215),(3.6,-58),(4.,XS),(4.16,XS+5),(4.30,XS+22),(5.0,XB+80),(5.5,XB+160)]
    if t<5.5: return track(t,K_,False)[0]
    if t<HITS: return track(t,[(8,XM-175),(9.3,XM-40),(HITS,XM)],False)[0]
    if t<V_IN0: return XM+dent(t)
    return track(t,[(32.8,XM-260),(33.5,XM-82),(34,XM-64)],False)[0]
def dent(t):
    if HITS<=t<V_IN0+.1: q=t-HITS; return 34*(1-math.exp(-q*8)*math.cos(q*17))+1.5*math.sin(q*30)*math.exp(-q*2)
    if V_IN1-.1<=t<31.: return 15+5*math.exp(-max(0,t-24)*5)*math.cos((t-24)*30)
    return 0.
def room(v):
    c=v.c; X,Y=v.X,v.Y; w=np.exp(-((X-428)/105)**2-((Y-205)/165)**2)+.8*np.exp(-((X-650)/120)**2-((Y-330)/130)**2); n=noise(X*.7+900,Y*.7+900,34,6); c.a=flat(.10+.74*w+(n-.5)*.22,[1,2,2,2,6,7,8],.5); c._im()
    c.put((np.abs(((X+35)%70)-35)>34.2)&(Y<428),12); c.put((np.abs(Y-60)<1)&(Y<428),12); c.put((Y<428)&(Y>392),12); c.put((np.abs(Y-392)<1.2),11)
    for x0 in (428,):                                                                     # lamp and its beam
        b=(np.abs(X-x0)<22+(Y-20)*.34)&(Y>20)&(Y<428); c.put(b&(BAY<.13),8); m=v.poly([(x0-30,2),(x0+30,2),(x0+22,20),(x0-22,20)]); c.put(m,4); c.put(edge(m),K); q=v.rect(x0-20,18,x0+20,23); c.put(q,LG); v.line([(x0,-90),(x0,2)],3,4)
    fl=Y>=428; c.put(fl,flat(.5+.5*w+(noise(X*.5+900,Y*3+900,20,3)-.5)*.5-(Y-428)/200,[1,1,4,3],.4)); c.put(np.abs(Y-428)<1.2,K)
def shade(v,m,val,cols,line=K): v.c.put(m,flat(val,cols,.3)); v.c.put(edge(m),line)
def tshirt(v,t):
    c=v.c; X,Y=v.X,v.Y; q=max(0,t-4.02); k=0 if t<4.02 else math.exp(-q*3.2); sw=lambda y:5*k*math.sin(q*20-(y-170)/42)*max(0,(y-170)/150)+.8*math.sin(t*1.3+y/60); S=lambda l:[(x+sw(y),y) for x,y in l]
    sh=(((X-2)/52)**2+((Y-438)/7)**2)<1; c.put(sh&(BAY<.7),K); v.line([(2,140),(2,428)],7,11); v.line([(0,140),(0,428)],1.6,7,None); m=v.poly([(-34,428),(38,428),(44,438),(-40,438)]); shade(v,m,.7-(X+34)/110,[12,11,7]); v.line([(-44,172),(-20,160),(2,156),(24,160),(42,172)],6,11); v.dot(2,140,8,11); v.dot(0,138,2.6,8,None)
    b=v.poly(S([(-22,163),(2,170),(26,163),(30,172),(2,182),(-24,172)]),3); c.put(b,3); c.put(edge(b),K)
    sl=v.poly(S([(30,166),(50,178),(70,226),(52,238),(40,214)]),4); shade(v,sl,.9-(X-30)/60+(noise(X*2+500,Y*2+500,14,5)-.5)*.3,[4,3,13,CRM,CRM])
    body=v.poly(S([(-26,164),(-44,176),(-52,214),(-40,222),(-37,250),(-44,316),(-12,323),(22,322),(50,314),(44,250),(46,214),(36,172),(24,164),(6,178),(-12,178)]),4)
    fold=.16*np.sin((X*1.2+Y*.35)/9)*np.clip((Y-215)/80,0,1); shade(v,body,.96-(X+52)/190+fold+(noise(X*1.4+700,Y*.7+700,26,8)-.5)*.34,[3,13,13,CRM,CRM,CRM])
    s2=v.poly(S([(-28,168),(-46,178),(-66,224),(-50,236),(-38,214)]),4); shade(v,s2,.98-(Y-170)/160,[13,CRM,CRM]); c.put(body&(np.abs(Y-311)<.8)&(XX%3<2),13)
    if t>=4.05:                                                                            # a clean little hole, nothing else
        h=(((X-XS-sw(IY))/5.2)**2+((Y-IY)/7.6)**2); c.put((h<1.55)&body,13); c.put(h<1,2); c.put((h<1.0)&(h>.72),K)
        for j in range(5): a=j*1.257+.4; x,y=XS+sw(IY)+5*math.cos(a),IY+7.4*math.sin(a); v.line([(x,y),(x+2.2*math.cos(a+.5),y+2.6*math.sin(a+.5))],.7,CRM,None)
    if 4.02<t<5.5:
        for j in range(18):                                                                # lint
            a=-1.3+((j*.618)%1)*2.6; sd=1 if j%3 else -1; r=(1-math.exp(-q*3))*(22+30*((j*.37)%1)); x0=XB if sd>0 else XS
            if sd>0 and t<4.45: continue
            r=(1-math.exp(-(q-(.45 if sd>0 else 0))*3))*(22+30*((j*.37)%1)); x,y=x0+sd*r*math.cos(a),IY+r*math.sin(a)+6*q*q; v.line([(x,y),(x+2.5*math.cos(j+q*4),y+2.5*math.sin(j+q*4))],1.1,CRM,None)
def handup(v,x,y,s):
    c=v.c; z=v.z
    for k in range(4): a=-1.57+s*(k-1.3)*.27; l=[v.p(x+s*4.2*(k-1.5),y-5),v.p(x+s*4.2*(k-1.5)+14*math.cos(a),y-5+15*math.sin(a))]; shape(c,mline(l,3.1*z),.9-(v.Y-y+20)/60,SK)
    l=[v.p(x-s*6,y+2),v.p(x-s*15,y-4)]; shape(c,mline(l,3.1*z),.8+0*XX,SK); a=v.p(x,y); shape(c,ell(a[0],a[1],9.5*z,10*z),.9-(v.Y-y+10)/50,SK)
LH=[(7.25,-84,198),(7.8,-84,198),(8.1,-58,318),(8.5,-58,318),(9.0,-84,198),(25.5,-84,198),(26.0,-42,266),(30.3,-42,266),(30.75,-40,214),(31.0,-40,214),(31.3,-82,150),(31.5,-82,150),(31.9,-58,318),(32.65,-58,318),(33.0,-84,198),(34,-84,198)]
RH=[(7.25,84,198),(7.8,84,198),(8.1,62,320),(8.5,62,320),(9.0,84,198),(25.4,84,198),(25.9,62,320),(27.95,62,320),(28.2,72,236),(30.2,72,236),(30.75,42,214),(31.0,42,214),(31.3,82,150),(31.5,82,150),(31.9,62,320),(32.65,62,320),(33.0,84,198),(34,84,198)]
LEAN=[(7.25,0),(8.6,0),(9.2,7),(10,9),(10.12,15),(10.6,11),(24.9,9),(25.6,0),(32.65,0),(33.1,7),(34,7)]
def vesty(t):
    """Height of the vest above its place; None = not wearing one."""
    if 7.3<t<7.75: return -330*(1-((t-7.3)/.45)**2)
    if 7.75<=t<31.: return 7*math.exp(-(t-7.75)*9)*math.sin((t-7.75)*32) if t<8.6 else 0.
    if 31.<=t<31.55: return -360*((t-31)/.55)**1.7
    return None
def pose(t):
    """Man in the vest scenes, by inner clock."""
    if t<7.75: f=("norm","none",(0,-7))
    elif t<8.15: f=("norm","none",(0,8))
    elif t<8.6: f=("norm","smile",(0,0))
    elif t<9.75: f=("wide","o" if t<9.1 else "scream",(-6,5))
    elif t<24.95: f=("shut","teeth",(0,0))
    elif t<26.05: f=("norm","none",(-5,5)) if t<25.3 else ("wide","o",(-5,7))
    elif t<27.7: f=("bliss","none" if t<26.5 else "o",(0,0))
    elif t<30.5: f=("bliss" if 29<t<29.15 else "norm","smile",(0,0))
    elif t<31.5: f=("norm","none",(0,-6))
    elif t<32.6: f=("bliss" if 32<t<32.15 else "norm","smile",(0,0))
    else: f=("wide","scream" if t<33.4 else "wob",(-6,6))
    return dict(L=track(t,LH),R=track(t,RH),lean=track(t,LEAN)[0],face=f,scared=8.6<t<24.9 or t>32.65,vy=vesty(t),dent=dent(t),stain=0.)
def pose0(w):
    """Man in the bare T-shirt: waiting, hit, falling."""
    if w<5: return dict(L=(-84,198),R=(84,198),lean=7+w,face=("wide","wob" if w<1.5 else "scream",(-6,6)),scared=True,vy=None,dent=dent0(w),stain=0.)
    k=ease((w-5)/.3); return dict(L=(-84+44*k,198+70*k),R=(84-10*k,198-20*k+60*ease((w-5.6)/.6)),lean=9+6*k,face=("wide","scream",(-4,6)) if w<5.25 else ("shut","o",(0,0)),scared=False,vy=None,dent=0.,stain=min(1,(w-5)/1.2)+.02)
dent0=lambda w:8*(1-math.exp(-(w-2)*12)) if 2<=w<3 else 0.
def vest_on(v,x0,br,dy,hit=False):
    """The vest itself, dy above its place."""
    c=v.c; X,Y=v.X,v.Y; Yv=Y-dy
    ve=v.poly([(x0-34,192+br),(x0-20,191+br),(x0-15,208+br),(x0+15,208+br),(x0+20,191+br),(x0+34,192+br),(x0+38,222+br),(x0+49,232+br),(x0+49,338+dy),(x0-47,338+dy),(x0-48,232+br),(x0-41,222+br)],3)
    shade(v,ve,.92-(X-x0+48)/150+(noise(X*1.5+300,Y*1.5+300,22,5)-.5)*.16,[1,4,4,3,3,13]); wb=ve&(Yv>228)&(Yv<324); r_=(Yv-228)%19; c.put(wb&(r_<1.1),K); c.put(wb&(r_>1.1)&(r_<2.4),13); c.put(wb&(r_>7.8)&(r_<8.8),1); c.put(wb&(((X-x0+48)%16)<1.1)&(r_>1)&(r_<8),1)
    q=ve&(Yv>324); c.put(q,4); c.put(ve&(np.abs(Yv-324)<.9),K)
    for s in (-1,1): m=v.poly([(x0+s*27-7,196+br),(x0+s*27+7,196+br),(x0+s*28+7,214+br),(x0+s*28-7,214+br)]); shade(v,m,.5+0*X,[1,4]); 
    if hit and abs(dy)>2: h_=((X-XM-14)/4)**2+((Yv-IY)/7)**2; c.put(h_<1.9,K); c.put(h_<.9,GLD)
def sleeve(v,a,el,T): m=(a[0]+(el[0]-a[0])*.72,a[1]+(el[1]-a[1])*.72); limb(v.c,[v.p(*a),v.p(*m)],20*v.z,T)
def man_(v,t,q_,shadow=True):
    c=v.c; z=v.z; X,Y=v.X,v.Y; x0=MX; scared=q_["scared"]; tr=.8*math.sin(t*math.pi*16) if scared else 0
    lean=q_["lean"]; br=1.3*math.sin(t*math.pi*.5); vy=q_["vy"]
    if 26.1<t<28.4: br=-4*ease((t-26.1)/.35)*(1-ease((t-26.6)/.9))+2.5*ease((t-26.9)/.6)*(1-ease((t-28)/.3))
    sh=(((X-x0)/62)**2+((Y-438)/8)**2)<1; shadow and c.put(sh&(BAY<.75),K); nav=[1,4,4,3]
    for s in (-1,1): l=[v.p(x0+s*19,330),v.p(x0+s*22,380),v.p(x0+s*23,425)]; limb(c,l,21*z,nav); m=v.poly([(x0+s*23-24,426),(x0+s*23-4,418),(x0+s*23+13,420),(x0+s*23+14,437),(x0+s*23-27,437)],4); shade(v,m,.8-(Y-418)/30,[K,12,11])
    lx_,ly_=q_["L"]; rx_,ry_=q_["R"]; T=[3,13,CRM,CRM,CRM]; lx_+=tr; rx_-=tr
    a,h=(x0+44,206+br),(x0+rx_,ry_); el=((a[0]+h[0])/2+(26 if ry_<260 else 12),(a[1]+h[1])/2+(30 if ry_<260 else 0)); limb(c,[v.p(*a),v.p(*el),v.p(*h)],13*z,SK); sleeve(v,a,el,T)
    tor=v.poly([(x0-26,188+br),(x0-46,200+br),(x0-50,226+br),(x0-45,IY),(x0-42,345),(x0+44,345),(x0+46,IY),(x0+52,226+br),(x0+48,200+br),(x0+26,188+br)],4); shade(v,tor,.97-(X-x0+50)/190+(noise(X*1.4+700,Y*.7+700,24,8)-.5)*.34,T); q=v.poly([(x0-17,193+br),(x0+17,193+br),(x0+12,206+br),(x0,211+br),(x0-12,206+br)],3)
    nk=v.poly([(x0-16+lean*.5,172),(x0+16+lean*.5,172),(x0+18,200+br),(x0-18,200+br)]); shade(v,nk,.5+0*X,SK)
    g_=q_["stain"]
    if g_>0:
        rr=np.hypot((X-XM-7)/(5+20*g_),(Y-IY-10*g_)/(7+30*g_)); wob2=.16*np.sin(np.arctan2(Y-IY,X-XM)*5+1); c.put(tor&(rr+wob2<1),RED); c.put(tor&(rr+wob2<1)&(rr>.72)&(BAY<.5),2); hh=np.hypot((X-XM-4)/4.4,(Y-IY)/6.4); c.put(hh<1,K)
    def put_vest(): vest_on(v,x0,br+(vy or 0),vy or 0,abs(q_["dent"])>10 and t>20)
    if vy is not None and vy>-25: put_vest()
    A_=q_["dent"]*(1 if vy is None or vy>-3 else 0)
    if abs(A_)>.3:                                                                          # the fabric goes in like a trampoline
        sg=(27 if t<V_IN1-.2 else 17) if vy is not None else 15; xl=XM; ry=(Y-IY)/sg; fx=np.clip(1-(X-xl-A_)/(78),0,1); rp=np.hypot((X-xl)*.8,Y-IY); wob_=((2.6 if vy is not None else 0)*math.exp(-(t-HITS)*2.4)*np.sin(rp/5.5-(t-HITS)*26)*np.exp(-rp/70)) if HITS<t<V_IN0 else 0
        D_=A_*np.exp(-np.abs(ry)**1.5)*np.where(X<xl+A_,1,fx**1.6)+wob_*(X<x0+48); D_=np.where((X>xl-12)&(X<x0+50)&(np.abs(Y-IY)<95),D_,0); src=c.arr(); rows=YY.astype(int); cols=(XX-D_*z).round().clip(0,W-1).astype(int); c.a=src[rows,cols].copy(); c._im(); d=c.d
        near=(X>xl+A_*np.exp(-np.abs(ry)**1.5))&(X<xl+A_+46)&(np.abs(Y-IY)<sg*1.5); val=np.exp(-(((X-xl-A_)/(10+A_*.5))**2)-((Y-IY)/(sg*.75))**2); c.put(near&(BAY<val*(.8 if vy is not None else .35)),K)
        if t>=V_IN1-.2 and vy is not None: h_=(((X-xl-A_-2)/4)**2+((Y-IY)/7)**2); c.put((h_<1.9),K); c.put(h_<.9,GLD); c.put((h_<.9)&((Y.astype(int)%3)==0),11); [v.line([(xl+A_+1,IY+e*7),(xl+A_-4,IY+e*9+j*2)],.9,LG,None) for e in (-1,1) for j in (-1,1)]
    hx,hy=x0-4+lean+tr*.6,134+br*.8; beat=int(t*8)
    ey,mo,lk=q_["face"]
    face(c,*v.p(hx,hy),1.0*z,beat,ey,mo,lk,0)
    if vy is not None and vy<=-25: put_vest()
    if scared:
        for k in range(3): u=(t*1.5+k/3)%1; x,y=hx+(44+16*u)*(1 if k%2 else -1),hy-38-16*math.sin(u*3.1)+14*u*u; v.dot(x,y,2.6*(1-u*.5),13); 
    # arms in front
    a,h=(x0-42,206+br),(x0+lx_,ly_); up_=ly_<240; el=((a[0]+h[0])/2-(24 if up_ else 22),(a[1]+h[1])/2+(30 if up_ else 16)); limb(c,[v.p(*a),v.p(*el),v.p(*h)],13*z,SK); sleeve(v,a,el,T)
    th=ease((t-28.05)/.15)*(1-ease((t-30.2)/.2))
    for x,y,s in ((x0+lx_,ly_,-1),(x0+rx_,ry_,1)):
        if y<225: handup(v,x,y,s)
        elif s>0 and th>.3:
            r=z*1.15*(1+.28*math.exp(-max(0,t-28.2)*9)*math.cos((t-28.2)*30)); x,y=v.p(x,y); m=mline([(x-1,y-4*r),(x-2*r,y-21*r)],5.6*r); shape(c,m,.9-(XX-x+6)/30,SK); m=mask_poly(smooth([(x-13*r,y-9*r),(x+12*r,y-10*r),(x+14*r,y+2),(x+12*r,y+13*r),(x-12*r,y+13*r)],5)); shape(c,m,.9-(XX-x+14)/70-(YY-y)/90,SK); [c.d.line((x-11*r,y+e*r,x+2*r,y+(e-1)*r),fill=6,width=2) for e in (-2,4,9)]
            if t<29:
                for j in range(7): a_=-2.9+j*.45; r0=34+(t-28.2)*26; L=11*(1-(t-28.2)/.8); L>0 and c.d.line((x+r0*math.cos(a_),y-8+r0*math.sin(a_),x+(r0+L)*math.cos(a_),y-8+(r0+L)*math.sin(a_)),fill=LG,width=3)
        else:
            if s<0 and 26.3<t<30.5: y+=3*math.sin(t*9)*(t<27.8)
            a_=v.p(x,y); shape(c,ell(a_[0],a_[1],12*z,10.5*z),.9-(Y-y+10)/50,SK); [c.d.line((a_[0]-9*z,a_[1]+q*z,a_[0]+2*z,a_[1]+(q-1)*z),fill=6,width=1) for q in (-4,1,6)]
    if 26.5<t<28.2:                                                                         # phew
        for k in range(5):
            u=(t-26.5-k*.17)/.95
            if 0<u<1:
                R_=(4+9*u)*(1-u*.35); X0,Y0=hx-12-62*u**.8,hy+42+10*math.sin(u*3+k)-6*u
                for o,cc in ((1.6,13),(0,CRM)):
                    for px,py,w_ in ((-.8,.1,.6),(-.1,-.3,.75),(.7,.1,.6)): a_=v.p(X0+px*R_,Y0+py*R_); rr=w_*R_*z*(1 if u<.7 else (1-u)/.3)+o; c.d.ellipse((a_[0]-rr,a_[1]-rr,a_[0]+rr,a_[1]+rr),fill=cc)
def rewind(T): u=(T-7.25); return 7.2-2.2*(u/.65) if u<.65 else 2.-1.9*(u-.65)/.35
def fall(w): 
    if w<5.45: return 0.
    u=min(1,(w-5.45)/.85); return 90*u**2.2-(7*math.sin(min(1,(w-6.3)/.3)*math.pi) if w>6.3 else 0)
def spurt(v,w):
    """Comic-book blood: round pixels on ballistic paths."""
    th=math.radians(fall(w))
    for k in range(95):
        e=5.0+1.35*((k*.618)%1)**1.3; q=w-e
        if q<0: continue
        te=math.radians(fall(e)); back=k%3==0; dx,dy=(48 if back else -45),IY-430; x0=MX+dx*math.cos(te)-dy*math.sin(te); y0=430-46*math.sin(te)+dx*math.sin(te)+dy*math.cos(te)
        a=(-.55+1.0*((k*.377)%1))-te*.0; sp=150+170*((k*.77)%1); vx=sp*math.cos(a)*(1 if back else -1); vy=sp*math.sin(a)-60
        if te>.9: vx,vy=(-70+140*((k*.377)%1)),-150-150*((k*.77)%1)
        fy=432+9*((k*.29)%1); g=560; disc=vy*vy+2*g*(fy-y0); tl=(-vy+math.sqrt(max(0,disc)))/g; r_=2.2+2.6*((k*.53)%1)
        if q<tl: v.dot(x0+vx*q,y0+vy*q+g/2*q*q,r_,RED,K if r_>3.2 else None)
        else: X0=x0+vx*tl; v.c.put((((v.X-X0)/(r_*2.1))**2+((v.Y-fy)/(r_*.7))**2)<1,RED)
def bare(w):
    """The T-shirt take. w: story time (also runs backwards)."""
    cam=track(w,[(0,385,240,1.),(2.,388,241,1.04),(2.18,388,241,1.06),(2.5,XM,IY,9.)]) if w<4 else track(w,[(5,425,248,1.08),(5.45,440,250,1.),(6.3,600,310,.72),(8,606,312,.73)])
    if 6.3<w<6.7: cam=[cam[0],cam[1]+5*math.exp(-(w-6.3)*10)*math.sin((w-6.3)*70),cam[2]]
    v=E_(w,*cam); room(v); c=v.c; th=math.radians(fall(w)); q_=pose0(w)
    if w<5.45: man_(v,w,q_)
    else:
        u=E_(w,420,240,1.); u.c.a=np.full((H,W),255,np.uint8); u.c._im(); man_(u,w,q_,False); src=u.c.arr(); X,Y=v.X-MX,v.Y-430+46*math.sin(th); dx=X*math.cos(th)+Y*math.sin(th); dy=-X*math.sin(th)+Y*math.cos(th)
        sx,sy=np.round(dx+135).astype(int),np.round(dy+430).astype(int); ok=(sx>=0)&(sx<W)&(sy>=0)&(sy<H); px=np.where(ok,src[sy.clip(0,H-1),sx.clip(0,W-1)],255); L_=150*math.sin(th); c.put((((v.X-MX-L_)/(62+L_*.9))**2+((v.Y-438)/8)**2<1)&(BAY<.75),K)
        if w>6.35: g_=ease((w-6.35)/.9); c.put((((v.X-MX-165)/(20+62*g_))**2+((v.Y-440)/(3+6*g_))**2+.12*np.sin(v.X/7))<1,RED)
        c.put(px<255,px.astype(np.uint8))
    if w<2.5: bullet(v,XM-64+32*w if w<2 else XM+dent0(w),IY,BS); w<2 and wake(v,XM-64+32*w,IY,BS,.8)
    if w>=5:
        n=XM+118+(w-5)*360
        if w<5.12: c.put((np.hypot((v.X-470)/16,(v.Y-IY)/13)+.3*np.sin(np.arctan2(v.Y-IY,v.X-470)*7)<1),RED)
        bullet(v,n,IY,BS); wake(v,n,IY,BS); spurt(v,w)
    if w>6.5:                                                                              # comic stars
        for k in range(4): a=w*3+k*1.571; x,y=v.p(MX+300+34*math.cos(a),330+9*math.sin(a)); c.d.polygon([(x+(5 if j%2 else 2)*math.cos(j*.628-1.57),y+(5 if j%2 else 2)*math.sin(j*.628-1.57)) for j in range(1,11)],fill=LG)
    return c
def outside(t):
    """Scenes with the vest, by inner clock: 7.25-11.5 and 24-34."""
    cam=(385,240,1.) if t<8 or t>25 else ocam(t); 
    if 8<=t<9 : u=1.; cam=(385,240,1.)
    if 7.75<=t<8.05: cam=(385,240+4*math.exp(-(t-7.75)*12)*math.cos((t-7.75)*60),1.)
    v=E_(t,*cam); room(v); c=v.c; man_(v,t,pose(t)); n=nose(t)
    if 8.35<=t<V_IN0: bullet(v,n,IY,BS,m=0 if t<HITS else .12*min(1,(t-HITS)*3)); t<HITS and wake(v,n,IY,BS)
    elif t>32.8: bullet(v,n,IY,BS); wake(v,n,IY,BS,.8)
    elif V_IN1<=t<30.4:                                                                     # it drops out, spent and flat
        q=t-24.15; x,y,a=XM+14,IY,0.
        if q>0:
            gy=432-9; T1=math.sqrt(2*(gy-IY)/620)
            if q<T1: y=IY+310*q*q; x=XM+14-46*q; a=-3.6*q
            else:
                q-=T1; x=XM+14-46*T1; a=-3.6*T1
                for h_ in (30,9): 
                    T2=2*math.sqrt(2*h_/620)
                    if q<T2: y=gy-(620*T2/2*q-310*q*q); x-=28*q; a-=5*q; q=0; break
                    q-=T2; x-=28*T2; a-=5*T2
                else: y=gy; 
                if y==gy or q>0: y=gy; a=-math.pi
                else: a=a
            y=min(y,gy); ro=max(0,t-29.2)**2*130; x-=ro; a-=ro/9*(1 if ro<400 else 1)
        bullet(v,x+12*math.cos(a),y+12*math.sin(a),BS,a,1.)
    if 7.75<=t<8.05:                                                                       # the vest lands
        q=(t-7.75)/.3; [v.line([(MX+s*(54+18*q),y),(MX+s*(66+34*q*1.2),y-4)],2.4*(1-q)+.6,LG if y!=270 else CRM,None) for s in (-1,1) for y in (215,270,325)]
    if HITS<=t<HITS+.35:
        q=(t-HITS)/.35; x,y=v.p(XM+6,IY); [c.d.arc((x-r,y-r,x+r,y+r),120,240,fill=CRM if k else LG,width=3) for k,r in enumerate((20+70*q,8+50*q))]
    return c

# ---------------------------------------------------------------- inside the cloth
ROW=(np.arange(H)+.5)
def sheet_geom(t,Yr):
    """x of each aramid sheet at every screen row, and whether it is broken there."""
    nl=vnose(t) if t<REB else max(vbul(t)[0],72+1.5*math.sin((t-REB)*30)*math.exp(-(t-REB)*4)); m=mush(t); rf=RF(m); ay=np.abs(Yr); fr=nl-np.minimum(1,ay/rf)**2*(4+9*(1-m)); edge_=nl-(4+9*(1-m)); P=[];G=[];prev=None
    for i in range(N_):
        e=ease((t-11.6-i*.125)/.24); xc=153-(N_-1-i)*4.4; x=xc+(i*SPC-xc)*e; p=np.full(H,x); gap=np.zeros(H,bool)
        if t>13.9:
            if i<NBRK and t>=TB[i]: h_=HB[i]; gap=ay<h_; c_=20+30*(1-math.exp(-(t-TB[i])*2)); p=x+9*np.exp(-np.maximum(0,ay-h_)/11)+3*np.exp(-np.maximum(0,ay-h_)/c_)
            else:
                k=max(0,i-NBRK); off=k*5.3; tgt=edge_+off; c_=(22 if i<NBRK else 26+(150+5*k)*(1-math.exp(-max(0,t-15.2)/2.6))); w=np.where(ay<rf,fr+off,x+(tgt-x)*np.clip(1-(ay-rf)/c_,0,1)**1.45)
                if tgt>x-6: p=np.maximum(x,w)
                if prev is not None and i>NBRK: p=np.maximum(p,prev+5.3)
                prev=p
        P.append(p); G.append(gap)
    return P,G,nl,rf,m
def cloth(v,p,gap,i,hot,kind="aramid",thick=1.):
    """One woven sheet, cut across: the warp snakes over and under the round ends of the weft. hot: how hard each row is pulling (0..1)."""
    c=v.c; z=v.z; Yr=(ROW-240)/z+v.cy; x0=max(0,int((p.min()-8-v.cx)*z+135)); x1=min(W,int((p.max()+8-v.cx)*z+137))
    if x1<=x0: return
    sl=np.gradient(p,Yr); cs=1/np.sqrt(1+sl**2); S=np.cumsum(1/cs)/z; S=S-np.interp(0,Yr,S); X=v.X[:,x0:x1]; d=(X-p[:,None])*cs[:,None]; am,rd,wp=(1.25,2.35,1.15) if kind=="aramid" else (2.0,3.1,1.7); cell=9.; u=S/cell+(i%2)*1.; n=np.round(u); sg=np.where(n%2==0,1.,-1.); jit=.35*np.sin(n*12.9+i*7.1); ds=((u-n)*cell)[:,None]; wv=am*np.cos(np.pi*u)[:,None]
    o=1.05/z; live=~gap[:,None]; dd=np.hypot(d-(sg*am+jit)[:,None],ds); yw=np.abs(d+wv); a=c.arr(); q=a[:,x0:x1]; hh=hot[:,None]
    q[((dd<rd+o)|(yw<wp+o))&live]=K
    if kind=="aramid": D1,D2,W1,W2=11,GLD,GLD,LG
    else: D1,D2,W1,W2=13,CRM,13,CRM
    dm=(dd<rd)&live; q[dm]=D1; q[dm&(d-(sg*am)[:,None]<-.2)]=D2; 
    if kind=="aramid": q[dm&(hh>.35)]=GLD; q[dm&(hh>.75)&(d-(sg*am)[:,None]<0)]=LG
    wm=(yw<wp)&live; q[wm]=W1; q[wm&(d+wv<-.1)]=W2
    if kind=="aramid": q[wm&(hh>.45)]=LG; q[wm&(hh>.8)]=CRM
    else: fz=(np.abs(np.abs(d)-4.6)<.5)&live&(np.sin(Yr*2.1+i)[:,None]>.55); q[fz]=13
    c.a=a; c._im()
def strand(v,x,y,s,q,cc,L=30,seed=0):
    """A yarn that has just let go: whips back and hangs curled."""
    k=1-math.exp(-q*5); w=math.sin(q*26)*math.exp(-q*3)*9; l=[(x-u*L*.55*k-2*math.sin(u*5+seed),y+s*(u*L*(.35+.65*k))+w*u*u*s*.4) for u in np.linspace(0,1,9)]; l=[(a-10*k*u*u,b) for (a,b),u in zip(l,np.linspace(0,1,9))]; v.line(smooth_line(l),1.7,cc)
def lens(v,t,kind,k,cx=68,cy=86):
    """Face-on view of the same sheet at the same moment."""
    c=v.c; R=57*k; a=c.arr(); rr=np.hypot(XX-cx,YY-cy); a[rr<R+6]=K; a[rr<R+4.5]=CRM; a[rr<R+1.5]=K; m=rr<R; X,Y=XX-cx,YY-cy; r=np.hypot(X,Y); ce=7.; 
    if kind=="cotton":
        n_=cnose(t); rb=float(np.interp(n_/70,_sb,_sr)) if 0<n_<70 else 0; U,V_=X/ce,Y/ce; br=n_>6
    else:
        mm=mush(t); rf=RF(mm)*.95; pw=ease((t-15.4)/3.5); s=1+.55*pw*np.exp(-r/26); U,V_=X*s/ce,Y*s/ce
    iu,iv=np.floor(U),np.floor(V_); fu,fv=np.abs(U-iu-.5)*2,np.abs(V_-iv-.5)*2; over=((iu+iv)%2)==0; e=np.where(over,fu,fv); al=np.where(over,fv,fu)
    if kind=="cotton": col=np.where(e>.86,4,np.where(e+.35*al>.72,3,np.where(e+.5*al>.55,13,CRM))).astype(np.uint8)
    else:
        sh=e+.45*al; col=np.where(e>.86,12,np.where(sh>.8,11,np.where(sh>.4,GLD,LG))).astype(np.uint8); wv=70*ease((t-15.2)/3.)
        arm=((np.abs(X)<rf)&over)|((np.abs(Y)<rf)&~over); on=arm&(np.maximum(np.abs(X),np.abs(Y))<wv+8); col[on&(e<.86)]=LG; col[on&(e<.5)]=CRM; dia=(np.abs(X)+np.abs(Y)); 
        col[(~on)&(dia<wv*1.1)&(dia>wv*1.1-5)]=CRM; col[(~on)&(dia<wv*1.1)&(e<.5)&(BAY<.5)]=LG
        for h_ in BEATS[5:]:
            q=(t-h_)*95
            if 0<q<62: col[arm&(np.abs(np.maximum(np.abs(X),np.abs(Y))-q)<4)]=CRM
        bump=(r<rf); col[bump&(BAY<.55-.5*(r/rf))]=11; col[(np.abs(r-rf)<1.3)]=12; 
        if t>16.5: col[bump&(r<rf*.6)&(BAY<.55*min(1,(t-16.5)/3))&(t<23.3)]=6
    if kind=="cotton" and br:
        an=np.arctan2(Y,X); h_=r<13.5+1.8*np.sin(an*7+1)+1.2*np.sin(an*13); col[h_]=K
    a[m]=col[m]; c.a=a; c._im(); d=c.d
    if kind=="cotton":
        if rb>0: mb=(r<rb)&m; c.put(mb,flat(.9-np.hypot(X+4,Y+4)/20,[12,11,7,8,CRM])); c.put(edge(mb),K)
        if br: d=c.d; [d.line((cx+13*math.cos(a_),cy+13*math.sin(a_),cx+9*math.cos(a_+.25),cy+9*math.sin(a_+.25)),fill=CRM) for a_ in np.arange(0,6.2,.62)]
def air(v,c1=1,c2=4): n=noise(v.X*.8+900,v.Y*.5+900,40,6); v.c.a=flat((n-.5)*.6+.42,[K,c1,c1,c2],.5); v.c._im()
def cnose(t): return track(t,[(5.5,-96),(6.,-2),(6.3,7),(6.95,105),(7.45,190),(8.,330)],False)[0]
def cotton(t):
    n=cnose(t); cam=track(t,[(5.5,-20,0,1.15),(7.2,0,0,1.3),(7.55,150,0,1.15),(8.,308,0,1.0)]); sk=2.2*math.exp(-(t-6.3)*9)*math.sin(t*90) if t>6.3 else 0; v=E_(t,cam[0]+sk,cam[1],cam[2]); air(v); c=v.c
    for k in range(9): y=-170+k*43; u=(t*2.2+k*.37)%1; v.line([(260-u*520,y),(230-u*520,y)],1,4,None)
    Yr=(ROW-240)/v.z+v.cy; ay=np.abs(Yr); hole=14.
    if n<6: p=np.maximum(0,(n+1)*np.exp(-np.maximum(0,ay-6)/7)) if n>-1 else 0*ay; gap=np.zeros(H,bool)
    else: q=t-6.28; p=(7*math.exp(-q*5)*math.cos(q*22)+2)*np.exp(-np.maximum(0,ay-hole)/7); gap=ay<hole
    bullet(v,n,0); wake(v,n,0,1.,.8) if n<-4 or n>110 else None
    cloth(v,p,gap,0,0*ay,"cotton")
    if n>=6:
        q=t-6.28
        for s in (-1,1):                                                                   # only these few ends are torn
            for j in range(4): v.line([(2+j*1.2,s*hole),(5+3*j*(1-.4*math.exp(-q*4)),s*(hole-3-2*(j%2)+4*math.exp(-q*6)))],1.,CRM,K if j==0 else None)
        for j in range(12): a=-1.1+((j*.618)%1)*2.2; r=(1-math.exp(-q*2.4))*(30+60*((j*.37)%1)); v.line([(8+r*math.cos(a),r*math.sin(a)),(11+r*math.cos(a)+2*math.sin(j+t*5),r*math.sin(a)+3*math.cos(j+t*5))],1.2,CRM if j%2 else 13,None)
    k=ease((t-5.65)/.25)*(1-ease((t-7.45)/.2)); k>.05 and lens(v,t,"cotton",k); return c
VCAM=[(11.5,66,0,1.02),(13.6,72,0,1.05),(14.1,40,0,1.22),(16,62,0,1.34),(18,84,0,1.42),(21.9,96,0,1.48),(22.,96,0,1.48),(22.5,126,0,1.08),(23.35,122,0,1.08),(24.,70,0,1.1)]
SNAP=[(16.55,7,-1),(17.1,8,1),(18.05,7,1),(19.05,9,-1),(20.4,8,-1)]
def vest(t,cam=None):
    cam=cam or track(t,VCAM); jx=jy=0.
    for h_ in BEATS:
        if h_<=t<h_+.25: q=1-(t-h_)/.25; jx+=q*q*2.4*math.sin(t*120); jy+=q*q*1.6*math.cos(t*140)
    if STOP<=t<STOP+.5: q=(1-(t-STOP)/.5)**2; jx+=q*7*math.sin(t*100); jy+=q*6*math.cos(t*130)
    v=E_(t,cam[0]+jx,cam[1]+jy,cam[2]); air(v); c=v.c; X,Y=v.X,v.Y; Yr=(ROW-240)/v.z+v.cy; ay=np.abs(Yr); P,G,nl,rf,m=sheet_geom(t,Yr); bn,by=vbul(t); first=min(float(p.min()) for p in P)-11
    heat=float(np.interp(t,[14,15.5,18,21.5,22.4,23.5],[0,.25,.8,1,.6,0]))
    back=np.maximum(168.,P[-1]+9); ins=(X>first)&(X<back[:,None]); c.put(ins,12); c.put(ins&(noise(X+900,Y+900,14,4)>.56)&(BAY<.5),K)
    if heat>.02: g_=heat*np.exp(-np.hypot((X-nl-6)/46,Y/62)**1.3); c.put(ins&(BAY<g_*.9),2); c.put(ins&(BAY<g_*.75-.2),6); c.put(ins&(BAY<g_*.8-.45),RED)
    # body behind the vest: never touched
    bt=1.6*max(0,math.sin(t*math.pi*4))**4; xb=214+bt; c.put(X>xb,13); c.put((X>xb)&(X<xb+3),CRM); c.put((X>xb)&(((Y+X*.3)%7)<1.2)&(X<xb+12),3); q=X>xb+12; c.put(q,flat(.9-(X-xb)/60+(noise(X+900,Y*.8+900,20,5)-.5)*.3,[6,7,8,8],.4)); c.put(np.abs(X-xb-12)<.8,K); c.put(np.abs(X-xb)<.7,K)
    bullet(v,bn,by,1.,0,m,hot=heat*.7 if t>15 else 0); (t<13.9) and wake(v,bn,0,1.,.55)
    if 14<t<STOP:                                                                          # slowing: the wake shortens with every sheet
        sp=float(np.interp(t,[14,16,18,20,22],[1,.6,.35,.15,0])); [v.line([(bn-72,k*7),(bn-72-70*sp*(.6+.4*((k*7+v.g)%3)/2),k*7)],1.5,CRM if k==0 else 13,None) for k in (-1,0,1) if sp>.05]
    # carrier fabric, front and back
    for xx,gp in ((np.full(H,first),(ay<15) if t>=14 else np.zeros(H,bool)),(back,np.zeros(H,bool))): d=X-xx[:,None]; k=(np.abs(d)<3.6)&~gp[:,None]; c.put((np.abs(d)<4.8)&~gp[:,None],K); c.put(k,3); c.put(k&(((Y*1.0+d)%5)<2),4); c.put(k&(d<-1.8),13)
    for i in range(N_):
        hot=np.zeros(H)
        if t>=14:
            if i>=NBRK: c_=rf+26+(150+5*(i-NBRK))*(1-math.exp(-max(0,t-15.2)/2.6)); hot=np.clip(1.15-ay/c_,0,1)*min(1,max(0,t-15.2-.05*(i-NBRK))/.8)*(1 if t<REB else max(0,1-(t-REB)*3))
            else: hot=.5*np.exp(-np.maximum(0,ay-rf)/26)*(t>=TB[i]-.2)*math.exp(-max(0,t-TB[i])*1.4)
            for h_ in BEATS+[STOP]:                                                        # every blow sends a pulse out along the yarns
                q=(t-h_)*(210 if h_<STOP else 320)-i*1.5
                if 0<q<260 and (i>=NBRK or t<TB[i]+.5): hot=np.maximum(hot,np.exp(-((ay-q)/9)**2)*(1 if i>=NBRK else .8))
        else: pop=t-11.6-i*.125; hot=np.full(H,math.exp(-pop*7) if pop>0 else 0.)
        cloth(v,P[i],G[i],i,hot)
        if i<NBRK and t>=TB[i]:
            q=t-TB[i]; x=i*SPC+10
            for s in (-1,1): [v.line([(x-1+j*1.5,s*(HB[i]+1)),(x+2+j*2.2,s*(HB[i]-4-2*(j%2)+5*math.exp(-q*5)))],1.,LG if j%2 else GLD,K if j==0 else None) for j in range(3)]
        for ts,li,s in SNAP:
            if li==i and t>=ts: y=s*(rf+9+6*((ts*3)%1)); yy=int(np.clip((y-v.cy)*v.z+240,0,H-1)); strand(v,float(P[i][yy])-3,y,s,t-ts,LG,24,ts)
        # rubbing: glowing crumbs between this sheet and the next, sliding opposite ways
        if heat>.05 and NBRK<=i<N_-1 and t<REB:
            for j in range(4):
                u=((t*(.9+.13*j)+i*.37+j*.61)%1); s=1 if (i+j)%2 else -1; y=s*(rf+8+(u if i%2 else 1-u)*min(110,26+40*(t-15))); yy=int((y-v.cy)*v.z+240)
                if 2<yy<H-3 and math.sin(u*math.pi)>.35: x=float((P[i][yy]+P[i+1][yy])/2); x2=float((P[i][yy-2]+P[i+1][yy-2])/2); v.line([(x2,y-3),(x,y+3)],1.5,LG if (j+v.g)%3==0 else RED if (i+j)%2 else 7,None)
    for ts,li,s in SNAP:
        q=t-ts
        if 0<=q<.22: x,y=v.p(li*SPC+50,s*(rf+14)); [c.d.line((x+(5+q*50)*math.cos(a),y+(5+q*50)*math.sin(a),x+(10+q*70)*math.cos(a),y+(10+q*70)*math.sin(a)),fill=CRM,width=2) for a in np.arange(0,6.2,1.05)]
    if STOP<=t<STOP+.5:
        q=t-STOP; x,y=v.p(118,0); [c.d.arc((x-r,y-r,x+r,y+r),-70,70,fill=CRM if k==0 else LG,width=max(1,round(5*(1-q*2)))) for k,r in enumerate((20+q*380,q*380-10)) if r>2]
        if q<.07: a=c.arr(); a[BAY<.3]=CRM; c.a=a; c._im()
    k=ease((t-16.3)/.3)*(1-ease((t-22.3)/.3)); k>.05 and lens(v,t,"aramid",k); return c
# ---------------------------------------------------------------- the two controls
TSH=[(-10,-20),(-24,-15),(-36,6),(-24,12),(-19,4),(-20,30),(20,30),(19,4),(24,12),(36,6),(24,-15),(10,-20),(0,-14)]
VES=[(-15,-20),(-8,-20),(-6,-10),(6,-10),(8,-20),(15,-20),(17,-4),(22,0),(22,30),(-22,30),(-22,0),(-17,-4)]
def badge_(c,x,y,s,kind):
    """Where the yarn comes from: a tiny T-shirt or a tiny vest."""
    m=mask_poly(smooth([(x+a*s,y+b*s) for a,b in (TSH if kind=="cotton" else VES)],2)); X=(XX-x)/s; Y=(YY-y)/s; c.put(mask_dil3(m),K)
    if kind=="cotton": c.put(m,flat(.95-(X+24)/80,[3,13,CRM,CRM],.3))
    else: c.put(m,flat(.9-(X+24)/60,[1,4,3,3,13],.3)); r_=(Y-3)%7; c.put(m&(Y>2)&(r_<1.2),K); c.put(m&(Y>2)&(r_>1.2)&(r_<2.4),13)
    c.put(edge(m),K)
def panels(c):
    l=XX<135; n=noise(XX*.9+500,YY*.9+500,46,5); c.a=np.where(l,flat(.62+(n-.5)*.22-np.abs(XX-67)/260,[K,1,1,4],.5),flat(.62+(n-.5)*.22-np.abs(XX-202)/260,[K,2,2,2],.5)).astype(np.uint8); c._im(); c.d.rectangle((132,0,137,480),fill=K); c.d.rectangle((134,0,135,480),fill=CRM)
def yarn(c,pts,w,kind,fray=False):
    """A twisted yarn through screen points."""
    d=c.d; d.line(pts,fill=K,width=round(w+3),joint="curve"); d.line(pts,fill=13 if kind=="cotton" else GLD,width=round(w),joint="curve"); q=np.array(pts,float); L_=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]
    for s in np.arange(2,L_[-1]-1,5): x,y=np.interp(s,L_,q[:,0]),np.interp(s,L_,q[:,1]); d.line((x-w/2,y+2,x+w/2-1,y-2),fill=CRM if kind=="cotton" else LG,width=1); d.line((x-w/2,y+4,x+w/2-1,y),fill=3 if kind=="cotton" else 11,width=1)
    if kind=="cotton": [d.line((np.interp(s,L_,q[:,0])+k*(w/2),np.interp(s,L_,q[:,1]),np.interp(s,L_,q[:,0])+k*(w/2+4),np.interp(s,L_,q[:,1])-3),fill=13) for s in np.arange(7,L_[-1],17) for k in (-1,1)]
PL=[16.,16.5,17.,17.25,17.5,17.75,18.,18.25]; SNP=16.78
def plate(c,x,y,w=92,h=15):
    d=c.d; d.rounded_rectangle((x-w/2-1,y-h-1,x+w/2+1,y+1),4,fill=K); d.rounded_rectangle((x-w/2,y-h,x+w/2,y),3,fill=3); d.rectangle((x-w/2+3,y-h+2,x+w/2-3,y-h+3),fill=13); d.rectangle((x-w/2+2,y-3,x+w/2-2,y-1),fill=4); d.rectangle((x-w/2+6,y-h+6,x-w/2+10,y-h+9),fill=CRM)
def hang(T):
    """Same yarn, same weights."""
    c=C(); panels(c)
    for side,x in (("cotton",67),("aramid",202)):
        n=sum(T>=p+.14 for p in PL[:2 if side=="cotton" else 8]); last=max([p+.14 for p in PL if T>=p+.14],default=0); q=T-last; jig=(3.2 if side=="cotton" else 1.6)*math.exp(-q*7)*math.cos(q*40) if last else 0; st=(0,9,26)[min(n,2)]*(1-math.exp(-q*9)) if side=="cotton" else .25*n; top=88; base=372+st+jig; w=7.
        if side=="cotton" and n==2: w=7-3*min(1,(T-16.64)/.14)
        y_rod=base-132; drop_=0
        if side=="cotton" and T>=SNP:
            q=T-SNP; drop_=420*q*q+30*q; e=170-34*(1-math.exp(-q*9)*math.cos(q*26)); wv=9*math.exp(-q*3)*math.sin(q*18); pts=[(x+wv*u*u,top+(e-top)*u) for u in np.linspace(0,1,8)]; yarn(c,pts,6,"cotton")
            for j in range(6): a=.5+j*.43; c.d.line((pts[-1][0],e-2,pts[-1][0]+11*math.cos(a),e-2+11*math.sin(a)),fill=CRM if j%2 else 13)
            y1=y_rod+drop_
            if y1<470: yarn(c,[(x,y1-62),(x+2,y1)],5,"cotton"); [c.d.line((x,y1-62,x+9*math.cos(-.5-j*.5),y1-62+9*math.sin(-.5-j*.5)),fill=CRM) for j in range(5)]
            if q<.25: [c.d.line((x+(8+q*90)*math.cos(a),180+(8+q*90)*math.sin(a),x+(16+q*120)*math.cos(a),180+(16+q*120)*math.sin(a)),fill=CRM,width=2) for a in np.arange(.2,6.3,.9)]
        else: yarn(c,[(x,top),(x+.4*jig,(top+y_rod)/2),(x,y_rod)],w,side)
        d=c.d; B=base+drop_
        if B<560:
            d.line((x,y_rod+drop_,x,B),fill=K,width=7); d.line((x,y_rod+drop_,x,B),fill=13,width=3); d.ellipse((x-6,y_rod+drop_-5,x+6,y_rod+drop_+7),outline=K,width=5); d.ellipse((x-5,y_rod+drop_-4,x+5,y_rod+drop_+6),outline=13,width=2); d.rounded_rectangle((x-32,B,x+32,B+8),3,fill=4,outline=K)
            for k in range(n): plate(c,x,B-k*16.2)
        for k,p in enumerate(PL[:2 if side=="cotton" else 8]):
            if p-.16<=T<p+.14: u=(T-p+.16)/.3; y=-10+(372+st-k*16.2+10)*u*u; plate(c,x,y)
        if side=="aramid" and last and q<.14: [d.line((x+s*(50+q*80),base-n*16,x+s*(60+q*120),base-n*16-4),fill=LG,width=2) for s in (-1,1)]
        badge_(c,x,62,1.25,side)
    return c
def micro(T):
    """Inside the two yarns. Cotton: short curly fibres, nothing ties them. Aramid: straight chains of rings, bonded to their neighbours."""
    c=C(); panels(c); d=c.d; pull=max(0,T-20.); g=46*ease(pull/1.1)+10*max(0,pull-1.1); rn=random.Random(5)
    for k in range(46):
        y0=rn.uniform(-30,510); L_=rn.uniform(70,125); x0=rn.uniform(14,120); am=rn.uniform(5,12); f_=rn.uniform(.05,.09); p_=rn.uniform(0,6); tilt=rn.uniform(-.22,.22); mid=y0<240; sh=(-g if mid else g)*(.55+.9*rn.random()); cc=(CRM,13,CRM,3)[k%4]
        am*=(1-.45*min(1,pull)); l=[(x0+tilt*u+am*math.sin(u*f_+p_),y0-L_/2+sh+u) for u in np.linspace(0,L_,16)]; w=5 if k%4!=3 else 4; d.line(l,fill=K,width=w+3,joint="curve"); d.line(l,fill=cc,width=w,joint="curve"); d.line([(a-1,b) for a,b in l],fill=CRM if cc!=CRM else 13,width=1)
    a=c.arr(); a[:,135:]=np.where(a[:,135:]==a[:,135:],C_R[:,135:],0); c.a=a; c._im(); d=c.d
    ten=ease(pull/.25); jx=lambda y:.0; beat=[20.,20.5,21.,21.5]
    def glow(y): return max([math.exp(-((abs(y-240)-(T-b)*900)/46)**2) for b in beat if T>=b],default=0)
    xs=[151+k*25.5 for k in range(5)]; off=.8*ten*math.sin(T*60)*math.exp(-pull*2)
    for k in range(4):                                                                     # cross-bonds first, behind the chains
        for j in range(-1,20):
            y=j*26+(13 if k%2 else 0)+6; h=glow(y); tw=.5+.5*math.sin(T*6+j*1.7+k); n_=3
            for m in range(n_): X=xs[k]+6.5+m*4.6; d.rectangle((X,y-1,X+2.4,y+(1 if h<.35 else 2)),fill=CRM if h>.35 else RED if tw>.35 else 7)
    for k,x in enumerate(xs):
        x+=off; d.line((x,-5,x,485),fill=K,width=7); d.line((x,-5,x,485),fill=11,width=3)
        for j in range(-1,20):
            y=j*26+(13 if k%2 else 0)-7; h=glow(y); cc=CRM if h>.45 else LG if h>.15 or ten>.5 else GLD; R_=10; p=[(x+R_*math.sin(a_),y+R_*math.cos(a_)) for a_ in np.arange(0,6.2,1.0472)]; d.polygon(p,fill=K); R_=8.4; p=[(x+R_*.92*math.sin(a_),y+R_*math.cos(a_)) for a_ in np.arange(0,6.2,1.0472)]; d.polygon(p,fill=cc); d.ellipse((x-3.6,y-3.6,x+3.6,y+3.6),fill=11); y+=13; d.ellipse((x-3.4,y-3.4,x+3.4,y+3.4),fill=K); d.ellipse((x-2.3,y-2.3,x+2.3,y+2.3),fill=CRM if h>.3 else LG)
    d.rectangle((132,0,137,480),fill=K); d.rectangle((134,0,135,480),fill=CRM)
    for side,x in (("cotton",34),("aramid",240)):
        m=np.hypot(XX-x,YY-42)<29; c.put(mask_dil3(m),CRM); c.put(m,1 if side=="cotton" else 2); badge_(c,x,38,.68,side)
    return c
def _cr(): c=C(); panels(c); return c.arr()
C_R=_cr()
def zoomhalf(c,k):
    """Push into each yarn separately, keeping the two halves side by side."""
    a=c.arr(); o=a.copy()
    for x0,xc in ((0,67),(135,202)):
        xs=((np.arange(135)+x0-xc)/k+xc).round().astype(int).clip(x0,x0+134); ys=((np.arange(H)-150)/k+150).round().astype(int).clip(0,H-1); o[:,x0:x0+135]=a[ys][:,xs]
    c.a=o; c._im(); return c
def stack18(t):
    """Eighteen sheets of T-shirt: the bullet does not even slow down."""
    v=E_(t,*track(t,VCAM)); air(v); c=v.c; n=(t-14)*190 if t>14 else vnose(t); Yr=(ROW-240)/v.z+v.cy; ay=np.abs(Yr); bullet(v,n,0); wake(v,n,0,1.,.6)
    for i in range(N_):
        x=i*SPC; tb=14+(x+5)/190; 
        if t<tb: k=max(0,n-x); p=x+k*np.exp(-np.maximum(0,ay-6)/7); gap=np.zeros(H,bool)
        else: q=t-tb; p=x+(6*math.exp(-q*5)*math.cos(q*22)+1.5)*np.exp(-np.maximum(0,ay-14)/7); gap=ay<14.5
        cloth(v,p,gap,i,0*ay,"cotton")
        if t>=tb: [v.line([(x+1,s*14.5),(x+5+2*j,s*(12-2*j))],.9,CRM,None) for s in (-1,1) for j in range(2)]
    if n>N_*SPC:
        for j in range(16): a=-1.1+((j*.618)%1)*2.2; q=t-14-(N_*SPC)/190; r_=(1-math.exp(-q*2.4))*(30+70*((j*.37)%1)); v.line([(158+r_*math.cos(a),r_*math.sin(a)),(161+r_*math.cos(a),r_*math.sin(a)+3)],1.2,CRM if j%2 else 13,None)
    return c
def duel(T):
    t=T-8; lo=vest(t).arr(); y0=int(round(240*(1-ease((T-23.75)/.5))))
    if y0<=0: c=C(); c.a=lo; c._im(); return c
    up=stack18(t).arr(); o=np.zeros_like(lo); s0=(480-y0)//2; o[y0:]=lo[240-s0:240-s0+480-y0]; o[:y0]=up[240-y0+120:240+120] if y0==240 else up[360-y0:360]; o[max(0,y0-3):y0+3]=K; o[max(0,y0-1):y0+1]=CRM; c=C(); c.a=o; c._im()
    for side,y in (("cotton",y0-206),("aramid",y0+34)):
        if y0>200: m=np.hypot(XX-30,YY-y)<25; c.put(mask_dil3(m),CRM); c.put(m,1 if side=="cotton" else 2); badge_(c,30,y-3,.6,side)
    return c
def rewound(c,T):
    a=c.arr(); g=int(T*24); rn=np.random.default_rng(g); rows=np.arange(H); sh=np.zeros(H,int)
    for k in range(3): y=int((g*37+k*170)%H); sh[y:y+22]=rn.integers(-16,17); 
    o=a[rows[:,None],(np.arange(W)[None]+sh[:,None])%W]; o[(rows+g*3)%6==0]=np.array([K,K,1,4,1,1,2,6,7,13,11,12,K,3,GLD,2],np.uint8)[o[(rows+g*3)%6==0]]
    for k in range(3): y=int((g*37+k*170)%H); o[y:y+2]=CRM
    c.a=o; c._im(); d=c.d; x=135; y=60
    for k in (0,1): d.polygon([(x+k*26-26,y),(x+k*26,y-17),(x+k*26,y+17)],fill=CRM,outline=K)
    return c
def draw(i,T):
    if T<2.5: c=bare(T)
    elif T<5: c=cotton(T+3)
    elif T<7.25: c=bare(T)
    elif T<8.25: c=rewound(bare(rewind(T)),T)
    elif T<12.5: c=outside(T-1)
    elif T<15.5:
        u=max(0,(T-14.95)/.55); c=vest(min(T-1,13.72),None if u<=0 else [72+(63-72)*min(1,u*2),0,1.05*(9/1.05)**(ease(u)**1.2)])
    elif T<19: c=hang(T); c=zoomhalf(c,1+9*ease((T-18.55)/.45)**2) if T>18.55 else c
    elif T<21.5: c=micro(T)
    elif T<24.3: c=duel(T)
    elif T<32: c=vest(T-8)
    else: c=outside(T-8)
    im=Image.fromarray(np.array(c.im)); im.putpalette(PALN); return im
