"""Why a soft vest stops a bullet and a T-shirt does not. 32 s, no text. 120 BPM: 1 bar = 2 s.
One row in one room: T-shirt on a stand (x=0), man in a vest (x=420), one bullet. Hook = the vest shot; the film then rewinds to the shirt.
Inside views share one scale and one bullet, so the two fabrics can be compared by eye. Cotton: three yarns snap, the rest never move.
Aramid: 18 sheets; the first 7 are holed, the other 11 hold, stretch into a widening cone, rub, and flatten the bullet until it stops."""
from nozzle import *
from nozzle import E_
SHOTS=[(0,32)]; IY=272.; XS,XB=-36.,44.; XM=375.; MX=420.; LG,RED=14,15; S_IN0,S_IN1,HITS,V_IN0,V_IN1,STOP,REB=5.5,8.,10.,11.5,24.,22.,23.2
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
    return track(t,[(30.45,XM-260),(31.1,XM-82),(32,XM-64)],False)[0]
def dent(t):
    if HITS<=t<V_IN0+.1: q=t-HITS; return 34*(1-math.exp(-q*8)*math.cos(q*17))+1.5*math.sin(q*30)*math.exp(-q*2)
    if V_IN1-.1<=t<29.6: return 15+5*math.exp(-max(0,t-24)*5)*math.cos((t-24)*30)
    return 0.
