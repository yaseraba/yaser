"""«Why do we need to pee all the time these days?» (cold-induced diuresis): 52.5 s comedy with a Persian voice-over.
Same engine as cold.py. Captions and gags are driven by the word times of the voice; the silent gaps are visual jokes."""
import json
import anxiety as A
from anxiety import *
from anxiety import _tape
from cold import STREET, snow, flake
BLU_=14; A.DARKTXT.update((GLD,BLU_))
A.WORDS[:]=[tuple(w) for w in json.load(open(f"{D}/assets/pee_words.json"))]; VO0=0
T0=[0,2.75,4.9,9.2,12.5,17.15,20.8,24.05,29.7,31.8,35.5,39.9,43.7,45.1,47.45,52.5]; A.T0=T0; SHOTS=list(zip(T0[:-1],T0[1:])); B_=BLU_
A.PAGES[:]=[[[("چرا",0),("این",0),("روزا",0)],[("همش",1),("جیش",GLD),("داریم؟",0)]],
 [[("هوا",0),("که",0),("سرد",1),("میشه",0)]],[[("بدنت",0),("داد",0),("می‌زنه:",0)]],[[("خون!",1),("بیا",0),("وسط!",0)]],
 [[("انگشتا؟",1)]],[[("فعلاً",0),("مهم",0),("نیستن!",0)]],
 [[("حالا",0),("وسطِ",0)],[("بدنت",0),("میشه",0)]],[[("متروی",0),("هفتِ",1),("صبح!",1)]],
 [[("کلیه‌هات",GLD),("میگن:",0)]],[[("اوه",1),("اوه!",1)]],[[("چقدر",0),("آبِ",B_),("اضافه",0),("داریم!",0)]],
 [[("نداریم",1),("بابا!",1)]],[[("فقط",0),("جاش",0)],[("عوض",GLD),("شده!",0)]],
 [[("ولی",0),("کلیه",GLD)],[("گوش",0),("نمیده",1)]],[[("شیر",0),("رو",0),("تا",1),("ته",1)],[("باز",0),("می‌کنه!",0)]],
 [[("حالا",0),("آبجو",GLD),("هم",0),("خوردی؟",0)]],[[("الکل",1)]],[[("نگهبانِ",0),("آب",B_),("رو",0)],[("می‌خوابونه!",0)]],
 [[("تازه",0)]],[[("گرمت",1),("هم",0),("نمی‌کنه",0)]],[[("فقط",0),("گولت",1),("می‌زنه!",0)]],
 [[("پس",0),("لباسِ",0),("گرم",1),("بپوش",0)]],[[("جیشتم",GLD),("نگه",0),("ندار",0)]],[[("زود",0),("باش!",0)]],[[("بدو",0),("بدو",0),("بدو!",1)]],
 [[("آخیش!",GLD)]],[[("عه!",1)]],[[("دوباره؟!",1)]]]
_n=[sum(len(l) for l in p) for p in A.PAGES]; assert sum(_n)==len(A.WORDS),(sum(_n),len(A.WORDS)); A.PG[:]=A._pages(); PG=A.PG
PEND=[A.WORDS[sum(_n[:k+1])-1][2] for k in range(len(_n))]
w0=lambda s,n=0:W0(s.replace("\u200c",""),n)
def captn(d,T):
    i=max([0]+[k for k,p in enumerate(PG) if T>=p[0]])
    if T<PEND[i]+.55: A.capt(d,T)
#            0      1      2      3      4      5      6      7      8      9      10     11     12     13     14     15
OUT=hexp("171a26 4a78a0 7c2c30 6c78ac 1f5a58 38907c c4694c e59a70 f6c89c fbf4e4 f2cc48 a86e3a 46282c 9fd4e6 58b4f4 ee5a3a")
INN=hexp("0b0f1e 14213c 3a1230 6a70ac 6c2450 a83c6c d8647c f49ca0 22506e fbeed2 f4c840 a8602c 2f7f5c 8adcc0 4aaef4 ee4c4c")
fa=lambda n:"".join("۰۱۲۳۴۵۶۷۸۹"[int(q)] for q in str(int(n)))

# ---------------------------------------------------------------- tools
def mline(p,w):
    im=Image.new("L",(W,H),0); d=ImageDraw.Draw(im); p=[(float(x),float(y)) for x,y in p]; d.line(p,fill=255,width=max(1,round(2*w)),joint="curve")
    for x,y in p: d.ellipse((x-w,y-w,x+w,y+w),fill=255)
    return np.array(im)>127
def ell(cx,cy,a,b): return ((XX-cx)/a)**2+((YY-cy)/b)**2<1
def limb(c,p,w,cols):
    m=mline(smooth_line(p) if len(p)>2 else p,w); x=[q[0] for q in p]; c.put(m,flat(.75-(XX-min(x))/(max(x)-min(x)+w*4)*.4+(noise(XX,YY,9,4)-.5)*.3,cols,.2)); c.put(edge(m),K)
def shape(c,m,v,cols,soft=.3): c.put(m,flat(v,cols,soft)); c.put(edge(m),K)
def bg(c,cols,seed=5,s=40): n=noise(XX,YY,s,seed); a=np.full((H,W),cols[0],np.uint8); a[n>.5]=cols[1]; a[(n>.43)&(n<=.5)&(BAY<.5)]=cols[1]; a[np.abs(((noise(XX,YY,s*.8,seed+6)*5)%1)-.5)<.025]=cols[2]; c.a=a; c._im()
def burst(c,cx,cy,f,c1,c2,n=9): a=c.arr(); an=np.arctan2(YY-cy,XX-cx); a[:]=np.where(((an*n/math.pi+f*.25)%2)<1,c1,c2); c.a=a; c._im()
def eyes(d,x,y,r,f,mood,look=(0,0),gap=.36,ink=K):
    """One small face for every organ in the cast."""
    if mood!="sleep" and f%23==7: mood_="blink"
    else: mood_=mood
    for s in (-1,1):
        ex,ey=x+s*r*gap,y; w=r*(.27 if mood=="shock" else .21)
        if mood_ in ("sleep","blink"): d.arc((ex-w,ey-w*.6,ex+w,ey+w),10,170,fill=ink,width=2); continue
        if mood_=="bliss": d.arc((ex-w,ey-w*.6,ex+w,ey+w),190,350,fill=ink,width=2); continue
        if mood_=="squeeze": d.line([(ex-s*-w,ey-w*.8),(ex-s*w*.6,ey),(ex+s*w,ey+w*.8)],fill=ink,width=2); continue
        d.ellipse((ex-w,ey-w*1.15,ex+w,ey+w*1.15),fill=CRM,outline=K); q=w*(.35 if mood=="shock" else .5); a,b=ex+look[0]*w*.4,ey+look[1]*w*.4; d.ellipse((a-q,b-q,a+q,b+q),fill=K)
        u,v={"shock":(1.9,1.9),"angry":(1.0,2.0),"sad":(2.1,1.2),"happy":(1.7,1.7),"cool":(1.5,1.7)}.get(mood,(1.7,1.7)); d.line((ex-s*w,ey-w*u,ex+s*w*1.1,ey-w*v),fill=ink,width=max(2,round(r*.07)))
    X,Y=x,y+r*.42; q=r*.2
    if mood=="shock": d.ellipse((X-q*.9,Y-q*.7,X+q*.9,Y+q*1.4),fill=2,outline=K)
    elif mood in ("happy","bliss","cool"): d.chord((X-q*1.5,Y-q*1.4,X+q*1.5,Y+q),10,170,fill=CRM,outline=K)
    elif mood in ("sad","squeeze"): d.line([(X+k*q*.55,Y+(1.5 if (k+f)%2 else -1.5)) for k in range(-2,3)],fill=ink,width=2)
    elif mood=="angry": d.chord((X-q*1.4,Y-q*.3,X+q*1.4,Y+q*1.9),190,350,fill=2,outline=K)
    elif mood=="sleep": d.ellipse((X-q*.5,Y-q*.2,X+q*.5,Y+q*.8),fill=2,outline=K)
