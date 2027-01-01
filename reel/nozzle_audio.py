"""Sound of nozzle.py. 128 BPM, 15 bars, so cuts and the «click» land on beats: plug-in on beat 3, inside at bar 2, hole covered at bar 8,
click on the downbeat of bar 11, outside at bar 12, thumb at bar 13. Two buses: the mechanism sits in front of the music while we are inside.
The air is one continuous «fsss» that follows the picture: when petrol covers the hole it stops, and so does the band."""
from synth import *
import synth
from voicemix import smooth,eq,bell,shelf,limit,wave_out,db
from nozzle import IT,FT,BAR,IN0,IN1,gate,TAQ as TQ,TRIP as TR,COVER as CO
CUT,PIN,COV=FT(TQ),FT(TR),FT(CO); S16=BAR/16; PLUG=BAR/2
TT=np.arange(N)/SR
def bus(fn):
    synth.L[:]=0; synth.R[:]=0; fn(); return np.stack([synth.L.copy(),synth.R.copy()])
def band(x,a,b,o=4): return eq(x,lambda F:1/np.sqrt(1+(a/np.maximum(F,1))**o)/np.sqrt(1+(F/b)**o))
auto=lambda *k:np.interp(TT,[a for a,_ in k],[b for _,b in k])
# ------------------------------------------------ music
Am,F_,G_,E7,Dm=(33,(57,60,64,67)),(29,(57,60,65,69)),(31,(59,62,67,71)),(28,(56,59,62,68)),(38,(57,62,65,69))
BARS={1:Am,2:Am,3:F_,4:Am,5:G_,6:Dm,7:E7,12:F_,13:Am,14:E7}
HOOK=[(0,76),(2,76),(3,79),(5,76),(6,74),(8,72),(10,74),(11,76),(14,69)]; H2=[(0,76),(2,76),(3,79),(5,81),(6,79),(8,76),(10,79),(11,81),(14,84)]; H3=[(0,80),(2,80),(3,83),(5,80),(6,77),(8,76),(10,77),(11,80),(12,83),(14,86)]
LEAD={1:HOOK,2:HOOK,4:H2,6:[(0,77),(3,81),(6,77),(8,74),(11,77),(14,81)],7:H3,12:[(0,81),(3,84),(6,81),(8,79),(10,81),(11,84),(14,88)],13:[(0,88),(2,88),(3,91),(5,88),(6,86),(8,84),(10,86),(11,88),(14,81)],14:H3}
BL=[(0,0,.16),(3,0,.10),(4,12,.07),(6,10,.12),(8,0,.10),(10,7,.10),(11,12,.07),(13,10,.07),(14,7,.10)]
def bass(t,m,d,g=.30):
    x=synth.T(d+.05); f=hz(m); s=sum(np.sin(2*np.pi*f*k*x)/k*np.exp(-x*(4+5*k)) for k in range(1,11)); add(t,s*np.minimum(1,x/.004)*np.minimum(1,(d+.05-x)/.03),g)
def dum(t,g=.3,p=-.25): x=synth.T(.22); add(t,np.sin(2*np.pi*ph(92+70*np.exp(-x*60),.22))*np.exp(-x*17)+.15*noi(.22,1)*np.exp(-x*300),g,p)
def tak(t,g=.13,p=.35): x=synth.T(.06); add(t,np.sin(2*np.pi*ph(620+500*np.exp(-x*150),.06))*np.exp(-x*85)+.9*noi(.06,1)*np.exp(-x*120),g,p)
def clap(t,g=.13): [add(t+o,noi(.10 if o else .014,1)*env(.10 if o else .014,.0008,38 if o>.02 else 160),g,p) for o,p in ((0.,-.2),(.011,.2),(.023,0))]
def bell_(t,g=.05,p=.5): x=synth.T(.09); add(t,(np.sign(np.sin(2*np.pi*560*x))+np.sign(np.sin(2*np.pi*835*x)))*np.exp(-x*42),g,p)
def groove(b,lv=3):
    t0=b*BAR
    for k in range(16):
        t=t0+k*S16+(.012 if k%2 else 0)
        if k in (0,4,8,12): kick(t,.60)
        if k in (4,12): clap(t,.14); snare(t,.13)
        hat(t,.055 if k%4==2 else .02)
        if k in (0,8): dum(t,.18)
        if k in (2,6,12): tak(t)
        if k in (3,7,10,13,15) and lv>1: tak(t,.05,-.35)
        if k in (0,3,6,10,12) and lv>2: bell_(t)
