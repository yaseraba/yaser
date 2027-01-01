"""Sound of nozzle.py (SECS=30). Two buses: the mechanism (fuel, air bubbles, vacuum, the «click») sits in front of a 120 BPM funk chiptune.
The music itself tells the story: it loses its top when the air stops, holds its breath, and comes back after the click."""
from synth import *
import synth
from voicemix import smooth,eq,bell,shelf,limit,wave_out,db
from nozzle import EM,COVER,TAQ,TRIP,VB
TT=np.arange(N)/SR
def bus(fn):
    synth.L[:]=0; synth.R[:]=0; fn(); return np.stack([synth.L.copy(),synth.R.copy()])
def band(x,a,b,o=4): return eq(x,lambda F:1/np.sqrt(1+(a/np.maximum(F,1))**o)/np.sqrt(1+(F/b)**o))
auto=lambda *k:np.interp(TT,[a for a,_ in k],[b for _,b in k])
# ------------------------------------------------ music
Em7,A7,Cmaj,D_,B7=(40,(59,62,64,67)),(45,(57,61,64,67)),(36,(55,59,60,64)),(38,(57,60,62,66)),(35,(57,59,63,66))
BARS=[Em7,A7,Em7,A7,Cmaj,D_,Em7,B7,Em7,Em7,None,Em7,Cmaj,D_,Em7]                       # 15 bars of 2 s
LEAD={0:[(0,76,.3),(.75,79,.2),(1,81,.2),(1.5,79,.2),(1.75,76,.2)],1:[(0,73,.3),(.5,76,.2),(1,79,.15),(1.25,78,.15),(1.5,76,.4)],2:[(0,76,.3),(.75,79,.2),(1,83,.2),(1.5,81,.2),(1.75,79,.2)],3:[(0,81,.2),(.25,79,.2),(.5,76,.2),(1,74,.2),(1.25,76,.5)],
 4:[(0,79,.3),(.75,76,.2),(1.25,79,.2),(1.5,83,.3)],5:[(0,81,.3),(.75,78,.2),(1.25,81,.2),(1.5,86,.3)],6:[(0,83,.5),(1,79,.2),(1.25,76,.4)],7:[(0,78,.3),(.75,81,.2),(1,84,.2),(1.5,83,.3)],
 11:[(0,76,.2),(.25,79,.2),(.5,83,.3),(1,81,.15),(1.25,83,.15),(1.5,88,.4)],12:[(0,86,.2),(.25,83,.2),(.5,79,.3),(1,83,.2),(1.5,84,.3)],13:[(0,86,.3),(.5,81,.2),(.75,78,.2),(1,81,.2),(1.5,86,.3)],14:[(0,88,.4),(.75,83,.2),(1,79,.2),(1.5,78,.2),(1.75,74,.2)]}
BASS=[(0,0,.2),(.375,0,.1),(.5,12,.1),(.75,10,.12),(1,0,.15),(1.25,7,.12),(1.5,10,.1),(1.625,12,.12),(1.875,-2,.1)]
def bass(t,m,d,g=.30):
    x=synth.T(d+.05); f=hz(m); s=sum(np.sin(2*np.pi*f*k*x)/k*np.exp(-x*(4+5*k)) for k in range(1,9)); add(t,s*np.minimum(1,x/.004)*np.minimum(1,(d+.05-x)/.03),g)
def music():
    for b,ch in enumerate(BARS):
        t0=b*2.
        if ch is None: continue
        r,c=ch; low=b in (8,9); full=b in (1,2,3,5,6,7,11,12,13,14)
        if not low:
            for dt,i,d in BASS: bass(t0+dt,r+i if r+i>=31 else r+i+12,d)
            for k in range(16):                                                               # swung sixteenths
                t=t0+k*.125+(.018 if k%2 else 0)
                if k in (0,6,10): kick(t,.55)
                if k in (4,12): snare(t,.22); add(t,noi(.09,2)*env(.09,.0008,40),.10)
                if k in (7,15): snare(t,.05)
                hat(t,.05 if k%4==2 else .025)
                if k in (2,5,8,11,14) : [note(t,m,.09,.030,.25,p,15) for m,p in zip(c,(-.5,-.15,.2,.5))]
            for dt,m,d in LEAD.get(b,[]): note(t0+dt,m,d,.055,.25,.12,3.5,.007); note(t0+dt+.1875,m,d*.7,.016,.125,-.5,6)
            if full:
                for k in range(8): note(t0+k*.25+.125,c[(k*3)%4]+12,.11,.020,.5,(-.6,.6)[k%2],13)
        else:
            for k in range(16 if b==8 else 10): note(t0+k*.125,c[(0,2,1,3)[k%4]],.08,.085,.125,(-.5,.5)[k%2],16)       # only a ticking muted line
            if b==8: bass(t0,28,1.2,.3)
    for k in range(4): snare(21.94+k*.0,.0)
    x=synth.T(2.55); add(18.2,pulse(hz(40)*2**(x/2.55*.9),2.55,.5)*(x/2.55)**2*.9,.05); add(18.2,noi(2.55,1)*(x/2.55)**3,.035)               # riser, cut dead at 20.75
    for k,t in enumerate((18.25,19.0,19.65,20.2,20.5,20.7)): bass(t,26,.12,.5); bass(t+.14,26,.1,.3)                                         # heartbeat
    for k in range(6): snare(22+(-.19+k*.03),.03+.015*k)
