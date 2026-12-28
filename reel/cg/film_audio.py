"""Score and effects for film.py: plucked strings, soft string pad, bells and foley, all synthesised, with a small-hall reverb."""
import numpy as np, sys, wave
SR=48000; N=SR*5; pi=np.pi; r=np.random.default_rng(2); dry=np.zeros((N+SR*3,2)); wet=np.zeros_like(dry); hz=lambda m:440*2**((m-69)/12)
def put(t,x,g=1,pan=0,rv=.3):
    i=int(t*SR); x=x[:len(dry)-i]; s=np.stack([x*np.cos((pan+1)*pi/4),x*np.sin((pan+1)*pi/4)],1)*g*1.41; dry[i:i+len(x)]+=s; wet[i:i+len(x)]+=s*rv
def T(d): return np.arange(int(d*SR))/SR
def band(x,lo,hi): F=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(np.fft.rfft(x)*(1/(1+(F/hi)**4))*((F/lo)**2/(1+(F/lo)**2)),len(x))
def pluck(m,d=1.2,br=.5,damp=.996):                         # Karplus-Strong string
    f=hz(m); p=int(SR/f-.5); b=band(r.uniform(-1,1,max(p,64)),60,1500+6000*br)[:p]; n=int(d*SR); y=np.empty(n+p); y[:p]=b
    for i in range(p,n+p,p-1):
        j=min(n+p,i+p-1); k=np.arange(i,j); y[k]=damp*.5*(y[k-p]+y[np.maximum(k-p-1,0)])
    y=y[:n]*np.minimum(1,(d-T(d))/.05); return y/np.abs(y).max()
def strings(m,d,a=.25,rel=.4):
    t=T(d); y=0
    for c in range(5):
        f=hz(m)*(1+(c-2)*.0016); v=.0035*np.sin(2*pi*(5+.23*c)*t+c); ph=2*pi*np.cumsum(f*(1+v))/SR+c*1.7; y=y+sum(np.sin(k*ph)/k**1.55 for k in range(1,9) if k*f<9000)
    return y/6*np.minimum(1,t/a)*np.minimum(1,(d-t)/rel)
def bell(m,d=1.6): t=T(d); f=hz(m); return sum(a*np.sin(2*pi*f*q*t)*np.exp(-k*t) for q,a,k in ((1,1,3.2),(2.76,.35,6),(5.4,.15,11)))*np.minimum(1,t/.002)
def whoosh(d,lo,hi): return band(r.uniform(-1,1,int(d*SR)),lo,hi)
TP=1.72
# --- tension: tip-toe pizzicato over a tremolo, cut dead by the plug
for k,(m,t) in enumerate(zip((45,57,60,45,58,61,46,59,62,65,68,71),(0,.2,.4,.6,.8,.95,1.1,1.22,1.34,1.44,1.54,1.63))): put(t,pluck(m,.45,.35,.985),.30+.015*k,(-.3,.3)[k%2],.35)
d=TP; t=T(d); put(0,(strings(57,d,.3,.02)+strings(63,d,.6,.02))*(.6+.4*np.sin(2*pi*11*t))*(.25+.75*(t/d)**2),.20,-.2,.4)
# suction: airy, gurgling, rising
d=TP; t=T(d); put(0,whoosh(d,250,1500)*(.35+.65*(t/d)**1.5)*(.8+.2*np.sin(2*pi*(9+6*t)*t))*np.minimum(1,t/.1)*np.minimum(1,(d-t)/.015),.50,.35,.15); put(0,np.sin(2*pi*np.cumsum(140+120*(t/d)**2+10*np.sin(2*pi*13*t))/SR)*np.minimum(1,t/.2)*np.minimum(1,(d-t)/.01)*(.3+.7*t/d),.10,.35,.1)
def voice(t0,d,f,g,vib=0,form=(700,1500),pan=-.25):         # small creature sounds: buzzy source through two formants
    t=T(d); fr=np.interp(t/d,np.linspace(0,1,len(f)),f)*(1+vib*np.sin(2*pi*17*t)); p=np.cumsum(fr)/SR; s=2*(p%1)-1+.15*r.uniform(-1,1,len(t)); y=band(s,form[0]*.7,form[0]*1.3)+.6*band(s,form[1]*.8,form[1]*1.2); put(t0,y*np.sin(pi*np.minimum(1,t/d*1.0))**.6,g,pan,.25)
