"""How a fuel nozzle shuts itself off. 28 s, no text of any kind. Outside (car, man, nozzle in his hand) -> crash zoom inside -> outside again.
The inside is one continuous shot on its own clock (IT maps film time to it), so the cuts can sit on the 128 BPM grid.
World units: spout tip at (0,0), y down; a camera (cx,cy,zoom) looks into that world, so every zoom is a true re-draw.
Physics: fuel through the venturi sucks air from the sensing hole near the tip. While air comes in, the vacuum stays weak and the
diaphragm is slack. Fuel covers the hole -> no air -> vacuum builds -> diaphragm pulls the pin -> red lever trips -> spring shuts the valve."""
from pee import *
SHOTS=[(0,844/30)]; BAR=1.875; IN0,IN1=2*BAR,12*BAR
ITK=[(IN0,.4),(5.5,3.6),(6.2,5.3),(7.5,7.4),(9.2,9),(10.1,11.1),(15.,16.),(16.3,17.),(17.2,18.3),(18.6,19.3),(20.425,20.8),(20.625,21.),(21.5,21.9),(22.2,24.1),(22.6,24.2)]
IT=lambda t:float(np.interp(t,*zip(*ITK))); FT=lambda s:float(np.interp(s,[b for _,b in ITK],[a for a,_ in ITK]))
#            0      1      2      3      4      5      6      7      8      9      10     11     12     13     14     15
PALN=hexp("10121f 1b2342 5a2648 62779c 323f60 2b9088 c4604c ea9a6c f8cc98 fffaf0 f6b828 b86a1c 45262c b2cadc ffe07a ee3434")
PALI=list(PALN); PALI[18:21]=[0x86,0xe2,0xff]; AIR=6; LG,RED=14,15; COVER,TRIP,TAQ=16.,20.8,21.
def track(t,K,e=True):
    for a,b in zip(K,K[1:]):
        if a[0]<=t<b[0]: u=(t-a[0])/(b[0]-a[0]); u=ease(u) if e else u; return [p+(q-p)*u for p,q in zip(a[1:],b[1:])]
    return list(K[-1][1:] if t>=K[-1][0] else K[0][1:])
WIDE=(-20,-235,.6)
CAM=[(0,*WIDE),(3.6,*WIDE),(5.3,30,-412,1.05),(7.4,42,-405,1.3),(9,42,-400,1.33),(10.1,40,-235,1.5),(11.1,16,-34,2.25),(14,16,-28,2.3),(15.6,17,-25,2.55),(17,17,-25,2.55),(18.3,46,-372,1.45),(19.3,44,-405,1.32),(20.7,39,-413,1.42),(21.9,39,-413,1.42),(22.6,30,-400,1.2),(24.1,*WIDE),(30,*WIDE)]
def level(t): return track(t,[(0,112),(4,74),(11,40),(14.4,-6),(15.1,-13),(16,-25),(16.8,-31),(21,-33),(28.6,-33)],False)[0] if t<28.6 else 112
_ts=np.arange(0,30.01,1/240); _rate=np.where(_ts<18.2,1,np.where(_ts<18.9,1-.8*(_ts-18.2)/.7,.2)); _rate=np.where((_ts>TAQ)&(_ts<29.45),0,_rate); _rate=np.where(_ts>=29.45,1,_rate); _tau=np.cumsum(_rate)/240
tau=lambda t:float(np.interp(t,_ts,_tau))
_rng=np.random.default_rng(4)
EM=[x for x in np.arange(-3,15.1,.105)]+[15.2,15.3,15.38,15.55,15.62,15.82,15.97]
PATH=smooth_line([(78,-34),(50,-27),(30,-23),(20,-30),(20,-60)])+[(20,-100),(20,-235)]+smooth_line([(20,-235),(26,-252),(60,-262),(118,-272),(127,-300),(127,-345)])+smooth_line([(127,-345),(124,-385),(114,-402),(106,-385),(100,-350),(80,-339),(30,-338),(-26,-338)])
_pp=np.array(PATH,float); _pp=_pp[np.r_[True,np.hypot(*np.diff(_pp,axis=0).T)>1e-3]]; _ss=np.r_[0,np.cumsum(np.hypot(*np.diff(_pp,axis=0).T))]
def along(s): return float(np.interp(s,_ss,_pp[:,0])),float(np.interp(s,_ss,_pp[:,1]))
VB=330.
def tail(t): return -455+max(0,t-TAQ)**2*2600 if TAQ<=t<28.6 else None               # top of the column that falls once the valve is shut

