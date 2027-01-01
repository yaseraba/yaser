"""How a fuel nozzle shuts itself off. 30 s, one continuous shot, no text of any kind.
World units: spout tip at (0,0), y down; a camera (cx,cy,zoom) looks into that world, so every zoom is a true re-draw.
Physics: fuel through the venturi sucks air from the sensing hole near the tip. While air comes in, the vacuum stays weak and the
diaphragm is slack. Fuel covers the hole -> no air -> vacuum builds -> diaphragm pulls the pin -> red lever trips -> spring shuts the valve."""
from pee import *
SHOTS=[(0,30)]
#            0      1      2      3      4      5      6      7      8      9      10     11     12     13     14     15
PALN=hexp("10121f 1b2342 5a2648 62779c 323f60 2b9088 c4604c ea9a6c f8cc98 fffaf0 f6b828 b86a1c 45262c b2cadc ffe07a ee3434")
LG,RED=14,15; COVER,TRIP,TAQ=16.,20.8,21.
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
_pp=np.array(PATH,float); _ss=np.r_[0,np.cumsum(np.hypot(*np.diff(_pp,axis=0).T))]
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
STA=_station()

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
def outside_(v,t,hold=0):
    c=v.c; op=t<TAQ or t>29.45; tr=0 if op else 1
    hs=[(-38,-596),(-34,-650),(20,-705),(150,-690),(330,-560)]; v.line(smooth_line(hs),34,12); v.line([(x-5,y) for x,y in smooth_line(hs)],7,6,None)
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
    # air bubbles on their way
    for i,e in enumerate(EM):
        if t<e: continue
        s=(tau(t)-tau(e) if e>=0 else tau(t)-e)*VB
        if s>_ss[-1]+330: continue
        if s<=_ss[-1]: x,y=along(s); w=1.5*math.sin(i*2.1+t*9)*(s>60); bub(v,x+w*(s<300),y+w*.5,4.6-.8*(i%3)*.6)
        else:                                                                             # mixed into the jet, as in the real thing
            y=-338+(s-_ss[-1])*1.35; q=.25+.5*((i*.618)%1); (y<-4) and bub(v,float(lx(y)*(1-q)+rx(y)*q),y,2.0,False)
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
def tip_air(v,t):
    """Air outside the hole being swallowed."""
    if v.z<1.5 or t>COVER: return
    d=v.c.d; lv=level(t)
    for k in range(7):
        u=(t*1.5+k/7)%1; a=-1.15+((k*.618)%1)*1.7; r=62*(1-u)+6; x,y=33+r*math.cos(a),-23+r*math.sin(a)*.8
        if y<lv-4: x2,y2=33+(r+9)*math.cos(a),-23+(r+9)*math.sin(a)*.8; d.line((*v.p(x,y),*v.p(x2,y2)),fill=13,width=2)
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
            u=(tau(t)*1.1+k/26)%1; a=(k*.618)%1; x=-9+(a-.5)*(36+90*u); y=max(lv,0)+70*math.sin(u*2.2)*(.4+.6*((k*.37)%1)); y>lv+3 and bub(v,x,y,1.3+1.5*((k*.77)%1),False)
        if lv>2:
            for k in range(n): u=(t*2.4+k/n)%1; a=(k*.618)%1*2-1; x=-9+a*(20+26*u); y=lv-abs(math.sin(k*3.1))*17*4*u*(1-u); v.dot(x,y,2.5*(1-u*.6),CRM if k%3 else LG,None)
