"""python3 render.py kiss|coffee|reset|bruise|pill|anxiety|cold|pee|nozzle|vest out.mp4  -> 1080x1920, 30 fps, H.264 + AAC."""
import sys, subprocess, tempfile, os, importlib
from multiprocessing import Pool
import numpy as np
M=importlib.import_module(sys.argv[1]); draw,SHOTS,D,W,H=M.draw,M.SHOTS,M.D,M.W,M.H
AUDIO={"kiss":"audio.py","coffee":"coffee_audio.py","reset":"reset_audio.py","bruise":"bruise_audio.py","pill":"pill_audio.py","anxiety":"anxiety_audio.py","cold":"cold_audio.py","pee":"pee_audio.py","nozzle":"nozzle_audio.py","vest":"vest_audio.py"}[sys.argv[1]]
def frame(n):
    i=next(k for k,(a,b) in enumerate(SHOTS) if a*30<=n<b*30); im=draw(i,(n-SHOTS[i][0]*30)/30)
    return np.array(im.convert("RGB")).tobytes()
if __name__=="__main__":
    out=sys.argv[2]; tmp=out+".part.mp4"; wav=os.path.join(tempfile.mkdtemp(),"a.wav"); subprocess.run([sys.executable,f"{D}/{AUDIO}",wav],check=True,env={**os.environ,"SECS":str(SHOTS[-1][1])})
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",wav,
      "-vf","scale=1080:1920:flags=neighbor,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-preset","medium","-crf","15","-tune","animation",
      "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:a","aac","-b:a","192k","-t",str(SHOTS[-1][1]),"-movflags","+faststart",tmp],stdin=subprocess.PIPE)
    with Pool() as pool:
        for b in pool.imap(frame,range(round(SHOTS[-1][1]*30)),4): p.stdin.write(b)
    p.stdin.close(); assert p.wait()==0; os.replace(tmp,out)   # a crash never leaves a broken file behind
