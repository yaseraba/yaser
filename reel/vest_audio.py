"""Sound of vest.py, 42 s, 120 BPM. A sneaking spy groove that falls over with the man, is rewound, and comes back with the vest. In the weight
test every plate is a note; inside the vest the band is replaced by the cloth itself. Parts are written on the inner clocks of their scenes: at(offset)."""
from synth import *
import synth, math
from voicemix import smooth,eq,bell,shelf,limit,wave_out,db
from vest import BEATS,SNAP,STOP,REB,N_,PL,SNP
_add=synth.add; OFF=0.
def at(o):
    global OFF; OFF=o
def add(t,x,g=1,pan=0): _add(t+OFF,x,g,pan)
synth.add=add
TT=np.arange(N)/SR; S16=.125
def bus(fn):
    synth.L[:]=0; synth.R[:]=0; fn(); return np.stack([synth.L.copy(),synth.R.copy()])
def band(x,a,b,o=4): return eq(x,lambda F:1/np.sqrt(1+(a/np.maximum(F,1))**o)/np.sqrt(1+(F/b)**o))
auto=lambda *k:np.interp(TT,[a for a,_ in k],[b for _,b in k])
def bass(t,m,d,g=.30):
    x=synth.T(d+.05); f=hz(m); s=sum(np.sin(2*np.pi*f*k*x)/k*np.exp(-x*(4+5*k)) for k in range(1,11)); add(t,s*np.minimum(1,x/.004)*np.minimum(1,(d+.05-x)/.03),g)
def dum(t,g=.3,p=-.25): x=synth.T(.22); add(t,np.sin(2*np.pi*ph(92+70*np.exp(-x*60),.22))*np.exp(-x*17)+.15*noi(.22,1)*np.exp(-x*300),g,p)
def tak(t,g=.13,p=.35): x=synth.T(.06); add(t,np.sin(2*np.pi*ph(620+500*np.exp(-x*150),.06))*np.exp(-x*85)+.9*noi(.06,1)*np.exp(-x*120),g,p)
def clap(t,g=.13): [add(t+o,noi(.10 if o else .014,1)*env(.10 if o else .014,.0008,38 if o>.02 else 160),g,p) for o,p in ((0.,-.2),(.011,.2),(.023,0))]
def bell_(t,g=.05,p=.5): x=synth.T(.09); add(t,(np.sign(np.sin(2*np.pi*560*x))+np.sign(np.sin(2*np.pi*835*x)))*np.exp(-x*42),g,p)
def ring(t,modes,g,pan=0):
    for f,d,a in modes: x=synth.T(min(d*7,1.2)); add(t,np.sin(2*np.pi*f*x+.3)*np.exp(-x/d)*np.minimum(1,x/.0004),g*a,pan)
def nz_(d,a,b): return band(np.r_[rng.uniform(-1,1,int(d*SR)),np.zeros(N-int(d*SR))],a,b)[:int(d*SR)]
# ------------------------------------------------ music: E minor
RIFF=[(0,64),(3,67),(6,66),(8,64),(11,62),(14,59)]; RIF2=[(0,64),(3,67),(6,71),(8,70),(11,67),(14,66)]; RIF3=[(0,71),(2,71),(3,74),(6,71),(8,69),(10,67),(11,69),(14,71)]
def sneak(t0,r,riff,full=2,n=16):
    for k in range(n):
        t=t0+k*S16+(.014 if k%2 else 0)
        if k in (0,7,10): kick(t,.5)
        if k in (4,12): clap(t,.11); snare(t,.08)
        hat(t,.045 if k%4==2 else .018)
        if full>1 and k in (2,6,11,13): tak(t,.10,(-.35,.35)[k%2])
        if k in (0,8): dum(t,.18)
        if full>1 and k in (0,3,6,10,12): bell_(t,.028)
    for k,i,d in ((0,0,.16),(3,0,.1),(4,12,.08),(6,10,.12),(8,0,.1),(11,7,.1),(12,10,.1),(14,11,.1)): k<n and bass(t0+k*S16,r+i,d,.30)
    for k,m in riff: k<n and (note(t0+k*S16,m,.17,.055,.25,.1,7,.006),note(t0+k*S16,m-12,.13,.03,.5,-.25,9),note(t0+(k+3)*S16,m,.1,.014,.125,-.6,9))
