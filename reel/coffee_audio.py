"""Soundtrack of coffee.py. Times are story time, stretched by Z=2 (20 s in total)."""
from synth import *
# drowsy A minor -> bright C major once the caffeine lands -> sneaky E7 -> collapse -> lullaby
CH=[(57,(64,67,72,76)),(48,(64,67,69,76)),(57,(64,67,72,76)),(53,(64,69,72,76)),(48,(64,67,72,79)),(53,(65,69,72,77)),(52,(64,68,71,74)),(50,(65,68,72,77)),(53,(65,69,72,76)),(48,(64,67,72,76))]
for i,(b,c) in enumerate(CH):
    t=i*Z; fast=4<=i<=6; lull=i>=9
    for k,m in enumerate(c[:3]): d=Z*1.0; tt=T(d); add(t,pulse(hz(m-12)*(1+.004*np.sin(2*np.pi*5*tt+k)),d,.5)*np.minimum(1,tt/.25)*np.minimum(1,(d-tt)/.2),.03,(-.4,0,.4)[k])
    n=16 if i in (4,5) else 8
    for k in range(n): note(t+k*Z/n,c[(0,1,2,3,2,1,2,3)[k%8]]+(12 if lull or k%4==3 else 0),.9*Z/n,.05 if fast else .032,.5 if lull else .125,-.35 if k%2 else .35,3 if lull else 5)
    pat=[(k*.125,12*(k%2)) for k in range(8)] if i in (4,5) else ([(0,0),(.5,0)] if i in (0,8,9) else [(0,0),(.375,0),(.5,12),(.75,7)])
    for k,o in pat: d=.11*Z if i in (4,5) else .3*Z; add(t+k*Z,tri(hz(b-12+o),d)*env(d,.004,2),.25)
MEL=[(0,76,.3),(.375,74,.1),(.5,72,.4),(1,79,.12),(1.125,81,.12),(1.25,84,.22),(1.5,72,.25),(1.75,76,.25),(2,79,.4),(2.5,76,.25),(2.75,72,.2),(3,69,.4),(3.5,65,.4),
     (4,72,.12),(4.125,76,.12),(4.25,79,.22),(4.5,84,.22),(4.75,79,.2),(5,81,.2),(5.25,84,.2),(5.5,81,.22),(5.75,77,.2),(6,76,.2),(6.25,80,.2),(6.5,83,.1),(6.75,80,.1),(7,77,.12),(7.25,74,.12),
     (7.5,72,.12),(7.625,71,.12),(7.75,68,.12),(7.875,65,.12),(8.5,81,.35),(8.875,77,.12),(9,79,.35),(9.375,76,.12),(9.5,72,.5)]
for t,m,d in MEL: lull=t>=8.5; t*=Z; d*=Z; note(t,m,d,.085 if lull else .1,.5 if lull else .25,0,1.4,.007); note(t+.25,m,d*.7,.028,.125,.5,2)
for q in range(80):                                     # drums, in story eighths of a beat
    s=q*.125; t=s*Z
    if s<1 or s>=8.5: continue
    if s<4:
        if q%4==0: hat(t,.04)
        if q%8==0: kick(t,.36)
        if q%8==4: snare(t,.1)
    elif s<6.5: hat(t,.05); (kick if q%4==0 else snare)(t,.44 if q%4==0 else .14) if q%2==0 else None
    elif s<7.5: hat(t,.045) if q%2==0 else hat(t+.04,.02)
for t in [1.5,3,4,5,6.5,7.5,8.5]: t*=Z; g=.05 if t==17 else .12; add(t-.12,noi(.12,2)*np.linspace(0,1,int(.12*SR))**2,g); add(t,noi(.3,2)*env(.3,.001,13),g)
for c in (1.5,4.0,7.5):                                 # tape tear
    for k in range(5): sweep(c*Z+k*.02,rng.uniform(300,2500),rng.uniform(200,3000),.02,.08)
# --- shot 1: yawn, slurp, ping
d=.9; tt=T(d); add(.1,pulse(250*np.exp(-.7*tt)*(1+.25*np.sin(np.pi*tt/d)),d,.4)*np.sin(np.pi*tt/d),.1)
d=.55; tt=T(d); add(1.35,noi(d,3)*(.5+.5*np.sin(2*np.pi*22*tt))*np.sin(np.pi*tt/d),.13)
for k,m in enumerate((84,88,91,96,100)): note(1.0*Z+k*.045,m,.5,.075,.5,(-.4,.4)[k%2],6)
for k in range(2): sweep((1.1+k*.08)*Z,150,260,.16,.14,.5,5)
# --- shot 2: every messenger lands with a plop
for i in range(16): sweep((1.5+.06+i*.075+.16)*Z,520+i*16,210+i*10,.09,.13,.5,14)
# --- shot 3: takes the seat, the sleepy signal goes out
kick(3.4*Z,.4); sweep(3.4*Z,330,165,.22,.13)
for k in range(5): sweep((3.5+k*.1)*Z,420-k*35,300-k*30,.17,.06,.5,4)
# --- shot 4: beans rush in
d=.7; tt=T(d); add(4.0*Z,noi(d,2)*np.sin(np.pi*tt/d)**2,.11)
for k in range(16): add(8+k*.125,noi(.02,2)*env(.02,.001,120,.005),.12,(-.5,.5)[k%2])
# --- shot 5: three seats taken, then the messenger bounces off
for k,s in enumerate((5.25,5.5,5.75)): kick(s*Z,.3); note(s*Z,(79,84,88)[k],.16,.13,.5,(-.4,.4,0)[k],12); note(s*Z+.05,(86,91,95)[k],.2,.08,.5,0,12)
for s in (5.87,6.37): d=.26; tt=T(d); add(s*Z,pulse(300+260*tt/d+70*np.sin(2*np.pi*17*tt),d,.5)*env(d,.002,8),.13)
# --- shot 6: the curtain opens
d=.76; tt=T(d); add(6.62*Z,noi(d,4)*np.sin(np.pi*tt/d)*(.6+.4*np.sin(2*np.pi*14*tt)),.11)
for k in range(4): sweep((6.75+k*.17)*Z,180-k*12,140-k*12,.2,.09,.5,4)
# --- shot 7: beans pop off, everything falls, crash
for k in range(3): sweep((7.6+k*.015)*Z+k*.03,400,1500,.09,.1)
sweep(7.8*Z,1700,120,.4,.13,.25,.5); kick(8.0*Z,.62); add(8.0*Z,noi(.7,6)*env(.7,.001,6),.3)
for k in range(9): kick(8.0*Z+.07+k*.055,.24-.02*k)
# --- shot 8: tiredness pops away, one by one
for i in range(8):
    s=8.5+i*.13+.55
    if s<9.95: note(s*Z,(84,88,91,96)[i%4],.12,.05,.5,(-.5,.5)[i%2],18)
finish(sys.argv[1])