def music():
    for k,m in ((0,64),(2,69),(3,72),(5,76)): [note(k*S16,m+o,.10,.05,.25,p,14) for o,p in ((0,-.3),(-12,.3))]                 # four pick-up notes under the twirl
    for k in (0,2,3,5): kick(k*S16,.45)
    for k in (6,7): tak(k*S16,.10+.04*(k-6)); snare(k*S16,.10)
    t0=PLUG                                                                                                            # plugged in on beat 3: the groove drops
    for k in range(8):
        t=t0+k*S16; (k%4==0) and kick(t,.6); (k==4) and clap(t); hat(t,.05 if k%4==2 else .02); k in (2,6,7) and tak(t); k in (0,3,6) and bell_(t)
    for k,i,d in BL[:5]: bass(t0+k*S16,33+i,d)
    for b,(r,c) in BARS.items():
        t0=b*BAR; groove(b,1 if b==1 else 2 if b<4 else 3); r=r+12 if r<31 else r
        for k,i,d in BL: bass(t0+k*S16,r+i,d)
        for k in (2,6,7,10,14): [note(t0+k*S16,m,.08,.028,.25,p,17) for m,p in zip(c,(-.5,-.15,.2,.5))]
        for k,m in LEAD.get(b,[]): note(t0+k*S16,m,.16,.060,.25,.12,7,.006); note(t0+k*S16,m-12,.12,.028,.5,-.2,10); note(t0+(k+3)*S16,m,.1,.015,.125,-.6,9)
        if b in (3,5): [note(t0+k*S16,c[(k*3)%4]+12,.09,.030,.5,(-.6,.6)[k%2],15) for k in range(16) if k%4!=3]
        if b in (3,7,14): [tak(t0+(12+k*.5)*S16,.06+.014*k,(-.4,.4)[k%2]) for k in range(8)]
    for k in range(16): t=8*BAR+k*S16; tak(t,.035 if k%4 else .07,(-.5,.5)[k%2])                                                 # only a fingertip tapping
    x=synth.T(PIN-9*BAR); u=x/x[-1]; add(9*BAR,pulse(hz(33)*2**(u*1.0),len(x)/SR,.5)[:len(x)]*u**2,.05)                          # riser, cut dead by the pin
    t=9*BAR; k=0
    while t<PIN-.03: dum(t,.34,0); dum(t+.13,.18,0) if t<10*BAR else None; t+=max(.11,.47*(1-(t-9*BAR)/3.9)**.9); k+=1           # a heart that speeds up
    t=12*BAR-4*S16                                                                                                     # fill back into the groove
    for k in range(8): tak(t+k*S16/2,.06+.012*k,(-.4,.4)[k%2])
    for k in (0,2,3): dum(t+k*S16,.3); kick(t+k*S16,.4)
M=bus(music); op=auto((0,9000),(COV-1.2,9000),(COV,1500),(9*BAR,900),(12*BAR-.5,900),(12*BAR-.45,9000),(40,9000))
lo=eq(M,lambda F:1/np.sqrt(1+(F/900)**4)); w=np.clip((op-900)/8100,0,1); M=M*w+lo*1.25*(1-w); M[:,(TT>PIN-.02)&(TT<12*BAR-.49)]=0
M=eq(M,lambda F:(F**2/(F**2+34**2))/np.sqrt(1+(F/7600)**4)*bell(F,2600,-2.,.8))
# ------------------------------------------------ mechanism
def ring(t,modes,g,pan=0):
    for f,d,a in modes: x=synth.T(min(d*7,1.2)); add(t,np.sin(2*np.pi*f*x+.3)*np.exp(-x/d)*np.minimum(1,x/.0004),g*a,pan)
