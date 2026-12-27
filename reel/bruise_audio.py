"""Soundtrack of bruise.py (SECS=24): 120 BPM, one chord per 4 s, kick on whole seconds, so every cut lands on a beat."""
from synth import *
CH=[(45,(57,60,64,69)),(41,(57,60,65,69)),(48,(55,60,64,67)),(43,(55,59,62,67)),(45,(57,60,64,69)),(41,(57,60,65,69))]   # Am F C G Am F
def on(t): return not 5<=t<6                             # everything ducks out for the slow-motion hit
for i,(b,c) in enumerate(CH):
    t0=i*4
    for k,m in enumerate(c[:3]): d=4.; tt=T(d); add(t0,pulse(hz(m)*(1+.003*np.sin(2*np.pi*4.5*tt+k)),d,.5)*np.minimum(1,tt/.2)*np.minimum(1,(d-tt)/.2),.026,(-.4,0,.4)[k])
    for k in range(16):
        t=t0+k*.25
        if on(t): add(t,tri(hz(b-12+(0,0,12,0,0,7,12,7)[k%8]),.21)*env(.21,.004,5),.27)
        if on(t) and t>=1: note(t,c[(0,2,3,1,2,3,1,2)[k%8]]+12,.2,.036,.125,(-.4,.4)[k%2],8)
MEL=[(0,69,.45),(.5,72,.2),(.75,71,.2),(2,76,.45),(2.5,74,.2),(2.75,72,.2),(3,69,.45),(3.5,67,.4),
 (6,72,.4),(6.5,69,.2),(6.75,72,.2),(7,77,.45),(7.5,76,.4),(8,79,.7),(9,76,.4),(9.5,72,.2),(9.75,76,.2),(10,74,.4),(10.5,72,.4),(11,67,.7),
 (12,74,.4),(12.5,71,.2),(12.75,74,.2),(13,79,.45),(13.5,77,.2),(13.75,74,.2),(14,71,.7),(15,74,.2),(15.25,76,.2),(15.5,79,.4),
 (16,81,.4),(16.5,79,.2),(16.75,76,.2),(17,72,.45),(17.5,76,.4),(18,74,.4),(18.5,72,.4),(19,69,.7),
 (20,72,.2),(20.25,77,.2),(20.5,81,.4),(21,79,.2),(21.25,77,.2),(21.5,76,.4),(22,77,.4),(22.5,76,.2),(22.75,74,.2),(23,72,.4),(23.5,71,.35)]
for t,m,d in MEL: note(t,m,d,.085,.25,0,2,.006); note(t+.25,m,d*.7,.022,.125,.5,3)
for q in range(96):
    t=q*.25
    if not on(t) or t<1: continue
    hat(t+.125,.03); hat(t,.045) if q%2 else None
    if q%4==0: kick(t,.42)
    if q%4==2: snare(t,.13)
for t in (2,6,9,12,15,18,20): g=.1; add(t-.12,noi(.12,2)*np.linspace(0,1,int(.12*SR))**2,g); add(t,noi(.25,2)*env(.25,.001,14),g)
for t in (4,20):                                         # tape noise on the picture's glitches
    for k in range(6 if t==4 else 3): sweep(t+k*.03,rng.uniform(300,2500),rng.uniform(200,3000),.03,.07)
for t in (.12,.62): add(t,noi(.05,5)*env(.05,.001,50),.16); kick(t,.16)                       # bare steps
kick(1,.7); add(1,noi(.3,5)*env(.3,.001,14),.28); sweep(1,520,120,.2,.13,.5,8)              # leg meets table
for k in range(3): sweep(1.32+k*.12,900-k*140,700-k*140,.09,.06,.5,6)
for k in range(2): note(1.9+.72+k*.12,96,.05,.07,.5,0,20)                                   # viewfinder
sweep(4.35,900,140,.52,.09,.25,0)                                                          # table edge falls in slow motion
kick(4.9,.8); add(4.9,noi(.8,9)*env(.8,.001,6),.3); d=.9; add(4.9,np.sin(2*np.pi*ph(np.geomspace(90,34,int(d*SR)),d))*env(d,.002,3),.45)
for k,t in enumerate((5.02,5.1,5.2,5.28)): sweep(t,1500-k*150,240,.08,.12,.5,10)            # four capillaries pop
for k in range(3): kick(5.45+k*.18,.22-.05*k)
for i in range(40): t=5.3+i*.09+rng.uniform(0,.03); f=rng.uniform(260,520); sweep(t,f,f*1.9,.05,.035,.5,12)   # blood bubbles out
for i in range(10): t=6.35+i*.11; note(t,84+(i*5)%12,.05,.05,.5,(-.4,.4)[i%2],20)            # platelets click in
for k in range(3): note(10.2+k*.09,88-k*5,.25,.055,.5,0,6)                                   # oxygen leaves
sweep(9.25,300,900,.15,.08,.5,4)                                                           # lens opens
for i in range(17): t=12.9+i*.3; sweep(t,210,120,.07,.12,.4,8); sweep(t+.08,130,240,.05,.09,.4,8)              # macrophages munch
sweep(13.3,700,1700,.3,.07,.25,3)                                                          # iron pops out of the ring
for k in range(4): note(15.6+k*.07,76+k*4,.2,.06,.5,0,7)                                     # turns yellow
d=1.4; tt=T(d); add(18.2,noi(d,3)*np.sin(np.pi*tt/d)**2,.07)                                # flushed away
for i,(t,m) in enumerate(((20,72),(20.5,74),(21,76),(21.5,79),(22,81),(22.75,84))): note(t,m+12,.3,.075,.5,0,6)    # one ping per colour
for k in range(6): note(23+k*.05,84+(0,4,7,12,16,19)[k],.4,.045,.5,(-.4,.4)[k%2],6)
finish(sys.argv[1])
