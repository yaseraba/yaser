"""Soundtrack of anxiety.py (SECS=30): chiptune at 120 BPM that ducks under the Persian voice-over."""
import subprocess
from synth import *
import synth
from anxiety import T0,W0,VO0,D
AM,F_,C_,G_,DM,E_=(45,(57,60,64,69)),(41,(57,60,65,69)),(48,(55,60,64,67)),(43,(55,59,62,67)),(38,(57,62,65,69)),(40,(56,59,64,68))
CH=[(0,AM),(2.5,AM),(4,F_),(6,DM),(8,E_),(10,F_),(11.5,C_),(13.25,AM),(15.25,DM),(17.75,AM),(19.75,E_),(21.5,F_),(23.5,DM),(25.75,F_),(27,G_),(28.25,C_),(30,None)]
night=lambda t:13.25<=t<21.5 or 23.4<=t<25.75
for (t0,ch),(t1,_) in zip(CH,CH[1:]):
    b,c=ch; d=t1-t0; tt=T(d); dark=night(t0)
    for k,m in enumerate(c[:3]): add(t0,pulse(hz(m)*(1+(.006 if dark else .003)*np.sin(2*np.pi*4.5*tt+k)),d,.5)*np.minimum(1,tt/.2)*np.minimum(1,(d-tt)/.15),.03,(-.4,0,.4)[k])
    n=int(round(d/.25))
    for k in range(n):
        t=t0+k*.25; calm=10.6<=t<13.25 or t>=25.75
        if dark:
            if k%2==0: add(t,tri(hz(b-12+(0,0,1,0)[(k//2)%4]),.4)*env(.4,.004,5),.26)
        else: add(t,tri(hz(b+(0 if b<40 else -12)+(0,12,0,7)[k%4]),.21)*env(.21,.004,6),.24)
        note(t,c[(0,2,3,1)[k%4]]+12,.2,.022 if dark else .032,.125 if not calm else .5,(-.5,.5)[k%2],9)
        hat(t+.125,.022 if dark else .035)
        if not dark:
            if k%4==0: kick(t,.34)
            if k%4==2: snare(t,.10 if not calm else .05)
MEL=[(25.75,72,.4),(26.25,76,.4),(26.75,77,.45),(27.25,74,.4),(27.75,79,.45),(28.25,76,.4),(28.75,79,.4),(29.1,84,.85),(10.75,72,.4),(11.25,76,.4),(11.75,79,.4),(12.25,76,.4),(12.75,72,.45)]
for t,m,d in MEL: note(t,m,d,.055,.25,0,2,.006); note(t+.25,m,d*.7,.016,.125,.5,3)
def alarm(t0,t1,g,slow=1.):
    t=t0
    while t<t1: d=.24*slow; add(t,pulse(np.r_[np.linspace(620,930,int(d*SR)//2),np.linspace(930,620,int(d*SR)-int(d*SR)//2)],d,.5)*env(d,.01,1),g); t+=d*1.04
alarm(.05,.55,.06); a=W0("آژیر"); alarm(3.45,3.95,.035); alarm(a-.1,a+.9,.05); alarm(10.05,11.0,.03,1.2); alarm(11.05,11.8,.02,1.9); sweep(11.9,560,90,.75,.045,.5,1.5)     # the siren runs down
alarm(W0("آژیره")-.1,W0("آژیره")+.7,.05); alarm(13.3,13.8,.03)
for q in range(7): add(2.55+q*.25,noi(.02,1)*env(.02,.0005,120,.004),.20 if q%2 else .28,.4)                                                                  # exam clock
kick(3.45,.5); add(3.45,noi(.14,3)*env(.14,.001,22),.22); sweep(2.9,900,260,.5,.03,.5,1)                                                                        # paper slams down
b=W0("آدرنالین")
for k in range(12): f=rng.uniform(500,900); sweep(b+k*.08,f,f*1.7,.05,.035,.5,12)                                                                              # adrenaline droplets
def heart(t,g): add(t,np.sin(2*np.pi*ph(38+50*np.exp(-T(.16)*30),.16))*env(.16,.002,12),g); add(t+.13,np.sin(2*np.pi*ph(34+40*np.exp(-T(.14)*30),.14))*env(.14,.002,14),g*.7)
h=W0("قلبت")
for k in range(4): heart(h-.05+k/2.6,.55)
for k in range(4): heart(13.7+k*1.0,.34)
for k in range(5): heart(18.8+k*.52,.30)
add(11.05,noi(.7,2)*np.sin(np.linspace(0,np.pi,int(.7*SR)))**2,.07)                                                                                              # a long breath out
for k in range(9): add(13.5+k*.5,noi(.015,1)*env(.015,.0005,150,.003),.09 if k%2 else .13,-.4)                                                                   # bedside clock
for t in (14.3,): sweep(t,180,70,1.6,.05,.5,.6)
for n in (0,1):
    t=W0("نکنه",n)
    for j,m in enumerate((69,70) if n==0 else (72,73)): note(t+j*.09,m,.1,.06,.25,0,10)
for k in range(12): note(17.9+k*.28*(1-k*.02),(57,60,64,60)[k%4]+12,.12,.026,.25,(-.6,.6)[k%2],12)                                                              # the loop keeps circling
for t in T0[1:-1]: add(t-.12,noi(.12,2)*np.linspace(0,1,int(.12*SR))**2,.08); add(t,noi(.22,2)*env(.22,.001,15),.08)
for k,m in enumerate((72,76,79,84,88)): note(W0("متخصص")+.05+k*.08,m,.5,.045,.5,(-.4,.4)[k%2],5)
# ---- mix: the voice leads, the music steps back whenever it speaks
raw=subprocess.run(["ffmpeg","-v","error","-i",f"{D}/assets/anxiety_vo.wav","-af","highpass=f=85,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=3500:t=q:w=1.2:g=2.5,deesser,acompressor=threshold=-24dB:ratio=3:attack=6:release=120,loudnorm=I=-15.5:TP=-2:LRA=7","-ar",str(SR),"-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout
v=np.frombuffer(raw,np.float32).astype(float); vo=np.zeros(N); i=int(VO0*SR); v=v[:N-i]; vo[i:i+len(v)]=v
x=np.stack([synth.L,synth.R]); x-=x.mean(1,keepdims=True); F=np.fft.rfftfreq(N,1/SR); x=np.fft.irfft(np.fft.rfft(x)*(1/np.sqrt(1+(F/9000)**4))*(F/np.sqrt(F**2+30**2)),N); x=np.tanh(x/np.abs(x).max()*1.7); x*=.42/np.abs(x).max()
w=int(.02*SR); e=np.sqrt(np.convolve(vo**2,np.ones(w)/w,"same")); act=(e>.012).astype(float); k=int(.18*SR); act=np.convolve(act,np.ones(k)/k,"same").clip(0,1); act=np.minimum(1,act*1.6)
duck=1-.62*act; bus=x*duck
if len(sys.argv)>2: r=lambda y:20*np.log10(np.sqrt(np.mean(y[...,act>.9]**2))+1e-9); print("voice/music under speech, dB:",round(r(vo),1),round(r(bus),1))
y=bus+vo; y=np.tanh(y*1.02)/1.02; y*=min(1,10**(-1.5/20)/np.abs(y).max()); y[:,-4800:]*=np.linspace(1,0,4800)
with wave.open(sys.argv[1],"wb") as o: o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((y.T*32767).astype("<i2").tobytes())
