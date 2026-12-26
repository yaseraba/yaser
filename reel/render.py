"""python3 render.py out.mp4  -> 1080x1920, 30 fps, 20 s (SLOW=2), H.264 + AAC."""
import sys, subprocess, tempfile, os
from multiprocessing import Pool
from kiss import *
def frame(n):
    i=next(k for k,(a,b) in enumerate(SHOTS) if a*30<=n<b*30); im=draw(i,(n-SHOTS[i][0]*30)/30)
    return np.array(im.convert("RGB")).tobytes()
if __name__=="__main__":
    out=sys.argv[1]; wav=os.path.join(tempfile.mkdtemp(),"a.wav"); subprocess.run([sys.executable,f"{D}/audio.py",wav],check=True)
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",wav,
      "-vf","scale=1080:1920:flags=neighbor,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-preset","medium","-crf","15","-tune","animation",
      "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:a","aac","-b:a","192k","-t",str(SHOTS[-1][1]),"-movflags","+faststart",out],stdin=subprocess.PIPE)
    with Pool() as pool:
        for b in pool.imap(frame,range(int(SHOTS[-1][1]*30)),4): p.stdin.write(b)
    p.stdin.close(); assert p.wait()==0
