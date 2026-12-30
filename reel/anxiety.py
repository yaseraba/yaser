"""«What is the difference between stress and anxiety?»: 30 s with a Persian voice-over.
Word times of the voice (assets/anxiety_words.json) drive both the captions and the events on screen."""
import json, re
from pill import *
from pill import _tape
VO0=.15; WORDS=[(w,a+VO0,b+VO0) for w,a,b in json.load(open(f"{D}/assets/anxiety_words.json"))]
T0=[0,2.5,5.75,10,13.25,17.75,21.5,25.75,30]; SHOTS=list(zip(T0[:-1],T0[1:])); VIO=14
#            0      1      2      3      4      5      6      7      8      9      10     11     12     13     14     15
OUTP=hexp("171a26 3c6a86 7c2c30 6c78ac 1f5a58 38907c c4694c e59a70 f6c89c fbeed2 ecc458 a86e3a 46282c 8ccbd6 8a5ce6 ee5a3a")
NIT =hexp("0b0d1e 1c2850 34183c 5560a0 141c40 24386c 5c4a80 8470a4 aa98c0 fbeed2 ecc458 3e2c58 1a1430 34509a 9a70f4 ee5a3a")
NITR=hexp("0b0d1e 3c2048 4c1430 7060a0 24183c 442c5c 8c4468 b86478 dc9088 fbeed2 ecc458 5c2c48 24102c 583c78 9a70f4 ee5a3a")   # the same night, lit by the siren
BODY=hexp("0b0f1e 14213c 2c1438 6a70ac 5c2a62 8c3c78 c4608c f09cae 1d4666 fbeed2 f0bc48 a8602c 2f7f8c 7accb4 9a70f4 ee4c4c")

# ---------------------------------------------------------------- captions locked to the voice
S_,A_=ORG,VIO
DARKTXT=set()          # extra swatches that need dark text (used by later reels)
PAGES=[[[("استرس",S_),("+و",0),("اضطراب",A_)],[("یکی",0),("نیستن!",0)]],
 [[("استرس",S_),("یعنی",0),("یه",0)],[("فشارِ",1),("واقعی",1)]],[[("همین",0),("الان",0),("جلوته",0)]],
 [[("آمیگدال",GLD),("آژیر",0),("می‌کشه",0)]],[[("آدرنالین",GLD),("می‌ریزه",0)],[("تو",0),("خون",0)]],[[("قلبت",1),("تند",0),("می‌زنه!",0)]],
 [[("امتحان",0),("که",0),("تموم",0),("شد",0)]],[[("آژیر",1),("هم",0),("کم‌کم",0)],[("خاموش",0),("میشه",0)]],
 [[("ولی",0),("اضطراب",A_)],[("همون",0),("آژیره",1)]],[[("برای",0),("خطری",0),("که",0)],[("هنوز",1),("نیومده!",1)]],
 [[("مغزت",0),("هی",0),("می‌پرسه:",0)]],[[("نکنه",1),("خراب",0),("کنم؟",0)]],[[("نکنه",1),("بد",0),("بشه؟",0)]],
 [[("استرس",S_),("میگه:",0)],[("الان",0),("سخته!",0)]],[[("اضطراب",A_),("میگه:",0)],[("اگه",0),("بد",0),("شد",0),("چی؟",0)]],
 [[("اگه",0),("بیشترِ",0),("روزا",0)],[("ولت",1),("نمی‌کنه",1)]],[[("با",0),("یه",0),("متخصص",GLD)],[("حرف",0),("بزن",0)]]]
assert sum(q[0]!="+" for p in PAGES for l in p for q,_ in l)==len(WORDS)          # "+x" shares the time of the word before it
def _pages():
    k=0; o=[]
    for p in PAGES:
        t0=WORDS[k][1]-.08; ts=[]
        for l in p:
            for q,_ in l: ts.append(ts[-1] if q[0]=="+" else WORDS[k][1]); k+=q[0]!="+"
        o.append((t0,[[(q.lstrip("+"),h) for q,h in l] for l in p],ts))
    return o
