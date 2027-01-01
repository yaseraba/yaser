"""Sound of vest.py. 120 BPM, 16 bars of 2 s. A sneaking spy groove; inside the vest the band is replaced by the cloth itself: each sheet that
appears is a note, each sheet that is hit is a drum, and the gaps grow as the bullet slows. Then one heavy stop, and a breath."""
from synth import *
import synth, math
from voicemix import smooth,eq,bell,shelf,limit,wave_out,db
from vest import BEATS,SNAP,STOP,REB,N_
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
def music():
    for k in range(12): bass(k*S16,28 if k%4 else 40,.09,.16); tak(k*S16,.05 if k%2 else .09,(-.4,.4)[k%2])                       # held breath
    for m,p in ((64,-.3),(65,.3)): x=synth.T(1.5); add(0,pulse(hz(m)*(1+.004*np.sin(40*x)),1.5,.5)*np.minimum(1,x/.1),.018,p)
    sneak(2,40,RIFF,1); sneak(4,40,[(12,71),(13,70),(14,69),(15,67)],2,12)
    sneak(5.5,40,RIF2,2,16)
    for k in range(4): tak(7.5+k*S16,.08+.02*k,(-.4,.4)[k%2])
    for k in range(16):                                                                                                       # bullet and man: tremolo climbs
        t=8+k*S16; note(t,64+k//4+(k%2)*6,.10,.030+.0016*k,.25,(-.5,.5)[k%2],13); bass(t,28+k//4+(12 if k%4==0 else 0),.09,.22); (k%2==0) and kick(t,.3+.02*k); k>11 and tak(t,.1)
    SC=[52,55,57,59,62,64,67,69,71,74,76,79,81,83,86,88,91,93]
    for i in range(N_): note(11.6+i*S16,SC[i],.26,.17,.25,-.5+i/17,8); note(11.6+i*S16,SC[i]-12,.2,.085,.5,-.5+i/17,8)        # one note for every sheet
    for h in BEATS: dum(h,.42,0); kick(h,.55)
    for k in range(32):                                                                                                       # a pedal that runs out of breath
        t=14+2*k*S16+.0; n_=(28,28,31,28,33,28,34,33)[k%8]; (t<18 or k%2==0) and t<21 and bass(t,n_,.14,.24*(1-.45*(t-14)/8)); t<18 and hat(t+S16,.035)
    for b,(a_,c) in enumerate(((16,(52,59,64)),(18,(50,57,62)),(20,(48,55,60)))):
        for m,p in zip(c,(-.4,0,.4)): x=synth.T(2.); add(a_,pulse(hz(m),2.,.5)*np.minimum(1,x/.3)*np.minimum(1,(2.-x)/.05),.016,p)
    for k,m in ((0,76),(3,79),(6,83)): note(24.1+k*S16,m,.1,.0,.25)
    sneak(26.0,36,[],1); sneak(28,40,RIF3,2); sneak(30,35,[(0,71),(3,69),(4,66)],2,5)
    for k in range(10): t=30.75+k*S16; bass(t,28 if k%4 else 40,.09,.16); tak(t,.05 if k%2 else .09,(-.4,.4)[k%2])
    for m,p in ((64,-.3),(65,.3)): x=synth.T(1.0); add(31,pulse(hz(m)*(1+.004*np.sin(40*x)),1.,.5)*np.minimum(1,x/.25),.018,p)
M=bus(music); M[:,(TT>21.6)&(TT<24.0)]*=.0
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
def sfx():
    whistle(0,1.5,1500,1350,.34,.42); whistle(30.5,1.5,1900,1500,.02,.34)
    x=synth.T(.5); add(1.5,pulse(300*np.exp(x*3.4),.5,.5)*(.5+.5*np.sign(np.sin(2*np.pi*26*x)))*np.minimum(1,(.5-x)/.05),.06); add(1.5,nz_(.5,500,5000)*np.sin(np.pi*x/.5),.45)          # the film runs back
    shot(1.98,.5); whistle(2.3,1.7,2300,1500,.03,.5)
    rip(4.,7,.16,.55,-.1); x=synth.T(.10); add(4.,np.sin(2*np.pi*ph(190*np.exp(-x*18)+60,.10))*np.exp(-x*30),.35); rip(4.42,4,.08,.28,.3); whistle(4.45,.9,1500,800,.4,.02,0,.7)
    add(5.05,nz_(.45,300,3000)*np.linspace(0,1,int(.45*SR))**2.5,.6); whistle(5.5,.75,1100,1000,.2,.42)
    creak(6.0,.26,240,420,.10); rip(6.28,3,.07,.75); [twang(6.28+.03*k,1500+260*k,.05,(-.3,.3,0)[k]) for k in range(3)]; whistle(6.45,1.5,1000,760,.42,.16,-.2,.6)           # three thin snaps, and gone
    whistle(8,1.97,1700,2100,.10,.60)
    x=synth.T(.5); add(10,np.sin(2*np.pi*ph(62+80*np.exp(-x*22),.5))*np.exp(-x*9),.9); add(10,nz_(.12,300,2400)*np.exp(-TT[:int(.12*SR)]*40),.9); x=synth.T(.9); add(10.03,np.sin(2*np.pi*ph(150+60*np.sin(2*np.pi*(3.2+2*x)*x)*np.exp(-x*2.5),.9))*np.exp(-x*3.6),.34)       # trampoline
    creak(10.05,.8,90,170,.16,-.2); add(11.05,nz_(.45,300,3000)*np.linspace(0,1,int(.45*SR))**2.5,.6); add(11.5,np.sin(2*np.pi*55*synth.T(.4))*np.exp(-synth.T(.4)*10),.5)
    for i in range(N_): add(11.6+i*S16,nz_(.06,1800,6500)*np.exp(-TT[:int(.06*SR)]*60),.30,-.5+i/17)                              # sheets leafing apart
    whistle(13.2,.8,900,1000,.05,.4)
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
    shot(30.42,.34)
F=bus(sfx); F=eq(F,lambda Q:(Q**2/(Q**2+32**2))*shelf(Q,8500,-3))
rm=lambda z,a,b:np.sqrt(np.mean(z[:,int(a*SR):int(b*SR)]**2)); M*=db(-20)/rm(M,2,10); F*=db(-19)/rm(F,14,21.5)
duck=np.interp(TT,[0,5.4,5.6,7.9,8.1,11.4,11.6,13.9,14.1,21.6,26,26.4,27.6,28,40],[1,1,.8,.8,1,1,1.25,1.25,.8,.55,1,.6,.6,1.15,1.15]); amb=eq(rng.standard_normal((2,N)),lambda Q:1/(1+(Q/500)**2)*(Q>60)); amb*=db(-54)/rm(amb,0,32)
y=M*duck+F+amb; g=db(-16)/rm(y,1,21); q=db(4.5*np.interp(TT,[0,STOP-.004,STOP-.001,STOP+.3,STOP+.6,40],[1,1,0,0,1,1])); y=limit(y*g*q,db(-1.3))/q; y=limit(y,db(-1.3)); y[:,:120]*=np.linspace(0,1,120); y[:,-240:]*=np.linspace(1,0,240)
if len(sys.argv)>2:
    r=lambda z,a,b:round(20*np.log10(rm(z*g,a,b)+1e-9),1); print("music|cloth dB:",*[f"{n} {r(M*duck,a,b)}|{r(F,a,b)}" for n,a,b in (("hook",0,1.4),("shirt",2,3.9),("rip",4,4.3),("cotton",5.6,7.9),("man",8,9.9),("sheets",11.6,13.8),("fast hits",14,16),("slow hits",18,21.5),("STOP",22,22.15),("heart",22.5,23.1),("breath",26.5,27.6),("thumb",28.2,30),("end",31,32))])
wave_out(sys.argv[1],y)