def sfx():
    n=band(rng.uniform(-1,1,N),300,5200); n2=band(rng.uniform(-1,1,N),90,700); fl=.6+.4*smooth(rng.uniform(-1,1,N),.03)*9
    on=((TT>PLUG+.02)&(TT<CUT)).astype(float); n1=band(rng.uniform(-1,1,N),1500,2600)
    splash=on*auto((0,.22),(IN0-.4,.3),(IN0,1),(5.3,.9),(6.2,.25),(9.2,.3),(10.1,1),(13.6,.9),(COV,.45),(16.5,.2),(17.2,.12),(CUT,.02))
    pipe_=on*auto((0,.5),(IN0,.3),(6.2,1),(9.2,1),(10.1,.5),(COV,.45),(16.5,.8),(17.2,.8),(18,.55),(CUT,.45))
    add(0,n*fl*splash,.20,-.1); add(0,n2*fl*pipe_,.55,.1); add(0,n1*pipe_*(.7+.3*np.sin(2*np.pi*11*TT)),.10)
    q=np.random.default_rng(3)
    for k in range(250):                                                                        # gurgle of the stream hitting the surface
        t=q.uniform(PLUG+.1,15.2); g=np.interp(t,[0,3.3,3.8,5.5,6.2,9.2,10.1,15.2],[.35,.35,1,1,.15,.2,1,.7]); f=q.uniform(260,900); d=q.uniform(.03,.09); x=synth.T(d); add(t,np.sin(2*np.pi*ph(f*(1+x/d*.9),d))*np.sin(np.pi*x/d),.075*g,q.uniform(-.5,.5))
    ga=np.array([gate(IT(t)) if IN0<=t<17 else 0 for t in np.arange(0,N/SR,.002)],float); ga=np.interp(TT,np.arange(len(ga))*.002,ga); ga=np.convolve(ga,np.ones(480)/480,'same')
    br=.72+.28*np.sin(2*np.pi*TT*128/60*2)                                                       # the air breathes in eighths, on the beat
    h=band(rng.uniform(-1,1,N),2600,6500)+.8*band(rng.uniform(-1,1,N),900,1500); add(0,h*ga*br*auto((0,0),(5.3,0),(6.4,.5),(9.2,.55),(10.2,1),(COV,1.15),(COV+.05,0)),.34,.3)
    x=synth.T(.42); add(COV-.01,np.sin(2*np.pi*ph(700*np.exp(-x*8)+95,.42))*np.exp(-x*8),.75); add(COV+.2,np.sin(2*np.pi*ph(180+500*x/.42,.42))*np.exp(-x*22),.25)       # «glup»: the hole goes under
    L_=PIN-16.6; x=synth.T(L_); u=x/L_; add(16.6,band(rng.uniform(-1,1,N),900,2400)[:len(x)]*(u**1.6)*(1+.3*np.sin(2*np.pi*(5+9*u)*x)),.42,.2); add(16.6,np.sin(2*np.pi*ph(420+900*u**2,L_))[:len(x)]*(u**2)*.5,.06,.2)   # vacuum builds
    for k in range(12): t=17.3+k*.27-.004*k*k; x=synth.T(.09); add(t,np.sign(np.sin(2*np.pi*ph(95+12*k+40*np.sin(x*90),.09)))*np.sin(np.pi*x/.09),.035+.004*k,.3)   # metal and membrane creak
    for k in range(7): ring(PIN-.72+k*.1,[(3300+90*k,.012,1)],.05)                                # lever trembles on the pin
    add(PIN,band(np.r_[noi(.12,1)*np.linspace(.2,1,int(.12*SR)),np.zeros(N-int(.12*SR))],1800,6000)[:int(.12*SR)],.10,.2); ring(PIN,[(2700,.02,1),(4100,.012,.6)],.05,.25)         # pin slips
    # the click
    add(CUT,noi(.012,1)*env(.012,.0002,160,.004),.95); ring(CUT,[(1180,.030,1),(1930,.024,.9),(2870,.020,.8),(4260,.012,.7),(6100,.007,.5)],.52); ring(CUT,[(620,.022,1),(185,.05,1.1),(72,.10,1.2)],.62)
    ring(CUT+.055,[(1400,.012,1),(2500,.010,.8)],.16,-.2); ring(CUT+.105,[(1500,.010,1),(2700,.008,.8)],.07,.2)
    for k,(dl,g) in enumerate(((.043,.20),(.071,.16),(.113,.12),(.167,.085),(.231,.055),(.31,.035))): add(CUT+dl,band(np.r_[noi(.05,2)*env(.05,.0005,60),np.zeros(N-int(.05*SR))],500,3200)[:int(.05*SR)],g,(-.5,.5)[k%2]); ring(CUT+dl,[(1180,.02,1),(620,.02,1)],g*.35,(-.5,.5)[k%2])
    add(CUT+.02,band(np.r_[noi(.35,2)*np.linspace(1,0,int(.35*SR))**2,np.zeros(N-int(.35*SR))],200,1500)[:int(.35*SR)],.22)                 # the column falls away
    for t,f in ((21.25,1250),(21.9,980),(23.9,900)): x=synth.T(.12); add(t,np.sin(2*np.pi*ph(f*(1+x*5),.12))*np.exp(-x*34),.24,.1); add(t+.13,np.sin(2*np.pi*ph(f*1.3*(1+x*5),.12))*np.exp(-x*40),.07,-.3)
    def whoosh(t,d,g,a_=400,b_=3200,up=True): x=synth.T(d); u=x/d; add(t,band(rng.uniform(-1,1,N),a_,b_)[:len(x)]*((u**2.5 if up else (1-u)**2)*np.minimum(1,(d-x)/.02)),g)
    whoosh(IN0-.55,.55,.55); ring(IN0,[(60,.09,1)],.5); whoosh(IN1,.45,.45,300,2600,False)                                       # crash in, pull out
    for t in (.08,.24,.40,23.55,23.70,23.85,26.45,26.60,26.75): whoosh(t,.15,.16,900,4200)                                     # the nozzle twirls
    ring(PLUG,[(700,.03,1),(1650,.02,.8),(150,.06,1.2)],.40); ring(PLUG+.06,[(2300,.012,1)],.14); ring(23.28,[(900,.03,1),(2100,.02,.7)],.22)
    for k,m in enumerate((88,93,96,100)): note(13*BAR+k*.045,m,.5,.045,.5,(-.3,.3)[k%2],5)                                         # thumb up
