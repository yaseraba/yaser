"""Shared mix: the voice leads, the chiptune in synth.L/R steps back whenever it speaks."""
import subprocess
from synth import *
import synth
def mix(path,voice,vo0,report=False):
    raw=subprocess.run(["ffmpeg","-v","error","-i",voice,"-af","highpass=f=85,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=3500:t=q:w=1.2:g=2.5,deesser,acompressor=threshold=-24dB:ratio=3:attack=6:release=120,loudnorm=I=-15.5:TP=-2:LRA=7","-ar",str(SR),"-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout
    v=np.frombuffer(raw,np.float32).astype(float); vo=np.zeros(N); i=int(vo0*SR); v=v[:N-i]; vo[i:i+len(v)]=v
    x=np.stack([synth.L,synth.R]); x-=x.mean(1,keepdims=True); F=np.fft.rfftfreq(N,1/SR); x=np.fft.irfft(np.fft.rfft(x)*(1/np.sqrt(1+(F/9000)**4))*(F/np.sqrt(F**2+30**2)),N); x=np.tanh(x/np.abs(x).max()*1.7); x*=.42/np.abs(x).max()
    w=int(.02*SR); e=np.sqrt(np.convolve(vo**2,np.ones(w)/w,"same")); act=(e>.012).astype(float); k=int(.18*SR); act=np.convolve(act,np.ones(k)/k,"same").clip(0,1); act=np.minimum(1,act*1.6)
    duck=1-.62*act; bus=x*duck
    if report: r=lambda y:20*np.log10(np.sqrt(np.mean(y[...,act>.9]**2))+1e-9); print("voice/music under speech, dB:",round(r(vo),1),round(r(bus),1))
    y=bus+vo; y=np.tanh(y*1.02)/1.02; y*=min(1,10**(-1.5/20)/np.abs(y).max()); y[:,-4800:]*=np.linspace(1,0,4800)
    with wave.open(path,"wb") as o: o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((y.T*32767).astype("<i2").tobytes())
