"""Shared mix. The voice stays clean: no compressor, no loudness pumping, only slow level riding, gentle EQ and a look-ahead limiter.
The chiptune is softened (rounded top end, a dip where consonants live) and steps back slowly under speech."""
import subprocess
from synth import *
import synth
db=lambda v:10**(v/20)
def smooth(x,sec): n=max(3,int(sec*SR)); w=np.hanning(n); w/=w.sum(); m=len(x)+n; k=int(2**np.ceil(np.log2(m))); return np.fft.irfft(np.fft.rfft(x,k)*np.fft.rfft(w,k),k)[n//2:n//2+len(x)]
def eq(x,curve): F=np.fft.rfftfreq(x.shape[-1],1/SR); return np.fft.irfft(np.fft.rfft(x)*curve(F),x.shape[-1])
bell=lambda F,f,g,o:db(g*np.exp(-.5*(np.log2(np.maximum(F,1)/f)/o)**2)); shelf=lambda F,f,g:db(g/(1+(f/np.maximum(F,1))**4))
def limit(x,top):
    """Transparent peak control: gain is known 4 ms ahead and moves smoothly."""
    p=np.abs(x).max(0) if x.ndim>1 else np.abs(x); n=int(.004*SR); g=np.minimum(1,top/np.maximum(p,1e-9)); h=g.copy()
    for k in (1,2,4,8,16,32,64,n-127 if n>127 else 1): h=np.minimum(h,np.minimum(np.r_[h[k:],np.ones(k)],np.r_[np.ones(k),h[:-k]]))
    return x*np.minimum(smooth(h,.004),1)
def mix(path,voice,vo0,report=False,voice_db=-17.5,under=-17.,free=-7.):
    raw=subprocess.run(["ffmpeg","-v","error","-i",voice,"-ar",str(SR),"-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout
    v=np.frombuffer(raw,np.float32).astype(float); vo=np.zeros(N); i=int(vo0*SR); v=v[:N-i]; vo[i:i+len(v)]=v
    vo=eq(vo,lambda F:(F**2/(F**2+80**2))*bell(F,280,-1.5,.6)*shelf(F,6500,-4.5))
    # de-ess: only while the 5-10 kHz band dominates, pull that band down
    s=eq(vo,lambda F:1/(1+np.exp(-(F-4800)/250))); es,ea=np.sqrt(smooth(s**2,.012).clip(0)),np.sqrt(smooth(vo**2,.012).clip(0)); cut=smooth(np.clip((es/(ea+1e-4)-.45)/.4,0,1),.012); vo=vo-s*cut*.5
    # slow level riding (about a syllable or longer), so the timbre is never touched
    r=np.sqrt(smooth(vo**2,.45).clip(1e-12)); talk=smooth((np.sqrt(smooth(vo**2,.03).clip(0))>.008).astype(float),.12).clip(0,1); ref=np.median(r[talk>.9]); ride=np.clip(.55*20*np.log10(ref/r),-4,4)*talk; vo*=db(smooth(ride,.25))
    vo*=db(voice_db)/np.sqrt(np.mean(vo[talk>.9]**2)); vo=limit(vo,db(-2.5))
    x=np.stack([synth.L,synth.R]); x-=x.mean(1,keepdims=True); x=eq(x,lambda F:(F**2/(F**2+38**2))/np.sqrt(1+(F/5200)**4)*bell(F,2600,-4,.8)); m=x.mean(0); m=np.sqrt(np.mean(m**2)); x=limit(x*db(-20)/m,db(-7))
    act=smooth((talk>.35).astype(float),.5).clip(0,1); near=smooth(np.minimum(1,act*1.5),.25).clip(0,1); g=db(free+(under-free)*near)*db(3); bus=x*g
    y=limit(bus+vo,db(-1.5)); y[:,-4800:]*=np.linspace(1,0,4800)
    if report: q=lambda z:20*np.log10(np.sqrt(np.mean(z[...,talk>.9]**2))+1e-9); print("voice / music under speech, dB:",round(q(vo),1),round(q(bus),1)); wv=lambda f,z:wave_out(f,z); wv(path[:-4]+"_voice.wav",np.stack([vo,vo])); wv(path[:-4]+"_music.wav",bus)
    wave_out(path,y)
def wave_out(path,y):
    with wave.open(path,"wb") as o: o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(y,-1,1).T*32767).astype("<i2").tobytes())