F=bus(sfx); F=eq(F,lambda Q:(Q**2/(Q**2+40**2))*shelf(Q,8000,-3))
rm=lambda z,a,b:np.sqrt(np.mean(z[:,int(a*SR):int(b*SR)]**2)); M*=db(-21)/rm(M,2,13); F*=db(-20)/rm(F,6.3,14.8)
duck=auto((0,1.3),(3.4,1.3),(IN0+.3,.85),(6.2,.72),(COV-.2,.72),(COV,1.1),(PIN,1.1),(IN1-.6,1.35),(40,1.35)); amb=eq(rng.standard_normal((2,N)),lambda Q:1/(1+(Q/500)**2)*(Q>60)); amb*=db(-52)/rm(amb,0,28)
y=M*duck+F+amb; g=db(-16.6)/rm(y,1,14.8); room=auto((0,1),(CUT-.004,1),(CUT-.001,0),(CUT+.25,0),(CUT+.45,1),(40,1)); q=db(6.*room); y=limit(y*g*q,db(-1.3))/q; y[:,:120]*=np.linspace(0,1,120); y[:,-240:]*=np.linspace(1,0,240)
if len(sys.argv)>2:
    r=lambda z,a,b:round(20*np.log10(rm(z*g,a,b)+1e-9),1); print("music|mechanism dB:",*[f"{n} {r(M*duck,a,b)}|{r(F,a,b)}" for n,a,b in (("outside",1.,3.3),("inside",6.3,9),("tip",10.2,14.8),("covered",15.5,16.5),("vacuum",18.5,20.3),("click",CUT,CUT+.06),("end",24.5,28))])
wave_out(sys.argv[1],y)