M=bus(music); op=auto((0,9000),(15.2,9000),(16,900),(18,700),(21.9,700),(22.0,9000),(30,9000))
lo=eq(M,lambda F:1/np.sqrt(1+(F/650)**4)); w=np.clip((op-700)/8300,0,1); M=M*w+lo*1.25*(1-w); M[:,(TT>20.76)&(TT<21.99)]*=.0
M=eq(M,lambda F:(F**2/(F**2+34**2))/np.sqrt(1+(F/7200)**4)*bell(F,2600,-2.5,.8))
# ------------------------------------------------ mechanism
def ring(t,modes,g,pan=0):
    for f,d,a in modes: x=synth.T(min(d*7,1.2)); add(t,np.sin(2*np.pi*f*x+.3)*np.exp(-x/d)*np.minimum(1,x/.0004),g*a,pan)
def sfx():
    n=band(noi(30,1),300,5200); n2=band(rng.uniform(-1,1,N),90,700); fl=.6+.4*smooth(rng.uniform(-1,1,N),.03)*9
    splash=auto((0,1),(3.6,1),(5.3,.25),(9.5,.3),(11,1),(14.4,.9),(16,.45),(17.2,.25),(18.2,.16),(18.9,.08),(20.7,.07),(20.95,.02),(20.999,.02),(21.0,0),(29.44,0),(29.5,.9),(30,1))
    pipe_=auto((0,.25),(3.8,.3),(5.3,1),(9.5,1),(11,.5),(16,.45),(17.5,.8),(18.3,.8),(18.9,.55),(20.9,.5),(20.999,.45),(21.0,0),(29.44,0),(29.5,.3),(30,.25))
    add(0,n*fl*splash,.20,-.1); add(0,n2*fl*pipe_,.55,.1); add(0,band(rng.uniform(-1,1,N),1500,2600)*pipe_*(.7+.3*np.sin(2*np.pi*11*TT)),.10)
    q=np.random.default_rng(3)
    for k in range(260):                                                                        # gurgle of the stream hitting the surface
        t=q.uniform(0,16.2); g=np.interp(t,[0,3.6,5,10,11.2,16],[1,1,.15,.2,1,.7]); f=q.uniform(260,900); d=q.uniform(.03,.09); x=synth.T(d); add(t,np.sin(2*np.pi*ph(f*(1+x/d*.9),d))*np.sin(np.pi*x/d),.075*g,q.uniform(-.5,.5))
    for i,e in enumerate(EM):                                                                   # every air bubble on screen is a sound: blip into the hole, later a tick in the throat
        if e<3.8: continue
        near=np.interp(e,[3.8,5,9.5,11,16],[0,.45,.5,1,1]); f=1500+380*((i*.618)%1); x=synth.T(.045); add(e+.12,np.sin(2*np.pi*ph(f*(1+x*16),.045))*np.exp(-x*75)*np.minimum(1,x/.002),.17*near,.25)
        if 4.8<e<9: f=900+300*((i*.37)%1); add(e+.02,np.sin(2*np.pi*ph(f*(1+x*9),.045))*np.exp(-x*90),.07,-.2)
    t=COVER; x=synth.T(.3); add(t-.02,np.sin(2*np.pi*ph(700*np.exp(-x*9)+110,.3))*np.exp(-x*11),.5)                                       # «glup»: the hole goes under
    x=synth.T(3.0); u=x/3.0; su=noi(3.0,1); su=band(np.r_[su,np.zeros(N-len(su))],900,2400)[:len(x)]; add(17.8,su*(u**1.6)*(1+.3*np.sin(2*np.pi*(5+9*u)*x)),.42,.2); add(17.8,np.sin(2*np.pi*ph(420+900*u**2,3.0))*(u**2)*.5,.06,.2)   # vacuum builds
    for k in range(9): t=18.5+k*.25-.008*k*k; x=synth.T(.09); add(t,np.sign(np.sin(2*np.pi*ph(95+14*k+40*np.sin(x*90),.09)))*np.sin(np.pi*x/.09),.035+.004*k,.3)   # metal and membrane creak
    for k in range(7): ring(20.05+k*.1,[(3300+90*k,.012,1)],.05)                                  # lever trembles on the pin
    add(TRIP,band(np.r_[noi(.12,1)*np.linspace(.2,1,int(.12*SR)),np.zeros(N-int(.12*SR))],1800,6000)[:int(.12*SR)],.10,.2); ring(TRIP,[(2700,.02,1),(4100,.012,.6)],.05,.25)         # pin slips
    # the click
    add(TAQ,noi(.012,1)*env(.012,.0002,160,.004),.95); ring(TAQ,[(1180,.030,1),(1930,.024,.9),(2870,.020,.8),(4260,.012,.7),(6100,.007,.5)],.52); ring(TAQ,[(620,.022,1),(185,.05,1.1),(72,.10,1.2)],.62)
    ring(TAQ+.055,[(1400,.012,1),(2500,.010,.8)],.16,-.2); ring(TAQ+.105,[(1500,.010,1),(2700,.008,.8)],.07,.2)
    for k,(dl,g) in enumerate(((.043,.20),(.071,.16),(.113,.12),(.167,.085),(.231,.055),(.31,.035))): add(TAQ+dl,band(np.r_[noi(.05,2)*env(.05,.0005,60),np.zeros(N-int(.05*SR))],500,3200)[:int(.05*SR)],g,(-.5,.5)[k%2]); ring(TAQ+dl,[(1180,.02,1),(620,.02,1)],g*.35,(-.5,.5)[k%2])
    add(TAQ+.02,band(np.r_[noi(.35,2)*np.linspace(1,0,int(.35*SR))**2,np.zeros(N-int(.35*SR))],200,1500)[:int(.35*SR)],.22)                 # the column falls away
    for t,f in ((21.62,1250),(22.25,980),(23.0,1120),(26.0,820)): x=synth.T(.12); add(t,np.sin(2*np.pi*ph(f*(1+x*5),.12))*np.exp(-x*34),.24,.1); add(t+.13,np.sin(2*np.pi*ph(f*1.3*(1+x*5),.12))*np.exp(-x*40),.07,-.3)
    x=synth.T(.7); add(24.8,band(np.r_[noi(.7,1)*np.sin(np.pi*x/.7),np.zeros(N-len(x))],1600,4200)[:len(x)],.10); ring(24.78,[(900,.03,1),(2100,.02,.7)],.16); ring(25.45,[(1500,.09,1),(2240,.08,.7)],.07)
    for k,m in enumerate((88,92,95,100)): note(25.86+k*.045,m,.5,.045,.5,(-.3,.3)[k%2],5)                                                   # thumb up
    x=synth.T(1.15); e_=np.sin(np.pi*np.minimum(1,x/1.15))**1.5; add(28.1,(tri(62+45*np.sin(np.pi*x/1.15),1.15)*.6+band(np.r_[noi(1.15,4),np.zeros(N-len(x))],80,900)[:len(x)]*1.2)*e_,.30,-.2)        # cars change places
    ring(29.38,[(700,.03,1),(1650,.02,.8),(150,.05,1)],.26); ring(29.46,[(2300,.012,1)],.12)