PG=_pages(); W0=lambda s,n=0:[w[1] for w in WORDS if re.sub("[\u064b-\u0652،؛:!؟.\u200c]","",w[0])==s][n]
def capt(d,T,y=372):
    i=max([0]+[k for k,p in enumerate(PG) if T>=p[0] or (k and any(abs(p[0]-c)<.3 and T>=c for c in T0[1:]))]); t0,lines,ts=PG[i]; ft=font(22,"Black"); k=0; y+=max(0,round(5-(T-t0)*30)) if T>=t0 else 5; y+=17*(len(lines)==1)
    for j,segs in enumerate(lines):
        ws=[(q,h,ft.getlength(q,direction="rtl",mode="1")) for q,h in segs]; sp=[13 if h>1 else 6 for _,h in segs]; tot=sum(w for *_,w in ws)+sum(sp[1:])+(6 if segs[0][1]>1 else 0)+(6 if segs[-1][1]>1 else 0); cy=y+j*35
        rbox(d,W//2-tot//2-9,cy-17,W//2+tot//2+9,cy+16,K,5); x=W/2+tot/2-(6 if segs[0][1]>1 else 0)
        for n,(q,h,w) in enumerate(ws):
            on=T>=ts[k]-.05; k+=1; cc=3
            if on: cc=ORG if h==1 else CRM
            if on and h>1: rbox(d,round(x-w)-5,cy-14,round(x)+4,cy+13,h,4); cc=K if h==GLD or h in DARKTXT else CRM
            d.text((round(x-w),cy+6),q,font=ft,fill=cc,direction="rtl",anchor="ls"); x-=w+(sp[n+1] if n+1<len(ws) and h<2 else 13)

# ---------------------------------------------------------------- props
def up(d,x,y,l1,l2,to,col):
    """Callout whose target sits above it."""
    for o,cc in ((-1,K),(1,K),(0,CRM)): d.line((x+o,y-14,to[0]+o,to[1]),fill=cc)
    d.rectangle((to[0]-2,to[1]-2,to[0]+2,to[1]+2),fill=K); d.rectangle((to[0]-1,to[1]-1,to[0]+1,to[1]+1),fill=CRM)
    q=max((lambda b:b[2]-b[0])(tw(l,font(16))) for l in (l1,l2))//2+7; rbox(d,x-q,y-15,x+q,y+26,K,4); text(d,x,y,l1,16,CRM,K); text(d,x,y+18,l2,15,col,K)
def badge(d,x,y,s,cc,size=27):
    q=(lambda b:b[2]-b[0])(tw(s,font(size,"Black")))//2+10; h=round(size*.7); rbox(d,x-q-2,y-h-2,x+q+2,y+h+2,K,6); rbox(d,x-q,y-h,x+q,y+h,cc,5); text(d,x,y+round(size*.37),s,size,CRM,K,"m","Black")
def siren(d,x,y,on,f,z=1.):
    """The alarm itself: the one prop that ties every scene together."""
    q=lambda v:round(v*z)
    if on:
        for k in range(8):
            a=k*.785+f*.39; r0,r1=q(21),q(29+(k+f)%2*6)
            if math.sin(a)<.45: d.line((x+r0*math.cos(a),y-q(6)+r0*math.sin(a),x+r1*math.cos(a),y-q(6)+r1*math.sin(a)),fill=GLD if k%2 else ORG,width=max(2,q(3)))
    d.pieslice((x-q(13)-1,y-q(19)-1,x+q(13)+1,y+q(11)+1),180,360,fill=K); d.rectangle((x-q(13)-1,y-q(5),x+q(13)+1,y+q(4)),fill=K)
    d.pieslice((x-q(12),y-q(18),x+q(12),y+q(10)),180,360,fill=ORG if on else 2); d.rectangle((x-q(12),y-q(4),x+q(12),y+q(3)),fill=ORG if on else 2)
    if on: b=q(9)*math.sin(f*.8); d.rectangle((x+b-q(3),y-q(12),x+b+q(3),y+q(3)),fill=GLD); d.rectangle((x+b-1,y-q(11),x+b+1,y+q(3)),fill=CRM)
    d.arc((x-q(9),y-q(15),x+q(9),y+q(7)),200,250,fill=CRM if on else 3,width=2)
    rbox(d,x-q(17),y+q(3),x+q(17),y+q(11),K,3); rbox(d,x-q(16),y+q(4),x+q(16),y+q(10),3,2); d.line((x-q(14),y+q(5),x+q(12),y+q(5)),fill=CRM)
def clock(d,x,y,r,u,face=CRM):
    d.ellipse((x-r-4,y-r-4,x+r+4,y+r+4),fill=K); d.ellipse((x-r-2,y-r-2,x+r+2,y+r+2),fill=ORG); d.ellipse((x-r+2,y-r+2,x+r-2,y+r-2),fill=face,outline=K)
    for k in range(12): a=k*math.pi/6; q=r-5; d.line((x+q*math.cos(a),y+q*math.sin(a),x+(q-(4 if k%3 else 7))*math.cos(a),y+(q-(4 if k%3 else 7))*math.sin(a)),fill=K,width=1 if k%3 else 3)
    for a,l,w,cc in ((u*.2-2.2,r*.45,4,K),(u*1.0-1.0,r*.68,3,K),(u*6.28-1.57,r*.75,1,ORG)): d.line((x,y,x+l*math.cos(a),y+l*math.sin(a)),fill=cc,width=w)
    d.ellipse((x-3,y-3,x+3,y+3),fill=K)
def sweat(d,x,y,z=1.):
    d.polygon([(x,y-7*z),(x-4*z,y+1*z),(x+4*z,y+1*z)],fill=K); d.ellipse((x-5*z,y-3*z,x+5*z,y+6*z),fill=K); d.polygon([(x,y-5*z),(x-3*z,y+1*z),(x+3*z,y+1*z)],fill=13); d.ellipse((x-3*z,y-2*z,x+3*z,y+4*z),fill=13); d.point((x-1,y+1),fill=CRM)
def bubble(d,x,y,s,size=17,tail=None,h=0,shake=0):
    ls=s if isinstance(s,list) else [s]; w=max((lambda b:b[2]-b[0])(tw(l,font(size,"Black"))) for l in ls)//2+11; hh=len(ls)*11+5; x+=shake
    x=min(max(x,w+5),W-w-5)
    for o,cc in ((2,K),(0,CRM)):
        rbox(d,x-w-o,y-hh-o,x+w+o,y+hh+o,cc,8)
        if tail: 
            for k,r in enumerate((6,4,2)): u=(k+1)/4; a,b=x+(tail[0]-x)*u,y+(hh+3)*(1 if tail[1]>y else -1)+(tail[1]-y-hh)*u; d.ellipse((a-r-o,b-r-o,a+r+o,b+r+o),fill=cc)
    for k,l in enumerate(ls): text(d,x,y+6+(k-(len(ls)-1)/2)*22,l,size,h or K,None,"m","Black")

# ---------------------------------------------------------------- people
def bust(c,hx,hy,z,f,look=(0,0),op=9,worry=1.,mouth="flat",kind="girl",sh=0,blanket=None,blink=True):
    """Front-facing person. (hx,hy): head centre; z: scale; worry 1 = brows up in the middle, 0 = relaxed; sh: shoulders raised."""
    P=lambda l:[(hx+x*z,hy+y*z) for x,y in l]; lx,ly=(XX-hx)/z,(YY-hy)/z; girl=kind=="girl"; hc=[K,12,12,2] if girl else [3,CRM,CRM,CRM]
    if girl:
        m=mask_poly(smooth(P([(-50,-40),(-59,0),(-62,40),(-56,72),(-34,78),(34,78),(56,72),(62,40),(59,0),(50,-40),(0,-70)]),5)); q=np.sin(lx/5+2*noise(lx+99,ly+99,16,5)); c.put(m,flat(.40+.3*q-(ly-10)/260,hc,.3)); c.put(edge(m),K)
    if blanket is None:
        y0=86-sh; m=mask_poly(smooth(P([(-26,y0-16),(-58,y0-4),(-84,y0+24),(-100,320),(100,320),(84,y0+24),(58,y0-4),(26,y0-16)]),5)); n=noise(lx+200,ly*.6+200,18,6); a,b,h=(4,5,13) if girl else (12,11,GLD)
        c.put(m,flat(.82-np.abs(lx+18)/150-(ly-70)/420+(n-.5)*.5,[a,a,b,b,h],.3)); c.put(m&(np.abs(((n*5)%1)-.5)<.05),a); c.put(edge(m),K)
        m=mask_poly(P([(-15,46),(15,46),(19,y0+2),(0,y0+12),(-19,y0+2)])); c.put(m,flat(.8-(lx+20)/60,[2,6,7])); c.put(m&(ly<62),2); c.put(edge(m),K)
        if not girl: m=mask_poly(P([(-20,y0-10),(-6,y0+22),(-26,y0+16)]))|mask_poly(P([(20,y0-10),(6,y0+22),(26,y0+16)])); c.put(m,CRM); c.put(edge(m),K)
    if not girl:
        for sg in (-1,1): m=np.hypot((lx-sg*46)/8,(ly-8)/12)<1; c.put(m,7 if sg<0 else 6); c.put(edge(m),K)
    m=mask_poly(smooth(P([(-43,-22),(-30,-50),(0,-58),(30,-50),(43,-22),(42,14),(31,40),(12,55),(-12,55),(-31,40),(-42,14)]),5))
    c.put(m,flat(.94-np.hypot(lx+14,ly+6)/88+(noise(lx+99,ly+99,20,4)-.5)*.12,[2,6,7,7,8,8],.3))
    for sg in (-1,1): c.put(m&(np.hypot((lx-sg*27)/10,(ly-21)/6)<1)&(BAY<(.5 if girl else .3)),ORG if girl else 6)
    if not girl: bd=m&(ly>24-6*np.cos(lx/14))&(np.hypot(lx/11,(ly-37)/6)>1); c.put(bd,flat(.95-(ly-20)/60+.12*np.sin(lx/2.5+ly/6),[3,3,CRM,CRM],.4))
    c.put(edge(m),K)
    if girl: hp=[(-46,20),(-53,-24),(-42,-60),(-12,-73),(18,-73),(45,-58),(54,-24),(46,20),(41,-8),(30,-26),(8,-40),(-12,-44),(-26,-28),(-40,-6)]
    else: hp=[(-46,-2),(-51,-28),(-40,-56),(-12,-68),(18,-68),(42,-54),(51,-26),(46,-2),(40,-22),(26,-38),(0,-42),(-26,-38),(-40,-20)]
    hr=mask_poly(smooth(P(hp),5)); q=np.sin(np.arctan2(ly+20,lx)*15+ly/14+2*noise(lx+99,ly+99,14,5)); c.put(hr,flat(.42+.3*q-lx/210-(ly+50)/200,hc,.3)); c.put(edge(hr),K); d=c.d; R=lambda v:v*z; lw=max(1,round(2*z))
    if girl: x,y=hx+R(27),hy-R(46); d.line((x-R(9),y-R(6),x+R(9),y+R(5)),fill=K,width=max(3,round(6*z))); d.line((x-R(8),y-R(5),x+R(8),y+R(4)),fill=GLD,width=max(1,round(3*z)))
    bl=blink and f%26 in (9,10)
    for sg in (-1,1):
        ex,ey=hx+R(sg*20),hy-R(1); w,h=R(10),R(op)
        if bl or op<=2: d.arc((ex-w,ey-R(5),ex+w,ey+R(7)),10,170,fill=K,width=lw)
        else:
            d.ellipse((ex-w,ey-h,ex+w,ey+h),fill=CRM,outline=K); gx,gy=R(look[0]),R(look[1]); r=R(5 if op<10 else 4)
            d.ellipse((ex-r+gx,ey-r+gy,ex+r+gx,ey+r+gy),fill=12 if girl else 4); r*=.55; d.ellipse((ex-r+gx,ey-r+gy,ex+r+gx,ey+r+gy),fill=K); d.rectangle((ex-R(3)+gx,ey-R(4)+gy,ex-R(1)+gx,ey-R(2)+gy),fill=CRM)
            d.arc((ex-w,ey-h,ex+w,ey+h),195,345,fill=K,width=max(2,round(3*z)))
            if girl: d.line((ex+sg*w,ey-R(3),ex+sg*(w+R(4)),ey-R(6)),fill=K,width=lw)
        by=ey-R(op+7); d.line((ex-sg*R(9),by-R(5*worry),ex+sg*R(10),by+R(4*worry)),fill=K,width=max(2,round(4*z)))
        if not girl: d.ellipse((ex-R(13),ey-R(11),ex+R(13),ey+R(12)),outline=K,width=lw)
    if not girl: d.line((hx-R(7),hy,hx+R(7),hy),fill=K,width=lw)
    d.line([(hx+R(1),hy+R(8)),(hx+R(4),hy+R(19)),(hx-R(3),hy+R(20))],fill=2,width=lw); x,y=hx,hy+R(35)
    if mouth=="flat": d.line((x-R(9),y,x+R(8),y-R(1)),fill=K,width=lw)
    elif mouth=="teeth": rbox(d,x-R(13),y-R(6),x+R(13),y+R(6),K,3); rbox(d,x-R(11),y-R(4),x+R(11),y+R(4),CRM,2); [d.line((x+R(k),y-R(4),x+R(k),y+R(4)),fill=K) for k in (-6,0,6)]; d.line((x-R(11),y,x+R(11),y),fill=K)
    elif mouth=="wob": d.line([(x+R(k),y+R(2.2)*(-1)**((k//4+f)%2)) for k in range(-12,13,4)],fill=K,width=lw)
    elif mouth=="smile": d.chord((x-R(13),y-R(11),x+R(13),y+R(8)),10,170,fill=CRM,outline=K)
    elif mouth=="calm": d.arc((x-R(11),y-R(10),x+R(11),y+R(5)),25,155,fill=K,width=lw)
    elif mouth=="talk": h=(3,7,5,8,2)[f%5]; d.ellipse((x-R(8),y-R(h)*.6,x+R(8),y+R(h)*.8),fill=2,outline=K)
    elif mouth=="o": d.ellipse((x-R(6),y-R(6),x+R(6),y+R(7)),fill=2,outline=K)

# ---------------------------------------------------------------- places
def _class():
    a=np.full((H,W),11,np.uint8); a[(YY<300)]=13; n=noise(XX,YY,34,3); a[(YY<300)&(n>.62)&(BAY<.07)]=CRM; a[(YY<232)&(XX%30<1)]=3; a[(YY>232)&(YY<300)]=3; a[(YY>232)&(YY<300)&(XX%22<1)]=1; a[(YY>229)&(YY<233)]=CRM; a[(YY>228)&(YY<=229)]=K
    c=C(); c.a=a; c._im(); d=c.d; d.rectangle((8,92,126,200),fill=K); d.rectangle((10,94,124,198),fill=11); d.rectangle((15,99,119,193),fill=4)
    for i in range(6): d.line([(22+k*7,112+i*13+3*math.sin(k*2.1+i*3)) for k in range(6+(i*5)%7)],fill=CRM if i%2 else 13)
    d.rectangle((15,193,119,196),fill=GLD)
    return c.arr()
CLS=_class()
def table_(c,y=326):
    a=c.arr(); g=noise(XX*.3,YY*2.2,7,5); m=YY>y; a[m]=flat(.62+(g-.5)*1.0-(YY-y)/500,[12,11,11,11,GLD])[m]; a[m&(YY<y+5)]=GLD; a[(YY>=y+5)&(YY<y+7)]=12; a[(YY>y-1)&(YY<=y)]=K; c.a=a; c._im()
def paper(d,x,y,a,w=104,h=64,done=0,f=0):
    R=lambda u,v:(x+(u*w/2)*math.cos(a)-v*h/2*math.sin(a),y+(u*w/2)*math.sin(a)+v*h/2*math.cos(a)); q=[R(-.86,-1),R(.86,-1),R(1,1),R(-1,1)]
    d.polygon([(u+3,v+4) for u,v in q],fill=K); d.polygon(q,fill=CRM); d.line(q+[q[0]],fill=K,width=2); text(d,*R(0,-.42),"امتحان",19,ORG,None,"m","Black")
    for k in range(3): d.line((*R(.8,-.12+k*.36),*R(-.55+.25*(k%2),-.12+k*.36)),fill=3,width=2); d.ellipse((R(.9,-.12+k*.36)[0]-2,R(.9,-.12+k*.36)[1]-2,R(.9,-.12+k*.36)[0]+2,R(.9,-.12+k*.36)[1]+2),fill=K)
def exam(c,t,f):
    a=CLS.copy(); c.a=a; c._im(); d=c.d; j=(1,-1)[f%2]; clock(d,204,118,31,t*1.0)
    for k in range(3): r=40+((f*4+k*9)%27); d.arc((204-r,118-r,204+r,118+r),-40+k*8,20-k*8,fill=ORG,width=2); d.arc((204-r,118-r,204+r,118+r),160+k*8,220-k*8,fill=ORG,width=2)
    hit=t>.95; sh=8*ease(t/1)+(3 if hit and t<1.2 else 0); bust(c,112+j*(1 if hit else 0),212+(4 if .95<t<1.1 else 0),1,f,(0,4) if hit else (3,-1),11 if hit else 9,1.2,"teeth" if hit else "flat","girl",sh)
    table_(c,322); d=c.d; u=min(1,t/.95)**2; y=-60+(352+60)*u; paper(d,135+(j if hit and t<1.4 else 0),y,-.05 if hit else .5*(1-u),132,58)
    if .95<=t<1.3:
        for k in range(10): q=-3.0+k*.31; r=74+(t-.95)*70; d.line((135+r*math.cos(q),350+r*.55*math.sin(q),135+(r+13)*math.cos(q),350+(r+13)*.55*math.sin(q)),fill=CRM,width=3)
    if hit:
        for k in range(3): u=((t*1.3+k*.37)%1); sweat(d,(62,166,157)[k]+(k-1)*3,176+u*52,1)
        siren(d,42,268+j,True,f,1.05)
    else: siren(d,42,268,False,f,1.05)
    if t>1.95: lbl(d,205,196,"عاملِ بیرونی","مشخص و واقعی",(188,328),ORG,True)
def after(c,t,f):
    """Exam handed in: the siren winds down, shoulders drop."""
    off=2.35; s=ease((t-.5)/1.6); a=CLS.copy(); c.a=a; c._im(); d=c.d; clock(d,204,118,31,3.2+min(t,.4)*.6)
    b=(0,0,1,1,2,2,1,1)[f%8]*.6; bust(c,112,212+6*s+b,1,f,(-1+4*(t<.7),0),9 if t<.7 else 2 if 1.0<t<2.1 else 8,1-s,"flat" if t<.7 else "o" if t<2.0 else "smile","girl",8-10*s,blink=t>2.2)
    table_(c,322); d=c.d; u=ease((t-.12)/.7); paper(d,135+210*u,350-8*math.sin(u*3.1),-.05+.25*u,132,58)
    if u<1: x,y=205+210*u,366; d.line((x,y,x+60,y+26),fill=K,width=20); d.line((x,y,x+60,y+26),fill=7,width=16); d.ellipse((x-13,y-11,x+10,y+10),fill=7,outline=K); d.line((x-9,y-4,x+2,y-6),fill=6,width=2)
    if 1.0<t<2.0:
        for k in range(4):
            v=(t-1.0)*1.1-k*.13
            if 0<v<.9: r=3+v*7; x,y=112+(k-1.5)*7+v*26,254+v*16; d.ellipse((x-r,y-r*.7,x+r,y+r*.7),fill=CRM if v<.6 else None,outline=3)
    lvl=1-ease((t-.4)/1.95); on=t<off and (lvl>.6 or f%4<2+(lvl>.3)); siren(d,42,268,on,f if lvl>.5 else f//2,1.05)
    x0,y0=30,216; d.rectangle((x0-3,y0-92,x0+13,y0+3),fill=K); d.rectangle((x0-1,y0-90,x0+11,y0+1),fill=3)          # alarm level gauge
    for k in range(9):
        if k<round(lvl*9): d.rectangle((x0+1,y0-8-k*10,x0+9,y0-1-k*10),fill=ORG if k>5 else GLD if k>2 else 5)
def nightroom(c,t,f,z=0):
    """3 a.m.: nothing is happening, and the siren is on."""
    a=np.full((H,W),1,np.uint8); a[(XX%30<1)]=4; n=noise(XX,YY,30,3); a[(n>.6)&(BAY<.4)]=4; wx=(XX>148)&(XX<254)&(YY>92)&(YY<196); a[wx]=13; a[wx&(noise(XX+f*.5,YY*2,26,8)>.56)]=1
    for i in range(16): a[96+(i*37)%92,152+(i*53)%98]=CRM if (i+f//2)%5 else 13
    r=np.hypot(XX-226,YY-118); a[wx&(r<14)&~(np.hypot(XX-219,YY-114)<12)]=CRM; fr=(wx&~((XX>153)&(XX<249)&(YY>97)&(YY<191)))|(wx&(np.abs(XX-201)<2)); a[fr]=11; c.a=a; c._im(); c.put(edge(wx),K); d=c.d
    g=ease((t-.9)/1.0)
    if g>0:                                                                            # the threat that is not there: only an outline
        sway=2*math.sin(f*.5); m=mask_poly(smooth([(12,330),(10,190),(20-sway,130),(8-sway,96),(34-sway,112),(62+sway,108),(92+sway,90),(86+sway,130),(104,180),(120,330)],6)); e=erode(m,2); dash=((XX+YY+f*2)%12<8); c.put(m&~e&dash&(BAY<g*1.1),VIO); c.put(e&((XX+YY)%6<1)&(BAY<g*.9),VIO); d=c.d
        for sg in (-1,1): x=52+sg*17+sway; d.ellipse((x-7,140,x+7,152),outline=VIO,width=2)
        if t>2.2: text(d,53+sway,186,"؟",38,VIO,K,"m","Black")
    d.rounded_rectangle((38,214,250,330),14,fill=K); d.rounded_rectangle((41,217,247,330),12,fill=11); d.line((48,224,240,224),fill=12,width=2)       # headboard
    m=mask_poly(smooth([(78,232),(135,222),(208,232),(220,268),(208,318),(135,326),(78,318),(66,268)],6)); c.put(m,flat(.8-(YY-225)/130+(noise(XX,YY,18,8)-.5)*.5,[3,3,8,CRM],.3)); c.put(edge(m),K)
    look=((-5,0),(-5,0),(-5,1),(4,-1),(4,0),(-4,-1))[(f//5)%6] if t>.8 else (0,-3); bust(c,143+(f%2 if t>1 else 0),264,.92,f,look,12,1.3,"wob","girl",blanket=1)
    y0=300-3*ease(t/.6); m=(YY>y0+5*np.sin(XX/23)+2*np.sin(XX/7+f*.4*(t>1))); n=noise(XX,YY*1.0,30,12); c.put(m,flat(.7-(YY-300)/420+(n-.5)*.9,[4,4,5,5,13],.3)); c.put(m&(np.abs(((n*4)%1)-.5)<.04),4); c.put(m&(YY<y0+14+5*np.sin(XX/23)),13); c.put(edge(m),K); d=c.d
    for sg in (-1,1):                                                                   # hands gripping the blanket
        x=143+sg*33; d.ellipse((x-12,y0-6,x+12,y0+13),fill=K); d.ellipse((x-11,y0-5,x+11,y0+12),fill=7)
        for k in (-5,0,5): d.line((x+k,y0+2,x+k,y0+10),fill=6,width=1)
    d.rectangle((222,318,270,480),fill=K); d.rectangle((224,320,270,480),fill=11); d.line((224,322,270,322),fill=7,width=2); siren(d,247,306,True,f,1.0)
    rbox(d,196,60,254,82,K,4); rbox(d,198,62,252,80,12,3); d.fontmode="1"; text(d,211,77,"۳",17,ORG,None,"m","Black"); text(d,234,77,"۰۰",17,ORG,None,"m","Black"); [d.rectangle((220,y,222,y+2),fill=ORG) for y in (68,74) if f%8<6]

# ---------------------------------------------------------------- inside the body
def body2(t,T):
    f=int(t*8+1e-6); c=C(); a=c.arr(); a[:]=K; a[(XX%18<1)|(YY%18<1)]=1; c.a=a; c._im()
    half=[(0,18),(22,20),(38,34),(43,62),(40,88),(30,108),(20,118),(20,140),(46,150),(86,162),(108,190),(116,250),(122,490),(0,490)]; pts=[(135+x,y) for x,y in half]; pts=smooth(pts+[(270-x,y) for x,y in pts[::-1]],4); m=mask_poly(pts)
    n=noise(XX,YY,20,3); c.put(m,1); c.put(m&(n>.5),8); c.put(m&(n>.43)&(n<=.5)&(BAY<.5),8); e=erode(m,3); c.put(m&~e,13); c.put(edge(m),K); d=c.d
    tA,tB,tC=W0("آژیر")-5.75,W0("آدرنالین")-5.75,W0("قلبت")-5.75
    for k in range(6):
        for sg in (-1,1): y=176+k*21; d.arc((135+sg*42-44,y-16,135+sg*42+44,y+34),200 if sg<0 else 210,330 if sg<0 else 340,fill=3,width=4)
    br=3*math.sin(t*(5 if t>tC else 2.5))
    for sg in (-1,1): m=mask_poly(smooth([(135+sg*12,172),(135+sg*34,166-br),(135+sg*(64+br),200),(135+sg*(72+br),256),(135+sg*40,262),(135+sg*14,244)],5)); c.put(m,flat(.8-np.abs(XX-135)/110+(noise(XX,YY,8,6)-.5)*.6,[4,4,5])); c.put(edge(m),2)
    d=c.d
    for k in range(17): y=122+k*17; d.rounded_rectangle((129,y,141,y+12),3,fill=3,outline=K)
    ART=smooth_line([(174,322),(160,318),(147,300),(146,270),(146,236)]); ART2=smooth_line([(96,322),(110,318),(123,300),(124,270),(130,240)])
    for p in (ART,ART2): d.line(p,fill=K,width=11,joint="curve"); d.line(p,fill=2,width=9,joint="curve"); d.line(p,fill=ORG,width=5,joint="curve")
    kick_=t>=tB-.12
    for sg in (-1,1):                                                                   # kidneys with their adrenal caps
        x=135+sg*48; m=mask_poly(smooth([(x-sg*6,322),(x+sg*14,320),(x+sg*24,342),(x+sg*16,368),(x-sg*2,370),(x-sg*6,356),(x+sg*2,345),(x-sg*8,334)],6)); c.put(m,flat(.8-((XX-x)*.6+(YY-335))/60,[2,5,6,7])); c.put(edge(m),K); g=2*(kick_ and f%2)
        m=mask_poly(smooth([(x-sg*12-g*sg,325),(x-sg*6,306-g),(x+sg*6,298-g*2),(x+sg*16,308-g),(x+sg*24+g*sg,324),(x+sg*6,318)],5)); c.put(m,flat(.8-(YY-300)/34,[11,GLD,GLD,CRM]) if kick_ else flat(.8-(YY-300)/34,[11,11,GLD])); c.put(edge(m),K)
    bpm=2.6 if t>tC-.1 else 1.3; bt=(t*bpm)%1; z=1+.16*max(0,1-bt*4)*(1.3 if t>tC-.1 else .6)+(.10 if t>tC-.1 else 0); hx,hy=142,242
    H_=[(-24,-10),(-14,-24),(-2,-16),(8,-25),(24,-18),(27,2),(8,27),(-10,16)]; m=mask_poly(smooth([(hx+x*z,hy+y*z) for x,y in H_],5)); c.put(m,flat(.9-((XX-hx)+(YY-hy)+42)/95+(noise(XX,YY,8,2)-.5)*.2,[2,5,ORG,ORG,7])); c.put(edge(m),K); d=c.d
    for o,cc in ((7,K),(5,13)): d.line([(hx-4*z,hy-14*z),(hx-6,hy-34*z),(hx+6,hy-40*z)],fill=cc,width=o,joint="curve")
    d.line([(hx-10*z,hy+2*z),(hx,hy+6*z),(hx+6*z,hy+18*z)],fill=CRM,width=2); d.line([(hx,hy+6*z),(hx+12*z,hy)],fill=CRM,width=1)
    if t>tC-.1:
        for k in range(2): r=34+((f*6+k*18)%36); d.arc((hx-r,hy-r,hx+r,hy+r),-35,35,fill=ORG,width=2); d.arc((hx-r,hy-r,hx+r,hy+r),145,215,fill=ORG,width=2)
    lx,ly=np.abs(XX-135),YY-62; m=(lx/35)**2+(ly/34)**2<1; q=((noise(lx+60,YY,12,21)*5)%1); c.put(m,6); c.put(m&(np.abs(q-.5)<.13),4); c.put(m&(q>.75)&(BAY<.5),7); c.put(m&(lx<1.2),2); c.put(edge(m),K); d=c.d
    on=t>=tA-.15
    for sg in (-1,1):                                                                   # the two amygdalae
        x,y=135+sg*13,76; r=7+(f%2 if on else 0)
        d.ellipse((x-r-2,y-r*.8-2,x+r+2,y+r*.8+2),fill=K); d.ellipse((x-r,y-r*.8,x+r,y+r*.8),fill=(ORG if f%2 else GLD) if on else GLD); d.rectangle((x-3,y-3,x-1,y-2),fill=CRM)
    if on:
        for j in range(12): q=j*.524+f*.13; r=43+(f%3)*3; d.line((135+r*math.cos(q),62+r*math.sin(q),135+(r+8)*math.cos(q),62+(r+8)*math.sin(q)),fill=ORG if j%2 else GLD,width=3)
        for k in range(7):                                                              # nerve signal: brain -> spine -> adrenals
            u=(t-tA-k*.07)/.75
            if 0<u<1: y=96+u*212; s=0 if u<.8 else (u-.8)/.2*34; [d.rectangle((135+sg*s-3,y-3,135+sg*s+2,y+2),fill=GLD,outline=K) for sg in ((-1,1) if s else (1,))]
    if t>=tB-.05:                                                                       # adrenaline pours into the blood and reaches the heart
        for p in (ART,ART2):
            for i in range(16):
                u=((t-tB)*.95-i*.085); 
                if u<0: continue
                u=u%1.25
                if u<1: x,y=p[int(u*(len(p)-1))]; o=(i%3-1)*2; d.rectangle((x+o-2,y-3,x+o+2,y+1),fill=GLD,outline=K); d.point((x+o-1,y-2),fill=CRM)
    if t<tB-.1 and t>.1: lbl(d,212,120,"آمیگدال","زنگِ خطرِ مغز",(152,78),GLD,True)
    elif tB-.1<=t<tC-.1: lbl(d,208,262,"فوق‌کلیه","آدرنالین می‌سازه",(190,308),GLD,True)
    elif t>=tC-.1: 
        lbl(d,50,196,"قلب","تندتر می‌زنه",(120,238),ORG,True)
    return c

# ---------------------------------------------------------------- the worry loop
BRN_=[(38,214),(30,176),(44,136),(80,108),(130,98),(180,108),(220,140),(236,184),(230,222),(206,246),(172,250),(156,262),(120,266),(92,258),(70,240)]
def loopbrain(t,T):
    f=int(t*8+1e-6); c=C(); a=c.arr(); n=noise(XX,YY,40,5); a[:]=K; a[n>.5]=1; a[(n>.43)&(n<=.5)&(BAY<.5)]=1; c.a=a; c._im(); t1,t2=W0("نکنه")-17.75,W0("نکنه",1)-17.75; oy=26
    pts=[(x,y+oy) for x,y in BRN_]; st=mask_poly(smooth([(150,270),(182,268),(178,300),(184,352),(152,352),(156,306)],5)); c.put(st,flat(.8-(XX-150)/50,[4,5,6])); c.put(edge(st),K)
    cb=mask_poly(smooth([(176,268),(214,258),(234,270),(226,300),(196,306),(178,292)],5)); c.put(cb,5); c.put(cb&((YY+3*np.sin(XX/9))%6<2),4); c.put(edge(cb),K)
    m=mask_poly(smooth(pts,6)); n1=noise(XX,YY,24,21); q=(n1*6)%1; c.put(m,5); c.put(m&(q>.3),6); c.put(m&(q>.62)&(BAY<.6),7); c.put(m&(np.abs(q-.12)<.10),4); c.put(m&(np.abs(q-.12)<.045),2)
    pf=m&(XX<104+8*np.sin(YY/15)); c.put(pf&(q>.3)&((XX+YY)%4<2),VIO); c.put(pf&(q>.62),VIO); e=erode(m,3); c.put(m&~e,7); c.put(edge(m),K)
    core=mask_poly(smooth([(110,214),(136,190),(172,192),(190,218),(176,250),(140,262),(112,248)],6)); c.put(core,1); c.put(core&(noise(XX,YY,10,3)>.55),8); c.put(edge(core),2); d=c.d
    A=(140,238); on=t>t1-.1; r=13+(f%2)*2
    cx,cy,rx,ry=108,206,42,42; sp=.55+.5*ease((t-t1)/1.5)+.35*ease((t-t2)/1)
    ang=t*sp*6.28; P=lambda q:(cx+rx*math.cos(q),cy+ry*math.sin(q)*.95)
    for w,cc in ((11,K),(7,GLD if on else 3)): d.line([P(k*.105) for k in range(61)],fill=cc,width=w,joint="curve")
    d.line([P(k*.105) for k in range(61)],fill=ORG if on else 1,width=2)
    for j in range(4):
        q=ang+j*1.571; x,y=P(q); u,v=-math.sin(q)*.95,math.cos(q)*.95; s=9; d.polygon([(x+u*s,y+v*s),(x-u*s-v*s,y-v*s+u*s),(x-u*s*.3,y-v*s*.3),(x-u*s+v*s,y-v*s-u*s)],fill=CRM,outline=K)
    x,y=A; d.ellipse((x-r-3,y-r-1,x+r+3,y+r+1),fill=K); d.ellipse((x-r,y-r+2,x+r,y+r-2),fill=ORG if on and f%2 else GLD); d.ellipse((x-r+3,y-r+4,x-r+9,y-r+8),fill=CRM)
    if on:
        for j in range(8): q=j*.785+f*.2; d.line((x+20*math.cos(q),y+20*math.sin(q),x+27*math.cos(q),y+27*math.sin(q)),fill=ORG,width=3)
    x,y=72,178; r=12+(f%2 if on else 0); d.ellipse((x-r-2,y-r-2,x+r+2,y+r+2),fill=K); d.ellipse((x-r,y-r,x+r,y+r),fill=VIO); text(d,x,y+8,"؟",24,CRM,None,"m","Black")
    if t<t1: lbl(d,66,101,"پیش‌پیشانی","سناریو می‌سازه",(72,163),VIO,True)
    if t>=t1-.05: u=ease((t-t1+.05)/.18); bubble(d,84,round(118-10*u),"خراب کنم؟",17 if u>.6 else 12,(72,164),0,(f%2)*(t<t1+.6))
    if t>=t2-.05: u=ease((t-t2+.05)/.18); bubble(d,204,round(100-10*u),"بد بشه؟",17 if u>.6 else 12,(120,170),0,(f%2)*(t<t2+.6))
    if t>t2+.45: bubble(d,216,166,"نکنه...",13); 
    if t>t2+.75: bubble(d,50,300,"نکنه...",13)
    if t>=t1+.2: up(d,84,334,"آمیگدال","باز آژیر",(138,254),ORG)
    return c

# ---------------------------------------------------------------- comparison and therapy
def compare(t,T):
    """Returns index picture of each side plus a mask; the left half is the calm-down curve, the right half never comes down."""
    f=int(t*8+1e-6); tS,tA=W0("استرس",2)-21.5,W0("اضطراب",2)-21.5; o=[]
    for night in (0,1):
        c=C(); a=np.full((H,W),13 if not night else 1,np.uint8); n=noise(XX,YY,30,3+night); a[(n>.6)&(BAY<(.4 if night else .07))]=4 if night else CRM; c.a=a; c._im(); d=c.d; act=(t<tA) if not night else t>=tA
        if not night: clock(d,28,112,17,t if t<9 else 0); bust(c,68,176,.80,f if act else 1,(0,4),10,1.1,"talk" if act and t>tS else "teeth","girl",6); d=c.d; d.rectangle((0,250,W,480),fill=11); d.line((0,250,W,250),fill=K,width=2); d.line((0,252,W,252),fill=GLD,width=2); paper(d,68,262,-.04,84,40); siren(d,117,140,True,f,.62)
        else:
            bust(c,202,176,.80,f if act else 1,((4,-2),(-4,-1))[(f//5)%2],11,1.3,"talk" if act else "wob","girl",6); d=c.d; d.rectangle((0,250,W,480),fill=12); d.line((0,250,W,250),fill=K,width=2)
            d.ellipse((238,92,260,114),fill=CRM); d.ellipse((232,90,252,110),fill=1); siren(d,154,140,True,f,.62)
            if t>tA:
                for k,(x,y,s) in enumerate(((160,106,20),(250,150,26),(224,112,18))):
                    if t>tA+.2+k*.3: text(d,x,y+2*math.sin(f+k),"؟",s,VIO,K,"m","Black")
        o.append(c)
    # merged index picture: night half is stored with +16
    a=o[0].arr().astype(int); b=o[1].arr().astype(int)+16; g=np.where(XX<135,a,b); g[np.abs(XX-135)<2]=0; g[(np.abs(XX-135)<1)]=9
    c=C(); c.a=np.zeros((H,W),np.uint8); c._im(); d=c.d; Z=255; c.d.rectangle((0,0,W,H),fill=200); d=c.d            # overlay layer, 200 = transparent
    rbox(d,6,280,264,350,K,5); d.line((16,342,254,342),fill=3); 
    y_=lambda v:340-v*46
    def curve(fn,x0,x1,u,col):
        p=[(x0+(x1-x0)*k/60,y_(fn(k/60))) for k in range(int(60*u)+1)]
        if len(p)>1:
            for w,cc in ((5,K),(3,col)): d.line(p,fill=cc,width=w,joint="curve")
            x,y=p[-1]; d.ellipse((x-4,y-4,x+4,y+4),fill=CRM,outline=K)
    st=lambda x:max(0,min(1,(x-.08)/.18))*(1 if x<.42 else max(.04,1-ease((x-.42)/.4)*.96)); an=lambda x:min(1,x/.15)*(.80+.12*math.sin(x*26)+.05*math.sin(x*61))
    d.line((135,284,135,342),fill=3)
    curve(st,14,128,min(1,max(0,(t-tS)/1.7)),ORG); curve(an,142,256,min(1,max(0,(t-tA)/1.7)),VIO)
    badge(d,66,64,"استرس",ORG,22); badge(d,204,64,"اضطراب",VIO,22); rbox(d,96,270,174,290,K,4); text(d,135,284,"آژیرِ بدن",14,CRM)
    if t>tS+1.45: text(d,59,334,"تموم میشه",12,GLD)
    if t>tA+1.2: text(d,204,334,"ادامه داره...",13,GLD)
    return c,g
def therapy(c,t,f):
    a=np.full((H,W),5,np.uint8); a[(noise(XX,YY,34,3)>.58)&(BAY<.35)]=4; a[(XX%34<1)]=4; r=np.hypot(XX-136,(YY-150)*1.0); a[(r<96)&(BAY<.30)]=GLD; a[(r<58)&(BAY<.35)]=GLD; c.a=a; c._im(); d=c.d
    d.rectangle((93,88,177,140),fill=K); d.rectangle((95,90,175,138),fill=11); d.rectangle((99,94,171,134),fill=13); m=(XX>99)&(XX<171)&(YY<134)&(YY>116+5*np.sin(XX/9)); c.put(m,5); c.put((np.hypot(XX-150,YY-107)<7),GLD); d=c.d
    d.line((135,330,135,214),fill=K,width=6); d.line((135,330,135,214),fill=GLD,width=2); d.polygon([(118,214),(152,214),(160,240),(110,240)],fill=GLD,outline=K); d.line((114,238,156,238),fill=CRM,width=2)
    for x,cc in ((62,2),(208,3)):                                                       # armchairs
        m=mask_poly(smooth([(x-54,226),(x-34,196),(x+34,196),(x+54,226),(x+58,300),(x+64,420),(x-64,420),(x-58,300)],5)); c.put(m,flat(.8-(np.hypot(XX-x+15,YY-240))/200+(noise(XX,YY,12,4)-.5)*.3,[12,cc,cc,6 if cc==2 else 13],.3)); c.put(edge(m),K)
    talk=t<2.0; b=(0,0,1,1,1,0)[f%6]
    bust(c,208,234+b*.6,.68,f+7,(-4,0),8,.0 if not talk else .3,"calm" if talk else "talk","doc",0); bust(c,62,238+(1-b)*.6,.68,f,(4,0),9,1.0*(1-ease((t-1.6)/1.6)),"talk" if talk else "calm" if t<3 else "smile","girl",5*(1-ease((t-1.2)/1.5))); d=c.d
    for sg,x in ((-1,62),(1,208)):
        for s in (-1,1): X=x+s*56; m=mask_poly(smooth([(X-13,310),(X+13,310),(X+14,420),(X-14,420)],5)); c.put(m,2 if x==62 else 3); c.put(edge(m),K)
    d=c.d; d.rectangle((0,346,W,H),fill=12); g=noise(XX*.4,YY*2,9,5); c.put((YY>346)&(g>.5),11); c.put((YY>=345)&(YY<347),K); d=c.d
    d.rectangle((108,322,162,330),fill=K); d.rectangle((109,323,161,328),fill=GLD); d.line((114,330,110,352),fill=K,width=4); d.line((156,330,160,352),fill=K,width=4)
    lv=ease((t-.2)/2.4); siren(d,135,312,t<1.7,f//2,.66)
    if talk and t>.15: 
        w=1-ease((t-1.4)/.6); x,y=70,142; rbox(d,x-34,y-16,x+34,y+16,K,7); rbox(d,x-32,y-14,x+32,y+14,CRM,6); d.polygon([(x-6,y+13),(x+8,y+13),(x-2,y+24)],fill=CRM); d.line([(x-24+k*4,y+(6*math.sin(k*2.4+f))*w) for k in range(13)],fill=VIO,width=3)
    if t>=2.0: x,y=204,142; rbox(d,x-30,y-16,x+30,y+16,K,7); rbox(d,x-28,y-14,x+28,y+14,CRM,6); d.polygon([(x-8,y+13),(x+6,y+13),(x+2,y+24)],fill=CRM); c.put(heart_mask(x,y,8+(f%4==0)),ORG)

# ---------------------------------------------------------------- one picture, two worlds, still 16 colours
def opening(t,T):
    f=int(t*8+1e-6); w=[]
    for night in (0,1):
        c=C()
        if not night: a=CLS.copy(); a[YY>232]=CLS[YY>232]; c.a=a; c._im(); clock(c.d,54,112,27,t)
        else:
            a=np.full((H,W),1,np.uint8); a[(noise(XX,YY,30,3)>.6)&(BAY<.4)]=4; wx=(XX>164)&(XX<256)&(YY>84)&(YY<190); a[wx]=13; a[wx&(noise(XX+f*.5,YY*2,26,8)>.56)]=1
            for i in range(14): a[88+(i*37)%92,168+(i*53)%86]=CRM
            a[wx&(np.hypot(XX-222,YY-116)<17)&~(np.hypot(XX-214,YY-111)<15)]=CRM; fr=wx&~((XX>169)&(XX<251)&(YY>89)&(YY<185)); a[fr]=11; c.a=a; c._im(); c.put(edge(wx),K)
        j=(1,-1)[f%2]*(t>.3); bust(c,135+j,216,1.12,f,(0,1) if not night else ((4,-1),(-4,0))[(f//4)%2],11,1.2,"teeth" if not night else "wob","girl",6,blink=False); d=c.d
        for k in range(2): u=((t*1.1+k*.5)%1); sweat(d,(78,194)[night]+k*4,176+u*56,1.1)
        siren(d,(34,236)[night],312,True,f+night*3,1.15); w.append(c.arr().astype(int)+16*night)
    s=135; g=np.where(XX<s,w[0],w[1]); e=np.abs(XX-s-3*np.sign(np.sin(YY/9))*1.0); g[e<4]=0; g[e<2]=9
    c=C(); c.d.rectangle((0,0,W,H),fill=200); d=c.d
    for x,s_,cc,t0 in ((66,"استرس",ORG,.0),(204,"اضطراب",VIO,.45)):
        if t>=t0: badge(d,x,round(44+22*ease((t-t0)/.2)),s_,cc)
    return c,g
def merge16():
    """32 palette entries (day + night) -> the best 16, with the text colours pinned."""
    P=np.array(OUTP+NIT,float).reshape(32,3); wt=np.zeros(32)
    for fn,t in ((opening,1.),(compare,3.)): wt+=np.bincount(fn(t,0)[1].ravel(),minlength=32)
    pin=[0,3,9,10,14,15]; cen=list(P[pin]); 
    while len(cen)<16: q=np.min([((P-k)**2).sum(1) for k in cen],0)*wt**.5; cen.append(P[q.argmax()])
    cen=np.array(cen)
    for _ in range(12):
        i=((P[:,None]-cen[None])**2).sum(2).argmin(1)
        for k in range(len(pin),16):
            if (i==k).any(): cen[k]=np.average(P[i==k],axis=0,weights=wt[i==k]+1)
    i=((P[:,None]-cen[None])**2).sum(2).argmin(1); order=[j for j in range(16) if j not in pin]; new=np.zeros((16,3)); slot={}
    for k,j in enumerate(pin): new[j]=cen[k]; slot[k]=j
    for k,j in zip(range(len(pin),16),order): new[j]=cen[k]; slot[k]=j
    return np.array([slot[k] for k in i],np.uint8),[int(v) for v in new.ravel()]
_duo=None
def draw(i,t):
    global _duo
    T=T0[i]+t; f=int(t*8+1e-6)
    if i in (0,6):
        if _duo is None: _duo=merge16()
        lut,pal=_duo; o,g=(opening if i==0 else compare)(t,T); a=lut[g]; v=o.arr(); a[v!=200]=v[v!=200]; c=C(); c.a=a; c._im()
    elif i in (2,5): c=(body2 if i==2 else loopbrain)(t,T); pal=BODY
    else: c=C(); (exam if i==1 else after if i==3 else nightroom if i==4 else therapy)(c,t,f); pal=(NITR if f%4<2 else NIT) if i==4 else OUTP
    d=c.d
    if i in (1,2,3,4,5): tape(d,*{1:("روز امتحان","play"),2:("داخل بدن","play"),3:("نیم ساعت بعد","ff"),4:("همون شب","ff"),5:("داخل مغز","play")}[i],**({"y":124} if i==2 else {}))
    capt(c.d,T); a=np.array(c.im); n=round(t*30)
    if i in (2,4,7) and n<4:
        r=random.Random(n+i)
        for _ in range(9): y=r.randrange(H-14); h=r.randrange(3,14); a[y:y+h]=np.roll(a[y:y+h],r.randrange(-26,27),1); a[y,::2]=CRM
    im=Image.fromarray(a); im.putpalette(pal); return im