# ---------------------------------------------------------------- background (built at the wide framing)
def _station():
    c=C(); n=noise(XX,YY*2.2,40,5); a=flat(.12+YY/330+(n-.5)*.22,[1,2,2,6,7,8],.5); r=np.hypot(XX-176,YY-214); a[r<34]=LG; a[(r>=34)&(r<46)&(BAY<.45)]=LG; c.a=a; c._im(); d=c.d; q=random.Random(9); x=-6
    while x<276: w=q.randrange(18,38); h=q.randrange(24,80); d.rectangle((x,282-h,x+w,480),fill=2); [d.rectangle((x+4+i*8,290-h+j*11,x+6+i*8,294-h+j*11),fill=10) for i in range(w//9) for j in range(h//13) if q.random()<.35]; x+=w+q.randrange(-2,7)
    d.polygon([(0,0),(270,0),(270,26),(0,46)],fill=K); d.polygon([(0,0),(270,0),(270,20),(0,40)],fill=3); d.polygon([(0,32),(270,13),(270,20),(0,40)],fill=5); d.line((0,40,270,20),fill=CRM)
    for k in range(4): X=30+k*66; Y=27-k*4.6; d.polygon([(X,Y-6),(X+36,Y-8.6),(X+32,Y-15),(X+4,Y-13)],fill=CRM,outline=K)
    for X in (4,): d.rectangle((X,38,X+12,480),fill=K); d.rectangle((X+2,38,X+10,480),fill=13); d.rectangle((X+7,38,X+10,480),fill=3)
    d.rounded_rectangle((226,128,290,420),8,fill=K); d.rounded_rectangle((229,131,290,420),6,fill=5); d.rectangle((229,300,290,420),fill=4); d.rectangle((229,131,233,420),fill=13); d.rounded_rectangle((238,146,290,196),4,fill=K); d.rectangle((241,149,290,193),fill=1); d.rectangle((226,216,290,222),fill=CRM)
    return c.arr()
STA=_station(); STI=STA.copy(); STI[STI==6]=7

class V:
    """One frame: camera plus helpers."""
    def __init__(s,t):
        s.t=t; s.cx,s.cy,s.z=track(t,CAM); 
        if TAQ<=t<TAQ+.45: q=(1-(t-TAQ)/.45)**2; s.cx+=q*4.5*math.sin(t*95); s.cy+=q*6*math.cos(t*120)
        s.c=C(); s.X=(XX-135)/s.z+s.cx; s.Y=(YY-240)/s.z+s.cy; s.f=int(tau(t)*8+t*.0+1e-6); s.g=int(t*8+1e-6)
    def p(s,x,y): return ((x-s.cx)*s.z+135,(y-s.cy)*s.z+240)
    def P(s,l): return [s.p(*q) for q in l]
    def poly(s,l,k=0): l=smooth(l,k) if k else l; return mask_poly(s.P(l))
    def rect(s,a,b,c,d): return (s.X>=a)&(s.X<c)&(s.Y>=b)&(s.Y<d)
    def put(s,m,v,line=None):
        s.c.put(m,v)
        if line is not None: s.c.put(edge(m),line)
    def line(s,l,w,cc,o=K):
        q=s.P(l); d=s.c.d
        if o is not None: d.line(q,fill=o,width=max(2,round(w*s.z)+3),joint="curve")
        d.line(q,fill=cc,width=max(1,round(w*s.z)),joint="curve")
    def dot(s,x,y,r,cc,o=K):
        a,b=s.p(x,y); r*=s.z; s.c.d.ellipse((a-r,b-r,a+r,b+r),fill=cc,outline=o)
STEEL=[4,3,3,13,13,CRM]
def metal(v,m,k=1.,ax="x",x0=0,w=60,line=K):
    """Turned or milled steel: soft bands plus brushed noise."""
    q=(v.X-x0)/w if ax=="x" else (v.Y-x0)/w; v.put(m,flat(.5+.42*np.cos((q-.32)*3.4)*k+(noise(v.X*3+400,v.Y*.5+900,7,3)-.5)*.16,STEEL,.35),line)
def bub(v,x,y,r,glow=True):
    """Air: white and shining, with a pale halo."""
    a,b=v.p(x,y); q=r*v.z; d=v.c.d
    if not(-9<a<279 and -9<b<489): return
    if q<1.6: d.rectangle((a-1,b-1,a+1,b+1),fill=CRM); return
    if glow: d.ellipse((a-q-2,b-q-2,a+q+2,b+q+2),outline=13)
    d.ellipse((a-q,b-q,a+q,b+q),fill=CRM,outline=13); 
    if q>4: d.arc((a-q+2,b-q+2,a+q-2,b+q-2),15,110,fill=13,width=max(1,round(q*.22))); d.ellipse((a-q*.5,b-q*.55,a-q*.1,b-q*.15),fill=13)
def fuel(v,m,still=False,depth=0.,run=True):
    """Clear golden petrol. run: in a pipe (grain follows the flow); otherwise calm, with flat ripples."""
    c=v.c; tt=tau(v.t); n=noise(v.X*2.2+900,v.Y*.28-tt*60+3000,20,8) if run else noise(v.X*.45+300+4*math.sin(tt*.9),v.Y*2.0+600+tt*5,26,8); c.put(m,GLD); c.put(m&(n>.66)&(BAY<np.clip((n-.62)*5,0,.8)),LG); d_=depth+(n-.5)*.35; c.put(m&(d_>.4)&(BAY<np.clip((d_-.34)*1.25,0,.7)),11)
def streaks(v,lanes,y0,y1,wob=0,sp=300.,cut=None,seed=0,L=26):
    """Running fuel: bright dashes racing down the lanes."""
    d=v.c.d; tt=tau(v.t); span=y1-y0
    for k in range(int(span/15)):
        i=k%len(lanes); y=y0+((k*53.7+seed*31+tt*sp*(1+.16*(k%3)))%span)
        if cut is not None and y<cut: continue
        x=lanes[i](y) if callable(lanes[i]) else lanes[i]; yb=min(y+L*(.6+.3*(k%3)),y1); xb=lanes[i](yb) if callable(lanes[i]) else x
        d.line((*v.p(x,y),*v.p(xb,yb)),fill=CRM if k%4==0 else LG if k%4<3 else 11,width=max(1,round((1.2+(k%2)*.9)*v.z)))

# ---------------------------------------------------------------- car and tank
TANK=[(-200,-36),(-182,-62),(-50,-62),(-44,-70),(-44,-206),(44,-206),(44,-70),(50,-62),(168,-62),(186,-36),(186,126),(166,148),(-180,148),(-200,126)]
def car(v,dx,lv,wave=1.):
    t=v.t; z=v.z; X,Y=v.X-dx,v.Y; c=v.c; S=lambda l:[(x+dx,y) for x,y in l]
    if z<1.9:
        m=v.poly(S([(-420,-178),(-330,-203),(-120,-207),(330,-207),(420,-196),(420,230),(-420,230)]),0); v.put(m,flat(.78-(Y+207)/420+.10*np.sin(X/90)+(noise(X+500,Y*2+500,60,4)-.5)*.22,[1,4,5,5,13],.35),K)
        c.put(m&(np.abs(Y+190-3*np.sin(X/80))<2.4),CRM); c.put(m&(np.abs(Y-176)<5),13); c.put(m&(np.abs(Y-182)<1.5),K); c.put(m&(np.abs(X+214-.1*Y)<1.1)&(Y>-186),4); c.put(m&(np.abs(X-204)<1.1)&(Y>-186),4)
        q=v.poly(S([(-420,-166),(-236,-170),(-226,-150),(-232,-104),(-420,-98)]),0); v.put(q,flat(.7-(Y+170)/120+.2*np.sin(X/6),[11,10,LG,CRM],.2),K)
    wall=v.poly(S([(x*1.045+(-7 if x<-45 else 7),y*1.03+(8 if y>0 else -7 if y>-100 else -3)) for x,y in TANK]),0); metal(v,wall,.8,"y",0,120); inn=v.poly(S(TANK),4); c.put(inn,1); n=noise(X+700,Y+700,44,6); c.put(inn&(n>.56)&(BAY<.5),4)
    for bx in (-120,-60,70,130): c.put(inn&(np.abs(X-bx)<3)&(Y>-50),4); c.put(inn&(np.abs(X-bx+2.5)<.8)&(Y>-50),3)
    sf=lv+(1.6*np.sin(X/13+t*6.1)+1.0*np.sin(X/6.3-t*9))*wave; fl=inn&(Y>sf); fuel(v,fl,depth=(Y-lv)/260,run=False); 
    for bx in (-120,-60,70,130): c.put(fl&(np.abs(X-bx)<2.6)&((XX+YY)%3<1),11)
    c.put(fl&(Y<sf+3.2),LG); c.put(fl&(Y<sf+1.1+.5/z),CRM); c.put(inn&~erode(inn,2),K); return inn,sf
def collar(v,dx):
    """Filler mouth in front of the spout."""
    if v.z>1.9: return
    m=v.poly([(dx+x,y) for x,y in [(-60,-214),(60,-214),(64,-204),(56,-196),(-56,-196),(-64,-204)]],0); metal(v,m,1,"x",dx,70)

# ---------------------------------------------------------------- nozzle, outside
def nz(t): return track(t,[(0,0,0),(24.75,0,0),(25.5,-240,.10),(28.95,-240,.10),(29.4,0,0),(30,0,0)])
class NV(V):
    """The same view seen from the nozzle's own frame."""
    def __init__(s,v,dy,a):
        s.__dict__.update(v.__dict__); s.dy=dy; s.a=a; s.ca,s.sa=math.cos(a),math.sin(a); x,y=v.X-30,v.Y+420-dy; s.X=x*s.ca+y*s.sa+30; s.Y=-x*s.sa+y*s.ca-420
    def p(s,x,y): u,w=x-30,y+420; return ((u*s.ca-w*s.sa+30-s.cx)*s.z+135,(u*s.sa+w*s.ca-420+s.dy-s.cy)*s.z+240)
BODY_=[(-32,-226),(-54,-246),(-88,-274),(-94,-330),(-94,-455),(-86,-500),(-82,-606),(6,-606),(10,-506),(44,-474),(122,-464),(152,-438),(156,-312),(140,-266),(62,-246),(32,-226)]
def outside_(v,t,hose=True):
    c=v.c; op=t<TAQ or t>29.45; tr=0 if op else 1
    hs=[(-38,-596),(-34,-650),(20,-705),(150,-690),(330,-560)]; v.line(smooth_line(hs),34,12) if hose else None; v.line([(x-5,y) for x,y in smooth_line(hs)],7,2,None) if hose else None
    gd=smooth_line([(0,-596),(90,-600),(136,-580),(146,-530),(128,-462)]); v.line(gd,13,4); v.line([(x-2,y-2) for x,y in gd],3,13,None)
    tg_=smooth_line([(104,-462),(84,-492),(46+30*tr,-520),(40+34*tr,-584)]); v.line(tg_,13,3); v.line([(x-2,y) for x,y in tg_],4,CRM,None)
    m=v.poly([(-32,0),(32,0),(32,-236),(-32,-236)]); metal(v,m,1.05,"x",0,62); c.put(m&(np.abs(v.Y+6)<1.2),K); q=((v.X-32)/5)**2+((v.Y+23)/8)**2<1; c.put(q&m,K)
    m=v.poly(BODY_,5); v.put(m,flat(.90-(v.X+94)/330+(noise(v.X+300,v.Y+900,40,6)-.5)*.2-(v.Y+460)/900,[4,4,3,3,13],.35),K); gp=m&(v.Y<-488); c.put(gp,flat(.8-(v.X+84)/110,[K,1,4,4],.3)); c.put(gp&(np.abs(((v.Y+.3*v.X)%15)-7)<1.3),K); c.put(m&(np.abs(v.Y+488)<2),K); c.put(m&(np.abs(v.X+78)<3)&(v.Y>-450)&(v.Y<-310),CRM)
    q=(v.X-96)**2+(v.Y+404)**2; c.put(q<46**2,K); c.put(q<43.5**2,flat(.9-((v.X-96)+(v.Y+404)+44)/110,[4,3,13,CRM],.3)); c.put((q<33**2)&(q>31**2),K)       # round cap over the diaphragm
    for k in range(6): a_=k*1.047; v.dot(96+38*math.cos(a_),-404+38*math.sin(a_),3.4,K,None)
    for x,y in ((-74,-464),(-66,-284),(40,-284)): v.dot(x,y,6,3); v.dot(x-1,y-1,2.6,13,None)
    m=v.poly([(-44,-222),(44,-222),(50,-240),(-50,-240)]); v.put(m,flat(.7-(v.X+40)/120,[12,2,6],.3),K)

# ---------------------------------------------------------------- nozzle, cut open
LX=[(-650,-62),(-490,-62),(-466,-62),(-458,-51),(-448,-51),(-440,-62),(-378,-62),(-348,-44),(-328,-44),(-290,-56),(-262,-50),(-236,-27),(4,-27)]
RX=[(-650,-14),(-490,-14),(-466,-14),(-458,-25),(-448,-25),(-440,-12),(-378,-12),(-348,-28),(-328,-28),(-290,-10),(-262,0),(-236,8),(4,8)]
lx=lambda y:np.interp(y,*zip(*LX)); rx=lambda y:np.interp(y,*zip(*RX))
PV=(-7,-405)
def state(t):
    """pull: diaphragm travel 0..1, ang: red lever, all continuous in time."""
    pull=.10*(1+.5*math.sin(t*21)) if t<COVER+1.2 else .1
    if t>=17.9: pull=.1+.52*ease((t-17.9)/1.9)+.38*max(0,min(1,(t-19.9)/.9))**2+(.02*math.sin(t*70) if 19.2<t<TRIP else 0)
    if t>=TAQ+.25: pull=1-.85*ease((t-TAQ-.25)/.9)
    a=.42
    if 19.9<t<TRIP: a=.42-.035*((t-19.9)/.9)+.012*math.sin(t*88)
    if t>=TRIP: u=min(1,(t-TRIP)/(TAQ-TRIP)); a=.385-(.385+.15)*u**2.2
    if t>=TAQ: q=t-TAQ; a=-.15+.10*math.exp(-q*11)*abs(math.sin(q*26))
    return pull,a
def coil(v,x,y0,y1,w,n,cc=13,wd=3.2):
    l=[(x+w*(-1)**k,y0+(y1-y0)*k/n) for k in range(n+1)]; v.line(l,wd,cc); v.line([(a-1,b-.6) for a,b in l],1,CRM,None) if v.z>.9 else None
def cutaway(v,t):
    c=v.c; X,Y=v.X,v.Y; z=v.z; tt=tau(t); cut=tail(t); pull,ang=state(t); vac=min(1,max(0,(pull-.1)/.5)) if t<TAQ+.3 else max(0,1-(t-TAQ-.3)/.8)
    # section of the casting: hatched steel
    bod=v.poly(BODY_,5)|v.poly([(-32,0),(32,0),(32,-240),(-32,-240)]); v.put(bod,flat(.55+(noise(X*1.3+500,Y*1.3+900,16,5)-.5)*.35,[4,3,3],.3)); c.put(bod&(((X+Y)%13)<1.6),4); c.put(bod&(((X+Y-2.4)%13)<1.0),13); rim=bod&~erode(bod,max(2,round(2.6*z))); c.put(rim,13); c.put(edge(bod),K)
    # wet passage
    L_,R_=lx(Y),rx(Y); ch=(X>L_)&(X<R_)&(Y<1)&(Y>-640); big=(X>L_-2.2)&(X<R_+2.2)&(Y<0)&(Y>-640); c.put(big,K); c.put(ch,1)
    top=ch&(Y<-455); wet=ch if cut is None else (top|(ch&(Y>cut))); nn=(X-L_)/(R_-L_+.01); fuel(v,wet,depth=.15+.35*np.abs(nn-.5)*1.6); c.put(wet&(nn<.10),LG); c.put(wet&(nn>.93),11)
    if v.t<TAQ or v.t>29.45: 
        lan=[(lambda y,q=q:float(lx(y)+(rx(y)-lx(y))*q)) for q in (.14,.32,.5,.68,.86)]; streaks(v,lan,-640,2,sp=330)
        # speed-up at the throat
        for k in range(7): u=(tt*3.2+k/7)%1; y=-372+u*70; q=.15+.7*((k*.37)%1); x=lx(y)+(rx(y)-lx(y))*q; c.d.line((*v.p(x,y),*v.p(x,y+13)),fill=CRM,width=max(1,round(1.4*z)))
    elif cut is not None and cut<0: streaks(v,[lambda y:float(lx(y)*.6+rx(y)*.4),lambda y:float(lx(y)*.3+rx(y)*.7)],-455,2,sp=300,cut=cut)
    # air line: hole, channel, vacuum chamber, port into the venturi throat
    dark=K; air=[[(20,-232),(20,-20)],smooth_line([(20,-235),(26,-252),(60,-262),(118,-272),(127,-300),(127,-345)])+[(127,-372)],smooth_line([(100,-366),(98,-350),(80,-339),(30,-338),(-29,-338)])]
    for l,w in zip(air,(12,12,10)): v.line(l,w+3.5,13,K)
    ca=v.poly([(94,-446),(128,-446),(142,-432),(142,-380),(128,-362),(94,-362)],4); v.put(mask_dil3(ca),13,K); 
    for l,w in zip(air,(12,12,10)): v.line(l,w,dark,None)
    c.put(ca,dark); hole=(Y>-31)&(Y<-15)&(X>19)&(X<33); c.put((Y>-33)&(Y<-13)&(X>25)&(X<33),13); c.put(hole,dark); c.put((X>12)&(X<29)&(Y>=-15)&(Y<-1.5),3); c.put((X>12)&(X<33)&(Y>=-15)&(Y<-13),13)
    c.put(ca&(noise(X+300,Y+900,12,4)>.5)&(BAY<.5),1)
    if vac>.05:                                                                           # the vacuum itself: thin streaks drawn towards the throat
        d=c.d
        for k in range(16):
            u=(t*(.5+vac*1.3)+k*.137)%1; s=_ss[-1]-175+u*175; x,y=along(s); x2,y2=along(min(_ss[-1],s+10+12*vac)); o=(k%3-1)*2.6; (k/16<vac) and d.line((*v.p(x+o,y+o*.4),*v.p(x2+o,y2+o*.4)),fill=3 if k%2 else 13,width=max(1,round(.9*z)))
        c.put(ca&(BAY<.95*vac),2)
    if COVER-.05<t<24: q=min(46,(t-COVER)*34)*(1 if t<TAQ+.6 else max(0,1-(t-TAQ-.6)*2)); m=(X>14.5)&(X<25.5)&(Y>-22-q)&(Y<-15); fuel(v,m,depth=.3); c.put(m&(Y<-20.5-q),CRM); c.put(hole&(Y>-31),GLD); c.put(hole&(((X+Y)%9)<2),LG)
    air_(v,t)
    for i,e in enumerate(EM):                                                              # in the petrol, and only there, the air is bubbles
        if t<e: continue
        q_=(tau(t)-tau(e) if e>=0 else tau(t)-e)*VB-_ss[-1]
        if 0<q_<330: y=-338+q_*1.35; q=.2+.6*((i*.618)%1); (y<-6) and hbub(v,float(lx(y)*(1-q)+rx(y)*q),y,2.2+2.6*((i*.37)%1),i,t)
    # dry cavity with lever, pin, diaphragm
    cav=v.poly([(-2,-446),(92,-446),(92,-362),(-2,-362)],0); v.put(cav,2 if False else 1,K); c.put(cav&(noise(X+200,Y+800,18,7)>.55)&(BAY<.5),4)
    bow=18*pull; mem=lambda y:93+bow*(1-((y+404)/42)**2) ; yy=np.linspace(-446,-362,15); 
    c.put((X>90)&(X<mem(np.clip(Y,-446,-362)))&(Y>-445)&(Y<-363),1); py=-391.; pin=mem(-404)
    metal(v,v.rect(64,py-11,76,py+11),1,"y",py,24); tip=44+bow*1.02                       # guide bush
    m=v.poly([(tip,py-1),(tip+5,py-5),(pin-2,py-5),(pin-2,py+5),(tip,py+5)]); metal(v,m,1.1,"y",py,12); l=[(float(mem(y)),float(y)) for y in yy]; v.line(l,6.5,11); v.line([(x-1.2,y) for x,y in l],2,LG,None)
    m=v.poly([(pin-8,-418),(pin-2,-418),(pin-2,-382),(pin-8,-382)]); metal(v,m,1,"y",-400,40)
    for s in (-1,1): metal(v,v.rect(88,-404+s*42-5,100,-404+s*42+5),1,"x",94,16)
    coil(v,124,-404,-404,0,1) if False else None
    l=[(pin+4+(139-pin-4)*k/8,-404+7*(-1)**k) for k in range(9)]; v.line(l,2.6,3)           # light spring behind the diaphragm
    # main valve: spring, disc, stem
    ca_,sa_=math.cos(ang),math.sin(ang); le=(PV[0]-31*ca_,PV[1]-31*sa_); re=(PV[0]+60*ca_,PV[1]+60*sa_); yd=le[1]-65
    metal(v,v.rect(-62,-560,-14,-552),1,"y",-556,14); coil(v,-38,-551,yd-6,11,9); v.line([(-38,yd),(-38,le[1]-2)],6,13)
    m=v.poly([(-56,yd-7),(-20,yd-7),(-18,yd),(-27,yd+7),(-49,yd+7),(-58,yd)]); metal(v,m,1.1,"x",-38,44)
    for a0,a1 in ((-62,-50),(-26,-14)): m=v.poly([(a0,-464),(a1 if a0<-40 else a0+1,-458),(a1 if a0<-40 else a0,-448),(a0,-440)] if a0<-40 else [(a1,-464),(a0,-458),(a0,-448),(a1,-440)]); v.put(m,13,K)
    # the red lever
    nx,ny=-sa_,ca_; B=lambda s,h:(PV[0]+s*ca_+h*nx,PV[1]+s*sa_+h*ny); m=v.poly([B(-37,-4),B(-10,-8),B(10,-9),B(58,-5),B(64,0),B(58,5),B(10,8),B(-10,8),B(-37,5)]); c.put(mask_dil3(m),K); c.put(m,RED); u=(X-PV[0])*nx+(Y-PV[1])*ny; c.put(m&(u<-3.2),7); c.put(m&(u>4.2),2)
    v.dot(*PV,7.5,13); v.dot(*PV,4.6,3); v.line([(PV[0]-3.4*ca_,PV[1]-3.4*sa_),(PV[0]+3.4*ca_,PV[1]+3.4*sa_)],1.6,K,None)
    if 19.3<t<TRIP:                                                                        # strain marks where pin still holds lever
        for k in range(5): a=-2.5+k*.45; r=9+2*(int(t*12)%2); c.d.line((*v.p(re[0]-2+r*math.cos(a),py-4+r*math.sin(a)),*v.p(re[0]-2+(r+6)*math.cos(a),py-4+(r+6)*math.sin(a))),fill=LG,width=max(1,round(1.5*z)))
    if t>=TAQ:
        q=t-TAQ; x,y=v.p(-38,-460)
        if q<.5:
            d=c.d
            for k in range(3): r=(20+q*330-k*16)*z*.7; r>0 and d.ellipse((x-r,y-r,x+r,y+r),outline=CRM if k==0 else LG,width=max(1,round(5*(1-q*2))))
            for k in range(14): a=k*.449; r0=(26+q*120)*z*.8; r1=r0+22*z*(1-q*2); d.line((x+r0*math.cos(a),y+r0*math.sin(a),x+r1*math.cos(a),y+r1*math.sin(a)),fill=CRM if k%2 else LG,width=3)
def gate(te): 
    """Was air entering at inner time te? It sputters while the waves lap at the hole."""
    return te<15.1 or (te<COVER and math.sin(te*31)>-.15)
def _inv(u): return float(np.interp(u,_tau,_ts)) if u>=0 else u
_nn=np.gradient(_pp[:,0],_ss),np.gradient(_pp[:,1],_ss)
S0=float(_ss[int(np.argmax(_pp[:,0]<32))])                         # where the path is inside the channel
def air_(v,t):
    """Flowing air: a pale blue stream with white wind strands. When it is gone the channel is simply black."""
    d=v.c.d; u=tau(t); z=v.z; st=5.; run=[]; segs=[]
    for s in np.arange(S0,_ss[-1]-2,st):
        if gate(_inv(u-s/VB)) and t<24: run.append(s)
        elif run: segs.append(run); run=[]
    if run: segs.append(run)
    off=lambda s,o:(lambda p:(p[0]-o*float(np.interp(s,_ss,_nn[1])),p[1]+o*float(np.interp(s,_ss,_nn[0]))))(along(s))
    for sg in segs:
        if len(sg)<2: continue
        d.line([v.p(*along(s)) for s in sg],fill=AIR,width=max(2,round(10.5*z)),joint="curve")
        for k,(A,ph,cc) in enumerate(((3.0,0,CRM),(2.4,2.4,CRM),(3.4,4.4,13))):
            l=[]
            for s in sg+[None]:
                on=s is not None and ((s-VB*u*1.15+k*37)%74)<(50 if k<2 else 34)
                if on: l.append(v.p(*off(s,A*math.sin(s/15.-u*9+ph))))
                elif len(l)>1: d.line(l,fill=cc,width=max(1,round((1.5 if k<2 else 1.1)*z)),joint="curve"); l=[]
                else: l=[]
def hbub(v,x,y,r,i,t):
    """A real bubble: hollow, wobbling, see-through, with one glint."""
    a,b=v.p(x,y); q=r*v.z; w=1+.16*math.sin(t*13+i*1.7); d=v.c.d
    if not(-9<a<279 and -9<b<489): return
    if q<1.5: d.point((a,b),fill=CRM); return
    X,Y=q*w,q/w; d.ellipse((a-X,b-Y,a+X,b+Y),outline=CRM,width=1 if q<5 else 2)
    if q>2.6: d.arc((a-X+2,b-Y+2,a+X-2,b+Y-2),190,262,fill=CRM,width=max(1,round(q*.2)))
    if q>4: d.ellipse((a-X*.1,b+Y*.25,a+X*.45,b+Y*.6),fill=LG)
def puff(v,x,y,r,a=0.,sq=1.):
    """A little cloud of air; sq > 1 stretches it along a, as when it is sucked away."""
    ca,sa=math.cos(a),math.sin(a); L=[(-.95,.15,.55),(-.35,-.28,.72),(.42,-.18,.66),(1.0,.18,.48),(.1,.28,.62)]; d=v.c.d
    for o,cc in ((2.2,AIR),(0,CRM)):
        for px,py,q in L: X,Y=px*r*sq,py*r/sq; m,n=v.p(x+X*ca-Y*sa,y+X*sa+Y*ca); R=q*r/sq**.5*v.z+o; d.ellipse((m-R,n-R,m+R,n+R),fill=cc)
def tip_air(v,t):
    """The air in the tank is drawn into the sensing hole; once petrol covers the hole the clouds just hang there."""
    if v.z<1.25 or t>17.6: return
    d=v.c.d; lv=level(t); on=gate(t); hx,hy=34,-23; u=tau(t)
    for k in range(6):                                                                     # wind lines bending into the hole
        a0=(-1.25,-.85,-.45,-.1,.3,.7)[k]; R=92; l=[]
        for j in range(25):
            w=j/24; r=R*(1-w)**1.15; a=a0*(1-w*.55)+.30*math.sin(w*5+k)*(1-w); x,y=hx+r*math.cos(a),hy+r*math.sin(a)*.9
            vis=on and ((w*1.25-u*1.7+k*.29)%1)<.5 and y<lv-3
            if vis: l.append(v.p(x,y))
            if (not vis or j==24) and len(l)>1: d.line(l,fill=AIR if k%2 else CRM,width=2 if v.z<2 else 3,joint="curve")
            if not vis: l=[]
    for k in range(4):
        w=(u*.62+k/4)%1 if t<COVER else None
        if w is None: x,y=70+k*17,min(-62-8*(k%2)+2*math.sin(t*3+k),lv-22); puff(v,x,y,6.5,0,1)if k<3 else None; continue
        r=100*(1-w)**1.3; a=(-.95,-.3,-.65,.05)[k]*(1-w*.4); x,y=hx+r*math.cos(a),hy+r*math.sin(a); 
        if y<lv-9: puff(v,x,y,8.5*(1-w)**.45+1.2,a,1+1.3*w**3)
def jet(v,t,lv):
    """Fuel leaving the tip, splash and foam."""
    c=v.c; X,Y=v.X,v.Y; cut=tail(t)
    if t>=TAQ and t<29.45 and (cut is None or cut>lv+30): return
    on=t<TAQ or t>=29.45; y0=-1 if cut is None or cut<0 else cut; grow=1 if t<28 else ease((t-29.45)/.12); yb=max(lv,0)+ (26 if lv>0 else 60); yb=y0+(yb-y0)*grow
    w=1.3*np.sin(Y/9-tau(t)*40); m=(Y>y0)&(Y<min(yb,lv+2) if lv>0 else (Y<0))&(X>-27+w*.5+Y*.02)&(X<8+w*.6-Y*.02); 
    if lv>0: fuel(v,m,depth=.1); c.put(edge(m)&(Y>1),11); c.put(m&(X<-21+w),LG); streaks(v,[-20,-12,-4,3],0,min(yb,lv),sp=330,cut=y0,L=20) if on and min(yb,lv)>16 else None
    d=c.d; n=18
    if on and grow>=1:
        for k in range(26):                                                                # bubbles dragged under by the jet
            u=(tau(t)*1.1+k/26)%1; a=(k*.618)%1; x=-9+(a-.5)*(36+90*u); y=max(lv,0)+70*math.sin(u*2.2)*(.4+.6*((k*.37)%1)); lv+3<y<140 and hbub(v,x,y,1.4+3.0*((k*.77)%1)**2,k,t)
        if lv>2:
            for k in range(n): u=(t*2.4+k/n)%1; a=(k*.618)%1*2-1; x=-9+a*(20+26*u); y=lv-abs(math.sin(k*3.1))*17*4*u*(1-u); v.dot(x,y,2.5*(1-u*.6),CRM if k%3 else LG,None)
SKI=[2,7,7,8,8]
def grip(v,t):
    """His hand on the handle: the same hand as in the outside shots."""
    if v.z>1.5: return
    c=v.c; o=3*(t>TAQ and t<TAQ+.3); m=v.poly([(-94,-570),(-150,-596),(-260,-640),(-260,-540),(-150,-500),(-94,-506)],5); v.put(m,flat(.8-(v.Y+640)/190,[1,4,4,3],.3),K)
    m=v.poly([(-92,-590),(-70,-604),(-40,-598),(-36,-510),(-60,-494),(-96,-506),(-112,-540)],5); v.put(m,flat(.95-(v.Y+600)/140,SKI,.3),K)
    for k in range(4): y=-590+k*26; m=v.poly([(-60,y-11),(20+o,y-12),(34+o,y-4),(34+o,y+7),(20+o,y+13),(-60,y+12)],5); v.put(m,flat(.95-(v.Y-y+14)/36,SKI,.3),K)
def scene(t):
    v=V(t); paint(v,t); c=v.c
    k=ease((t-6.6)/.35)*(1-ease((t-8.7)/.3))+ease((t-18.75)/.3)*(1-ease((t-22.2)/.25))       # the lens: what happens at the tip, at the same moment
    if k>.05:
        w=V(t); w.cx,w.cy,w.z=27,-27,1.28; w.X=(XX-135)/w.z+w.cx; w.Y=(YY-240)/w.z+w.cy; paint(w,t); A,B_=c.arr(),w.c.arr(); R=58*k; cx,cy=203,82; rr=np.hypot(XX-cx,YY-cy); m=rr<R; A[rr<R+6]=K; A[rr<R+4.5]=CRM; A[rr<R+1.5]=K; sh=np.roll(np.roll(B_,cy-240,0),cx-135,1); A[m]=sh[m]; c.a=A; c._im()
    return c
TINT=np.array([12,12,12,11,11,11,11,GLD,LG,CRM,GLD,11,12,GLD,LG,RED],np.uint8)          # what each colour looks like through petrol
def paint(v,t):
    c=v.c; sx=((v.X+20)*.6+135).clip(0,W-1).astype(int); sy=((v.Y+235)*.6+240).clip(0,H-1).astype(int); c.a=STI[sy,sx].copy(); c._im(); lv=level(t); calm=1. if t<TAQ else max(.12,1-(t-TAQ)*.9)
    car(v,0,lv,calm); u=ease((t-4.0)/.9)*(1-ease((t-22.6)/.9)); N=NV(v,0,0); jet(v,t,lv)
    if u<1: outside_(N,t)
    if u>0:
        if u<1: base=c.arr().copy(); cutaway(v,t); q=c.arr(); q=np.where(BAY<u,q,base); c.a=q; c._im()
        else: cutaway(v,t)
    if u<1: grip(v,t)
    if lv<0:                                                                               # petrol in front of the submerged tip
        X,Y=v.X,v.Y; w=lv+1.2*np.sin(X/6.3-t*9)*calm; m=(np.abs(X)<33.5)&(Y>w)&(Y<1); a=c.arr(); a[m]=TINT[a[m]]; c.a=a; c._im(); c.put(m&(Y<w+1.6),LG)
    tip_air(v,t); collar(v,0)
    if TAQ<=t<TAQ+.07: q=c.arr(); q[BAY<.3]=CRM; c.a=q; c._im()

# ---------------------------------------------------------------- outside: one man, one car
FILL=(150,274)
def _out():
    c=C(); n=noise(XX,YY*2.2,40,5); a=flat(.05+YY/330+(n-.5)*.2,[1,2,2,6,7,8],.5); r=np.hypot(XX-58,YY-196); a[r<30]=LG; a[(r>=30)&(r<40)&(BAY<.45)]=LG; c.a=a; c._im(); d=c.d; q=random.Random(5); x=-6
    while x<276: w=q.randrange(18,38); h=q.randrange(20,86); d.rectangle((x,290-h,x+w,480),fill=2); [d.rectangle((x+4+i*8,298-h+j*11,x+6+i*8,302-h+j*11),fill=10) for i in range(w//9) for j in range(h//13) if q.random()<.35]; x+=w+q.randrange(-2,7)
    d.rectangle((0,322,270,480),fill=4); c.put((YY>322)&(noise(XX*.6,YY*3,22,8)>.55),1); c.put((np.abs(YY-322)<1.5),K); d=c.d; d.polygon([(0,404),(270,396),(270,410),(0,420)],fill=GLD); d.polygon([(0,352),(270,352),(270,366),(0,366)],fill=1) if False else None
    d.rectangle((16,40,30,330),fill=K); d.rectangle((18,40,28,330),fill=13); d.rectangle((25,40,28,330),fill=3)
    d.polygon([(0,0),(270,0),(270,54),(0,34)],fill=K); d.polygon([(0,0),(270,0),(270,46),(0,28)],fill=3); d.polygon([(0,18),(270,36),(270,47),(0,28)],fill=5); d.line((0,28,270,46),fill=CRM,width=2)
    for k in range(4): X=14+k*66; Y=9+k*4.4; d.polygon([(X,Y),(X+40,Y+2.6),(X+36,Y+8),(X+5,Y+6)],fill=CRM,outline=K)
    d.rectangle((222,326,290,336),fill=K); d.rectangle((224,328,290,336),fill=13); d.rounded_rectangle((232,150,300,330),8,fill=K); d.rounded_rectangle((235,153,300,330),6,fill=5); d.rectangle((235,250,300,328),fill=4); d.rectangle((235,160,239,326),fill=13); d.rounded_rectangle((244,166,300,206),4,fill=K); d.rectangle((247,169,300,203),fill=1); [d.rectangle((250,174+k*9,262+k*5,178+k*9),fill=LG) for k in range(3)]; d.rectangle((232,222,300,229),fill=CRM)
    return c.arr()
OUTB=_out()
class E_(V):
    def __init__(s,t,cx=135,cy=240,z=1.): s.t=t; s.cx,s.cy,s.z=cx,cy,z; s.c=C(); s.X=(XX-135)/z+cx; s.Y=(YY-240)/z+cy; s.g=int(t*8+1e-6)
class Held(V):
    """Nozzle frame: handle at the hand h, turned by a, scale k."""
    def __init__(s,v,h,a,k): s.__dict__.update(v.__dict__); s.h=h; s.k=k; s.ca,s.sa=math.cos(a),math.sin(a); s.vz=v.z; s.z=v.z*k; x,y=(v.X-h[0])/k,(v.Y-h[1])/k; s.X=x*s.ca+y*s.sa-38; s.Y=-x*s.sa+y*s.ca-547
    def p(s,x,y): u,w=(x+38)*s.k,(y+547)*s.k; return ((u*s.ca-w*s.sa+s.h[0]-s.cx)*s.vz+135,(u*s.sa+w*s.ca+s.h[1]-s.cy)*s.vz+240)
NK=.168
# hand x, hand y, nozzle angle, clip (how much of the spout is inside the car)
REST=(186,222,2.75,0); INS=(203,222,.93,120)
def hold(t):
    k=2*math.pi
    return track(t,[(0,*REST),(.47,186,214,2.75-k,0),(.72,212,212,.93-k,0),(.9375,INS[0],INS[1],.93-k,INS[3]),(23.25,INS[0],INS[1],.93-k,INS[3]),(23.5,216,210,.93-k,0),(24.0,186,222,2.75-k,0),(26.4,186,222,2.75-k,0),(26.9,186,212,2.75,0),(27.1,186,222,2.75,0),(29,*REST)])
def auto_car(v,t,b):
    c=v.c; O=lambda l:[(x,y+b*(1 if y<322 else 0)) for x,y in l]; X,Y=v.X,v.Y-b
    sh=(((X-88)/100)**2+((v.Y-358)/9)**2)<1; c.put(sh&(BAY<.75),K)
    m=v.poly(O([(-8,334),(-10,296),(0,278),(36,266),(60,228),(76,214),(134,214),(156,230),(168,264),(176,290),(176,332)]),4); v.put(m,flat(.86-(Y-214)/190+(noise(X+300,Y+300,40,4)-.5)*.18,[1,4,5,5,13],.35),K)
    c.put(m&(np.abs(Y-279)<1.1)&(X<168),13); c.put(m&(Y>322),4); c.put(m&(np.abs(Y-321)<1),K)
    for l in ([(48,264),(68,232),(80,223),(101,223),(101,264)],[(108,223),(133,223),(148,236),(155,264),(108,264)]): q=v.poly(O(l),0); v.put(q,flat(.85-(Y-222)/60+.15*np.sin((X+Y)/7),[1,4,3,13],.3),K)
    for x0 in (104.5,): c.put(m&(np.abs(X-x0)<.7)&(Y>264)&(Y<320),K); 
    c.put((np.abs(X-52)<.7)&(Y>268)&(Y<320)&m,K); q=v.rect(90,284+b,100,287+b); c.put(q,CRM); c.put(edge(q),K)
    # a passenger who cares
    wg=math.sin(t*math.pi*128/30)*1.2; dx,dy=128+wg,250+b+abs(wg); w=v.poly(O([(108,223),(133,223),(148,236),(155,264),(108,264)]),0)
    def dg(l,cc,k=5): q=v.poly([(dx+a,dy+e) for a,e in l],k)&w; c.put(q,cc); c.put(edge(q)&w,K)
    dg([(-9,-12),(9,-12),(11,2),(7,10),(-7,10),(-11,2)],11); dg([(-9,-11),(-15,-7),(-15,5),(-10,3)],12); dg([(9,-11),(15,-7),(15,5),(10,3)],12); dg([(-5,0),(5,0),(6,8),(0,11),(-6,8)],8); d=c.d
    for s in (-1,1): v.dot(dx+s*4.4,dy-4.5,1.9,K,None); v.dot(dx+s*4.4-.5,dy-5.1,.7,CRM,None)
    v.dot(dx,dy+1.5,2.1,K,None); (t>23.9 or t<.9 or int(t*4)%4==0) and c.put(v.poly([(dx-2.5,dy+6),(dx+2.5,dy+6),(dx+1.5,dy+12.5),(dx-1.5,dy+12.5)],4)&w,RED)
    q=((X-2)/8)**2+((Y-288)/8)**2<1; c.put(q,LG); c.put(edge(q),K); q=v.rect(168,272+b,176,292+b); c.put(q,RED); c.put(edge(q),K); q=v.rect(-12,312+b,20,320+b)|v.rect(150,312+b,180,320+b); c.put(q,13); c.put(edge(q),K)
    for x in (38,134): 
        for r,cc in ((24,K),(21,12),(12.5,K),(11.5,13),(4,3)): v.dot(x,334,r,cc,None)
        for k in range(5): a=k*1.257+.3; v.dot(x+7.4*math.cos(a),334+7.4*math.sin(a),1.8,4,None)
    fx,fy=FILL; v.dot(fx,fy+b,9.2,K,None); v.dot(fx,fy+b,7.8,13,None); v.dot(fx,fy+b,5.6,K,None); q=v.poly([(fx-9,fy-8+b),(fx-14,fy-11+b),(fx-14,fy+10+b),(fx-9,fy+8+b)],0); v.put(q,13,K)
def hero(v,t,front=False):
    z=v.z; c=v.c; g=v.g; bt=abs(math.sin(t*math.pi*128/60)); idle=.95<t<4 or 22<t<23.2; cam_=24.0<t<27.9 ; by=2.2*bt; x0,y0=222,352; S=lambda x,y:v.p(x0+x,y0+y); hxy=hold(t); h=v.p(hxy[0],hxy[1]); nav=[1,4,4,3]
    if not front:
        c.put((((v.X-x0)/34)**2+((v.Y-356)/6)**2<1)&(BAY<.7),K)
        for s in (-1,1):
            tap=4*max(0,math.sin(t*math.pi*128/60))*(s<0)*idle; l=[S(s*10,-78+by),S(s*13,-42),S(s*13,-8)]; limb(c,l,10.5*z,nav); m=mask_poly(smooth([S(s*13-9,-10),S(s*13+8,-10),S(s*13+9,2),S(s*13-17,2-tap),S(s*13-15,-5-tap)],4)); shape(c,m,.6+0*XX,[K,12,11])
        m=mask_poly(smooth([S(-27,-136+by),S(27,-136+by),S(31,-104+by),S(26,-66+by),S(-26,-66+by),S(-31,-104+by)],5)); shape(c,m,.85-(v.X-x0+30)/90+(noise(v.X+400,v.Y+900,14,4)-.5)*.25,nav); m=mask_poly([S(-10,-138+by),S(10,-138+by),S(6,-122+by),S(0,-116+by),S(-6,-122+by)]); c.put(m,CRM); c.put(edge(m),K); q=mask_poly([S(-26,-76+by),S(26,-76+by),S(26,-70+by),S(-26,-70+by)]); c.put(q,11)
        th=ease((t-24.3)/.14)*(1-ease((t-26.1)/.3)); a=S(25,-128+by); lo=S(30,-78+by); hi=S(26,-122+by); hh=(lo[0]+(hi[0]-lo[0])*th+4*z*th,lo[1]+(hi[1]-lo[1])*th); el=S(44,-100+by); limb(c,[a,el,hh],8.5*z,nav)
        x,y=hh
        if th<.5: shape(c,ell(x,y,8*z,8*z),.7+0*XX,SK)
        fx=S(-2,-178+by*1.3); look=(0,0) if cam_ else (-5,4) if int(t*1.07)%4!=3 else (0,-3); blink=(3.0<t<3.1) or 25.3<t<25.42; mo="smile" if cam_ else "o" if idle and int(t*128/60)%2==0 and t<4 else "none"; startled=22.4<t<23.1
        face(c,*fx,.72*z,1,"wide" if startled else "bliss" if blink else "norm",mo if not startled else "o",look,0); z_=.72*z; Q=lambda l:[(fx[0]+x*z_,fx[1]+y*z_) for x,y in l]
        m=mask_poly(smooth(Q([(-50,-28),(-48,-60),(-16,-80),(24,-78),(50,-56),(52,-28),(0,-38)]),5)); shape(c,m,.85-(XX-fx[0]+50*z_)/(190*z_),[4,5,5,13]); m=mask_poly(smooth(Q([(46,-32),(0,-42),(-50,-32),(-62,-20),(0,-28),(54,-20)]),5)); shape(c,m,.6+0*XX,[K,4,4])
        if th>.5:
            r=z*.86*(1+.28*math.exp(-max(0,t-24.42)*9)*math.cos((t-24.42)*30)); m=mline([(x+1,y-4*r),(x+2*r,y-21*r)],5.6*r); shape(c,m,.9-(XX-x+6)/30,SK); m=mask_poly(smooth([(x-13*r,y-9*r),(x+12*r,y-10*r),(x+14*r,y+2),(x+12*r,y+13*r),(x-12*r,y+13*r)],5)); shape(c,m,.9-(XX-x+14)/70-(YY-y)/90,SK); [c.d.line((x-11*r,y+e*r,x+2*r,y+(e-1)*r),fill=6,width=max(1,round(1.3*z))) for e in (-2,4,9)]
            if t<25.2:
                for j in range(7): a_=-2.9+j*.45; r0=(26+(t-24.4)*26)*z; L=9*z*(1-(t-24.4)/.8); c.d.line((x+r0*math.cos(a_),y-8+r0*math.sin(a_),x+(r0+L)*math.cos(a_),y-8+(r0+L)*math.sin(a_)),fill=LG,width=max(2,round(2*z)))
        return
    a=S(-24,-128+by); el=((a[0]+h[0])/2+2*z,max(a[1],h[1])+14*z); limb(c,[a,el,h],8.5*z,nav); m=ell(h[0],h[1],9.5*z,9*z); shape(c,m,.75+0*XX,SK); ca,sa=math.cos(hxy[2]),math.sin(hxy[2])
    for q in (-5,0,5): X,Y=h[0]+(-sa*q)*z,h[1]+(ca*q)*z; c.d.line((X-ca*3*z,Y-sa*3*z,X+ca*8*z,Y+sa*8*z),fill=6,width=max(1,round(1.3*z)))
def outdoor(t,cam=(135,240,1.)):
    v=E_(t,*cam); c=v.c; c.a=OUTB[v.Y.clip(0,H-1).astype(int),v.X.clip(0,W-1).astype(int)].copy(); c._im(); flow=.95<t<4; b=1.3*max(0,math.sin(t*math.pi*128/60*1))*(1 if flow or t>23.9 or t<.9 else 0)
    if .9375<=t<1.2: b+=3*math.exp(-(t-.9375)*14)*math.cos((t-.9375)*45)
    auto_car(v,t,b); hero(v,t); hx,hy,a,cl=hold(t); N=Held(v,(hx,hy),a,NK); e=((N.p(-38,-606)[0]-135)/v.z+v.cx,(N.p(-38,-606)[1]-240)/v.z+v.cy); g=(236,238)
    l=[(e[0]*(1-u)**3+3*(e[0]+12*math.sin(a)*1.2)*(1-u)**2*u+3*(232)*(1-u)*u*u+g[0]*u**3, e[1]*(1-u)**3+3*(e[1]-12*math.cos(a)+30)*(1-u)**2*u+3*(330)*(1-u)*u*u+g[1]*u**3) for u in np.linspace(0,1,22)]; v.line(l,5,12); v.line([(x-1,y) for x,y in l],1,6,None)
    if flow: u=(t*2.13)%1; i=int((1-u)*20); v.dot(*l[i],4.0,6)                            # a gulp of petrol travels along the hose
    bk=c.arr().copy(); outside_(N,t if t<5 else 25,False); q=c.arr(); m=(N.Y>-cl)&(cl>0); q[m]=bk[m]; c.a=q; c._im(); hero(v,t,True); return c
def warp(im,zz,rot,at):
    """Extra zoom and spin on the finished pixels, for the crash into the car."""
    ca,sa=math.cos(rot)/zz,math.sin(rot)/zz; return im.transform((W,H),Image.AFFINE,(ca,sa,at[0]-135*ca-240*sa,-sa,ca,at[1]+135*sa-240*ca),Image.NEAREST)
def draw(i,t):
    if IN0<=t<IN1: c=scene(IT(t)); pal=PALI
    else:
        pal=PALN; cam=(135,240,1.); w=None
        if BAR<=t<IN0: cam=(176,246,2.05+.12*(t-BAR))
        if t>=13*BAR and t<14*BAR: cam=(206,222,1.62)
        if t>=IN1: u=ease((t-IN1)/.4); cam=(150+(135-150)*u,274+(240-274)*u,1.) if u<1 else cam
        c=outdoor(t,cam)
        if IN0-.42<t<IN0: u=((t-IN0+.42)/.42)**2; x,y=((FILL[0]+4-cam[0])*cam[2]+135,(FILL[1]-cam[1])*cam[2]+240); w=(1+11*u,-.93*min(1,u*1.3),(135+(x-135)*min(1,u*3),240+(y-240)*min(1,u*3)))
        if IN1<=t<IN1+.4: u=(1-ease((t-IN1)/.4)); w=(1+9*u*u,-.93*u,(135,240))
        if w: im=Image.fromarray(np.array(c.im)); c.im=warp(im,*w)
    im=Image.fromarray(np.array(c.im)); im.putpalette(pal); return im