voice(.18,.28,(430,520,470),.35,.05); voice(.88,.70,(480,720,900),.42,.08,(800,1900))
# falling capsule, then the POP
d=.5; t=T(d); put(TP-d,np.sin(2*pi*np.cumsum(np.geomspace(1500,420,len(t)))/SR)*(t/d)**1.2,.13,.3,.3)
d=.32; t=T(d); put(TP,np.sin(2*pi*np.cumsum(70+520*np.exp(-t*34))/SR)*np.exp(-t*13),.95,.3,.4); put(TP,whoosh(.09,500,6000)*np.exp(-T(.09)*60),.7,.3,.4)
d=.55; t=T(d); put(TP+.03,np.sin(2*pi*np.cumsum(190+45*np.sin(2*pi*8.4*t)*np.exp(-t*5))/SR)*np.exp(-t*7),.22,.35,.25)          # rubbery wobble
for k in range(2): put(TP+.28+k*.09,pluck(84,.12,.9,.95),.14,-.2,.3)                                                           # blink blink
d=.29; t=T(d); put(TP+.35,np.sin(2*pi*np.cumsum(np.linspace(760,300,len(t)))/SR)*np.sin(pi*t/d),.15,-.2,.3)
def thump(t0,g): d=.3; t=T(d); put(t0,np.sin(2*pi*np.cumsum(62+110*np.exp(-t*30))/SR)*np.exp(-t*14),g,-.2,.2); put(t0,whoosh(.16,150,900)*np.exp(-T(.16)*22),g*.55,-.2,.2)
thump(TP+.64,.75); voice(TP+.66,.13,(420,300),.35,0,(600,1200)); voice(2.52,.26,(430,410,640),.32,0,(650,1700))                     # "oof", then "hm?"
# --- release: harp sweep into a warm C major with bells
for k,m in enumerate((60,64,67,71,72,76,79,83,84,88)): put(2.72+k*.030,pluck(m,1.6,.7,.998),.24,-.5+k*.1,.55)
for m,g in ((36,.30),(48,.30),(55,.22),(60,.22),(64,.24),(67,.20),(72,.16)): put(2.98,strings(m,3.2,.14,1.2),g*.95,(m-56)/45,.55)
put(2.98,pluck(36,1.5,.4,.998),.5,0,.3)
for t0,m in ((2.98,79),(3.24,83),(3.50,84),(3.72,88),(3.90,86),(4.08,84),(4.36,91),(4.52,96)): put(t0,bell(m),.13,(m-86)/18,.6); put(t0,pluck(m-12,.9,.7,.997),.24,(86-m)/18,.45)
voice(2.99,.50,(620,980,880),.42,.03,(900,2100)); voice(3.73,.32,(700,1040,900),.34,.03,(900,2100)); thump(3.50,.5); thump(4.08,.38)       # "wheee!"
put(4.38,bell(103,.5),.16,.35,.5)                                                                                                    # wink
for k in range(26): put(2.9+r.uniform(0,2.0),bell(r.choice([96,98,100,103,105,108]),.35),r.uniform(.008,.025),r.uniform(-.8,.8),.7)
n=int(1.7*SR); ir=r.normal(0,1,(n,2))*np.exp(-T(1.7)*3.6)[:,None]; ir[:int(.012*SR)]=0; ir/=np.sqrt((ir**2).sum(0)); M=2**19; y=np.zeros((N,2))
for c in range(2): y[:,c]=dry[:N,c]+.55*band(np.fft.irfft(np.fft.rfft(wet[:,c],M)*np.fft.rfft(ir[:,c],M),M),150,6500)[:N]
y=np.tanh(y/np.abs(y).max()*1.3); y*=10**(-1.5/20)/np.abs(y).max(); y[-int(.22*SR):]*=np.linspace(1,0,int(.22*SR))[:,None]**1.3
with wave.open(sys.argv[1],"wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype("<i2").tobytes())