def held(t0,n):                                                                                                               # held breath
    for k in range(n): bass(t0+k*S16,28 if k%4 else 40,.09,.16); tak(t0+k*S16,.05 if k%2 else .09,(-.4,.4)[k%2])
    for m,p in ((64,-.3),(65,.3)): x=synth.T(n*S16); add(t0,pulse(hz(m)*(1+.004*np.sin(40*x)),n*S16,.5)*np.minimum(1,x/.1),.018,p)
def music():
    at(0); held(0,16); sneak(2.5,40,RIF2,1,16)
    for k in range(4): tak(4.5+k*S16,.06+.02*k,(-.4,.4)[k%2])
    for k,(m,d) in enumerate(((67,.3),(66,.3),(65,.3),(64,.75))): t=5.15+k*.32; x=synth.T(d); add(t,pulse(hz(m-12)*(1-.05*x/d+.012*np.sin(2*np.pi*6*x)),d,.35)*np.minimum(1,x/.02)*np.minimum(1,(d-x)/.05),.085,-.1); bass(t,m-36,d*.7,.2)     # the band falls over too
    for k,m in enumerate((64,67,71,76)): note(8.25+k*S16,m,.1,.05,.25,-.3+.2*k,10); snare(8.25+k*S16,.05+.03*k)
    for m,p in zip((64,68,71,76),(-.4,-.1,.2,.4)): note(8.75,m,.5,.045,.5,p,4)
    kick(8.75,.6); bass(8.75,40,.3,.35)
    at(1)
    for k in range(16):                                                                                                       # bullet and man: tremolo climbs
        t=9+k*S16/2; t=8+k*S16; note(t,64+k//4+(k%2)*6,.10,.030+.0016*k,.25,(-.5,.5)[k%2],13); bass(t,28+k//4+(12 if k%4==0 else 0),.09,.22); (k%2==0) and kick(t,.3+.02*k); k>11 and tak(t,.1)
    SC=[52,55,57,59,62,64,67,69,71,74,76,79,81,83,86,88,91,93]
    for i in range(N_): note(11.6+i*S16,SC[i],.26,.17,.25,-.5+i/17,8); note(11.6+i*S16,SC[i]-12,.2,.085,.5,-.5+i/17,8)        # one note for every sheet
    at(0)                                                                                                                      # weights: a plate, a note
    for k in range(20): t=16+k*S16; hat(t,.05 if k%4==2 else .02); (k%4==0) and kick(t,.5); (k%8==4) and clap(t,.10); k in (2,6,11,13,18) and tak(t,.09)
    for k,p in enumerate(PL): m=(64,67,69,71,74,76,79,83)[k]; note(p+.14,m,.3,.085,.25,.3,6); note(p+.14,m-12,.3,.04,.5,.3,6); bass(p+.14,(40,40,43,43,45,45,47,47)[k],.2,.28)
    for b,(t0,c) in enumerate(((19.,(52,59,64,67)),(20.,(55,59,62,67)),(21.,(57,60,64,69)))):                                     # inside the yarn: glassy arpeggio
        for k in range(8 if b<2 else 4): note(t0+k*S16,c[(k*3)%4]+24,.3,.032,.5,(-.5,.5)[k%2],7); k%4==0 and bass(t0+k*S16,c[0]-12,.3,.22)
        for m,p in zip(c,(-.5,-.15,.15,.5)): x=synth.T(1.0 if b<2 else .5); add(t0,pulse(hz(m),len(x)/SR,.5)[:len(x)]*np.minimum(1,x/.15)*np.minimum(1,(x[-1]-x)/.05),.016,p)
    for k in range(4): tak(21.5+k*S16,.08+.03*k,(-.4,.4)[k%2]); snare(21.5+k*S16,.05+.03*k)
    at(8)
    for h in BEATS: dum(h,.42,0); kick(h,.55)
    for k in range(32):                                                                                                       # a pedal that runs out of breath
        t=14+2*k*S16; n_=(28,28,31,28,33,28,34,33)[k%8]; (t<18 or k%2==0) and t<21 and bass(t,n_,.14,.24*(1-.45*(t-14)/8)); t<18 and hat(t+S16,.035)
    for a_,c in ((16,(52,59,64)),(18,(50,57,62)),(20,(48,55,60))):
        for m,p in zip(c,(-.4,0,.4)): x=synth.T(2.); add(a_,pulse(hz(m),2.,.5)*np.minimum(1,x/.3)*np.minimum(1,(2.-x)/.05),.016,p)
    sneak(26.0,36,[],1); sneak(28,40,RIF3,2); sneak(30,35,[(0,71),(3,69),(6,67),(8,66),(10,67),(12,71)],2); sneak(32,40,[(0,76),(3,71)],2,4)
    held(32.75,10)
M=bus(music); M[:,(TT>29.6)&(TT<32.0)]*=.0
M=eq(M,lambda F:(F**2/(F**2+34**2))/np.sqrt(1+(F/7600)**4)*bell(F,2600,-2.,.8))
# ------------------------------------------------ everything you can touch
def shot(t,g):                                                                                                               # far away: a dull crack and the valley answering
    x=nz_(.5,90,900)*np.exp(-TT[:int(.5*SR)]*16); add(t,x,g*3)
    for k,(dl,q) in enumerate(((.16,.5),(.31,.34),(.52,.22),(.80,.13),(1.15,.07))): add(t+dl,nz_(.6,70,420)*np.exp(-TT[:int(.6*SR)]*7),g*3*q,(-.6,.6)[k%2])
def whistle(t,d,f0,f1,g0,g1,p0=-.6,p1=0):
    x=synth.T(d); u=x/d; f=f0*(f1/f0)**u*(1+.006*np.sin(2*np.pi*5.5*x)); w=(np.sin(2*np.pi*ph(f,d))+.35*np.sin(2*np.pi*ph(f*1.503,d)))*.5; a=nz_(d,900,4200)*(.6+.4*np.sin(2*np.pi*7*x)); y=(w*.34+a*.9)*(g0+(g1-g0)*u**1.6)*np.minimum(1,np.minimum(x,d-x)/.03); add(t,y*.5,1,p0); add(t,y*.5,1,p1)
def rip(t,n,d,g,p=0):
    for k in range(n): u=k/n; add(t+d*u**1.2,nz_(.03,1400,7000)*np.exp(-TT[:int(.03*SR)]*130),g*(1.1-.6*u)*(1.2+rng.uniform(-.4,.4)),p)
    add(t,nz_(d+.05,900,5200)*np.linspace(1,0,int((d+.05)*SR))**1.5,g*.35,p)
def creak(t,d,f0,f1,g,p=0): x=synth.T(d); u=x/d; f=f0*(f1/f0)**u*(1+.05*np.sin(2*np.pi*13*x)); q=ph(f,d)%1; add(t,eq(np.r_[np.where(q<.16,1.,-.19)*(.5+.5*rng.uniform(0,1,len(x))),np.zeros(N-len(x))],lambda F:bell(F,1100,9,1.2)/np.sqrt(1+(F/3800)**4)*(F**2/(F**2+300**2)))[:len(x)]*np.sin(np.pi*np.minimum(1,u*1.02))**.6,g,p)
def twang(t,f,g,p): x=synth.T(.35); add(t,np.sin(2*np.pi*ph(f*(1+.5*np.exp(-x*40)),.35)+2.*np.sin(2*np.pi*ph(f*2.01,.35))*np.exp(-x*18))*np.exp(-x*13),g,p); add(t,nz_(.02,2500,9000)*np.exp(-TT[:int(.02*SR)]*220),g*3.2,p)
def splat(t,n,d,g):                                                                                                         # wet, comic, not real
    for k in range(n): u=rng.uniform(0,1); f=rng.uniform(260,620); dd=rng.uniform(.04,.08); x=synth.T(dd); add(t+d*u,(np.sin(2*np.pi*ph(f*(1-.5*x/dd),dd))+.5*nz_(dd,300,1500))*np.sin(np.pi*x/dd)**2,g*(1-.5*u),rng.uniform(-.5,.5))
def clank(t,g,k=0,pan=.3): ring(t,[(410+22*k,.10,1),(1130+60*k,.07,.7),(1940+90*k,.05,.5),(3260,.03,.3)],g*.30,pan); add(t,nz_(.05,200,2600)*np.exp(-TT[:int(.05*SR)]*80),g*.7,pan); x=synth.T(.18); add(t,np.sin(2*np.pi*ph(52+70*np.exp(-x*40),.18))*np.exp(-x*20),g*.5,pan)
def sfx():
    at(0); whistle(0,2.,1900,1450,.30,.55); rip(2.,5,.1,.4); x=synth.T(.10); add(2.,np.sin(2*np.pi*ph(190*np.exp(-x*18)+60,.10))*np.exp(-x*30),.4); add(2.1,nz_(.4,300,3000)*np.linspace(0,1,int(.4*SR))**2.5,.6)
    at(-3); whistle(5.5,.75,1100,1000,.2,.42)
    creak(6.0,.26,240,420,.10); rip(6.28,3,.07,.75); [twang(6.28+.03*k,1500+260*k,.05,(-.3,.3,0)[k]) for k in range(3)]; whistle(6.45,1.5,1000,760,.42,.16,-.2,.6)           # three thin snaps, and gone
    at(0); rip(5.,4,.08,.35,.3); x=synth.T(.2); add(5.,np.sin(2*np.pi*ph(150*np.exp(-x*14)+50,.2))*np.exp(-x*16),.8); splat(5.0,34,1.3,.20); whistle(5.05,.7,1500,800,.4,.02,.2,.8); add(5.0,nz_(1.2,500,2600)*np.exp(-synth.T(1.2)*3)*(.6+.4*np.sin(2*np.pi*9*synth.T(1.2))),.16)
    x=synth.T(.7); add(5.6,np.sin(2*np.pi*ph(620*(1-.62*x/.7),.7))*np.sin(np.pi*x/.7)**.6,.11)                                     # slide whistle down
    x=synth.T(.5); add(6.3,np.sin(2*np.pi*ph(44+80*np.exp(-x*20),.5))*np.exp(-x*9),1.25); add(6.3,nz_(.16,150,1600)*np.exp(-TT[:int(.16*SR)]*26),1.1); x=synth.T(.2); add(6.56,np.sin(2*np.pi*ph(48+40*np.exp(-x*20),.2))*np.exp(-x*18),.45)
    for k in range(3): x=synth.T(.13); add(6.72+k*.16,np.sin(2*np.pi*ph((2500+300*(k%2))*(1+.05*np.sin(2*np.pi*30*x)),.13))*np.sin(np.pi*x/.13),.06,(-.3,.3)[k%2])      # dizzy birds
    x=synth.T(1.); add(7.25,pulse(240*np.exp(x*2.4)*(1+.10*np.sign(np.sin(2*np.pi*11*x))),1.,.5)*(.5+.5*np.sign(np.sin(2*np.pi*23*x)))*np.minimum(1,(1.-x)/.05),.075); add(7.25,nz_(1.,500,5200)*(.5+.5*np.sin(2*np.pi*17*x))*(x**.5),.5)           # the film runs back
    add(8.3,nz_(.45,300,2600)*np.linspace(0,1,int(.45*SR))**2,.45); add(8.75,nz_(.10,200,2400)*np.exp(-TT[:int(.1*SR)]*40),1.1); x=synth.T(.3); add(8.75,np.sin(2*np.pi*ph(60+70*np.exp(-x*25),.3))*np.exp(-x*13),.9); ring(8.77,[(1400,.02,1),(2600,.015,.7)],.22); rip(8.9,6,.14,.16,.2)        # vest on, velcro
    shot(9.1,.45); at(1)
    whistle(8,1.97,1700,2100,.10,.60)
    x=synth.T(.5); add(10,np.sin(2*np.pi*ph(62+80*np.exp(-x*22),.5))*np.exp(-x*9),.9); add(10,nz_(.12,300,2400)*np.exp(-TT[:int(.12*SR)]*40),.9); x=synth.T(.9); add(10.03,np.sin(2*np.pi*ph(150+60*np.sin(2*np.pi*(3.2+2*x)*x)*np.exp(-x*2.5),.9))*np.exp(-x*3.6),.34)       # trampoline
    creak(10.05,.8,90,170,.16,-.2); add(11.05,nz_(.45,300,3000)*np.linspace(0,1,int(.45*SR))**2.5,.6); add(11.5,np.sin(2*np.pi*55*synth.T(.4))*np.exp(-synth.T(.4)*10),.5)
    for i in range(N_): add(11.6+i*S16,nz_(.06,1800,6500)*np.exp(-TT[:int(.06*SR)]*60),.30,-.5+i/17)                              # sheets leafing apart
    at(0); add(14.95,nz_(.55,300,3200)*np.linspace(0,1,int(.55*SR))**2.5,.55)
    for k,p in enumerate(PL):
        clank(p+.14,.85,k,.4); creak(p+.16,.22,140+14*k,190+14*k,.05,.4)
        if k<2: clank(p+.14,.85,k,-.4); creak(p+.15,.30,230+80*k,330+120*k,.12,-.4)
    rip(SNP-.10,5,.10,.5,-.4); twang(SNP,520,.35,-.4); add(SNP,nz_(.05,800,6000)*np.exp(-TT[:int(.05*SR)]*80),.9,-.4)
    for t,g in ((17.5,.8),(17.62,.4)): clank(t,g,-2,-.5)
    x=synth.T(.9); add(17.6,np.sin(2*np.pi*ph(196+1.5*np.sin(2*np.pi*6*x),.9))*np.sin(np.pi*x/.9)*.5,.09,.4)                         # the gold one only hums
    add(18.55,nz_(.45,400,4200)*np.linspace(0,1,int(.45*SR))**2,.5)
    for k in range(9): u=k/9; add(20.+u*1.0,nz_(.16,700,3600)*np.sin(np.pi*np.linspace(0,1,int(.16*SR))),.24*(1-.5*u),-.5)                # fibres slide apart
    for t in (20.,20.5,21.,21.5):
        x=synth.T(.45); add(t,sum(np.sin(2*np.pi*f*x)*np.exp(-x*(7+k*3))/(k+1) for k,f in enumerate((1318,1976,2637,3951))),.085,.45); kick(t,.45)
    at(8); [rip(14+(i*9+5)/190,2,.03,.30,-.3) for i in range(N_)]; whistle(14.95,.5,900,600,.4,.02,-.3,.7)                          # eighteen cotton sheets, one zip
    for k,h in enumerate(BEATS):                                                                                              # sheet by sheet
        g=.95-.045*k; d=.10+.012*k; add(h,nz_(d,250,1900)*np.exp(-TT[:int(d*SR)]*30),g); k<7 and rip(h+.01,3,.05,.42,(-.2,.2)[k%2])
        gap=(BEATS[k+1] if k<11 else STOP)-h; L_=min(gap*.95,1.9); x=synth.T(L_); add(h+.03,nz_(L_,1100,4200)*(x/L_*np.exp(1-x/L_*1.0))*(.55+.45*np.sin(2*np.pi*ph(np.linspace(46-2.4*k,15,len(x)),L_)))*np.minimum(1,(L_-x)/.04),.20+.022*k,(-.3,.3)[k%2])      # rubbing, slower each time
        if k>=5: creak(h+.02,min(L_,1.6),150-7*k,85-3*k,.13+.012*k,(.3,-.3)[k%2])
    for t,li,s in SNAP: twang(t,620+90*li-(t-16)*50,.20,s*.4)
    x=synth.T(1.9); u=x/1.9; add(20.1,np.sin(2*np.pi*ph(150*(1-.5*u),1.9))*u**2,.10)
    x=synth.T(.9); add(STOP,np.sin(2*np.pi*ph(40+95*np.exp(-x*20),.9))*np.exp(-x*6.5)+.4*np.sin(2*np.pi*ph(120+160*np.exp(-x*40),.9))*np.exp(-x*16),1.5); add(STOP,nz_(.2,160,2600)*np.exp(-TT[:int(.2*SR)]*26),1.5); ring(STOP,[(310,.05,1),(520,.035,.7)],.22)            # the stop
    for k in range(4): t=22.45+k*.5*.5; x=synth.T(.16); add(t if k%2==0 else t-.09,np.sin(2*np.pi*ph(58+25*np.exp(-x*40),.16))*np.exp(-x*22),.40 if k%2==0 else .26)     # a heart, still going
    creak(REB,.55,80,210,.17); x=synth.T(.5); add(REB,np.sin(2*np.pi*ph(120+90*np.sin(2*np.pi*5*x)*np.exp(-x*5),.5))*np.exp(-x*7),.28)
    T1=24.15+math.sqrt(2*(423-272)/620)
    for t,g in ((T1,.5),(T1+2*math.sqrt(60/620),.28),(T1+2*math.sqrt(60/620)+2*math.sqrt(18/620),.14)): ring(t,[(2350,.07,1),(3720,.05,.7),(5480,.03,.5),(900,.02,.8)],g*.5,-.3); add(t,nz_(.03,500,3000)*np.exp(-TT[:int(.03*SR)]*120),g*.5,-.3)
    add(26.0,nz_(.12,300,1800)*np.sin(np.pi*np.linspace(0,1,int(.12*SR))),.35)
    for a_,d,lo,hi,g,up in ((26.08,.36,900,3200,.20,1),(26.5,1.45,380,1700,.62,0)):                                              # in … and out
        x=synth.T(d); u=x/d; e=np.sin(np.pi*u**(.8 if up else .45))**1.2; y=nz_(d,lo,hi); y2=nz_(d,200,800); add(a_,(y*(1-.5*u*(1-up))+.8*y2*u*(1-up))*e,g); up or add(a_,pulse(112*(1-.22*u),d,.5)*e*.5,.035)
    for k,m in enumerate((76,83,88)): note(28.2+k*.05,m,.5,.045,.5,(-.3,.3)[k%2],5)
    add(30.95,nz_(.5,350,3000)*np.sin(np.pi*np.linspace(0,1,int(.5*SR)))**1.3,.5); rip(30.72,6,.16,.2,-.2); add(31.4,nz_(.25,800,4000)*np.linspace(1,0,int(.25*SR))**2,.2,.3)      # vest off
    shot(32.45,.5); whistle(32.75,1.25,2200,1900,.03,.30); at(0)
F=bus(sfx); F=eq(F,lambda Q:(Q**2/(Q**2+32**2))*shelf(Q,8500,-3))
rm=lambda z,a,b:np.sqrt(np.mean(z[:,int(a*SR):int(b*SR)]**2)); M*=db(-20.5)/rm(M,36,38.4); F*=db(-19)/rm(F,22,29.5)
duck=np.interp(TT,[0,2.4,2.6,4.9,5.1,12.4,12.6,14.9,15.5,21.9,22.1,29.6,34,34.4,35.6,36,50],[1,1,.8,.8,1,1,1.25,1.25,1.1,1.1,.8,.55,1,.6,.6,1.15,1.15]); amb=eq(rng.standard_normal((2,N)),lambda Q:1/(1+(Q/500)**2)*(Q>60)); amb*=db(-54)/rm(amb,0,42)
F*=np.interp(TT,[0,4.98,5,7.2,7.25,15.9,16,18.5,18.6,50],[1,1,.58,.58,1,1,.60,.60,1,1]); duck*=np.interp(TT,[0,12.4,12.6,14.9,15.2,18.9,19,21.5,21.6,40.6,40.8,50],[1.15,1,1.9,1.9,1,1,2.2,2.2,1,1,1.5,1.5])
y=M*duck+F+amb; g=db(-16)/rm(y,1,29); q=db(4.5*np.interp(TT,[0,STOP+7.996,STOP+7.999,STOP+8.3,STOP+8.6,50],[1,1,0,0,1,1])); y=limit(y*g*q,db(-1.3))/q; y=limit(y,db(-1.3)); y[:,:120]*=np.linspace(0,1,120); y[:,-240:]*=np.linspace(1,0,240)
if len(sys.argv)>2:
    r=lambda z,a,b:round(20*np.log10(rm(z*g,a,b)+1e-9),1); print("music|cloth dB:",*[f"{n} {r(M*duck,a,b)}|{r(F,a,b)}" for n,a,b in (("hook",0,1.9),("cotton",2.6,4.9),("fall",5,7.2),("rewind",7.3,8.2),("man",9,11),("sheets",12.6,14.8),("weights",16,18.5),("chains",19,21.5),("duel",22,23.5),("slow",26,29.5),("STOP",30,30.15),("breath",34.5,35.6),("thumb",36.2,38),("off",38.6,40),("end",40.8,42))])
wave_out(sys.argv[1],y)