def hud(d,v,f):
    """The running gag: how full is the bladder."""
    x0,x1,y=96,256,34; al=v>=95; j=(1,-1)[f%2] if al else 0
    rbox(d,x0-48+j,y-13,x1+4+j,y+14,K,5); d.rectangle((x0+j,y-8,x1-40+j,y+9),fill=1); w=(x1-42-x0-2)*min(v,100)/100; d.rectangle((x0+2+j,y-6,x0+2+w+j,y+7),fill=(ORG if al and f%2 else GLD)); d.line((x0+3+j,y-4,x0+2+w+j,y-4),fill=CRM)
    text(d,x0-24+j,y+6,"مثانه",15,CRM,None); d.text((x1-18+j,y+1),fa(v)+"٪",font=font(17,"Black"),fill=ORG if al else GLD,anchor="mm")

# ---------------------------------------------------------------- the hero
SK=[2,6,7,7,8,8]
def face(c,hx,hy,z,f,eye="wide",mouth="teeth",look=(0,0),cold=1,hat=False,red=False):
    P=lambda l:[(hx+x*z,hy+y*z) for x,y in l]; lx,ly=(XX-hx)/z,(YY-hy)/z; R=lambda v:v*z; lw=max(1,round(2.4*z))
    for s in (-1,1): m=ell(hx+R(s*43),hy+R(6),R(9),R(12)); c.put(m,(ORG if cold else 7)); c.put(edge(m),K)
    m=mask_poly(smooth(P([(-42,-24),(-28,-50),(0,-57),(28,-50),(42,-24),(42,16),(33,44),(14,58),(-14,58),(-33,44),(-42,16)]),5)); shape(c,m,.95-np.hypot(lx+14,ly+8)/92+(noise(lx+99,ly+99,20,4)-.5)*.12,SK)
    st=m&(ly>24)&(np.hypot(lx/16,(ly-36)/9)>1)&(BAY<.34); c.put(st,11)
    for s in (-1,1): c.put(m&(np.hypot((lx-s*28)/10,(ly-20)/7)<1)&(BAY<(.8 if red else .5)),ORG)
    c.put(edge(m),K)
    if not hat:
        q=mask_poly(smooth(P([(-45,-6),(-50,-34),(-34,-62),(-4,-74),(22,-70),(16,-62),(42,-56),(50,-30),(45,-6),(40,-26),(24,-36),(-4,-30),(-30,-36),(-40,-24)]),5)); c.put(q,flat(.5+.3*np.sin(lx/5+ly/9)-(ly+50)/200,[K,12,12,11],.3)); c.put(edge(q),K)
    d=c.d
    for s in (-1,1):
        ex,ey=hx+R(s*18),hy-R(3); w=R(10)
        if eye=="wide": h=R(13); d.ellipse((ex-w*1.05,ey-h,ex+w*1.05,ey+h),fill=CRM,outline=K); a,b=ex+R(look[0]),ey+R(look[1]); r=R(3.6); d.ellipse((a-r,b-r,a+r,b+r),fill=K)
        elif eye=="norm": h=R(9); d.ellipse((ex-w,ey-h,ex+w,ey+h),fill=CRM,outline=K); a,b=ex+R(look[0]),ey+R(look[1]); r=R(4.6); d.ellipse((a-r,b-r,a+r,b+r),fill=12); d.rectangle((a-r*.5,b-r*.6,a-r*.5+1,b-r*.6+1),fill=CRM)
        elif eye=="half": h=R(8); d.ellipse((ex-w,ey-h,ex+w,ey+h),fill=CRM,outline=K); a=ex+R(look[0]); r=R(4.2); d.ellipse((a-r,ey-r+R(1),a+r,ey+r+R(1)),fill=12); d.pieslice((ex-w,ey-h,ex+w,ey+h),180,360,fill=7,outline=K)
        elif eye=="shut": d.line([(ex-s*w,ey-R(6)),(ex+s*R(4),ey+R(1)),(ex-s*w,ey+R(7))],fill=K,width=lw+1)
        elif eye=="bliss": d.arc((ex-w,ey-R(6),ex+w,ey+R(8)),190,350,fill=K,width=lw+1)
        by=ey-R(20 if eye=="wide" else 15); t_={"wide":(-3,2),"shut":(5,-3),"norm":(-2,1),"half":(0,-1),"bliss":(0,1)}[eye]; d.line((ex-s*R(11),by+R(t_[0]),ex,by-R(2),ex+s*R(11),by+R(t_[1])),fill=K,width=max(3,round(5.5*z)),joint="curve")
    d.ellipse((hx-R(9),hy+R(1),hx+R(9),hy+R(19)),fill=ORG if cold else 7,outline=K); d.rectangle((hx-R(5),hy+R(4),hx-R(5)+max(1,R(2)),hy+R(4)+max(1,R(2))),fill=CRM)
    x,y=hx,hy+R(38)
    if mouth=="teeth":
        j=R(1.5)*(-1)**f; rbox(d,x-R(15),y-R(7)+j,x+R(15),y+R(8)+j,K,3); rbox(d,x-R(13),y-R(5)+j,x+R(13),y+R(6)+j,CRM,2); d.line((x-R(13),y+j,x+R(13),y+j),fill=K); [d.line((x+R(k),y-R(5)+j,x+R(k),y+R(6)+j),fill=K) for k in (-7,0,7)]
    elif mouth=="scream": d.ellipse((x-R(13),y-R(8),x+R(13),y+R(17)),fill=K); d.ellipse((x-R(11),y-R(6),x+R(11),y+R(15)),fill=2); d.ellipse((x-R(7),y+R(5),x+R(7),y+R(15)),fill=ORG); d.rectangle((x-R(7),y-R(5),x+R(7),y-R(1)),fill=CRM)
    elif mouth=="smile": d.chord((x-R(15),y-R(13),x+R(15),y+R(10)),8,172,fill=CRM,outline=K)
    elif mouth=="o": d.ellipse((x-R(6),y-R(4),x+R(6),y+R(9)),fill=2,outline=K)
    elif mouth=="wob": d.line([(x+R(k),y+R(2.5)*(-1)**((k//4+f)%2)) for k in range(-12,13,4)],fill=K,width=lw+1)
    q=mask_poly(smooth(P([(0,19),(12,18),(25,25),(29,32),(16,31),(0,27),(-16,31),(-29,32),(-25,25),(-12,18)]),4)); c.put(q,12); c.put(edge(q),K)                                   # the moustache
    if hat:
        q=mask_poly(smooth(P([(-48,-22),(-44,-62),(-10,-86),(24,-84),(46,-58),(48,-22),(0,-34)]),5)); shape(c,q,.75-(lx+10)/130+.18*np.sin(lx/3.2),[2,ORG,ORG,7],.2)
        q=mask_poly(smooth(P([(-51,-18),(-50,-38),(0,-48),(50,-38),(51,-18),(0,-30)]),5)); shape(c,q,.8-(lx+10)/160+.16*np.sin(lx/2.2),[3,13,CRM,CRM],.2); q=ell(hx+R(4),hy-R(92),R(13),R(13)); shape(c,q,.9-(lx+ly+100)/50,[13,CRM,CRM])
def can(c,x,y,z,a=0.,mood=None,f=0,look=(0,0)):
    ca,sa=math.cos(a),math.sin(a); u=((XX-x)*ca+(YY-y)*sa)/z; v=(-(XX-x)*sa+(YY-y)*ca)/z; m=(np.abs(u)<15)&(np.abs(v)<27); big=(np.abs(u)<15+1.6/z)&(np.abs(v)<27+1.6/z); c.put(big,K)
    c.put(m,flat(.9-np.abs(u+6)/26,[11,GLD,GLD,CRM],.2)); c.put(m&(np.abs(v)>23),3); c.put(m&(np.abs(v)>23)&(u<-2)&(u>-9),CRM); c.put(m&(np.abs(np.abs(v)-22.4)<.8),K)
    b=m&(np.abs(v-(12 if mood else 2))<(8 if mood else 9)); c.put(b,CRM); c.put(m&(np.abs(np.abs(v-(12 if mood else 2))-(8 if mood else 9))<.7),ORG)
    if z>1.3: text(c.d,x-(12 if mood else 2)*z*sa,y+(12 if mood else 2)*z*ca+3*z,"آبجو",round(11*z),ORG,None,"m","Black")
    if mood=="cool":
        d=c.d; X,Y=x+7*z*sa,y-7*z*ca; rbox(d,X-13*z,Y-5*z,X-1*z,Y+4*z,K,3); rbox(d,X+1*z,Y-5*z,X+13*z,Y+4*z,K,3); d.line((X-14*z,Y-4*z,X+14*z,Y-4*z),fill=K,width=max(2,round(2*z))); [d.line((X+s*7*z-3*z,Y+2*z,X+s*7*z+1*z,Y-3*z),fill=3,width=2) for s in (-1,1)]
        d.arc((X-6*z,Y+1*z,X+7*z,Y+10*z),10,140,fill=K,width=max(2,round(1.4*z)))
def dude(c,x,y,f,z=1.,eye="wide",mouth="teeth",look=(0,0),coat=0,beer=True,dance=1.,cross=True,hold=True,lift=0,red=False,cold=1,shut=False):
    """Full figure, feet at y. dance: the pee dance."""
    s=math.sin(f*1.57)*dance; b=-3*abs(math.cos(f*1.57))*dance; P=lambda l:[(x+u*z,y+v*z) for u,v in l]; hp=5*s
    jean=[12,1,1,3]; sh=[4,5,5,13] if not coat else [2,ORG,ORG,7]
    if cross: L=[([(hp+12,-74),(-6+hp*1.4,-42),(-16-4*s,-6)],-16-4*s),([(hp-12,-74),(7+hp*1.4,-44),(15+4*max(0,s),-6-8*max(0,s))],15+4*max(0,s))]
    else: L=[([(hp+11,-74),(13,-40),(14,-6)],14),([(hp-11,-74),(-13,-40),(-14,-6)],-14)]
    for k,(p,fx) in enumerate(L):
        fy=p[-1][1]; m=mask_poly(smooth(P([(fx-9,fy-4),(fx+9,fy-4),(fx+14*(1 if fx>0 else -.6),fy+6),(fx-14*(1 if fx<0 else -.6),fy+6)]),4)); shape(c,m,.6+0*XX,[2,ORG,7]); limb(c,P(p),10*z,jean)
    # right arm behind, then torso, left arm on the belly
    T=[(-26+hp*.3,-138+b),(26+hp*.3,-138+b),(33+hp*.6,-104),(25+hp,-68),(-25+hp,-68),(-33+hp*.6,-104)]; m=mask_poly(smooth(P(T),5)); n=noise(XX,YY,11,6); shape(c,m,.85-(XX-x+30*z)/(110*z)-(YY-y+140*z)/(330*z)+(n-.5)*.35,sh)
    d=c.d
    if coat: d.line([*P([(hp*.3,-134+b),(hp,-68)])],fill=K,width=2); [d.ellipse((x+(hp*.6+5)*z-2,y+v*z-2,x+(hp*.6+5)*z+2,y+v*z+2),fill=GLD,outline=K) for v in (-118,-100,-82)]
    else: d.line([*P([(-24+hp,-74),(24+hp,-74)])],fill=4,width=2); text(d,x+hp*.5*z,y-106*z,"تابستون",round(12*z),CRM,None,"m","Black")
    if hold: q=P([(-28+hp*.3,-130+b),(-46,-102+b),(-6+hp,-82)]); limb(c,q,8*z,sh if coat else SK[1:]); 
    else: q=P([(-28,-130+b),(-42,-104+b),(-38,-76)]); limb(c,q,8*z,sh if coat else SK[1:])
    hx,hy=q[-1]; m=ell(hx,hy,9*z,8*z); shape(c,m,.7+0*XX,SK)
    if not coat: m=mline(P([(-28+hp*.3,-131+b),(-37,-117+b)]),10*z); c.put(m,5); c.put(edge(m),K)
    q=P([(28+hp*.3,-130+b),(48,-108+b),(44+s*2,-134+b-lift)]) if beer else P([(28,-130+b),(44,-106+b),(38,-78)]) if not lift else P([(28,-130+b),(50,-140+b),(56,-170+b+s*3)]); limb(c,q,8*z,sh if coat else SK[1:])
    if not coat: m=mline(P([(28+hp*.3,-131+b),(39,-117+b)]),10*z); c.put(m,5); c.put(edge(m),K)
    hx,hy=q[-1]
    if beer: can(c,hx+3*z,hy-13*z,z*.72,.12+.12*s,f=f)
    m=ell(hx,hy,9*z,8*z); shape(c,m,.7+0*XX,SK); d=c.d; [d.line((hx-5*z,hy+k*z,hx+5*z,hy+k*z),fill=6) for k in (-3,0,3)] if beer else None
    face(c,x+hp*.5*z,y+(-178+b*1.3)*z,z*.70,f,eye,mouth,look,cold,bool(coat),red)
    if coat>1: 
        q=mask_poly(smooth(P([(-30,-146+b),(0,-138+b),(30,-146+b),(34,-130+b),(0,-120+b),(-34,-130+b)]),5)); shape(c,q,.7-(XX-x)/160,[2,GLD,GLD,CRM]); q=mline(P([(16,-126+b),(20,-96+b)]),6*z); c.put(q,GLD); c.put(q&(YY%7<2),ORG); c.put(edge(q),K)
def snowman(c,x,y,z,f,mood="calm",paper_=False,look=0):
    for yy,r in ((-22,26),(-58,19),(-88,14)): m=ell(x,y+yy*z,r*z,r*z*.95); shape(c,m,.95-((XX-x)+(YY-y-yy*z)+r*z)/(4*r*z),[3,13,CRM,CRM])
    d=c.d; hy=y-90*z
    for s in (-1,1): d.ellipse((x+s*5*z-2+look,hy-3,x+s*5*z+2+look,hy+2),fill=K); d.line((x+s*13*z,y-60*z,x+s*34*z,y-(74+4*math.sin(f+s))*z),fill=12,width=max(2,round(3*z))); mood=="judge" and d.line((x+s*2*z,hy-6*z,x+s*9*z,hy-(9 if s>0 else 5)*z),fill=K,width=2)
    d.polygon([(x-1,hy+1),(x-1,hy+6*z),(x-15*z,hy+5*z)],fill=ORG,outline=K); d.line((x-3*z,hy+9*z,x+5*z,hy+9*z),fill=K,width=2); [d.ellipse((x-2,y-v*z-2,x+2,y-v*z+2),fill=K) for v in (64,52,28,16)]
    d.rectangle((x-15*z,hy-15*z,x+15*z,hy-11*z),fill=K); d.rectangle((x-10*z,hy-31*z,x+10*z,hy-13*z),fill=K); d.rectangle((x-9*z,hy-18*z,x+9*z,hy-15*z),fill=ORG)
    if paper_: X,Y=x-26*z,y-60*z; d.polygon([(X-19*z,Y-13*z),(X,Y-10*z),(X+19*z,Y-13*z),(X+19*z,Y+13*z),(X,Y+16*z),(X-19*z,Y+13*z)],fill=CRM,outline=K); d.line((X,Y-10*z,X,Y+16*z),fill=3); [d.line((X+s*4*z,Y+(k*5-6)*z,X+s*16*z,Y+(k*5-7)*z),fill=3) for k in range(4) for s in (-1,1)]
def street(c,f,shift=0,n=60):
    c.a=np.roll(STREET,int(shift),1) if shift else STREET.copy(); c._im()
def temp_sign(d,x,y): rbox(d,x-29,y-15,x+29,y+15,K,4); rbox(d,x-27,y-13,x+27,y+13,1,3); d.text((x,y+1),"۱۰°-",font=font(20,"Black"),fill=CRM,anchor="mm")

# ---------------------------------------------------------------- shots
def p1(c,t,f):
    street(c,f); snowman(c,38,352,.95,f,look=2); dude(c,146,356,f,1.12,"wide" if t<1.7 else "shut","teeth",(0,0) if f%8<4 else (-3,0)); d=c.d; snow(d,f,46); temp_sign(d,232,84); hud(d,min(99,86+t*5),f)
    for k in range(2): u=(t*1.3+k*.5)%1; sweat(d,146+(-46,50)[k],140+u*46,1)
def p2(c,t,f):
    """Zoom on the face, then the whole street hears it."""
    if t<1.25:
        burst(c,135,210,f,ORG if f%2 else GLD,2 if f%2 else ORG); j=(3,-3)[f%2]; m=mask_poly(smooth([(40,350),(64,306),(108,290),(162,290),(206,306),(230,350),(236,480),(34,480)],5)); shape(c,m,.7-(XX-60)/400,[4,5,5,13]); face(c,135+j,212,1.62+.1*ease(t/.2),f,"wide","scream",(0,0)); d=c.d
        text(d,135,76,"دارم می‌ترکم!",34,CRM,K,"m","Black"); [sweat(d,(34,238,48,226)[k],130+((t*2+k*.27)%1)*110,1.6) for k in range(4)]
    else:
        street(c,f); snowman(c,58,352,1.25,f,"judge",look=4); dude(c,186,356,0,1.12,"wide","wob",(-5,1),dance=0); d=c.d; snow(d,f,46); hud(d,99,f); bubble(d,72,176,"زشته آقا!",18,(58,226))
CO=(135,190)
def human(c,ox,oy,s,u,f,shiver=True):
    """Standing body; warmth (red) withdraws towards the core as u goes 0 -> 1."""
    j=(1 if f%2 else -1)*(u>.6)*shiver; Q=lambda l,k=0:[(ox+(x*s)+k*j,oy+y*s) for x,y in l]
    paths=[Q([(sg*20,-58),(sg*40,-20),(sg*52,18)],1) for sg in (-1,1)]+[Q([(sg*11,14),(sg*14,58),(sg*16,104)],1) for sg in (-1,1)]
    m=mask_poly(smooth(Q([(-24,-68),(24,-68),(28,-40),(20,-8),(24,22),(0,30),(-24,22),(-20,-8),(-28,-40)]),5))|ell(ox,oy-90*s,16*s,19*s)|mline(Q([(0,-76),(0,-60)]),8*s)
    for k,p in enumerate(paths): m|=mline(p,(8.5 if k<2 else 11)*s)
    for sg in (-1,1): m|=ell(ox+sg*53*s+j,oy+24*s,9*s,10*s)|ell(ox+sg*20*s+j,oy+108*s,14*s,7*s)
    dd=np.minimum(np.hypot((XX-ox),(YY-oy+30*s)/1.05),np.hypot(XX-ox,(YY-oy+90*s))+12*s)/s; R=150-100*u; v=(R-dd)/26; warm=v+(BAY-.5)*1.2>0
    n=noise(XX,YY,14,5); c.put(m,flat(.55+(n-.5)*.8-(XX-ox)/(200*s),[1,8,3,3],.3)); c.put(m&warm,flat(.62+(n-.5)*.7-(dd/190),[2,5,ORG,ORG,7],.3)); 
    e=m&~erode(m,2); c.put(e,13 if u<.5 else CRM); c.put(edge(m),K); return paths
def p3(c,t,f):
    bg(c,(K,1,1)); a=c.arr(); a[(XX%18<1)|(YY%18<1)]=1; c.a=a; c._im(); tk=w0("خون")-4.9; u=ease((t-tk+.1)/1.3); ps=human(c,135,218,1.14,u,f); d=c.d
    for i in range(44):                                                                   # red cells hurry home
        p=smooth_line(ps[i%4]); q=(i*.137+t*(.22 if t<tk else 1.0))%1; q=1-q; 
        if u>.92 and i%3: continue
        x,y=p[int(q*(len(p)-1))]; o=((i*7)%9-4); d.ellipse((x+o-3,y-3,x+o+3,y+3),fill=ORG,outline=2); d.point((x+o-1,y-1),fill=CRM)
    z=1+.18*abs(math.sin(t*(5 if t<tk else 9))); hx,hy=135,180; c.put(heart_mask(hx,hy,21*z),K); c.put(heart_mask(hx,hy,18*z),ORG); d=c.d; eyes(d,hx,hy-3,20,f,"angry" if t>tk-.7 else "happy")
    if t<tk-.65:
        for i in range(8): x=(i*67+f*6)%300-15; y=70+(i*53+f*9)%260; flake(d,x,y,8,13,1,f*.1+i)
        text(d,216,130,"بررر!",24,13,K,"m","Black")
    if t>=tk-.03:
        q=min(1,(t-tk+.03)/.12); bubble(d,135,round(76-6*q),"خون! بیا وسط!",round(16+6*q),None,ORG,(f%2)*2)
        for k in range(3): r=30+((f*6+k*17)%52); d.arc((hx-r,hy-r,hx+r,hy+r),-30,30,fill=GLD,width=2); d.arc((hx-r,hy-r,hx+r,hy+r),150,210,fill=GLD,width=2)
def p4(c,t,f):
    """A frozen hand: each finger has an opinion."""
    a=c.arr(); a[:]=1; a[(noise(XX,YY,34,3)>.55)&(BAY<.5)]=3; c.a=a; c._im(); d=c.d; j=(1,-1)[f%2]; q=t+9.2-w0("نیستن")-.55
    for i in range(14): flake(d,(i*61+f*2)%290-8,(i*47+f*4)%370,7+i%4,13,1,i+f*.05)
    F=[((66,268),(34,214),13,-.5),((92,238),(78,122),14,-.1),((128,230),(126,96),15,0),((164,236),(174,116),14,.1),((198,256),(220,164),12,.25)]; ice=[1,3,13,13,CRM]
    m=mask_poly(smooth([(78,250),(135,226),(196,240),(206,300),(188,350),(182,500),(98,500),(94,350),(64,300)],6)); shape(c,m,.75-(XX-70)/260+(noise(XX,YY,16,4)-.5)*.4,ice)
    for k,(b,tp,w,an) in enumerate(F):
        jj=j*(1 if k%2 else -1); m=mline([b,(tp[0]+jj,tp[1])],w); c.put(m,flat(.95-(XX-tp[0]+w)/(w*3.4)-(YY-tp[1])/500,ice,.3)); c.put(edge(m)&(YY<b[1]-4),K); d=c.d
        x,y=tp[0]+jj,tp[1]; d.arc((x-w+4,y-w+2,x+w-4,y+8),190,350,fill=CRM,width=3); mood=("sad","shock","angry","shock","sad")[k] if q>0 else ("sad","squeeze","sad","squeeze","sad")[k]; eyes(d,x,y+18,w*1.75,f+k*5,mood,(0,1))
        for s in range(2): d.line((x-w+4+s*7,y+48+s*7,x-w+10+s*7,y+47+s*7),fill=3)
        if k!=2: d.polygon([(x-5,y-w+2),(x+5,y-w+2),(x,y-w-9)],fill=CRM,outline=K)
    if q>0: bubble(d,84,58,"پس ما چی؟!",19,(80,104),ORG,j)
    if q>.55: bubble(d,204,72,"نامرد!",17,(176,100),0,-j)
def rbc(c,x,y,r,f,seed=0,mood="squeeze",sq=0.,look=(0,0)):
    a,b=r*(1+sq),r*(1-sq*.6); m=ell(x,y,a,b); c.put(ell(x,y,a+1.6,b+1.6),K); c.put(m,flat(.95-((XX-x)+(YY-y)+r)/(3.4*r),[2,ORG,ORG,7],.2)); d=c.d; d.arc((x-a*.62,y-b*.55,x+a*.62,y+b*.75),20,160,fill=2,width=2); eyes(d,x,y-r*.15,r*1.05,f+seed*3,mood,look)
def p5(c,t,f):
    """Rush hour."""
    a=c.arr(); a[:]=6; a[(XX%26<1)|(YY%16<1)]=5; a[(noise(XX,YY,34,3)>.6)&(BAY<.3)]=7; a[YY>330]=1; a[(YY>330)&(YY<338)]=GLD; a[(YY>328)&(YY<=330)]=K; c.a=a; c._im(); d=c.d; arr=ease(t/.55); X=round(-300*(1-arr)); tm=w0("متروی")-12.5; q=t+12.5-w0("صبح"); bob=(1,0)[f%2]*(arr>=1)
    d.rectangle((X-12,82,X+282,330),fill=K); d.rectangle((X-12,85,X+282,327),fill=3); d.rectangle((X-12,92,X+282,120),fill=13); d.rectangle((X-12,300,X+282,308),fill=ORG)
    rbox(d,X+54,91,X+216,121,K,3); ro=(t*60)%400; txt="ایستگاهِ وسطِ بدن"; text(d,X+135,112,txt,18,GLD,None,"m","Black")
    d.rectangle((X+30,126,X+240,326),fill=K); d.rectangle((X+33,129,X+237,323),fill=2)
    if arr>.2:
        P=[(58,152),(100,146),(144,150),(188,146),(220,158),(48,192),(86,186),(128,190),(170,186),(212,196),(62,232),(106,228),(150,230),(192,234),(224,238),(52,272),(94,268),(136,272),(180,272),(218,278),(70,306),(114,308),(158,308),(200,310)]
        for i,(x,y) in enumerate(P): rbc(c,X+x+math.sin(f*1.1+i)*1.5,y+math.cos(f*1.3+i*2)*1.5,24,f,i,("squeeze","shock","sad","squeeze","angry")[i%5],.12*math.sin(f*.8+i),(math.sin(i),0))
        d=c.d; cl=ease((t-tm-.1)/.5)*.16+(.02*(f%2)); w=102*(.12+cl)                                         # doors that cannot close
        for s in (-1,1):
            x0,x1=(X+33,X+33+w) if s<0 else (X+237-w,X+237); d.rectangle((x0,129,x1,323),fill=13,outline=K); d.rectangle((x0+(4 if s<0 else 6),142,x1-(6 if s<0 else 4),230),fill=1,outline=K) if w>16 else None
        a=c.arr(); a[(YY<82)]=np.where(a[YY<82]==0,K,a[YY<82]); c.a=a; c._im()
        for k,(x,y) in enumerate(((X+62,250),(X+205,206))): m=mline([(x,y),(x+(-26 if k==0 else 28),y+10+4*math.sin(f+k))],6); c.put(m,ORG); c.put(edge(m),K)
    if t>tm-.7: 
        u=ease((t-tm+.7)/.5); x=300-62*u-8*(f%2)*(u>=1); rbc(c,x,262,31,f,3,"angry",-.08,(-1,0)); m=mline([(x-22,262),(x-42,250)],7); c.put(m,ORG); c.put(edge(m),K); m=mline([(x-20,280),(x-42,284)],7); c.put(m,ORG); c.put(edge(m),K)          # one more pushes in
    d=c.d
    if q>.5: bubble(d,92,56,"آقا هُل نده!",18,(100,132),0,(f%2))
    elif t<1.3 and arr>=1: text(d,135,66,"دینگ دینگ!",22,CRM,K,"m","Black")
def kidney(c,x,y,r,sg,f,mood,look=(0,0),hat=True,wob_=0):
    P=[(-.35,-1),(.25,-.96),(.6,-.6),(.42,-.2),(.26,0),(.42,.25),(.6,.62),(.2,1),(-.4,1),(-.85,.55),(-.98,0),(-.85,-.55)]; m=mask_poly(smooth([(x-sg*u*r*(1+.03*math.sin(f+v*3)*wob_),y+v*r*1.15) for u,v in P],6)); c.put(mask_dil3(m),K); shape(c,m,.95-np.hypot(XX-x+r*.4,YY-y+r*.6)/(2.1*r)+(noise(XX,YY,13,7)-.5)*.25,[2,5,5,6,6,7]); d=c.d; X=x+sg*r*.28
    eyes(d,X,y-r*.12,r*.98,f,mood,look)
    if hat: hx,hy=x+sg*r*.05,y-r*1.02; q=(YY<hy+1)&ell(hx,hy,r*.62,r*.52); shape(c,q,.9-(XX-hx+r*.5)/(1.7*r),[11,GLD,GLD,CRM]); d=c.d; d.rectangle((hx-r*.78,hy-1,hx+r*.78,hy+4),fill=GLD,outline=K); d.line((hx,hy-r*.5,hx,hy-2),fill=11,width=3)
def mask_dil3(m): q=np.pad(m,2); return np.any([q[2+i:q.shape[0]-2+i,2+j:q.shape[1]-2+j] for i,j in ((-2,0),(2,0),(0,-2),(0,2),(-1,-1),(1,1),(-1,1),(1,-1),(0,0))],0)
def pipe(d,p,w,cc,o=K): d.line(p,fill=o,width=w+4,joint="curve"); d.line(p,fill=cc,width=w,joint="curve")
def dial(d,x,y,r,v,f):
    d.ellipse((x-r-3,y-r-3,x+r+3,y+r+3),fill=K); d.ellipse((x-r,y-r,x+r,y+r),fill=3); d.ellipse((x-r+4,y-r+4,x+r-4,y+r-4),fill=CRM,outline=K)
    for a0,a1,cc in ((150,240,13),(240,310,GLD),(310,390,ORG)): d.arc((x-r+7,y-r+7,x+r-7,y+r-7),a0,a1,fill=cc,width=7)
    a=math.radians(150+240*v+(4 if f%2 else -4)*(v>.8)); d.line((x,y,x+(r-13)*math.cos(a),y+(r-13)*math.sin(a)),fill=K,width=4); d.ellipse((x-5,y-5,x+5,y+5),fill=ORG,outline=K); text(d,x,y+r*.62,"خونِ وسط",13,K,None,"m","Black")
def p6(c,t,f):
    bg(c,(2,4,5)); d=c.d; to=w0("اوه")-17.15; v=min(1,.25+.75*ease((t-.1)/(to))); q=t+17.15-w0("اضافه")
    pipe(d,[(135,60),(135,170),(135,480)],26,ORG); pipe(d,[(135,232),(84,232)],12,ORG); pipe(d,[(135,232),(186,232)],12,ORG)
    for i in range(12): y=(i*37+f*11)%420+60; x=135+((i*5)%15-7); d.ellipse((x-4,y-3,x+4,y+3),fill=2 if i%2 else 7)
    sh=t>to-.1; j=(f%2)*2*sh
    for sg,x in ((1,62),(-1,208)): pipe(d,[(x+sg*14,266),(x+sg*22,320),(x+sg*30,480)],9,GLD); kidney(c,x-j*sg,236-(8*abs(math.sin(f*.8)) if sh else 0),44,sg,f+(sg>0)*4,"shock" if sh else "happy",(sg,-1.4)); d=c.d
    dial(d,135,126,44,v,f)
    if sh:
        siren(d,40,112,True,f,1.0); siren(d,230,112,True,f+3,1.0); [sweat(d,x,190+((t*1.6+x*.01)%1)*50,1.2) for x in (20,250)]
    if t>w0("آب")-17.15: bubble(d,56,326,"آب اضافه‌ست!",15,(62,284),0,f%2); 
    if t>w0("آب")-17.15+.55: bubble(d,212,326,"خالیش کن!",15,(208,284),0,-(f%2))
def bottle(d,x,y,f): 
    d.rounded_rectangle((x-23,y-40,x+23,y+38),8,fill=K); d.rounded_rectangle((x-20,y-37,x+20,y+35),6,fill=CRM); d.rectangle((x-9,y-50,x+9,y-38),fill=K); d.rectangle((x-20,y-14,x+20,y+30),fill=ORG); d.rounded_rectangle((x-20,y+20,x+20,y+35),6,fill=ORG); d.line([(x-20+k*8,y-14+(1 if (k+f)%2 else -1)) for k in range(6)],fill=7,width=2); [d.line((x+10,y-28+k*10,x+19,y-28+k*10),fill=K) for k in range(6)]
def p7(c,t,f):
    a=c.arr(); a[:]=np.where(XX<135,1,8); a[(noise(XX,YY,34,3)>.55)&(BAY<.35)]=K; a[np.abs(XX-135)<2]=K; c.a=a; c._im(); tn=w0("فقط")-20.8; e=ease((t-tn-.1)/.9)
    human(c,204,164,.72,0,f,False); human(c,66,164,.72,e if t>.0 else 0,f); d=c.d; text(d,204,84,"قبل",21,CRM,K,"m","Black"); text(d,66,84,"بعد",21,CRM,K,"m","Black")
    for x in (66,204): bottle(d,x,304,f); 
    for x in (66,204): rbox(d,x-17,302,x+17,322,K,3); d.text((x,313),"۵ لیتر",font=font(13,"Black"),fill=CRM,anchor="mm",direction="rtl")
    w=1+.12*(f%2)*(t<tn); r=round(20*w); d.ellipse((135-r-2,304-r-2,135+r+2,304+r+2),fill=K); d.ellipse((135-r,304-r,135+r,304+r),fill=GLD); [d.rectangle((135-11,304+v-3,135+11,304+v+2),fill=K) for v in (-6,7)]
    if t<tn: text(d,135,60,"همونه که بود!",25,GLD,K,"m","Black")
    else:
        text(d,135,60,"فقط رفته وسط!",24,GLD,K,"m","Black")
def bladder(c,x,y,r,v,f,mood):
    P=[(-.55,-.95),(0,-1.05),(.55,-.95),(1,-.35),(.95,.35),(.45,.85),(.16,1.1),(.16,1.4),(-.16,1.4),(-.16,1.1),(-.45,.85),(-.95,.35),(-1,-.35)]; m=mask_poly(smooth([(x+a*r*(1+.03*math.sin(f*1.4+b*3)),y+b*r*.92) for a,b in P],6)); c.put(mask_dil3(m),K); shape(c,m,.9-((XX-x)+(YY-y)+r)/(4*r),[4,5,6,7]); e=erode(m,4); c.put(e,2); lv=y+r*.9-(1.8*r*v)+2*np.sin(XX/7+f*.9); c.put(e&(YY>lv),GLD); c.put(e&(YY>lv)&(YY<lv+3),CRM); c.put(e&(YY>lv)&(noise(XX,YY+f*2,9,4)>.68),11); eyes(c.d,x,y-r*.05,r*.95,f,mood,(0,-1) if mood!="shock" else (0,0),ink=CRM if v<.5 else K)
def p8(c,t,f):
    """Kidney does not listen; opens the valve; bladder pays."""
    bg(c,(1,8,K)); d=c.d; ts,tb=w0("شیر")-24.05,w0("باز")-24.05; op=ease((t-ts)/(tb-ts+.3)); fl=max(0,t-tb); fill=min(1,.18+ease(fl/1.9)*.82); r=25+27*fill; bx,by=184,262 if r<40 else 272
    pipe(d,[(104,158),(184,158),(184,236)],22,3); 
    if fl>0:
        d.line([(104,158),(184,158),(184,240)],fill=GLD,width=20,joint="curve"); [d.line((112+((f*13+k*21)%66),151+(k%3)*7,112+((f*13+k*21)%66)+9,151+(k%3)*7),fill=CRM,width=2) for k in range(5)]; [d.line((177+(k%3)*7,168+((f*13+k*19)%56),177+(k%3)*7,176+((f*13+k*19)%56)),fill=CRM,width=2) for k in range(4)]
    kidney(c,66,176+3*math.sin(f*1.57),54,1,f,"cool" if t<ts else "happy",(1,0),False,1); d=c.d; y0=176+3*math.sin(f*1.57)
    d.arc((66-34,y0-76,66+38,y0-4),185,355,fill=K,width=10); d.arc((66-32,y0-74,66+36,y0-6),185,355,fill=GLD,width=5); [(rbox(d,X-9,y0-46,X+9,y0-14,K,5),rbox(d,X-6,y0-43,X+6,y0-17,ORG,4)) for X in (28,104)]
    a=op*7.5; X,Y=144,132; pipe(d,[(144,158),(144,134)],8,3); d.ellipse((X-24,Y-24,X+24,Y+24),outline=K,width=10); d.ellipse((X-22,Y-22,X+22,Y+22),outline=ORG,width=6)
    for k in range(4): q=a+k*1.571; d.line((X,Y,X+20*math.cos(q),Y+20*math.sin(q)),fill=K,width=7); d.line((X,Y,X+19*math.cos(q),Y+19*math.sin(q)),fill=ORG,width=4)
    d.ellipse((X-6,Y-6,X+6,Y+6),fill=GLD,outline=K); 
    if t>ts-.1: m=mline([(100,186),(126,168),(X+19*math.cos(a*.5+2.2),Y+19*math.sin(a*.5+2.2))],7); c.put(m,6); c.put(edge(m),K); d=c.d
    if t<ts:
        for k in range(3): u=(t*.8+k*.33)%1; x=30+k*38+6*math.sin(f+k); text(d,x,112-u*44,"♪",24,GLD,K,"m","Bold") if False else note_(d,x,112-u*44)
        bubble(d,196,74,"لا لا لااا...",18,(112,136))
    j=(2,-2)[f%2]*(fill>.75); bladder(c,bx+j,by,r,fill,f,"sad" if fl<=0 else "shock"); d=c.d
    if fl<=0: up(d,84,322,"مثانه","بی‌خبر از همه‌جا",(172,280),GLD)
    elif fl>1.35: bubble(d,64,300,"بسه دیگه!",19,(146,276),ORG,j); [sweat(d,bx+s*(r+8),by-20+((t*2+s*.3)%1)*40,1.2) for s in (-1,1)] if False else None
def note_(d,x,y):
    d.ellipse((x-6,y+3,x+2,y+10),fill=K); d.ellipse((x-5,y+4,x+1,y+9),fill=GLD); d.line((x+1,y+6,x+1,y-9),fill=K,width=4); d.line((x+1,y+6,x+1,y-8),fill=GLD,width=2); d.line((x+1,y-8,x+8,y-4),fill=GLD,width=3)
def p9(c,t,f):
    burst(c,135,200,f,GLD,7,8); u=ease(t/.25); s=math.sin(f*1.57); d=c.d
    for k in range(9): v=(t*.9+k*.13)%1; x=40+(k*53)%200; r=4+(k%3)*3; d.ellipse((x-r,340-v*260-r,x+r,340-v*260+r),outline=K,width=3); d.ellipse((x-r+1,340-v*260-r+1,x+r-1,340-v*260+r-1),outline=CRM,width=2)
    can(c,135+4*s,212-26*(1-u)*8,2.9,.10*s,"cool",f); d=c.d
    if t>.95: bubble(d,204,92,"سلام داداش!",18,(160,150),0,0)
def guard(c,x,y,f,sleep):
    m=mask_poly(smooth([(x,y-52),(x+22,y-18),(x+30,y+10),(x+18,y+32),(x-18,y+32),(x-30,y+10),(x-22,y-18)],6)); c.put(mask_dil3(m),K); shape(c,m,.95-((XX-x)+(YY-y)+30)/120,[8,B_,B_,13,CRM]); d=c.d; eyes(d,x,y-3,29,f,"sleep" if sleep else "angry",(0,0)); 
    d.pieslice((x-22,y-50,x+22,y-8),180,360,fill=1,outline=K); d.rectangle((x-27,y-31,x+27,y-26),fill=K); d.rectangle((x-5,y-44,x+5,y-34),fill=GLD,outline=K); rbox(d,x-18,y+15,x+18,y+30,K,3); d.text((x,y+23),"ADH",font=font(13,"Black"),fill=GLD,anchor="mm")
def p10(c,t,f):
    """Vasopressin holds the tap shut until alcohol sings it to sleep."""
    a=c.arr(); a[:]=8; a[(XX%30<1)|(YY%22<1)]=1; a[(noise(XX,YY,34,3)>.58)&(BAY<.35)]=1; c.a=a; c._im(); d=c.d; ts=w0("می‌خوابونه")-31.8; sl=t>ts; go=max(0,t-ts-.45)
    pipe(d,[(-10,170),(96,170),(96,206)],30,3); d.line((-10,162,88,162),fill=CRM,width=3); rbox(d,74,200,118,214,K,3); rbox(d,76,202,116,212,GLD,2)
    if go>0: 
        lv=360-ease(go/2.1)*250; w=14+3*math.sin(f*2); m=(np.abs(XX-96-2*np.sin(YY/8+f*2))<w)&(YY>213)&(YY<360); c.put(m,B_); c.put(m&(np.abs(XX-90)<3),CRM); d=c.d
    elif f%8<3: d.ellipse((93,222+(f%8)*22,99,230+(f%8)*22),fill=B_,outline=K)
    d.rectangle((90,136,102,158),fill=K); rbox(d,60,128,132,140,K,4); rbox(d,62,130,130,138,ORG,3)
    tilt=ease((t-ts)/.4)*8; guard(c,96+tilt*.6,92+tilt+(0 if sl else -abs(math.sin(f*.8))*1),f,sl); d=c.d
    s=math.sin(f*1.57); u=ease((t+.1)/.45); X=300-92*u; can(c,X,216+(0 if go<=0 else -min(60,go*0)),1.75,.14*s,"cool",f); d=c.d
    if t>.35 and not sl: bubble(d,196,128,["لالا لالا","گلِ لاله..."],16,(206,166)); 
    if not sl: 
        for k in range(3): v=(t*.7+k*.33)%1; note_(d,176-v*60,150-v*50+6*math.sin(f+k))
    if sl:
        for k in range(3): v=((t-ts)*.7+k*.33)%1; text(d,140+v*34+k*3,84-v*40,"خخخ",round(13+v*10),CRM,K,"m","Black")
    if t<w0("آب",1)-31.8+.2 and t>.25: up(d,84,290,"هورمونِ ADH","نمی‌ذاره آب هدر بره",(70,108),B_)
    if go>0:
        lv=362-ease(go/1.9)*96; m=YY>lv+3*np.sin(XX/15+f*.9)+2*np.sin(XX/6-f); c.put(m,B_); n=noise(XX-f*3,YY*2,22,5); c.put(m&(n>.6),8); c.put(m&(YY<lv+7+3*np.sin(XX/15+f*.9)),13); c.put(m&(np.abs(YY-lv-3*np.sin(XX/15+f*.9)-2*np.sin(XX/6-f))<1.5),CRM); d=c.d
        if go>1.1: X=52; y=lv-10+4*math.sin(f*.9); d.ellipse((X-30,y-9,X+30,y+15),fill=K); d.ellipse((X-27,y-6,X+27,y+12),fill=ORG); d.ellipse((X-12,y-2,X+12,y+7),fill=B_,outline=K); rbc(c,X,y-13,17,f,2,"happy")      # someone enjoys the pool
THL=np.array([K,2,2,2,2,2,ORG,GLD,CRM,2,2,2,K,2,2,GLD],np.uint8)
def p11(c,t,f):
    street(c,f); tg=w0("فقط",1)-35.5; red=t<tg; j=(f%2)*(not red); hx,hy=135+j,206; m=mask_poly(smooth([(40,350),(62,304),(108,286),(162,286),(208,304),(230,350),(236,480),(34,480)],5)); shape(c,m,.75-(XX-60)/400+(noise(XX,YY,16,5)-.5)*.2,[4,5,5,13]); text(c.d,135,336,"تابستون",26,CRM,None,"m","Black") if False else None; m=mask_poly([(118,250),(152,250),(158,292),(135,304),(112,292)]); shape(c,m,.6-(YY-250)/90,[2,6,7])
    face(c,hx,hy,1.38,f,"half" if red else "wide","smile" if red else "wob",(3,0) if red else (0,0),1,False,True); d=c.d; X=232; can(c,X,262,1.5,.12*math.sin(f*1.57)*red,f=f); m=ell(X-2,290,17,15); shape(c,m,.7+0*XX,SK); d=c.d; snow(d,f,50)
    if red:
        if t>.35: bubble(d,88,92,"وای چه گرمه!",19,(116,132),ORG)
        text(d,216,142,"واقعاً؟",18,CRM,K,"m","Black") if t>w0("نمی‌کنه")-35.5-.0 else None
    else:
        u=ease((t-tg)/.35); a=c.arr(); x0=18+0*u; x1=x0+234*u; bx=(XX>x0)&(XX<x1)&(YY>98)&(YY<346); n=noise(XX,YY,20,6); th=THL[a]; th[(th==2)&(n>.6)&(BAY<.4)]=K; a[bx]=th[bx]; c.a=a; c._im(); d=c.d                                    # thermal camera
        d.rectangle((x0-3,95,x1+3,349),outline=K,width=4); d.rectangle((x0-1,97,x1+1,347),outline=CRM,width=2); rbox(d,x0+4,322,x0+100,342,K,3) if u>=1 else None; text(d,x0+52,338,"دوربین حرارتی",13,CRM,None) if u>=1 else None
        if u>=1:
            for k in range(7):
                v=(t*1.2+k*.143)%1; an=-2.9+k*.44; r=78+v*44; x,y=135+r*math.cos(an),200+r*math.sin(an); q=9; e=(x+q*math.cos(an),y+q*math.sin(an)); d.line((x-6*math.cos(an),y-6*math.sin(an),*e),fill=K,width=6); d.line((x-6*math.cos(an),y-6*math.sin(an),*e),fill=ORG,width=3); d.polygon([(e[0]+6*math.cos(an),e[1]+6*math.sin(an)),(e[0]+5*math.cos(an+1.9),e[1]+5*math.sin(an+1.9)),(e[0]+5*math.cos(an-1.9),e[1]+5*math.sin(an-1.9))],fill=ORG,outline=K)
            text(d,135,78,"گرما داره در میره!",23,ORG,K,"m","Black")
def p12(c,t,f):
    tl,tj=w0("لباس")-39.9,w0("جیشتم")-39.9; street(c,f); st=(t>tl)+(t>tl+.42); hold=t>tj
    if st==0: dude(c,135,356,f,1.12,"norm","teeth",(0,0),0,False,.4,False,False)
    else: dude(c,135,356,f,1.12,"wide" if hold else "norm","teeth" if hold else "smile",(0,2) if hold else (0,0),st,False,1.0 if hold else .15,hold,hold)
    d=c.d; snow(d,f,46); hud(d,99,f) if hold else None
    for q in (tl,tl+.42):
        if 0<=t-q<.3:
            v=(t-q)/.3
            for k in range(11): an=k*.571; r=50+v*56; x,y=135+r*math.cos(an),230+r*1.25*math.sin(an); s=13*(1-v)+2; d.ellipse((x-s,y-s,x+s,y+s),fill=CRM,outline=K)
    if hold and t>w0("زود")-39.9-.1: d=c.d; text(d,44,150,"!",40,ORG,K,"m","Black"); text(d,226,150,"!",40,ORG,K,"m","Black")
def runner(c,x,y,f,z=1.):
    P=lambda l:[(x+u*z,y+v*z) for u,v in l]; b=-5*abs(math.sin(f*1.57+.6)); 
    def leg(ph):
        a=.95*math.sin(ph); kx,ky=2-32*math.sin(a),-66+b+32*math.cos(a); bb=a-.35-.95*max(0,math.cos(ph)); return [(2,-68+b),(kx,ky),(kx-32*math.sin(bb),ky+32*math.cos(bb))]
    for ph,cc in ((f*1.57+3.14,[12,12,1]),(f*1.57,[12,1,1,3])):
        l=leg(ph); limb(c,P(l),10*z,cc); fx,fy=l[-1]; m=mask_poly(smooth(P([(fx+8,fy-6),(fx+8,fy+6),(fx-15,fy+6),(fx-10,fy-3)]),4)); shape(c,m,.6+0*XX,[2,ORG,7])
        if ph==f*1.57: pass
    w=5*math.sin(f*1.4); m=mline(smooth_line(P([(4,-128+b),(28,-132+b+w),(54,-126+b-w),(76,-134+b+w)])),6*z); c.put(m,GLD); c.put(m&(XX%9<3),ORG); c.put(edge(m),K)
    m=mask_poly(smooth(P([(-22,-134+b),(8,-138+b),(22,-104+b),(20,-64+b),(-18,-62+b),(-24,-96+b)]),5)); shape(c,m,.8-(XX-x+24*z)/(90*z),[2,ORG,ORG,7]); limb(c,P([(0,-126+b),(18,-104+b),(-12,-78+b)]),8*z,[2,ORG,ORG,7]); m=ell(x-14*z,y+(-77+b)*z,8*z,8*z); shape(c,m,.7+0*XX,SK)
    face(c,x-14*z,y+(-168+b)*z,.66*z,f,"wide","scream",(-5,0),1,True); m=mline(P([(-28,-134+b),(8,-132+b)]),7*z); c.put(m,GLD); c.put(m&(XX%9<3),ORG); c.put(edge(m),K)
def cabin(c,x,y,f,busy=True,open_=0.,glow=0,shake=0,z=1.):
    x+=shake; w,h=50*z,186*z; d=c.d; d.polygon([(x-w-8,y-h),(x+w+8,y-h),(x+w-4,y-h-22*z),(x-w+4,y-h-22*z)],fill=CRM,outline=K); m=(np.abs(XX-x)<w)&(YY>y-h)&(YY<y); shape(c,m,.8-(XX-x+w)/(3*w),[4,5,5,13]); d=c.d
    rbox(d,x-32*z,y-h+8*z,x+32*z,y-h+34*z,K,3); d.text((x,y-h+21*z),"WC",font=font(round(20*z),"Black"),fill=CRM,anchor="mm")
    X0,X1,Y0=x-36*z,x+36*z,y-h+42*z; d.rectangle((X0-2,Y0-2,X1+2,y),fill=K); 
    if open_>0: d.rectangle((X0,Y0,X1,y-2),fill=12); d.rectangle((X0+4,Y0+6,X1-4,Y0+10),fill=GLD)
    if open_<.95:
        xw=X1-(X1-X0)*(1-open_)*1.0; d.rectangle((xw,Y0,X1,y-2),fill=11); [d.line((q,Y0,q,y-2),fill=12) for q in np.arange(X1,xw,-12*z)]
        if open_<.05: 
            c.put(heart_mask(x,Y0+26*z,11*z),K); c.put(heart_mask(x,Y0+26*z,9*z),GLD if glow and f%4<3 else 2); d=c.d
            rbox(d,x-28*z,Y0+48*z,x+28*z,Y0+72*z,K,3); rbox(d,x-26*z,Y0+50*z,x+26*z,Y0+70*z,ORG if busy else 5,2); text(d,x,Y0+66*z,"اشغال" if busy else "آزاد",round(17*z),CRM,None,"m","Black"); d.ellipse((X0+5,Y0+82*z,X0+13,Y0+90*z),fill=GLD,outline=K)
def p13(c,t,f):
    street(c,f,f*22); d=c.d; [d.line(((k*83+f*47)%330-30,96+k*31,(k*83+f*47)%330+24,96+k*31),fill=CRM,width=2) for k in range(8)]; x=300-160*ease(t/.45); runner(c,x,352,f,1.1); d=c.d
    for k in range(5): v=((f+k)%5)/5; r=5+v*11; d.ellipse((x+24+v*66-r,346-v*14-r+(k%2)*6,x+24+v*66+r,346-v*14+r+(k%2)*6),fill=CRM,outline=13)
    hud(d,99,f)
def p14(c,t,f):
    """Occupied. By whom?"""
    street(c,f); d=c.d; op=ease((t-.75)/.25); sh=((2,-2)[f%2] if .3<t<.75 else 0); cabin(c,84,352,f,True,op,0,sh)
    if t>.75: snowman(c,84+ease((t-1.0)/.8)*-4,352,1.05,f,"judge",True,4 if t>1.1 else 0)
    dude(c,206,356,f if t<.85 or t>1.5 else 0,.98,"wide","teeth" if t<.8 else "o",(-5,0),2,False,1 if t<.8 else 0,True,True); d=c.d; snow(d,f,46); hud(d,99,f)
    if .3<t<.75: text(d,84,126,"تق تق تق!",24,GLD,K,"m","Black")
    if t>1.25: bubble(d,78,108,"داشتم می‌خوندم!",16,(84,226),0)
def p15(c,t,f):
    ta,tb,tc=w0("آخیش")-47.45,w0("عه")-47.45,w0("دوباره")-47.45; street(c,f); d=c.d
    if t<ta+1.15:
        r=np.hypot(XX-135,YY-250); a=c.arr(); an=np.arctan2(YY-250,XX-135); a[(((an*9/math.pi+f*.2)%2)<1)&(YY<330)&(BAY<.55)]=GLD if t>ta-.05 else 13; c.a=a; c._im(); cabin(c,135,352,f,True,0,t>ta-.05,(1,-1)[f%2] if t<ta-.05 else 0,1.12); d=c.d
        if t>ta-.05:
            v=ease((t-ta+.05)/.15); text(d,135,84,"آخیــــش!",round(28+12*v),GLD,K,"m","Black")
            for k in range(6): u=(t*.7+k*.17)%1; x=135+(k-2.5)*34+6*math.sin(f*.6+k); y=330-u*230; r=7*(1-u*.4); c.put(heart_mask(x,y,r+2),K); c.put(heart_mask(x,y,r),ORG if k%2 else GLD)
            d=c.d; hud(d,max(1,99-98*ease((t-ta)/.9)),0)
        else: hud(d,99,f)
        snow(d,f,40)
    else:
        q=t-tb; cabin(c,58,352,f,False,0,0,0,.92); jn=q>-.02
        if not jn: dude(c,176,356,f//2,1.12,"bliss","smile",(0,0),2,False,.3,False,False)
        elif t<tc: dude(c,176,356-10*max(0,1-q*6),0,1.12,"wide","o",(0,0),2,False,0,True,True)
        else: dude(c,176,356,f,1.12,"wide","scream",(0,0),2,False,1.3,True,True)
        d=c.d; snow(d,f,46+40*(jn)); v=1 if q<-.25 else min(99,1+98*ease((q+.25)/.9)); hud(d,v,f)
        if -.45<q<.35: [d.line(((k*71+f*61)%360-60,110+k*27,(k*71+f*61)%360+10,104+k*27),fill=CRM,width=2) for k in range(8)]; text(d,70,112,"هوووو",22,13,K,"m","Black")
        if t>tc+.85: bubble(d,70,118,"من که همین الان...",15,(140,150)) if t<tc+1.55 else None
P_=(p1,p2,p3,p4,p5,p6,p7,p8,p9,p10,p11,p12,p13,p14,p15); IN={2,3,4,5,6,7,8,9}
TP={2:("داخل بدن","play"),3:("انگشتا","play"),5:("اتاقِ کنترلِ کلیه","play"),7:("کلیه، همون لحظه","play"),13:("سه ثانیه بعد","ff")}; TY={2:64,3:348,5:64,7:64,13:66}
def draw(i,t):
    f=int(t*8+1e-6); T=T0[i]+t; c=C(); P_[i](c,t,f)
    if i in TP and i!=3: tape(c.d,*TP[i],y=TY[i]-(26 if i!=13 else 0))
    captn(c.d,T); a=np.array(c.im); n=round(t*30)
    if i in (2,7,11,13) and n<4:
        r=random.Random(n+i)
        for _ in range(9): y=r.randrange(H-14); h=r.randrange(3,14); a[y:y+h]=np.roll(a[y:y+h],r.randrange(-26,27),1); a[y,::2]=CRM
    im=Image.fromarray(a); im.putpalette(INN if i in IN else OUT); return im
