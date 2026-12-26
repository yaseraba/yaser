"""Chiptune (two pulses, triangle, noise) plus effects, synthesised with numpy. 60 BPM feel, 20 s.
Music and event times are written in story time and stretched by Z (= SLOW in kiss.py)."""
from synth import *
# --- harmony: two beats a chord, C major, resolves on the last bar and loops back to F ---
CH=[(53,(65,69,72,76)),(48,(64,67,72,76)),(55,(62,67,71,74)),(57,(64,69,72,76)),(53,(65,69,72,77)),(55,(65,67,71,74)),(52,(64,67,71,76)),(57,(64,69,72,76)),(55,(65,69,71,74)),(48,(64,67,72,79))]
for i,(b,c) in enumerate(CH):
    t=float(i)*Z
    for k,m in enumerate(c[:3]): d=Z*1.0; tt=T(d); add(t,pulse(hz(m-12)*(1+.004*np.sin(2*np.pi*5*tt+k)),d,.5)*np.minimum(1,tt/.25)*np.minimum(1,(d-tt)/.2),.028,(-.4,0,.4)[k])   # soft pad
    thin=i in (4,)                                      # brain shot: only arps, room for the nerve zap
    for k in range(8): note(t+k*.125*Z,c[(0,1,2,3,2,1,2,3)[k]]+(12 if k%4==3 else 0),.12*Z,.055 if i else .04,.125,-.35 if k%2 else .35,5/Z)
    if i>=1:
        for k,o in ((0,0),(.375,0),(.5,12),(.75,7)):
            if thin and k: continue
            d=(.2 if k else .33)*Z; add(t+k*Z,tri(hz(b-12+o),d)*env(d,.003,3/Z),.26)
    if i==0: add(0,tri(hz(b-12),.95*Z)*env(.95*Z,.01,1/Z),.2)
MEL=[(0,72,.25),(.25,76,.25),(.5,77,.4),(1,79,.45),(1.5,76,.25),(1.75,79,.25),(2,83,.4),(2.5,81,.25),(2.75,79,.2),(3,81,.25),(3.25,84,.2),(3.5,83,.4),
     (5,79,.2),(5.25,81,.2),(5.5,83,.4),(6,84,.25),(6.25,83,.2),(6.5,81,.45),(7,84,.4),(7.5,86,.2),(7.75,84,.2),(8,83,.2),(8.25,86,.22),(8.5,88,.5),(9,84,.25),(9.25,79,.2),(9.5,76,.45)]
for t,m,d in MEL: t*=Z; d*=Z; note(t,m,d,.105,.25,0,2.2/Z,.006); note(t+.25,m,d*.7,.03,.125,.5,4/Z)
for q in range(40):                                     # drums
    s=q*.25; t=s*Z
    if s<1.5: 
        if s in (0,1.): kick(t,.36)
        continue
    if 4<=s<5: 
        if q%2==0: hat(t)
        continue
    b=q%4; hat(t+.125*Z,.035); hat(t)
    if b==0 or (s>=7.5 and b==2): kick(t,.42)
    if b==2 and s<9.5: snare(t,.13)
for k in range(4): snare((4.75+k*.0625)*Z,.05+.02*k)        # fill into shot 5
CUTS=[1.5,3,4,5,6.5,7.5,8.5]
for t in CUTS: t*=Z; add(t-.12,noi(.12,2)*np.linspace(0,1,int(.12*SR))**2,.13); add(t,noi(.3,2)*env(.3,.001,13),.12)
# --- effects, tied to on-screen events ---
add(1.0*Z,noi(.05,4)*env(.05,.001,60),.4); sweep(1.0*Z+.005,420,1500,.07,.22)          # lips meet
for k,m in enumerate((84,88,91,96)): note(1.0*Z+.06+k*.05,m,.3,.07,.5,(-.4,.4)[k%2],8)
for k in range(5): note((1.625+k*.25)*Z,(96,100,103,98,101)[k],.07,.05,.5,(-.6,.6)[k%2],22)   # touch sparks
for c in (3.0,5.0,7.5):                                                         # tape tear, three frames
    for k in range(5): sweep(c*Z+k*.02,rng.uniform(300,2500),rng.uniform(200,3000),.02,.08)
for k in range(11): note((3.12+k*.05)*Z,72+[0,2,4,7,9,12,14,16,19,21,24][k],.09,.075,.5,(-.5,.5)[k%2],16)  # receptors light up
d=.62*Z; tt=T(d); add(4.0*Z,pulse(np.geomspace(180,1900,len(tt))*(1+.12*np.sign(np.sin(2*np.pi*32*tt))),d,.125)*np.minimum(1,tt*40)*.9,.12)   # nerve signal
for k,m in enumerate((91,96,103)): note(4.62*Z+k*.03,m,.35,.09,.5,0,7)
sweep(5.0*Z,1800,240,.3,.12); sweep(5.17*Z,200,900,.16,.17)                          # impulse, dopamine pops out
for k in range(8): m=(88,91,93,96)[k%4]; note((5.5+k*.125)*Z,m,.05,.045,.5,(-.5,.5)[k%2],20); note((5.5+k*.125)*Z+.03,m+5,.08,.045,.5,(-.5,.5)[k%2],16)
for k,m in enumerate((76,79,84,88)): note(6.9*Z+k*.05,m,.5,.07,.5,(-.3,.3)[k%2],4,.008)     # the two molecules join
for k in range(4):                                                              # heartbeats, 4 per second as drawn
    for o,g in ((0,.55),(.09,.3)): dd=.13; add((7.5+k*.25)*Z+o*1.6,np.sin(2*np.pi*ph(38+60*np.exp(-T(dd)*30),dd))*env(dd,.002,14),g)
add(8.5*Z,noi(1.6)*env(1.6,.001,3),.13)
for k in range(6): note(8.5*Z+k*.07,(72,76,79,84,88,91)[k],.4,.06,.25,(-.5,.5)[k%2],5)
sweep(9.4*Z,900,1300,.05,.1); sweep(9.4*Z+.07,1100,700,.06,.06)                         # lips part
finish(sys.argv[1])