F=bus(sfx); F=eq(F,lambda Q:(Q**2/(Q**2+40**2))*shelf(Q,8000,-3))
rm=lambda z,a,b:np.sqrt(np.mean(z[:,int(a*SR):int(b*SR)]**2)); M*=db(-21)/rm(M,2,14); F*=db(-19.5)/rm(F,5,15.5)
duck=auto((0,1),(3.8,1),(5,.62),(15.8,.62),(16,.8),(20.7,.9),(22,1.25),(28,1.25),(29.4,1),(30,1)); amb=eq(rng.standard_normal((2,N)),lambda Q:1/(1+(Q/500)**2)*(Q>60)); amb*=db(-52)/rm(amb,0,30)
y=M*duck+F+amb; g=db(-17.6)/rm(y,1,15); room=auto((0,1),(TAQ-.004,1),(TAQ-.001,0),(TAQ+.25,0),(TAQ+.45,1),(30,1)); q=db(6.*room); y=limit(y*g*q,db(-1.3))/q; y[:,:240]*=np.linspace(0,1,240); y[:,-240:]*=np.linspace(1,0,240)
if len(sys.argv)>2:
    r=lambda z,a,b:round(20*np.log10(rm(z*g,a,b)+1e-9),1); print("music / mechanism dB: wide",r(M*duck,0,3.5),r(F,0,3.5),"| tip",r(M*duck,11,15.5),r(F,11,15.5),"| covered",r(M*duck,16.3,17.5),r(F,16.3,17.5),"| click",r(F,TAQ,TAQ+.05),"peak",round(20*np.log10(np.abs(y[:,int(TAQ*SR):int((TAQ+.1)*SR)]).max()),1),"| before click",r(y/g,20.9,20.99),"| after",r(y/g,21.4,21.6))
wave_out(sys.argv[1],y)
