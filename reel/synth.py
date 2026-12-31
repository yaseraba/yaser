"""Small chiptune synth: band-limited pulses, stepped triangle, noise, and a mixer."""
import numpy as np, wave, sys, os
Z=2; SR=48000; N=round(SR*float(os.environ.get("SECS",10*Z))); L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(1)
def hz(m): return 440*2**((m-69)/12)
def add(t,x,g=1,pan=0):
    i=round(t*SR); x=x[:max(0,N-i)]; L[i:i+len(x)]+=x*g*min(1,1-pan); R[i:i+len(x)]+=x*g*min(1,1+pan)
def T(d): return np.arange(int(d*SR))/SR
def env(d,a=.004,dec=6,rel=.02):
    t=T(d); return np.minimum(1,t/a)*np.exp(-dec*t)*np.minimum(1,(d-t)/rel)
def ph(f,d): f=np.broadcast_to(np.asarray(f,float),T(d).shape); return np.cumsum(f)/SR
def pulse(f,d,duty=.25): 
    p=ph(f,d); f=np.broadcast_to(np.asarray(f,float),p.shape)
    def saw(p):                                         # polyBLEP: keeps the squares free of aliasing
        q=p%1; dt=f/SR; y=2*q-1; a=q<dt; u=q/dt; y=y-np.where(a,2*u-u*u-1,0); b=q>1-dt; u=(q-1)/dt; return y-np.where(b,u*u+2*u+1,0)
    return (saw(p)-saw(p+duty))*.5
def tri(f,d): return np.round((4*np.abs(ph(f,d)%1-.5)-1)*7.5)/7.5
def noi(d,hold=1): return np.repeat(rng.uniform(-1,1,int(d*SR)//hold+1),hold)[:int(d*SR)]
def kick(t,g=.5): d=.16; add(t,np.sin(2*np.pi*ph(45+130*np.exp(-T(d)*38),d))*env(d,.001,14),g)
def snare(t,g=.2): add(t,noi(.13,3)*env(.13,.001,26)+tri(190,.13)*env(.13,.001,34)*.5,g)
def hat(t,g=.06): add(t,np.diff(noi(.04),prepend=0)*env(.04,.001,80),g,.25)
def note(t,m,d,g,duty=.25,pan=0,dec=3,vib=0): 
    tt=T(d); add(t,pulse(hz(m)*(1+vib*np.sin(2*np.pi*6*tt)*np.minimum(1,tt*5)),d,duty)*env(d,.004,dec),g,pan)
def sweep(t,a,b,d,g,duty=.5,dec=2): add(t,pulse(np.geomspace(a,b,int(d*SR)),d,duty)*env(d,.003,dec),g)
def finish(path):
    x=np.stack([L,R]); x-=x.mean(1,keepdims=True)
    F=np.fft.rfftfreq(N,1/SR); x=np.fft.irfft(np.fft.rfft(x)*(1/np.sqrt(1+(F/12000)**4))*(F/np.sqrt(F**2+28**2)),N)
    x=np.tanh(x/np.abs(x).max()*1.7); x*=10**(-1.6/20)/np.abs(x).max(); x[:,-2400:]*=np.linspace(1,0,2400)
    with wave.open(path,"wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x.T*32767).astype("<i2").tobytes())