def room(v):
    c=v.c; X,Y=v.X,v.Y; w=sum(np.exp(-((X-x)/105)**2-((Y-205)/165)**2) for x in (8,428)); n=noise(X*.7+900,Y*.7+900,34,6); c.a=flat(.10+.74*w+(n-.5)*.22,[1,2,2,2,6,7,8],.5); c._im()
    c.put((np.abs(((X+35)%70)-35)>34.2)&(Y<428),12); c.put((np.abs(Y-60)<1)&(Y<428),12); c.put((Y<428)&(Y>392),12); c.put((np.abs(Y-392)<1.2),11)
    for x0 in (8,428):                                                                     # lamp and its beam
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
LH=[(0,-84,198),(1.5,-84,198),(8.5,-58,318),(9.0,-84,198),(25.5,-84,198),(26.0,-42,266),(30.55,-42,266),(30.95,-84,198),(32,-84,198)]; RH=[(0,84,198),(1.5,84,198),(8.5,62,320),(9.0,84,198),(25.4,84,198),(25.9,62,320),(27.95,62,320),(28.2,72,236),(30.2,72,236),(30.55,62,320),(30.95,84,198),(32,84,198)]
def man_(v,t):
    c=v.c; z=v.z; X,Y=v.X,v.Y; x0=MX; scared=t<2 or 8.6<t<24.9 or t>30.7; tr=.8*math.sin(t*math.pi*16) if scared else 0
    lean=track(t,[(0,7),(1.5,9),(8.6,0),(9.2,7),(10,9),(10.12,15),(10.6,11),(24.9,9),(25.6,0),(30.6,0),(31.1,7),(32,7)])[0]; br=1.3*math.sin(t*math.pi*.75); 
    if 26.1<t<28.4: br=-4*ease((t-26.1)/.35)*(1-ease((t-26.6)/.9))+2.5*ease((t-26.9)/.6)*(1-ease((t-28)/.3))
    sh=(((X-x0)/62)**2+((Y-438)/8)**2)<1; c.put(sh&(BAY<.75),K); nav=[1,4,4,3]
    for s in (-1,1): l=[v.p(x0+s*19,330),v.p(x0+s*22,380),v.p(x0+s*23,425)]; limb(c,l,21*z,nav); m=v.poly([(x0+s*23-24,426),(x0+s*23-4,418),(x0+s*23+13,420),(x0+s*23+14,437),(x0+s*23-27,437)],4); shade(v,m,.8-(Y-418)/30,[K,12,11])
    lx_,ly_=track(t,LH); rx_,ry_=track(t,RH); T=[1,5,5,5,13]; lx_+=tr; rx_-=tr
    a,h=(x0+44,206+br),(x0+rx_,ry_); el=((a[0]+h[0])/2+(26 if ry_<260 else 12),(a[1]+h[1])/2+(30 if ry_<260 else 0)); limb(c,[v.p(*a),v.p(*el),v.p(*h)],15*z,T)
    tor=v.poly([(x0-26,188+br),(x0-46,200+br),(x0-50,226+br),(x0-45,IY),(x0-42,345),(x0+44,345),(x0+46,IY),(x0+52,226+br),(x0+48,200+br),(x0+26,188+br)],4); shade(v,tor,.85-(X-x0+50)/150,T)
    nk=v.poly([(x0-16+lean*.5,172),(x0+16+lean*.5,172),(x0+18,200+br),(x0-18,200+br)]); shade(v,nk,.5+0*X,SK)
    ve=v.poly([(x0-34,192+br),(x0-20,191+br),(x0-15,208+br),(x0+15,208+br),(x0+20,191+br),(x0+34,192+br),(x0+38,222+br),(x0+49,232+br),(x0+49,338),(x0-47,338),(x0-48,232+br),(x0-41,222+br)],3)
    shade(v,ve,.92-(X-x0+48)/150+(noise(X*1.5+300,Y*1.5+300,22,5)-.5)*.16,[1,4,4,3,3,13]); wb=ve&(Y>228)&(Y<324); r_=(Y-228)%19; c.put(wb&(r_<1.1),K); c.put(wb&(r_>1.1)&(r_<2.4),13); c.put(wb&(r_>7.8)&(r_<8.8),1); c.put(wb&(((X-x0+48)%16)<1.1)&(r_>1)&(r_<8),1)
    q=ve&(Y>324); c.put(q,4); c.put(ve&(np.abs(Y-324)<.9),K)
    for s in (-1,1): m=v.poly([(x0+s*27-7,196+br),(x0+s*27+7,196+br),(x0+s*28+7,214+br),(x0+s*28-7,214+br)]); shade(v,m,.5+0*X,[1,4]); 
    A_=dent(t)
    if abs(A_)>.3:                                                                          # the fabric goes in like a trampoline
        sg=27 if t<V_IN1-.2 else 17; xl=XM; ry=(Y-IY)/sg; fx=np.clip(1-(X-xl-A_)/(78),0,1); rp=np.hypot((X-xl)*.8,Y-IY); wob_=(2.6*math.exp(-(t-HITS)*2.4)*np.sin(rp/5.5-(t-HITS)*26)*np.exp(-rp/70)) if HITS<t<V_IN0 else 0
        D_=A_*np.exp(-np.abs(ry)**1.5)*np.where(X<xl+A_,1,fx**1.6)+wob_*(X<x0+48); D_=np.where((X>xl-12)&(X<x0+50)&(np.abs(Y-IY)<95),D_,0); src=c.arr(); rows=YY.astype(int); cols=(XX-D_*z).round().clip(0,W-1).astype(int); c.a=src[rows,cols].copy(); c._im(); d=c.d
        near=(X>xl+A_*np.exp(-np.abs(ry)**1.5))&(X<xl+A_+46)&(np.abs(Y-IY)<sg*1.5); val=np.exp(-(((X-xl-A_)/(10+A_*.5))**2)-((Y-IY)/(sg*.75))**2); c.put(near&(BAY<val*.8),K)
        if t>=V_IN1-.2: h_=(((X-xl-A_-2)/4)**2+((Y-IY)/7)**2); c.put((h_<1.9),K); c.put(h_<.9,GLD); c.put((h_<.9)&((Y.astype(int)%3)==0),11); [v.line([(xl+A_+1,IY+e*7),(xl+A_-4,IY+e*9+j*2)],.9,LG,None) for e in (-1,1) for j in (-1,1)]
    hx,hy=x0-4+lean+tr*.6,134+br*.8; beat=int(t*8)
    if t<1.75 or t>30.75: ey,mo,lk="wide","wob" if t<1.2 or t>31.3 else "scream",(-6,6)
    elif t<8.55: ey,mo,lk="norm","none",(-4,2)
    elif t<9.75: ey,mo,lk="wide","o" if t<9.1 else "scream",(-6,5)
    elif t<11.6: ey,mo,lk="shut","teeth",(0,0)
    elif t<24.95: ey,mo,lk="shut","teeth",(0,0)
    elif t<26.05: ey,mo,lk=("norm","none",(-5,5)) if t<25.3 else ("wide","o",(-5,7))
    elif t<27.7: ey,mo,lk="bliss","none" if t<26.5 else "o",(0,0)
    elif t<30.5: ey,mo,lk="bliss" if 29<t<29.15 else "norm","smile",(0,0)
    else: ey,mo,lk="norm","smile",(-6,2)
    face(c,*v.p(hx,hy),1.0*z,beat,ey,mo,lk,0)
    if scared:
        for k in range(3): u=(t*1.5+k/3)%1; x,y=hx+(44+16*u)*(1 if k%2 else -1),hy-38-16*math.sin(u*3.1)+14*u*u; v.dot(x,y,2.6*(1-u*.5),13); 
    # arms in front
    a,h=(x0-42,206+br),(x0+lx_,ly_); up_=ly_<240; el=((a[0]+h[0])/2-(24 if up_ else 22),(a[1]+h[1])/2+(30 if up_ else 16)); limb(c,[v.p(*a),v.p(*el),v.p(*h)],15*z,T)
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
def outside(t):
    v=E_(t,*ocam(t)); room(v); c=v.c
    if v.cx<250: tshirt(v,t)
    if v.cx>150: man_(v,t)
    n=nose(t); X=v.X
    if t<1.96: bullet(v,n,IY,BS); t<1.5 and wake(v,n,IY,BS,.8)
    elif 2.15<t<5.5: cl=(X<XS+1)|(X>XB+2) if t>4 else None; bullet(v,n,IY,BS,clip=cl); (t<4 or t>4.5) and wake(v,n,IY,BS,1. if t<4 else .6)
    elif 8<=t<V_IN0: bullet(v,n,IY,BS,m=0 if t<HITS else .12*min(1,(t-HITS)*3)); t<HITS and wake(v,n,IY,BS)
    elif t>30.45: bullet(v,n,IY,BS); wake(v,n,IY,BS,.8)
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
    if HITS<=t<HITS+.35:
        q=(t-HITS)/.35; x,y=v.p(XM+6,IY); [c.d.arc((x-r,y-r,x+r,y+r),120,240,fill=CRM if k else LG,width=3) for k,r in enumerate((20+70*q,8+50*q))]
    if 1.5<t<2.0:                                                                           # whip pan
        sp=abs(ocam(t+.02)[0]-ocam(t-.02)[0])/.04/30*1.5; a=c.arr(); rows=YY.astype(int); c.a=a[rows,(XX+(BAY-.5)*sp).clip(0,W-1).astype(int)].copy(); c._im()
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
def vest(t):
    cam=track(t,VCAM); jx=jy=0.
    for h_ in BEATS:
        if h_<=t<h_+.25: q=1-(t-h_)/.25; jx+=q*q*2.4*math.sin(t*120); jy+=q*q*1.6*math.cos(t*140)
    if STOP<=t<STOP+.5: q=(1-(t-STOP)/.5)**2; jx+=q*7*math.sin(t*100); jy+=q*6*math.cos(t*130)
    v=E_(t,cam[0]+jx,cam[1]+jy,cam[2]); air(v); c=v.c; X,Y=v.X,v.Y; Yr=(ROW-240)/v.z+v.cy; ay=np.abs(Yr); P,G,nl,rf,m=sheet_geom(t,Yr); bn,by=vbul(t); first=min(float(p.min()) for p in P)-11
    heat=float(np.interp(t,[14,15.5,18,21.5,22.4,23.5],[0,.25,.8,1,.6,0]))
    back=np.maximum(168.,P[-1]+9); ins=(X>first)&(X<back[:,None]); c.put(ins,12); c.put(ins&(noise(X+900,Y+900,14,4)>.56)&(BAY<.5),K)
    if heat>.02: g_=heat*np.exp(-np.hypot((X-nl-6)/46,Y/62)**1.3); c.put(ins&(BAY<g_*.9),2); c.put(ins&(BAY<g_*.75-.2),6); c.put(ins&(BAY<g_*.8-.45),RED)
    # body behind the vest: never touched
    bt=1.6*max(0,math.sin(t*math.pi*4))**4; xb=214+bt; c.put(X>xb,5); c.put((X>xb)&(X<xb+2),13); c.put((X>xb)&(((Y+X*.3)%7)<1.2)&(X<xb+12),1); q=X>xb+12; c.put(q,flat(.9-(X-xb)/60+(noise(X+900,Y*.8+900,20,5)-.5)*.3,[6,7,8,8],.4)); c.put(np.abs(X-xb-12)<.8,K); c.put(np.abs(X-xb)<.7,K)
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
    k=ease((t-15.1)/.3)*(1-ease((t-22.3)/.3)); k>.05 and lens(v,t,"aramid",k); return c
def draw(i,t):
    c=cotton(t) if S_IN0<=t<S_IN1 else vest(t) if V_IN0<=t<V_IN1 else outside(t)
    im=Image.fromarray(np.array(c.im)); im.putpalette(PALN); return im