def man(v,t,front=False):
    """The attendant. Mostly hidden behind the car."""
    if v.z>1.0: return
    k=v.z/.6; g=v.g; c=v.c; dy,na=nz(t); up=25.55<t<28.5; cam_=25.5<t<28.3; w_=t<4.5; bt=abs(math.sin(t*math.pi*2)) if w_ or t>29 else 0; hx,hy=-157,-452+(3*bt if not cam_ else 0); S=lambda x,y:v.p(hx+x,hy+y)
    N=NV(v,dy,na); grip=(N.p(-78,-400))
    if not front:
        m=mask_poly(smooth([S(-34,62),(S(34,62)),S(92,94),S(112,160),S(116,300),S(-116,300),S(-112,160),S(-92,94)],5)); shape(c,m,.8-(v.X-hx+110)/330+(noise(v.X+400,v.Y+900,30,4)-.5)*.3,[1,4,4,3]); m=mask_poly([S(-30,60),S(30,60),S(20,104),S(0,120),S(-20,104)]); c.put(m,CRM); c.put(edge(m),K); m=mask_poly([S(-18,40),S(18,40),S(20,80),S(0,92),S(-20,80)]); shape(c,m,.5+0*XX,[6,7])
        if t<24.5 or t>29.7: l=[S(-88,112),S(-92,180),S(-20,206)]; limb(c,l,15*v.z,[1,4,3]); l=[S(88,112),S(92,184),S(14,196)]; limb(c,l,15*v.z,[1,4,3]); q=S(-4,196); shape(c,ell(q[0],q[1],15*v.z,12*v.z),.7+0*XX,SK)
        lookd=(5,4) if not (1.9<t<2.9) else (4,8); eye="norm" if t<24.3 or t>28.6 else "wide" if t<24.9 else "norm"; lk=lookd if not cam_ else (0,0); mo="o" if (t<1.9 and (g//4)%3==0) else "none"; mo="smile" if cam_ else mo
        face(c,*S(0,0),1.06*v.z,g if not cam_ else 1,"bliss" if 26.9<t<27.3 else eye,mo,lk,0)
        z_=1.06*v.z; Q=lambda l:[(S(0,0)[0]+x*z_,S(0,0)[1]+y*z_) for x,y in l]; m=mask_poly(smooth(Q([(-50,-28),(-48,-60),(-16,-80),(24,-78),(50,-56),(52,-28),(0,-38)]),5)); shape(c,m,.85-(v.X-hx+50)/190,[4,5,5,13]); m=mask_poly(smooth(Q([(-46,-32),(0,-42),(50,-32),(58,-20),(0,-28),(-54,-20)]),5)); shape(c,m,.6+0*XX,[K,4,4])
        return
    if 24.35<t<29.75:                                                                      # the arm that works the nozzle
        u=ease((t-24.35)/.35)*(1-ease((t-29.4)/.35)); a=S(88,112); rest=S(14,196); h=(rest[0]+(grip[0]-rest[0])*u,rest[1]+(grip[1]-rest[1])*u); el=((a[0]+h[0])/2+6,(a[1]+h[1])/2+26*v.z); limb(c,[a,el,h],15*v.z,[1,4,3]); shape(c,ell(h[0],h[1],19*v.z,16*v.z),.75-(YY-h[1])/60,SK); [c.d.line((h[0]-2,h[1]+q,h[0]+9,h[1]+q-1),fill=6,width=1) for q in (-5,0,5)]
    if up:
        u=ease((t-25.6)/.25)*(1-ease((t-28.15)/.3)); a=S(-86,116); h0=S(-30,210); hh=S(-58,150); h=(h0[0]+(hh[0]-h0[0])*u,h0[1]+(hh[1]-h0[1])*u); h=(max(h[0],30),h[1]); limb(c,[a,((a[0]+h[0])/2-8,(a[1]+h[1])/2+38*v.z),h],15*v.z,[1,4,3])
        q=1.0+.22*math.exp(-max(0,t-25.85)*9)*math.cos((t-25.85)*30); r=q*u; x,y=h
        if r>.3:
            m=mline([(x+1,y-4*r),(x+3*r,y-25*r)],6.2*r); shape(c,m,.9-(XX-x+6)/30,SK); m=mask_poly(smooth([(x-15*r,y-9*r),(x+13*r,y-11*r),(x+16*r,y+2),(x+13*r,y+14*r),(x-14*r,y+14*r)],5)); shape(c,m,.9-(XX-x+14)/60-(YY-y)/90,SK); [c.d.line((x-13*r,y+e*r,x+2*r,y+(e-1)*r),fill=6,width=2) for e in (-2,4,10)]
            if 25.85<t<26.7:
                for j in range(6): a=-2.9+j*.5; r0=34+(t-25.85)*26; L=9*(1-(t-25.85)/.85); c.d.line((x+r0*math.cos(a),y-6+r0*math.sin(a),x+(r0+L)*math.cos(a),y-6+(r0+L)*math.sin(a)),fill=LG,width=3)
TINT=np.array([12,12,12,11,11,11,11,GLD,LG,CRM,GLD,11,12,GLD,LG,RED],np.uint8)          # what each colour looks like through petrol
def draw(i,t):
    v=V(t); c=v.c; k=.6/1.; sx=((v.X+20)*.6+135).clip(0,W-1).astype(int); sy=((v.Y+235)*.6+240).clip(0,H-1).astype(int); a=STA[sy,sx].copy(); scr=(sx>=241)&(sy>=149)&(sy<193); g=int(t*4)
    bar=scr&((sy-149)%11>3)&(sx-241<8+((sy-149)//11*13+(g if t<TAQ or t>29.4 else 84)*5)%28); a[bar]=LG if t<TAQ or t>29.4 else 5; c.a=a; c._im()
    lv=level(t); dy,na=nz(t); man(v,t)
    dx=0. if t<28.25 else -560*ease((t-28.25)/.62); nx_=None if t<28.25 else 560*(1-ease((t-28.3)/.7)); calm=1. if t<TAQ or t>29.5 else max(.12,1-(t-TAQ)*.9)
    cars=[(dx,-33 if t>=28.25 else lv)]+([(nx_,112)] if nx_ is not None else []); 
    for x,l in cars:
        if abs(x)<470: inn,sf=car(v,x,l,calm)
    u=ease((t-4.3)/.9)*(1-ease((t-22.9)/.9)); N=NV(v,dy,na); cx,cy=dx,0
    if abs(dy)<1: jet(v,t,lv)
    if u<1: outside_(N,t)
    if u>0:
        if u<1: base=c.arr().copy(); cutaway(v,t); q=c.arr(); q=np.where(BAY<u,q,base); c.a=q; c._im()
        else: cutaway(v,t)
    if lv<0 and abs(dy)<1:                                                                 # fuel in front of the submerged tip, still see-through
        X,Y=v.X,v.Y; m=(np.abs(X)<33.5)&(Y>lv+1.2*np.sin(X/6.3-t*9)*calm)&(Y<1); a=c.arr(); a[m]=TINT[a[m]]; c.a=a; c._im(); c.put(m&(Y<lv+1.6+1.2*np.sin(X/6.3-t*9)*calm),LG)
    tip_air(v,t)
    for x,l in cars: abs(x)<470 and collar(v,x)
    if 25.55<t<26.0: y=-212+(t-25.55)**2*900+6; y<-34 and v.dot(8,y,4.5,GLD)                 # the last drop falls back in
    if 26.0<t<26.5: r=(t-26)*70; [v.line([(8+s*r,-33),(8+s*(r+9),-33)],1.6,CRM,None) for s in (-1,1)]
    man(v,t,True)
    if TAQ<=t<TAQ+.07: q=c.arr(); q[BAY<.3]=CRM; c.a=q; c._im()
    im=Image.fromarray(np.array(c.im)); im.putpalette(PALN); return im
