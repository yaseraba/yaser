"""Soundtrack of reset.py. Story time, stretched by Z=2: tension, disco, peak, stomps, power-down, muzak, noir, warm ending."""
from synth import *
CH=[(57,(64,67,72,76)),(53,(65,69,72,76)),(55,(62,67,71,74)),(53,(65,69,72,77)),(52,(64,67,71,74)),(57,(64,67,72,76)),(48,(64,67,69,74)),(52,(64,68,71,74)),(53,(65,69,72,76)),(48,(64,67,72,76))]
def chord(s): return CH[min(9,int(s))]
for i,(b,c) in enumerate(CH):
    for k,m in enumerate(c[:3]): d=Z*1.0; tt=T(d); add(i*Z,pulse(hz(m-12)*(1+.004*np.sin(2*np.pi*5*tt+k)),d,.5)*np.minimum(1,tt/.25)*np.minimum(1,(d-tt)/.2),.03,(-.4,0,.4)[k])
for q in range(80):                                     # bass, arps and drums on a 0.25 s grid
    s=q*.125; t=s*Z; b,c=chord(s); disco=1.5<=s<3.5 or 4<=s<5.5; dark=5.5<=s<6.5; mz=6.5<=s<7.5; noir=7.5<=s<8.5; end=s>=8.5
    if disco:
        add(t,tri(hz(b-12+12*(q%2)),.2)*env(.2,.003,5),.27); note(t,c[q%4]+12*(q%4==3),.2,.05,.125,(-.35,.35)[q%2],6)
        hat(t+.125,.05)
        if q%2==0: kick(t,.46)
        if q%4==2: snare(t,.13)
    elif mz or end:
        if q%4==0: add(t,tri(hz(b-12),.45)*env(.45,.004,3),.24)
        if q%4==2: add(t,tri(hz(b-5),.4)*env(.4,.004,3),.18)
        note(t,c[(0,2,1,3)[q%4]]+(12 if end else 0),.3,.045,.5,(-.35,.35)[q%2],7)
        if mz and q%2: hat(t,.03)
    elif noir:
        if q%2==0: add(t,tri(hz(b-12+(0,4,7,10)[q//2%4]),.4)*env(.4,.004,4),.27); hat(t,.03)
        if q%8==4: snare(t,.07)
    elif dark:
        if q%4==0: add(t,tri(hz(b-24+12),.8)*env(.8,.01,2),.2)
    elif s<1:
        if q%2==0: add(t,tri(hz(b-12),.35)*env(.35,.003,4),.26); kick(t,.34)
        note(t,c[q%4],.2,.045,.125,(-.35,.35)[q%2],6)
MEL=[(0,76,.2),(.25,79,.2),(.5,81,.2),(.75,84,.22),(1.5,84,.1),(1.625,81,.1),(1.75,77,.2),(2,79,.1),(2.125,83,.1),(2.25,86,.22),(2.5,83,.2),(2.75,79,.2),(3,81,.1),(3.125,84,.1),(3.25,86,.1),(3.375,88,.1),(3.5,89,.45),
     (4,71,.2),(4.25,67,.2),(4.5,71,.2),(4.75,74,.2),(5,76,.12),(5.125,79,.12),(5.25,81,.2),(6.5,76,.12),(6.625,79,.12),(6.75,81,.2),(7,80,.12),(7.125,83,.12),(7.25,80,.2),
     (7.5,76,.12),(7.625,75,.12),(7.75,76,.2),(8,77,.12),(8.125,76,.12),(8.25,72,.2),(8.5,81,.3),(8.875,77,.12),(9,79,.3),(9.375,76,.12),(9.5,72,.5)]
for t,m,d in MEL: soft=t>=6.5; t*=Z; d*=Z; note(t,m,d,.085 if soft else .1,.5 if soft else .25,0,1.6,.007); note(t+.25,m,d*.7,.028,.125,.5,2.4)
if sys.argv[2:]==["sfx"]: L[:]=0; R[:]=0   # effects only, for montage.py
for t in [1.5,3,4,5,6.5,7.5,8.5]: t*=Z; add(t-.12,noi(.12,2)*np.linspace(0,1,int(.12*SR))**2,.1); add(t,noi(.3,2)*env(.3,.001,13),.1)
for c in (1.5,4.0,7.5):
    for k in range(5): sweep(c*Z+k*.02,rng.uniform(300,2500),rng.uniform(200,3000),.02,.08)
def down(s,g,d): tt=T(d); add(s*Z,pulse(620*np.exp(-3.4*tt/d)*(1+.03*np.sin(2*np.pi*9*tt)),d,.4)*np.minimum(1,(d-tt)/.1),g)
sweep(.5*Z,180,1250,.13,.2); add(.5*Z,noi(.05,3)*env(.05,.001,50),.25); kick(.5*Z,.3)   # shot 1: the heart pops out ...
for k in range(6): note(.5*Z+.08+k*.05,(84,88,91,96,93,100)[k],.3,.065,.5,(-.5,.5)[k%2],8)
for k in range(2): d=.5; tt=T(d); add((1.14+k*.2)*Z-.1,noi(d,9)*np.sin(np.pi*tt/d)**2*(.6+.4*np.sin(2*np.pi*(26-8*k)*tt)),.05)  # ... then gentle snoring
add(1.0*Z,noi(.03,3)*env(.03,.001,80),.4); down(1.0,.15,.8)                     # shot 1: click, power-down, heart cracks
for k in range(3): add(1.02*Z+k*.05,noi(.05,5)*env(.05,.001,50),.14)
for i in range(8): sweep((1.5+i*.09+.1)*Z,260+i*30,620+i*60,.09,.09,.5,10)       # shot 2: dopamine hops in
d=1.0; tt=T(d); add(3.0*Z,pulse(np.geomspace(110,1500,len(tt)),d,.25)*(tt/d)**1.5*.9,.15); add(3.0*Z,noi(d,1)*(tt/d)**3,.12)     # shot 3: riser ...
kick(3.5*Z,.65); add(3.5*Z,noi(.95,3)*env(.95,.001,4.5),.27)                     # ... and burst
for k in range(12): note(3.52*Z+k*.05,(84,88,91,96,100,103)[k%6],.25,.06,.5,(-.6,.6)[k%2],9)
for k in range(3): kick((4.0+k*.25)*Z,.55); add((4.0+k*.25)*Z,noi(.12,7)*env(.12,.001,26),.2)                                    # shot 4: footsteps
for k,m in enumerate((52,51,48)): note((4.62+k*.06)*Z,m,.4,.12,.5,0,4)
add(5.5*Z,noi(.06,4)*env(.06,.001,45),.45); kick(5.5*Z,.6); down(5.5,.2,1.3)       # shot 5: the lever, everything spins down
add(5.6*Z,noi(.12,1)*env(.12,.001,16),.09)
d=.6; tt=T(d); add(6.5*Z,noi(d,5)*(.35+.65*(np.sin(2*np.pi*21*tt)>0))*.8,.14); kick(6.8*Z,.55); add(6.8*Z,noi(.2,6)*env(.2,.001,16),.24)   # shot 6: shutter
for k in range(8): add((6.9+k*.075)*Z,noi(.012,2)*env(.012,.001,200,.003),.13,(-.4,.4)[k%2])
for s,m in ((7.75,76),(8.0,83)): note(s*Z,m,.3,.12,.5,0,8); note(s*Z+.07,m+1,.3,.08,.5,0,8)                                     # shot 7: question marks
for k in range(8): note((8.55+k*.14)*Z,72+(0,2,4,7,9,12,14,16,19)[k],.1,.045,.5,(-.5,.5)[k%2],18)                                # shot 8: progress bar
for k,m in enumerate((84,88,91,96)): note(9.75*Z+k*.05,m,.4,.07,.5,(-.4,.4)[k%2],5)   # reset complete, lights back on
finish(sys.argv[1])
