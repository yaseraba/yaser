"""Pixel-art scenes, 270x480 canvas, 16 indexed colours, drawn only with code.
draw(shot, t) -> P image. Character motion is quantised to 8 fps (f = int(t*8))."""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H = 270, 480
HEX = "07080f 161a3d 2c2f73 4a58b8 8b95e8 4b1d52 96305f d9607a f4a79d fbf0d6 f2b63d a8652a 4d2b26 17605f 3fae7a ff6a32".split()
K,NVY,IND,BLU,LAV,PLM,MAG,ROS,PNK,CRM,GLD,OCH,BRN,TEA,GRN,ORG = range(16)
PAL = [int(h[i:i+2],16) for h in HEX for i in (0,2,4)]
D = os.path.dirname(os.path.abspath(__file__))
# (start, end) seconds. Every cut sits on a beat of 120 BPM (0.5 s).
SHOTS = [(0,1.5),(1.5,3),(3,4),(4,5),(5,6.5),(6.5,7.5),(7.5,8.5),(8.5,10)]
YY, XX = np.mgrid[0:H,0:W].astype(float)
B4 = np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16+1/32
BAY = np.tile(B4,(H//4+1,W//4+1))[:H,:W]

# ---------- low level ----------
def ramp(v, cols):
    """v in 0..1 -> palette index, with ordered dithering between neighbours."""
    q = np.clip(v,0,.9999)*(len(cols)-1); i = q.astype(int)
    # contrast curve leaves flat areas between the dithered transitions
    fr = np.clip((q-i-.5)*2+.5,0,1)
    return np.array(cols,np.uint8)[np.minimum(i+(fr>BAY),len(cols)-1)]
def noise(x, y, s, seed=0):
    g = np.random.default_rng(seed).random((64,64)); x=x/s; y=y/s
    i=np.floor(x).astype(int); j=np.floor(y).astype(int); u=x-i; v=y-j; u=u*u*(3-2*u); v=v*v*(3-2*v)
    G=lambda a,b: g[b%64,a%64]
    return (G(i,j)*(1-u)+G(i+1,j)*u)*(1-v)+(G(i,j+1)*(1-u)+G(i+1,j+1)*u)*v
_f = {}
def font(s, w="Bold"):
    return _f.setdefault((s,w), ImageFont.truetype(f"{D}/fonts/Vazirmatn-{w}.ttf", s, layout_engine=ImageFont.Layout.RAQM))
class C:
    """Canvas: index array plus a PIL drawing layer over the same picture."""
    def __init__(s): s.a=np.zeros((H,W),np.uint8); s._im()
    def _im(s): s.im=Image.fromarray(s.a); s.d=ImageDraw.Draw(s.im); s.d.fontmode="1"
    def arr(s): s.a=np.array(s.im); return s.a
    def put(s, mask, idx): a=s.arr(); a[mask]=idx[mask] if isinstance(idx,np.ndarray) else idx; s._im()
def tw(s, ft): b=ft.getbbox(s,mode="1",direction="rtl",anchor="ls"); return b
def text(d, x, y, s, size, col, out=None, anchor="m", w="Bold"):
    ft=font(size,w); b=tw(s,ft)
    X = {"m":x-(b[0]+b[2])/2,"r":x-b[2],"l":x-b[0]}[anchor]; X=round(X); Y=round(y)
    if out is not None:
        for dx in (-1,0,1):
            for dy in (-1,0,1): d.text((X+dx,Y+dy),s,font=ft,fill=out,direction="rtl",anchor="ls")
    d.text((X,Y),s,font=ft,fill=col,direction="rtl",anchor="ls"); return X+b[0],X+b[2]
def rbox(d, x0,y0,x1,y1, fill, c=4):
    c=max(0,min(c,int(x1-x0)//2,int(y1-y0)//2)); ins=[c,c//2,c//4] if c>2 else [c]
    for i in range(c+1):
        k=round(c-math.sqrt(max(0,c*c-(c-i)**2))) if c else 0
        d.rectangle((x0+k,y0+i,x1-k,y1-i),fill=fill)
def caption(d, lines, y=338):
    """Dark chips; each line is a list of (word, highlighted) in reading order."""
    ft=font(21,"Black")
    for n,segs in enumerate(lines):
        ws=[(s,h,ft.getlength(s,direction="rtl",mode="1")) for s,h in segs]; sp=6
        tot=sum(w for *_,w in ws)+sp*(len(ws)-1); cy=y+n*33
        rbox(d,W//2-tot//2-9,cy-16,W//2+tot//2+9,cy+15,K,5); x=W/2+tot/2
        for s,h,w in ws:
            d.text((round(x-w),cy+6),s,font=ft,fill=ORG if h else CRM,direction="rtl",anchor="ls"); x-=w+sp
def label(d, x, y, l1, l2, to, anchor="m"):
    a,b=text(d,x,y,l1,16,CRM,K,anchor); yy=y+5
    if l2: a2,b2=text(d,x,y+19,l2,16,GLD,K,anchor); a,b=min(a,a2),max(b,b2); yy=y+25
    sx=min(max(to[0],a+4),b-4) if to[1]>y else (a+b)/2
    sy=yy if to[1]>y else y-17
    for o,c in ((1,K),(0,CRM)): d.line((sx+o,sy+o,to[0]+o,to[1]+o),fill=c)
    d.rectangle((to[0]-1,to[1]-1,to[0]+1,to[1]+1),fill=CRM)
def tape(d, s, kind="ff", y=66):
    x=16
    def tri(x,dr,c,o): 
        for i in range(6): d.line((x+(i if dr>0 else 5-i)+o,y-5+i+o,x+(i if dr>0 else 5-i)+o,y+5-i+o),fill=c)
    n=1 if kind=="play" else 2; dr=-1 if kind=="rew" else 1
    for i in range(n): tri(x+i*7,dr,K,1); tri(x+i*7,dr,CRM,0)
    text(d,x+n*7+5,y+5,s,16,CRM,K,"l")

# ---------- shaded shapes ----------
def mask_poly(pts):
    m=Image.new("1",(W,H)); ImageDraw.Draw(m).polygon([(float(a),float(b)) for a,b in pts],fill=1); return np.array(m)
def smooth(pts, n=6):
    """Closed Catmull-Rom curve through the points."""
    o=[]; N=len(pts)
    for i in range(N):
        p=[np.array(pts[(i+k)%N],float) for k in (-1,0,1,2)]
        for j in range(n):
            t=j/n; o.append(tuple(.5*((2*p[1])+(-p[0]+p[2])*t+(2*p[0]-5*p[1]+4*p[2]-p[3])*t*t+(-p[0]+3*p[1]-3*p[2]+p[3])*t**3)))
    return o
def edge(m):
    e=m.copy(); e[1:-1,1:-1]=m[:-2,1:-1]&m[2:,1:-1]&m[1:-1,:-2]&m[1:-1,2:]; return m&~e
def solid(c, m, cols, axis="x", flip=False, out=K, grain=.12, seed=3):
    """Fill a mask with cylinder-style light across x or y, plus grain."""
    if not m.any(): return
    A,P=(XX,1) if axis=="x" else (YY,0)
    lo=np.where(m,A,1e9).min(P,keepdims=True); hi=np.where(m,A,-1e9).max(P,keepdims=True)
    v=(A-lo)/np.maximum(hi-lo,1); v=np.sin(np.clip(v*.86+.12,0,1)*math.pi)**.8 if not flip else 1-v
    v=np.clip(np.nan_to_num(v),0,1)+(noise(XX,YY,9,seed)-.5)*grain*2
    c.put(m,ramp(v,cols)); 
    if out is not None: c.put(edge(m),out)
def cell(c, cx,cy,rx,ry, cols, s=None, size=24, f=0, seed=0, col=CRM, out=K):
    """Organic blob: lit from the upper left, rim, wobble at 8 fps."""
    an=np.arctan2(YY-cy,XX-cx); wob=1+.035*np.sin(an*3+seed+f*.7)+.03*np.sin(an*5-seed*2+f*.5)
    r=np.hypot((XX-cx)/rx,(YY-cy)/ry)/wob; m=r<1
    l=.62-.42*((XX-cx)/rx+(YY-cy)/ry*1.3)/1.6-.25*r**3+(noise(XX,YY,6,seed)-.5)*.25
    c.put(m,ramp(l,cols)); c.put((r>=1)&(r<1+2.4/min(rx,ry)),out)
    c.put((r<.93)&(r>.86)&(an<-1.6)&(an>-2.7),CRM)
    if s: text(c.d,cx,cy+size*.27,s,size,col,K,w="Black")

# ---------- outside: rooftop at dusk, a hand holding a phone ----------
def outside(c, f, shift=0):
    v=YY/300+(noise(XX+f*.4,YY*3,40,5)-.5)*.12
    a=ramp(v,[NVY,IND,PLM,MAG,ROS,PNK,GLD])
    r=random.Random(2)
    for _ in range(26): a[r.randrange(70),r.randrange(W)]=CRM if (_+f)%7 else LAV
    r2=np.hypot(XX-52,YY-232); a[r2<27]=GLD; a[r2<23]=CRM
    cl=noise(XX+f*.5,YY*4.2,46,8)*(1-abs(YY-135)/95); m=cl>.52
    a[m]=ramp((cl-.5)*5+(noise(XX,YY,7,2)-.5)*.5,[MAG,ROS,PNK,CRM])[m]
    def sky(seed,base,hmin,hmax,cols,win,wm,wM):
        r=random.Random(seed); x=-5
        while x<W:
            w=r.randrange(wm,wM); h=r.randrange(hmin,hmax); y=base-h; x0,x1=max(x,0),min(x+w,W)
            if x1>x0:
                a[y:H,x0:x1]=ramp((XX-x)/w*.7+(YY-y)/260,cols)[y:H,x0:x1]; a[y,x0:x1]=cols[0]; a[y:H,x0]=PNK if cols[0]!=BLU else LAV
                for wx in range(x+4,x+w-4,6):
                    for wy in range(y+6,base+40,9):
                        if 0<=wx<W-2 and r.random()<win: a[wy:wy+4,wx:wx+2]=GLD if r.random()<.7 else CRM
                if r.random()<.5 and 0<x+w//2<W: a[max(0,y-14):y,x+w//2]=cols[-1]
            x+=w+r.randrange(0,3)
    sky(11,300,20,75,[ROS,MAG,MAG,PLM],.12,16,30); sky(5,345,25,95,[BLU,IND,IND,NVY],.35,24,44)
    n=noise(XX,YY,11,4)*26+noise(XX,YY,4,6)*8+np.sin(XX/21)*7      # tree canopy
    m=YY>352-n*.9; a[m]=ramp((noise(XX,YY,7,9)*.8+noise(XX,YY,3,1)*.5)-(YY-330)/260,[K,TEA,TEA,GRN,GRN])[m]
    m=YY>420+np.sin(XX/30)*2; a[m]=ramp(noise(XX,YY*2,8,12)*.9-(YY-420)/160+.2,[K,BRN,OCH,OCH])[m]; a[(YY>420)&(YY<423)]=GLD
    c.a=a; c._im()
def phone(c, f, z, ox, oy, q, ans, ok=False, pulse=0):
    """Phone in a hand. z scales the layout, not the pixels."""
    P=lambda x,y:(ox+x*z,oy+y*z); S=lambda l:[P(*p) for p in l]
    SK=[MAG,ROS,PNK,PNK]
    # forearm and jacket cuff, palm behind the phone
    solid(c,mask_poly(smooth(S([(-58,96),(-20,90),(44,96),(68,112),(74,170),(92,300),(20,300),(0,206),(-34,178),(-60,136)]))),SK)
    solid(c,mask_poly(S([(-6,198),(88,184),(120,330),(-10,330)])),[NVY,IND,BLU,LAV],grain=.25)
    for i in range(5): c.d.line([P(8+i*18,200-i*2.5),P(12+i*20,300)],fill=NVY)
    solid(c,mask_poly(S([(-9,194),(89,180),(92,196),(-8,211)])),[IND,BLU,LAV],"y",True)
    # phone
    x0,y0=P(-59,-108); x1,y1=P(59,112); d=c.d
    rbox(d,x0-2,y0-2,x1+4,y1+4,K,int(13*z)); rbox(d,x0,y0,x1,y1,LAV,int(12*z)); rbox(d,x0+2,y0+2,x1,y1,IND,int(12*z)); rbox(d,x0+4,y0+4,x1-4,y1-4,K,int(10*z))
    sx0,sy0,sx1,sy1=[int(v) for v in (x0+6,y0+7,x1-6,y1-7)]
    m=(XX>=sx0)&(XX<=sx1)&(YY>=sy0)&(YY<=sy1); c.put(m,ramp((YY-sy0)/(sy1-sy0)*.8+(XX-sx0)/400,[NVY,NVY,IND]))
    d=c.d; hd=sy0+24*z; d.rectangle((sx0,sy0,sx1,hd),fill=IND); d.line((sx0,hd,sx1,hd),fill=BLU); rbox(d,ox-13*z,sy0+2,ox+13*z,sy0+2+4*z,K,2)
    minihead(d,round(sx0+14*z),round(hd-10*z),f); text(d,sx0+27*z,hd-5*z,"ChatGPT",round(12*z),CRM,None,"l")
    b=lambda a,y,b_,y2,col:(rbox(d,a+1,y+1,b_+1,y2+2,K,5),rbox(d,a,y,b_,y2,col,5))
    yq=hd+9*z; b(sx0+15*z,yq,sx1-4,yq+27*z,BLU); fit(d,(sx0+15*z+sx1-4)/2,yq+18*z,q,round(13*z),CRM,None,sx1-4-sx0-15*z-8,'Bold')
    ya=yq+38*z; p=pulse; col=GRN if ok else (ROS if p else PNK)
    b(sx0+4-p,ya-p,sx1-18*z+p,ya+46*z+p,col)
    if not ok:
        mm=(XX>sx0+6)&(XX<sx1-20*z)&(YY>ya+30*z)&(YY<ya+45*z); c.put(mm,ramp((YY-ya-26*z)/(24*z),[col,ROS if not p else MAG])); d=c.d
    fit(d,(sx0+4+sx1-18*z)/2,ya+31*z,ans,round(26*z),CRM,K,sx1-18*z-sx0-16,'Black')
    yb=ya+56*z
    for i,w in enumerate((62,46)): d.rectangle((sx0+6,yb+i*9*z,sx0+6+w*z,yb+3*z+i*9*z),fill=BLU)
    rbox(d,sx0+5,sy1-21*z,sx1-5,sy1-6*z,IND,5); d.rectangle((sx1-18*z,sy1-17*z,sx1-10*z,sy1-10*z),fill=ORG)
    for i in range(int(26*z)): d.point((sx1-4-i,sy0+28*z+int(26*z)-i),fill=BLU)
    # fingers over the right edge, thumb over the left
    for i,yy in enumerate((-22,4,30,55)):
        L=(20,24,22,15)[i]
        solid(c,mask_poly(smooth(S([(64,yy-11),(66-L,yy-10),(56-L,yy-1),(66-L,yy+9),(64,yy+11),(72,yy+6),(72,yy-6)]),5)),SK,"y",True)
        x,y=P(59-L,yy-5); c.d.rectangle((x,y,x+6*z,y+6*z),fill=CRM); c.d.line((x,y+6*z,x+6*z,y+6*z),fill=PNK)
    tb=(0,0,1,1,2,1,1,0)[f%8]
    solid(c,mask_poly(smooth(S([(-70,100),(-67,62),(-54,38+tb),(-38,22+tb),(-26,24+tb),(-26,36+tb),(-38,52),(-44,82),(-44,112),(-30,136),(-34,160),(-58,142)]),6)),SK)
    x,y=P(-35,26+tb); c.d.polygon([(x,y+3),(x+8*z,y),(x+8*z,y+6*z),(x+2*z,y+9*z)],fill=CRM)
def fit(d,x,y,s,size,col,out,maxw,w):
    while True:
        b=tw(s,font(size,w))
        if b[2]-b[0]<=maxw or size<9: break
        size-=1
    text(d,x,y,s,size,col,out,w=w)
def minihead(d,x,y,f):
    rbox(d,x-9,y-7,x+9,y+7,K,3); rbox(d,x-8,y-6,x+8,y+6,LAV,3); rbox(d,x-6,y-4,x+6,y+4,NVY,2)
    for s in (-3,3): d.rectangle((x+s-1,y-2,x+s,y+1),fill=CRM)

# ---------- inside: cross-section of the "brain" ----------
VP=np.random.default_rng(8).random((170,2))*[620,130]+[-170,150]
def section(f, z=1, ox=135, oy=240, amp=0, bx=135, bw=48):
    """World is 1:1 with the screen at z=1. Pixels stay native at every zoom."""
    X=(XX-135)/z+ox; Y=(YY-240)/z+oy
    S=lambda x:158-amp*np.exp(-((x-bx)/bw)**2)+3*np.sin(x/47)
    dep=Y-S(X); k=np.clip(1-dep/190,0,1); base=Y-158-(S(X)-158)*k     # layers relax with depth
    e=base+2*np.sin(X/23+1)*(base>28)
    a=np.full((H,W),K,np.uint8); T=lambda lo,hi:(e>=lo)&(e<hi)
    a[(e<0)&(noise(X*9,Y*9,3,2)>.985)]=IND
    # token cells: staggered bricks with nuclei
    row=np.floor((e-4)/12); jx=X+row*7+3*np.sin(row*9+np.floor(X/13)); u=(jx/13)%1; v=((e-4)/12)%1; cid=np.floor(jx/13)*7+row*13
    rr=np.hypot((u-.5)*1.15,(v-.5)); lit=(np.sin(cid*12.9+(f//2)*.9)>.93)
    m=T(3,28); q=ramp(.85-rr*1.05-(e-3)/90+(noise(X,Y,4,3)-.5)*.2,[NVY,IND,BLU,LAV,LAV]); q[rr<.2]=IND; q[(u<.1)|(v<.1)]=NVY
    q[lit&(rr<.42)&(rr>=.2)]=GLD; q[lit&(rr<.2)]=OCH; a[m]=q[m]
    m=T(0,3.2); a[m]=CRM; a[T(1.7,3.2)]=LAV
    m=T(28,31); a[m]=LAV; a[T(31,33)]=NVY
    # network tissue: folded fibres
    n=noise(X,Y*1.3,38,1); fib=np.abs(np.sin((n*7+Y/34)*math.pi)); m=T(33,136)
    a[m]=ramp(.62-(e-33)/230+(noise(X,Y,60,4)-.5)*.7+(noise(X,Y,5,5)-.5)*.16,[NVY,PLM,PLM,MAG,MAG])[m]
    a[m&(fib<.05)&(noise(X,Y,17,6)>.42)]=PLM; a[m&(fib>.05)&(fib<.1)&(noise(X,Y,17,6)>.6)]=ROS
    # signal bus with moving packets
    m=T(136,154); a[m]=ramp(np.sin((e-136)/18*math.pi)*.9+(noise(X,Y,6,7)-.5)*.2,[BRN,MAG,ORG,ORG])[m]
    pk=np.hypot(((X+f*4)%34-17)/7,(e-145+3*np.sin(np.floor((X+f*4)/34)*5))/3.6); a[m&(pk<1.25)]=MAG; a[m&(pk<1)]=GLD; a[m&(pk<.5)]=CRM
    a[T(136,137.5)|T(152.5,154)]=K; m=T(154,160); a[m]=ramp(1-(e-154)/6,[NVY,TEA,GRN])[m]
    # training data: packed nuggets (Voronoi) carrying lines of "text"
    m=T(160,262)
    if m.any():
        px,py=X[m],e[m]; d2=(px[:,None]-VP[:,0])**2+((py[:,None]-VP[:,1])*1.15)**2; o=np.argpartition(d2,1,1)[:,:2]
        dd=np.sort(np.take_along_axis(np.sqrt(d2),o,1),1); idx=d2.argmin(1); c0=VP[idx]; gap=dd[:,1]-dd[:,0]
        li=.55-((px-c0[:,0])+(py-c0[:,1])*1.4)/34; full=np.zeros((H,W)); full[m]=li; g=np.zeros((H,W)); g[m]=gap
        q=ramp(full,[BRN,OCH,GLD,GLD,CRM]); q[g<3.4]=OCH; q[g<2.2]=BRN
        t=np.zeros((H,W),bool); t[m]=(gap>8)&(np.abs(px-c0[:,0])<6)&((np.floor(py-c0[:,1])%4)==0)&(np.sin(np.floor(px/3)*7+idx)>-.4); q[t]=BRN; a[m]=q[m]
    a[T(262,267)]=CRM; a[T(265,267)]=PNK
    m=e>=267; a[m]=ramp(.5+.5*np.sin((e+3*noise(X,Y,30,9))/5)-(e-267)/140+(noise(X*.4,Y*3,8,3)-.5)*.5,[K,PLM,PLM,MAG])[m]
    def scr(x,y):                                       # world -> screen, following the bulge
        s=float(S(x))-158; yy=y+s*max(0,min(1,1-(y-158)/190)); return (x-ox)*z+135,(yy-oy)*z+240
    return a,scr
NODES=[(28,205),(70,238),(118,212),(165,246),(212,208),(248,240),(40,272),(98,274),(188,278),(240,276)]
LINKS=[(0,1),(1,2),(2,3),(3,4),(4,5),(1,6),(1,7),(2,7),(3,8),(5,9),(8,9),(6,7),(7,8),(4,8)]
def neurons(c,scr,z,f,hot=()):
    for i,(a,b) in enumerate(LINKS):
        p,q=scr(*NODES[a]),scr(*NODES[b]); pts=[]
        for k in range(13):
            t=k/12; pts.append((p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t+math.sin(t*math.pi)*(9 if i%2 else -8)*z))
        on=a in hot and b in hot
        c.d.line(pts,fill=K,width=round(4*z)); c.d.line(pts,fill=GLD if on else OCH,width=max(1,round(2*z)))
        k=(f+i*3)%12; x,y=pts[k]; c.d.rectangle((x-1,y-1,x+1,y+1),fill=CRM if on else GLD)
    for i,n in enumerate(NODES):
        x,y=scr(*n)
        if -20<x<W+20 and -20<y<H+20: cell(c,x,y,(8 if i in hot else 6)*z,(7 if i in hot else 5)*z,[OCH,GLD,CRM] if i in hot else [BRN,OCH,GLD],f=f,seed=i)
def bot(d, cx, by, mood="smile", f=0, arms=("down","down")):
    """Small guesser robot, about 52x74."""
    cx=round(cx); by=round(by); b=(0,0,1,1,2,1,1,0)[f%8]; y=by-72+b
    for s in (-1,1):
        rbox(d,cx+s*9-6,by-16,cx+s*9+6,by+1,K,2); d.rectangle((cx+s*9-4,by-15,cx+s*9+3,by-6),fill=BLU); rbox(d,cx+s*10-6,by-6,cx+s*10+6,by,LAV,2); d.line((cx+s*10-5,by,cx+s*10+5,by),fill=IND)
    for s,p in zip((-1,1),arms):
        P={"down":[(17,44),(25,53),(24,62)],"up":[(17,44),(29,38),(31,22)],"shrug":[(17,45),(27,52),(36,44)]}[p]; P=[(cx+s*a,y+v) for a,v in P]
        d.line(P,fill=K,width=8); d.line(P,fill=LAV,width=4); d.line([(a,v+1) for a,v in P],fill=BLU,width=1)
        x,v=P[2]; rbox(d,x-5,v-5,x+5,v+5,K,4); rbox(d,x-4,v-4,x+4,v+4,ORG,3); d.point((x-1,v-2),fill=CRM)
    rbox(d,cx-18,y+36,cx+18,by-11,K,5); rbox(d,cx-16,y+38,cx+16,by-13,LAV,4); d.rectangle((cx+9,y+41,cx+15,by-16),fill=BLU); d.rectangle((cx-14,y+41,cx-12,by-17),fill=CRM)
    for yy in range(y+40,by-14,2): d.point((cx+7+(yy//2%2),yy),fill=BLU)
    rbox(d,cx-8,y+42,cx+5,y+51,NVY,2)
    for i in range(3): d.rectangle((cx-6+i*4,y+45,cx-5+i*4,y+48),fill=(GRN,GLD,ORG)[i] if (f+i)%4 else IND)
    d.line((cx,y-8,cx,y+2),fill=K,width=4); d.line((cx,y-8,cx,y+2),fill=LAV); rbox(d,cx-5,y-15,cx+5,y-6,K,4); rbox(d,cx-3,y-13,cx+3,y-8,ORG if f%4<2 else GLD,2)
    for s in (-1,1): rbox(d,cx+s*28-4,y+10,cx+s*28+4,y+25,K,2); rbox(d,cx+s*28-2,y+12,cx+s*28+2,y+23,ORG,1)
    rbox(d,cx-27,y,cx+27,y+37,K,7); rbox(d,cx-25,y+2,cx+25,y+35,LAV,6); d.rectangle((cx-19,y+3,cx+18,y+4),fill=CRM); d.rectangle((cx-19,y+33,cx+19,y+35),fill=BLU)
    for yy in range(y+8,y+32): d.point((cx+23+(yy%2),yy),fill=BLU)
    rbox(d,cx-21,y+6,cx+21,y+31,K,4); rbox(d,cx-20,y+7,cx+20,y+30,NVY,4)
    for i in range(9): d.point((cx+17-i,y+18-i),fill=IND); d.point((cx+18-i,y+20-i),fill=IND)
    for s in (-1,1):
        x=cx+s*9
        if mood=="cool": continue
        if mood=="happy": d.line([(x-4,y+18),(x,y+13),(x+4,y+18)],fill=CRM,width=2)
        elif f%16==13: d.line((x-3,y+17,x+3,y+17),fill=CRM,width=2)
        else: rbox(d,x-3,y+11,x+3,y+20,CRM,1); d.rectangle((x-(1 if mood!="look" else -1),y+14,x+(1 if mood!="look" else 3),y+18),fill=K)
    if mood=="cool":
        d.rectangle((cx-19,y+11,cx+19,y+13),fill=GLD)
        for s in (-1,1): rbox(d,cx+s*9-8,y+11,cx+s*9+8,y+21,GLD,2); rbox(d,cx+s*9-6,y+13,cx+s*9+6,y+19,K,1); d.line((cx+s*9-3,y+18,cx+s*9,y+14),fill=LAV)
    if mood=="look": d.rectangle((cx-3,y+25,cx+3,y+26),fill=CRM)
    else: d.line([(cx-6,y+23),(cx-3,y+26),(cx+3,y+26),(cx+6,y+23)],fill=CRM,width=2)
def drops(c,scr,pts,f,col=GLD):
    for i,(x,y) in enumerate(pts):
        x,y=scr(x,y+(0,1,2,1)[(f+i)%4]); rbox(c.d,x-3,y-3,x+3,y+3,K,2); rbox(c.d,x-2,y-2,x+2,y+2,col,1); c.d.point((x-1,y-1),fill=CRM)

# ---------- shots ----------
def s1(c,t,f):
    outside(c,f); phone(c,f,1.0,140,214,"پایتخت استرالیا؟","سیدنی!")
    caption(c.d,[[("چرا",0),("ChatGPT",1)],[("با اعتمادبه‌نفس",0),("دروغ میگه؟",1)]])
def s2(c,t,f):
    outside(c,f); phone(c,f,1.42,136,250,"پایتخت استرالیا؟","سیدنی!",pulse=(0,2,3,1)[f%4])
    tape(c.d,"۱۰۰٪ مطمئن","play")
    caption(c.d,[[("جوابش",0),("غلطه",1)],[("ولی کاملاً",0),("مطمئنه!",1)]],350)
def s3(c,t,f):
    a,scr=section(f,1,135,240,amp=-20,bx=118,bw=34); c.a=a; c._im(); neurons(c,scr,1,f)
    # the question enters like a needle
    x,y=126,196; q=[(x-46,60),(x-34,54),(x+4,y-8),(x,y+6),(x-10,y-2)]
    solid(c,mask_poly([(68,104),(80,99),(127,198),(124,212),(114,204)]),[IND,BLU,LAV,CRM],grain=.2)
    for i in range(5): c.d.line((84+i*8,122+i*17,95+i*8,118+i*17),fill=K); 
    cell(c,72,100,24,21,[MAG,ORG,GLD,CRM],"؟",30,f,2)
    drops(c,scr,[(108,228),(126,234),(138,222),(120,248),(146,240),(98,246)],f)
    label(c.d,196,92,"سؤال تو","وارد میشه",(102,150)); tape(c.d,"برگرد عقب","rew")
    for y in (150,157,262,268,275): # tape tearing
        a=c.arr(); a[y:y+3]=np.roll(a[y:y+3],9 if y%2 else -7,1); a[y,::2]=LAV; c._im()
    caption(c.d,[[("بریم",0),("توی مغزش",1)]])
def s4(c,t,f):
    a,scr=section(f,1.3,140,222); c.a=a; c._im(); neurons(c,scr,1.3,f,(1,2,7))
    drops(c,scr,[(60,196),(76,200),(96,196),(180,200),(196,232),(150,204)],f)
    x,y=scr(141,276); bot(c.d,x,y,"look",f,("shrug","shrug")); text(c.d,x+46,y-62,"؟",28,GLD,K,w="Black")
    label(c.d,84,100,"بانک حقیقت؟","همچین چیزی نیست",(112,250)); tape(c.d,"داخل مدل","play")
    caption(c.d,[[("دنبالِ",0),("حقیقت",1),("نمی‌گرده",0)]],362)
def s5(c,t,f):
    a,scr=section(f,2.1,135,205); c.a=a; c._im(); neurons(c,scr,2.1,f)
    k=min(1,.45+t*.9)
    cell(c,92,196,64*k,46*k,[PLM,MAG,ROS,ORG,GLD],"سیدنی",33,f,1); cell(c,206,236,42,30,[NVY,TEA,GRN,GRN],"کانبرا",21,f,4); cell(c,66,284,34,18,[NVY,IND,BLU,LAV],"نمی‌دونم",14,f,6)
    x=158; bot(c.d,x,316,"happy",f,("up","down"))
    label(c.d,72,88,"محتمل‌تر","۶۲٪",(84,152)); label(c.d,212,88,"درست","۳۱٪",(212,206)); 
    caption(c.d,[[("کلمه‌ی",0),("محتمل‌تر",1)],[("رو حدس می‌زنه",0)]],350)
def s6(c,t,f):
    a,scr=section(f,1.25,135,250); c.a=a; c._im()
    bot(c.d,135,250,"happy",f,("up","up"))
    cell(c,62,228,50,32,[PLM,MAG,ROS,ORG,GLD],"حدس",29,f,1); cell(c,208,228,50,32,[NVY,IND,BLU,LAV],"نمی‌دونم",20,f,5)
    for i in range(7):                                  # reward nuggets rise into the guess
        y=326-((f*6+i*17)%74); x=62+(-20,14,-6,24,2,-28,18)[i]
        if y>262: rbox(c.d,x-5,y-5,x+5,y+5,K,4); rbox(c.d,x-4,y-4,x+4,y+4,GLD,3); c.d.line((x-2,y-2,x,y-2),fill=CRM)
    label(c.d,62,92,"حدس درست","+۱ امتیاز",(62,194)); label(c.d,208,92,"«نمی‌دونم»","۰ امتیاز",(208,194)); tape(c.d,"زمان آموزش","ff")
    caption(c.d,[[("توی آموزش",0)],[("حدس زدن",1),("امتیاز داره",0)]],352)
def s7(c,t,f):
    up=min(1,t/.4); a,scr=section(f,1.15,135,206,amp=62*up,bx=135,bw=50); c.a=a; c._im()
    for i in range(6):                                  # glow rays
        an=math.pi*(1.06+i*.088); r0=74+(f+i)%3*4; r1=r0+16+(i%2)*12
        c.d.line((135+r0*math.cos(an),176+r0*math.sin(an),135+r1*math.cos(an),176+r1*math.sin(an)),fill=GLD if i%2 else ORG,width=2)
    neurons(c,scr,1.15,f,(1,2,3,7,8)); cell(c,135,166,62,38,[PLM,MAG,ROS,ORG,GLD],"سیدنی!",34,f,1)
    bot(c.d,135,292,"cool",f,("up","up"))
    label(c.d,214,98,"لحن: مطمئن","منبع: هیچی",(190,152)); tape(c.d,"جواب آماده‌ست","play")
    caption(c.d,[[("پس حدسش رو",0)],[("با اطمینان",1),("میگه",0)]],334)
def s8(c,t,f):
    outside(c,f+4); phone(c,f,1.0,140,214,"منبعت چیه؟","کانبرا",ok=True)
    label(c.d,44,112,"خودت","چک کن",(84,206)); d=c.d
    for col,w in ((K,9),(GRN,5)): d.line([(216,122),(226,134),(248,104)],fill=col,width=w,joint="curve")
    caption(c.d,[[("مطمئن",1),("یعنی درست؟ نه!",0)],[("همیشه",0),("چک کن",1)]])
FN=[s1,s2,s3,s4,s5,s6,s7,s8]
def draw(i,t):
    c=C(); FN[i](c,t,int(t*8+1e-6)); im=Image.fromarray(np.array(c.im)); im.putpalette(PAL); return im
