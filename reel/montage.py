"""python3 montage.py out.mp4 -> 24 s cut: opening shot (0-6 s) and music from assets/muse_source.mp4, then shots 2-8 of reset.py."""
import sys, os, subprocess, tempfile, wave
from multiprocessing import Pool
import numpy as np
import reset
from reset import draw, SHOTS, D, Image
reset.REWIND=True; SRC=f"{D}/assets/muse_source.mp4"; SR=48000; OPEN=180; HOLD=30      # HOLD: last shot lasts one second longer
JOBS=[(i,k/30) for i in range(1,8) for k in range(int((SHOTS[i][1]-SHOTS[i][0])*30)+(HOLD if i==7 else 0))]
def frame(j): return np.array(draw(*j).convert("RGB").resize((1080,1920),Image.NEAREST)).tobytes()
def wav(p):
    with wave.open(p) as w: return np.frombuffer(w.readframes(w.getnframes()),"<i2").reshape(-1,2)/32768
def audio(path):
    tmp=tempfile.mkdtemp(); subprocess.run(["ffmpeg","-v","error","-i",SRC,"-vn","-ar",str(SR),"-ac","2",tmp+"/m.wav"],check=True); subprocess.run([sys.executable,D+"/reset_audio.py",tmp+"/s.wav","sfx"],check=True)
    m,s=wav(tmp+"/m.wav"),wav(tmp+"/s.wav"); n=24*SR; out=np.zeros((n,2)); x=240          # 5 ms crossfades
    def lay(at,a,b):                                    # copy music a..b (seconds) to position at
        g=m[max(0,int(a*SR)-x):int(b*SR)+x].copy(); r=np.linspace(0,1,2*x)[:,None]
        if at: g[:2*x]*=r
        if at+b-a<24: g[-2*x:]*=r[::-1]
        p=max(0,int(at*SR)-x); g=g[:n-p]; out[p:p+len(g)]+=g
    lay(0,0,20-.02); out[int(19.98*SR)-x:]=0; lay(19.98,7.98,8); lay(20,6,8); lay(22,6,8)  # Am F C G Am + F, which leads back to Am on loop
    a=int(2.86*SR); e=s[a:]; p=a+3*SR; out*=1.25; out[p:p+len(e)]+=e[:n-p]*.42              # effects under the music, shifted by 3 s
    out=np.tanh(out*1.25)/np.tanh(1.25); out*=10**(-1.5/20)/np.abs(out).max(); out[-960:]*=np.linspace(1,0,960)[:,None]
    with wave.open(path,"wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype("<i2").tobytes())
if __name__=="__main__":
    out=sys.argv[1]; tmp=out+".part.mp4"; wv=tempfile.mkdtemp()+"/a.wav"; audio(wv)
    if sys.argv[2:]==["audio"]: os.replace(wv,out); sys.exit()
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-i",wv,"-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
      "-c:v","libx264","-preset","medium","-crf","16","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:a","aac","-b:a","192k","-t","24","-movflags","+faststart",tmp],stdin=subprocess.PIPE)
    q=subprocess.Popen(["ffmpeg","-v","error","-i",SRC,"-vf","scale=in_color_matrix=bt601,format=rgb24","-frames:v",str(OPEN),"-f","rawvideo","-"],stdout=subprocess.PIPE)
    size=1080*1920*3
    with Pool() as pool:
        rest=pool.imap(frame,JOBS,4)
        for _ in range(OPEN): b=q.stdout.read(size); assert len(b)==size; p.stdin.write(b)
        for b in rest: p.stdin.write(b)
    p.stdin.close(); assert p.wait()==0; os.replace(tmp,out)
