"""Soundtrack of cold.py (SECS=30): 120 BPM chiptune, sneaky for the virus, a march for the immune army; ducks under the voice."""
from synth import *
from voicemix import mix
import cold
from cold import T0,W0,VO0,D
Am,Dm,E7,F_,C_,G_=(45,(57,60,64,69)),(38,(57,62,65,69)),(40,(56,59,62,68)),(41,(57,60,65,69)),(48,(55,60,64,67)),(43,(55,59,62,67))
CH=[(0,C_),(1.25,G_),(2.25,Am),(4.25,E7),(5.5,C_),(7.25,Dm),(8.5,Am),(9.75,Dm),(10.75,E7),(11.75,C_),(13,G_),(14.5,F_),(15.75,Dm),(16.75,E7),(17.75,F_),(19,C_),(20.5,Am),(22,F_),(23.5,Dm),(24.5,E7),(25.5,C_),(26.75,F_),(28,G_),(28.75,C_),(30,None)]
LATE=lambda t:t+.25*(16.75<=t<30)          # everything after "stuffed nose" sits a quarter second later
CH=[(LATE(t),c) for t,c in CH]
def mood(t): return "sneak" if 2.25<=t<5.5 or 7.25<=t<11.75 or 23.75<=t<25.75 else "march" if 11.75<=t<14.5 else "pop"
for (t0,(b,c)),(t1,_) in zip(CH,CH[1:]):
    d=t1-t0; tt=T(d); mo=mood(t0)
    for k,m in enumerate(c[:3]): add(t0,pulse(hz(m)*(1+.003*np.sin(2*np.pi*4.5*tt+k)),d,.5)*np.minimum(1,tt/.08)*np.minimum(1,(d-tt)/.1),.026,(-.4,0,.4)[k])
    for k in range(int(round(d/.25))):
        t=t0+k*.25; q=round(t*4); b_=b+(0 if b<40 else -12)
        if mo=="sneak":
            if q%2==0: add(t,tri(hz(b_+(0,3,7,6)[(q//2)%4]),.2)*env(.2,.003,9),.30)
            note(t,c[(3,2,1,2)[q%4]]+(12 if q%2 else 0),.12,.026,.125,(-.5,.5)[q%2],16)
        else:
            add(t,tri(hz(b_+(0,12,0,7)[q%4]),.21)*env(.21,.004,6),.25); note(t,c[(0,2,3,1)[q%4]]+12,.2,.032,.25 if mo=="pop" else .5,(-.5,.5)[q%2],9)
            if q%4==0: kick(t,.36)
            if q%4==2: snare(t,.11)
            if mo=="march": [snare(t+j*.0625,.05) for j in range(4) if (q+j)%3]
        hat(t+.125,.03)
for t,m,d in [(0,79,.2),(.25,76,.2),(.5,72,.2),(.75,76,.2),(17.75,77,.4),(18.25,81,.4),(18.75,84,.3),(19.1,79,.4),(19.6,76,.4),(20,79,.4),(25.5,76,.2),(25.75,79,.2),(26,84,.6),(28.75,79,.2),(29,84,.2),(29.25,88,.7),
  (11.75,72,.2),(12,72,.12),(12.25,79,.4),(12.75,76,.2),(13,74,.2),(13.25,74,.12),(13.5,83,.4),(14,79,.4)]: t=LATE(t); note(t,m,d,.05,.25,0,2,.006)
tt=T(2.2); add(0,noi(2.2,2)*(.5+.5*np.sin(2*np.pi*.8*tt))*np.minimum(1,tt/.1)*np.minimum(1,(2.2-tt)/.3),.035)                      # wind
x=W0("سرما",1); sweep(x,500,130,.22,.12,.5,6); kick(x,.4)                                                                            # snowflake crossed out
n=W0("راینوویروس")
for t in (2.3,n): add(t,noi(.06,1)*env(.06,.0005,50),.22); sweep(t+.03,2200,3400,.09,.03,.5,8)                                       # mugshot flashes
for k,m in enumerate((57,56,57,51)): note(n+.12+k*.09,m,.16,.07,.5,0,8)
for k in range(6): sweep(6.4+k*.13,900,1300,.05,.028,.5,16)                                                                         # rubbing the nose
for t in (.12,.22,.32,.48,.62): sweep(7.25+t,300,760,.07,.09,.5,9); note(7.25+t+.05,84,.06,.04,.5,.3,18)                             # key meets lock
sweep(8.8,480,150,.35,.07,.5,3); a=W0("هزارتا")
for k in range(26): t=a+1.95*(1-(1-k/26)**1.7); note(t,60+k,.07,.045,.25,(-.6,.6)[k%2],16)                                           # copying, faster and faster
kick(11.55,.5); add(11.5,noi(.25,3)*env(.25,.001,12),.12)
for k in range(3): t=11.8+k*.3; note(t,81,.12,.05,.5,.3,9); note(t+.12,76,.12,.05,.5,.3,9)                                           # call for help
l=W0("لشکر")
for k,m in enumerate((67,67,72,76)): note(l-.05+(0,.125,.25,.5)[k],m,.22,.075,.25,0,5)
sweep(14.6,180,520,1.0,.05,.5,.8); k_=W0("کیپ"); sweep(k_,420,90,.3,.14,.5,5); add(k_+.05,noi(.2,4)*env(.2,.002,14),.12)              # swelling, then shut
z=17.; sweep(z-.28,300,900,.32,.06,.5,1); add(z+.1,noi(.6,1)*env(.6,.002,7),.34); sweep(z+.1,900,160,.3,.10,.5,6); kick(z+.1,.5)    # a-CHOO
b=W0("کار")
for i,m in enumerate((72,76,79)): note(b+.05+i*.18,m,.14,.05,.5,0,10)
note(20.8,69,.12,.06,.25,-.3,10); note(20.95,75,.2,.06,.25,.3,8)
h=W0("همه"); add(h,noi(.25,1)*env(.25,.002,14),.14)
for k in range(9): note(23.85+k*.2,96-k*2,.12,.03,.5,(-.6,.6)[k%2],14)                                                                # icy glitter going down
tt=T(1.2); add(25.75,noi(1.2,1)*(.7+.3*np.sin(2*np.pi*9*tt))*np.minimum(1,tt/.05)*np.minimum(1,(1.2-tt)/.15),.07)                     # tap
for k in range(8): f=rng.uniform(700,1500); sweep(25.85+k*.14,f,f*1.7,.05,.03,.5,14)
sweep(27.55-.45,300,900,.42,.04,.5,1); sweep(27.55,900,220,.25,.12,.5,5); kick(27.55,.45)                                               # pill bounces off
e=W0("اثر"); sweep(e,420,140,.28,.09,.5,5)
for k in range(3): note(29+k*.11,(62,60,62)[k],.09,.035,.5,.4,12)
for t in T0[1:-1]: add(t-.1,noi(.1,2)*np.linspace(0,1,int(.1*SR))**2,.07); add(t,noi(.2,2)*env(.2,.001,16),.07)
mix(sys.argv[1],f"{D}/assets/cold_vo.wav",VO0,len(sys.argv)>2)
