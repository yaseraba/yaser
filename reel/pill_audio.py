"""Soundtrack of pill.py (SECS=28): 120 BPM, one chord per 4 s; thin and minor at first, opens up to C major at the end."""
from synth import *
from pill import RELS,PLUG,SIM
CH=[(45,(57,60,64,69)),(41,(57,60,65,69)),(48,(55,60,64,67)),(43,(55,59,62,67)),(38,(57,62,65,69)),(43,(55,59,62,67)),(48,(55,60,64,72))]   # Am F C G Dm G C
for i,(b,c) in enumerate(CH):
    t0=i*4; end=i==6
    for k,m in enumerate(c[:3]): d=4.; tt=T(d); add(t0,pulse(hz(m)*(1+.003*np.sin(2*np.pi*4.5*tt+k)),d,.5)*np.minimum(1,tt/.25)*np.minimum(1,(d-tt)/.2),.034 if end or i==0 else .026,(-.4,0,.4)[k])
    for k in range(16):
        t=t0+k*.25; brake=15.5<=t<18
        if t>=3 and (not brake or k%4==0): add(t,tri(hz(b+(0 if b<40 else -12)+(0,0,12,0,0,7,12,7)[k%8]),.21)*env(.21,.004,5),.26)
        elif t<3 and k%4==0: add(t,tri(hz(b),.9)*env(.9,.01,2),.17)
        if not brake: note(t,c[(0,2,3,1,2,3,1,2)[k%8]]+12,.2,.034 if t>=3 else .02,.125 if not end else .25,(-.4,.4)[k%2],8)
MEL=[(0,76,.9),(1,72,.45),(1.5,71,.45),(2,69,.9),(3,72,.2),(3.25,76,.2),(3.5,81,.4),(4,77,.4),(4.5,76,.2),(4.75,72,.2),(5,69,.7),(6,72,.4),(6.5,77,.4),(7,76,.7),
 (8,79,.4),(8.5,76,.2),(8.75,74,.2),(9,72,.45),(9.5,76,.4),(10,79,.7),(11,76,.4),(11.5,72,.4),(12,74,.4),(12.5,79,.4),(13,83,.45),(13.5,79,.2),(13.75,74,.2),(14,71,.7),
 (15,74,.45),(16,69,.9),(17,65,.9),(18,69,.2),(18.25,72,.2),(18.5,74,.4),(19,77,.4),(19.5,81,.4),(20,79,.4),(20.5,74,.2),(20.75,77,.2),(21,79,.45),(21.5,83,.4),(22,86,.7),(23,83,.4),(23.5,79,.4),
 (24,84,.7),(25,79,.4),(25.5,76,.4),(26,79,.4),(26.5,81,.2),(26.75,79,.2),(27,76,.7)]
for t,m,d in MEL: soft=t<3 or 15.5<=t<18; note(t,m,d,.06 if soft else .08,.5 if soft else .25,0,2,.006); note(t+.25,m,d*.7,.02,.125,.5,3)
for q in range(112):
    t=q*.25
    if t<3 or 15.5<=t<18: continue
    hat(t+.125,.028); hat(t,.042) if q%2 else None
    if q%4==0: kick(t,.4)
    if q%4==2: snare(t,.12)
for t in (3,6,9,12,15,18,21,24): add(t-.12,noi(.12,2)*np.linspace(0,1,int(.12*SR))**2,.09); add(t,noi(.25,2)*env(.25,.001,14),.09)
for t in (6,24):
    for k in range(4): sweep(t+k*.03,rng.uniform(300,2500),rng.uniform(200,3000),.03,.06)
d=2.9; tt=T(d); add(0,noi(d,2)*np.minimum(1,tt/.1)*np.minimum(1,(d-tt)/.3),.035)                                # rain
for k in range(26): t=k*.11+rng.uniform(0,.05); add(t,noi(.01,1)*env(.01,.0005,200,.002),rng.uniform(.05,.12),rng.uniform(-.6,.6))
add(1.1,noi(.05,2)*env(.05,.001,60),.32); sweep(1.1,300,1300,.07,.13,.5,8); sweep(1.2,500,900,.9,.03,.5,1)      # tablet pops out and flies
sweep(2.27,380,130,.16,.16,.5,5); sweep(2.42,150,240,.08,.1,.5,8)                                              # gulp
sweep(3.05,700,240,.6,.05,.5,1.5); kick(3.75,.3)
for k in range(14): t=4.05+k*.07; f=rng.uniform(500,900); sweep(t,f,f*1.8,.05,.045,.5,12)                       # fizz into the blood
for k,m in enumerate((72,76,79,84,88)): note(5.05+k*.07,m,.4,.055,.5,(-.4,.4)[k%2],6)                          # reaches the brain
for t,x in RELS: g=.10 if t<15 else .07; sweep(t,260,720,.07,g,.5,10); [note(t+.05+j*.03,88+j*3,.05,.022,.5,(x-135)/60,20) for j in range(3)]     # vesicle opens
last=set()
for f,s in enumerate(SIM[2]):                                                                                # each pump stroke
    for i in s-last: sweep(6+f/8,620,190,.12,.085,.4,7)
    last=s
for t in PLUG: sweep(t-.5,300,700,.45,.04,.5,1); kick(t,.45); note(t+.01,60,.12,.13,.25,0,16); note(t+.07,55,.16,.11,.25,0,12)      # clunk: pump plugged
d=.7; tt=T(d); add(15.5,pulse(np.geomspace(1500,420,int(d*SR))*(1+.03*np.sin(2*np.pi*31*tt)),d,.5)*env(d,.01,3),.08); add(15.5,noi(d,3)*env(d,.01,5),.1)     # brakes
for k in range(5): note(16.25+k*.35,57,.09,.06,.5,(-.5,.5)[k%2],10)
sweep(18.5,220,620,.7,.07,.5,1.5); add(18.5,noi(.5,3)*env(.5,.02,6),.07)                                       # brake released
for k in range(22): note(21.3+k*.1,(72,74,79,81,84,86,91)[(k*3)%7]+(12 if k>12 else 0),.09,.032,.5,(-.5,.5)[k%2],14)       # branches sprout
for k,m in enumerate((84,88,91,96)): note(25+k*.12,m,.5,.05,.5,(-.4,.4)[k%2],5)
finish(sys.argv[1])
