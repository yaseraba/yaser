"""Soundtrack of pee.py (SECS=52.5): a tiptoe chiptune that stops dead for the jokes; every gag has its own sound."""
from synth import *
from voicemix import mix
import pee
from pee import T0,w0,D
C_,F_,G_,Am,Dm,E7=(48,(60,64,67,72)),(41,(60,65,69,72)),(43,(59,62,67,71)),(45,(60,64,69,72)),(50,(62,65,69,74)),(40,(59,62,64,68))
MUTE=[(3.95,4.95),(29.65,29.95),(34.5,35.5),(45.8,47.45),(50.0,50.75)]                # comic silences
SEC=[(0,"tip",(C_,Am,F_,G_)),(5,"tip",(Am,Dm,E7,Am)),(9.25,"sneak",(Dm,E7)),(12.5,"march",(C_,G_)),(17.25,"sneak",(Am,E7)),(20.75,"tip",(F_,G_)),(24,"tip",(C_,F_,G_,C_)),(30,"funk",(Am,)),(32,"none",()),(35.5,"tip",(F_,C_)),(38,"sneak",(Dm,E7)),(40,"tip",(C_,G_)),(43.75,"run",(Am,E7)),(45.25,"sneak",(Dm,)),(47.5,"none",()),(49.5,"tip",(C_,)),(50.75,"run",(Am,E7))]
ok=lambda t:not any(a<=t<b for a,b in MUTE)
for (t0,mo,ch),(t1,*_) in zip(SEC,SEC[1:]+[(52.4,)]):
    if mo=="none": continue
    st=.125 if mo=="run" else .25
    for k in range(int((t1-t0)/st)):
        t=t0+k*st; b,c=ch[(k//8)%len(ch)]
        if not ok(t): continue
        if mo=="run": add(t,tri(hz(b-0+(0,12)[k%2]),.11)*env(.11,.003,8),.26); note(t,c[(0,1,2,3,2,1)[k%6]]+12,.1,.032,.25,(-.4,.4)[k%2],12); (k%2==0) and hat(t,.04); (k%4==0) and kick(t,.4); (k%4==2) and snare(t,.1); continue
        if mo=="sneak":
            if k%2==0: add(t,tri(hz(b+(0,7,6,3)[(k//2)%4]),.2)*env(.2,.003,9),.28)
            note(t,c[(3,1,2,0)[k%4]]+(12 if k%2 else 0),.1,.026,.125,(-.5,.5)[k%2],16)
        else:
            if k%2==0: add(t,tri(hz(b+(0,7)[(k//2)%2]),.18)*env(.18,.003,9),.30)                  # oom
            else: [note(t,m,.09,.024,.25,p,14) for m,p in zip(c[1:],(-.4,0,.4))]                  # pah
            if mo=="march": (k%4==0) and kick(t,.4); (k%2) and snare(t,.07)
            if mo=="funk": kick(t,.35) if k%4==0 else snare(t,.12) if k%4==2 else None
        hat(t+st/2,.022)
for t,m,d in [(0,72,.2),(.25,76,.1),(.375,75,.1),(.5,76,.2),(1,79,.2),(1.25,76,.2),(1.5,72,.3),(2,69,.2),(2.25,71,.2),(2.5,72,.35),(20.75,77,.2),(21,81,.2),(21.5,79,.2),(22,83,.3),(24,79,.2),(24.25,79,.1),(24.5,76,.2),(24.75,72,.2),(40,76,.2),(40.25,79,.2),(40.5,84,.35),(41,83,.2),(41.25,79,.2),(49.5,84,.15),(49.75,79,.2)]: note(t,m,d,.045,.25,.1,3,.006)
def water(t,d,g,h=1): x=T(d); add(t,noi(d,h)*(.65+.35*np.sin(2*np.pi*7*x+np.sin(x*31)))*np.minimum(1,x/.08)*np.minimum(1,(d-x)/.15),g); [sweep(t+rng.uniform(0,max(.05,d-.1)),(f:=rng.uniform(500,1300)),f*1.8,.05,.022,.5,14) for _ in range(int(d*9))]
def wind(t,d,g): x=T(d); add(t,noi(d,2)*(.5+.5*np.sin(2*np.pi*.8*x-1))*np.minimum(1,x/.2)*np.minimum(1,(d-x)/.3),g)
def cricket(t): [note(t+j*.055,98,.035,.035,.5,.4,20) for j in range(4)]
def boing(t,g=.09): sweep(t,180,620,.12,g,.5,3); sweep(t+.12,620,300,.16,g*.8,.5,5)
def hush(t,d=.1): add(t-d,noi(d,2)*np.linspace(0,1,int(d*SR))**2,.07); add(t,noi(.2,2)*env(.2,.001,16),.07)
def quack(t,m,g=.07): sweep(t,hz(m)*1.3,hz(m),.12,g,.125,6)
wind(0,2.7,.035)
for k in range(20): add(.1+k*.13,noi(.012,1)*env(.012,.0005,90),.09,(-.3,.3)[k%2])                                                   # teeth
kick(2.75,.6); x=T(1.2); add(2.75,pulse(620+130*np.sin(2*np.pi*6*x)+120*x,1.2,.5)*np.minimum(1,x/.02)*np.minimum(1,(1.2-x)/.05),.075); wind(3.95,1.,.05); cricket(4.1); cricket(4.5)
h=w0("خون")
for k in range(8): t=5+k*.32; kick(t,.28); kick(t+.11,.18)
for k,m in enumerate((67,72,76,79)): note(h-.02+k*.09,m,.16,.07,.25,0,6)
for k in range(12): t=h+.1+k*.085; sweep(t,900-k*30,400,.05,.026,.5,14)
for k in range(7): note(9.25+k*.17,100-k*2,.12,.025,.5,(-.6,.6)[k%2],14)
n=w0("نیستن")+.55; quack(n,72); quack(n+.13,70); quack(n+.26,74); quack(n+.55,66,.09); quack(n+.75,64,.07)
note(12.62,83,.3,.05,.5,.2,5); note(12.86,79,.4,.05,.5,.2,5); add(12.5,noi(.5,3)*np.linspace(1,0,int(.5*SR)),.06); add(w0("متروی")+.1,noi(.4,1)*env(.4,.01,8),.08)
z=w0("صبح"); [quack(z+.5+k*.16,(60,63,58,61)[k],.06) for k in range(4)]; boing(z+.95,.07)
o=w0("اوه"); sweep(17.3,220,900,o-17.35,.035,.5,.4)
for k in range(9): t=o-.05+k*.26; note(t,(81,76)[k%2],.22,.034,.5,(-.4,.4)[k%2],3)
b=w0("نداریم"); note(b-.12,46,.13,.09,.5,0,4); note(b+.04,41,.28,.09,.5,0,4)
b=w0("فقط"); note(b,84,.12,.05,.5,.2,9); note(b+.12,88,.25,.05,.5,.2,6); sweep(b+.15,300,900,.7,.03,.5,1.5)
for t,m in ((24.2,76),(24.45,76),(24.7,79),(25.1,76),(25.35,74),(25.6,72)): note(t,m+12,.18,.03,.5,-.3,5,.012)                          # headphones
v,b=w0("شیر"),w0("باز")
for k in range(5): sweep(v+k*.22,1100+k*60,1500+k*60,.11,.035,.125,4)                                                              # squeaky valve
water(b,29.7-b,.10); sweep(b,160,900,29.55-b,.055,.5,.25); quack(29.0,62,.08); quack(29.2,58,.08)
add(29.72,noi(.35,1)*env(.35,.002,9),.24); add(29.72,noi(.02,1)*env(.02,.0005,60),.4)                                                # psst
for k,m in enumerate((57,60,63,64,69)): note(30+k*.25,m,.16,.06,.125,.2,7)
for k in range(5): sweep(31.2+k*.1,240+k*40,420+k*50,.07,.05,.5,8)                                                                  # glug
s_=w0("می‌خوابونه"); LUL=[(0,76),(.18,76),(.36,79),(.9,76),(1.08,76),(1.26,79),(1.62,76),(1.8,79),(1.98,84)]
for t,m in LUL: note(31.95+t,m,.5,.05,.5,.25,5); note(31.95+t,m+12,.35,.018,.5,.3,8)                                                # music box lullaby
for m,t in ((48,31.95),(55,32.13),(55,32.31),(48,32.85),(55,33.03),(55,33.4)): add(t,tri(hz(m),.4)*env(.4,.004,5),.18)
for k in range(2): x=T(.42); add(s_+.05+k*.75,noi(.42,5)*(.5+.5*np.sign(np.sin(2*np.pi*32*x)))*np.sin(np.pi*x/.42),.13)               # snore
kick(s_+.45,.5); water(s_+.45,35.5-s_-.45,.15); boing(35.0,.06)
g=w0("فقط",1); note(g-.02,91,.07,.05,.5,.2,8); note(g+.08,96,.12,.05,.5,.2,8); [sweep(g+.35+k*.17,500,1300,.13,.025,.5,5) for k in range(6)]
for k,m in enumerate((79,83,86,91)): note(35.6+k*.07,m,.25,.035,.5,.2,6)
l=w0("لباس")
for q in (l,l+.42): add(q,noi(.18,2)*env(.18,.001,20),.2); boing(q,.06)
j=w0("جیشتم"); [snare(j+.1+k*.0833,.03+.0022*k) for k in range(22)]
for k in range(11): add(43.75+k*.125,noi(.03,4)*env(.03,.001,40),.13,(-.2,.2)[k%2])
sweep(45.0,1400,300,.25,.05,.5,3)                                                                                                    # skid
for k in range(3): add(45.42+k*.13,tri(150,.07)*env(.07,.001,40),.6); add(45.42+k*.13,noi(.03,3)*env(.03,.001,60),.25)               # knock
x=T(.3); add(45.85,pulse(np.linspace(190,330,len(x))+22*np.sin(2*np.pi*17*x),.3,.125)*np.minimum(1,(.3-x)/.05),.05); cricket(46.35); cricket(46.75); quack(47.12,57,.09); quack(47.26,55,.09)
a=w0("آخیش"); wind(47.45,a-47.45,.02)
for k in range(12): note(a-.05+k*.05,(60,64,67,72)[k%4]+12*(k//4),.5,.035,.5,(-.5,.5)[k%2],4)
x=T(1.7)
for m,p in ((60,-.4),(64,.4),(67,-.2),(72,.2),(76,0)): add(a,pulse(hz(m)*(1+.004*np.sin(2*np.pi*5*x+m)),1.7,.5)*np.minimum(1,x/.1)*np.minimum(1,(1.7-x)/.6),.035,p)
u=w0("عه"); sweep(u-.12,2200,300,.12,.10,.25,2); wind(u-.35,1.1,.11); sweep(u-.2,200,1400,.85,.05,.5,.4)
r=w0("دوباره"); kick(r,.5); [note(r+.95+k*.09,m,.12,.06,.25,0,6) for k,m in enumerate((69,68,67,66))]; note(r+1.32,65,.3,.07,.25,0,4); kick(r+1.32,.4)
for t in T0[2:-1]: hush(t)
mix(sys.argv[1],f"{D}/assets/pee_vo.wav",0,len(sys.argv)>2)
