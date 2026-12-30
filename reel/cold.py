"""«Why do we catch colds?»: 30 s with a Persian voice-over. Captions and events are driven by the word times of the voice."""
import json
import anxiety as A
from anxiety import *
from bruise import _tape
VIR=14; A.DARKTXT.add(VIR); VO0=.15
A.WORDS[:]=[(w,a+VO0,b+VO0) for w,a,b in json.load(open(f"{D}/assets/cold_words.json"))]
T0=[0,2.25,5.5,7.25,8.5,11.75,14.5,16.75,17.75,20.5,23.5,25.5,26.75,30]; A.T0=T0; SHOTS=list(zip(T0[:-1],T0[1:]))
A.PAGES[:]=[[[("از",0),("سرما،",1)],[("سرما",0),("نمی‌خوری!",0)]],
 [[("بیشترِ",0),("وقتا",0),("مقصر",1)],[("یه",0),("ویروسه:",VIR)]],[[("راینوویروس",VIR)]],
 [[("از",0),("دستت",0),("میره",0)],[("تو",0),("دماغت",1)]],[[("می‌چسبه",1),("به",0),("سلول‌ها",0)]],
 [[("میره",0),("داخل",0)]],[[("هزارتا",1),("کپی",1)],[("از",0),("خودش",0),("می‌سازه!",0)]],
 [[("بدنت",GLD),("که",0),("بفهمه،",0)]],[[("لشکر",1),("می‌فرسته!",0)]],
 [[("رگ‌ها",1),("گشاد",0),("میشن",0)]],[[("دماغت",0),("کیپ",1),("میشه",0)]],[[("عطسه",1),("می‌کنی!",0)]],
 [[("یعنی",0),("بیشترِ",1)],[("این",0),("حالِ",0),("بد",0)]],[[("کارِ",0),("خودِ",0),("بدنته!",GLD)]],
 [[("پس",0),("چرا",0),("زمستون؟",1)]],[[("چون",0),("همه",0),("تو",0)],[("اتاقِ",1),("دربسته‌ایم",1)]],[[("دماغِ",0),("سرد",1),("هم",0)],[("ضعیف‌تر",0),("می‌جنگه",0)]],
 [[("پس",0),("دستاتو",0),("بشور!",1)]],[[("آنتی‌بیوتیک",GLD),("هم",0)],[("رو",0),("ویروس",VIR),("اثر",0),("نداره",1)]]]
assert sum(len(l) for p in A.PAGES for l in p)==len(A.WORDS); A.PG[:]=A._pages()
#            0      1      2      3      4      5      6      7      8      9      10     11     12     13     14     15
OUTC=hexp("171a26 4a78a0 7c2c30 6c78ac 1f5a58 38907c c4694c e59a70 f6c89c fbf4e4 ecc458 a86e3a 46282c 9fd4e6 8ed044 ee5a3a")
INP =hexp("0b0f1e 14213c 3a1230 6a70ac 6c2450 a83c6c d8647c f49ca0 22506e fbeed2 f0bc48 a8602c 2f7f5c 8adcc0 8ed044 ee4c4c")
INC =hexp("080d20 10244c 181c48 6a80c4 28407c 3c64a4 6494cc a0c8e8 1c4a78 f0f8fc d8c878 6c6c88 2c7060 b0ecf0 8ed044 ee4c4c")
MUG =hexp("10141c 1c2c3c 143c28 6c80a0 24303c 384c60 1f6a34 3f9a3c 78c23c fbeed2 f0bc48 c8f078 0c2418 a4b8c8 8ed044 ee4c4c")

# ---------------------------------------------------------------- cast
VS=spr(["..o.o..",".ogcgo.","ogcgggo",".gggdg.","ogggddo",".ogdgo.","..o.o.."],{".":-1,"o":K,"g":VIR,"c":CRM,"d":12})
VT=spr([".oo.","ogco","oggo",".oo."],{".":-1,"o":K,"g":VIR,"c":CRM})
def virus(d,x,y,r,f,mood="evil",seed=0):
    """Rhinovirus with a face, for medium sizes."""
    for k in range(10):
        a=k*.628+f*.06+seed; d.ellipse((x+r*math.cos(a)-r*.24-1,y+r*math.sin(a)-r*.24-1,x+r*math.cos(a)+r*.24+1,y+r*math.sin(a)+r*.24+1),fill=K); d.ellipse((x+r*math.cos(a)-r*.24+1,y+r*math.sin(a)-r*.24+1,x+r*math.cos(a)+r*.24-1,y+r*math.sin(a)+r*.24-1),fill=12)
    d.ellipse((x-r-1,y-r-1,x+r+1,y+r+1),fill=K); d.ellipse((x-r+1,y-r+1,x+r-1,y+r-1),fill=12); d.ellipse((x-r+1,y-r+1,x+r*.72,y+r*.72),fill=VIR)
    for u,v,q in ((-.45,-.55,.13),(.1,-.72,.09),(-.68,-.1,.08)): d.ellipse((x+u*r-q*r,y+v*r-q*r,x+u*r+q*r,y+v*r+q*r),fill=CRM)
    for s in (-1,1):
        ex,ey=x+s*r*.34,y-r*.05; w=r*.24; d.ellipse((ex-w,ey-w,ex+w,ey+w),fill=CRM,outline=K); d.ellipse((ex-w*.4+s*-1,ey-w*.3,ex+w*.5+s*-1,ey+w*.6),fill=K); d.line((ex-w*1.2,ey-w*(.5 if s>0 else 1.7)-1,ex+w*1.2,ey-w*(1.7 if s>0 else .5)-1) if mood=="evil" else (ex-w,ey-w*1.4,ex+w,ey-w*1.4),fill=K,width=max(2,round(r*.12))) 
    if mood=="evil": d.chord((x-r*.42,y+r*.08,x+r*.42,y+r*.66),10,170,fill=CRM,outline=K); [d.line((x+k*r*.17,y+r*.38,x+k*r*.17,y+r*.6),fill=K) for k in (-1,0,1)]
    else: d.ellipse((x-r*.16,y+r*.3,x+r*.16,y+r*.6),fill=K)
def wbc(d,x,y,r,f,seed=0,mood="war",spear=True):
    """White blood cell in the body's army."""
    n=18; p=[(x+(r+1.6*math.sin(k*2.1+f*.9+seed))*math.cos(k*2*math.pi/n),y+(r+1.6*math.sin(k*2.1+f*.9+seed))*math.sin(k*2*math.pi/n)) for k in range(n)]
    if spear: d.line((x+r*.9,y+r*1.1,x+r*1.25,y-r*1.7),fill=K,width=5); d.line((x+r*.9,y+r*1.1,x+r*1.25,y-r*1.7),fill=GLD,width=2); d.polygon([(x+r*1.25-4,y-r*1.6),(x+r*1.25+4,y-r*1.6),(x+r*1.27,y-r*2.2)],fill=CRM,outline=K)
    d.polygon(p,fill=CRM); d.line(p+[p[0]],fill=K,width=2)
    d.arc((x-r+3,y-r+3,x+r-3,y+r-3),20,110,fill=3,width=2)
    for u,v,q in ((-.35,.5,.2),(.05,.62,.2),(.4,.42,.18)): d.ellipse((x+u*r-q*r,y+v*r-q*r,x+u*r+q*r,y+v*r+q*r),fill=3 if mood!="war" else 13)
    if mood=="war": d.pieslice((x-r-1,y-r*1.25,x+r+1,y+r*.55),180,360,fill=GLD,outline=K); d.line((x-r*1.15,y-r*.33,x+r*1.15,y-r*.33),fill=K,width=4); d.line((x-r*1.05,y-r*.36,x+r*1.05,y-r*.36),fill=GLD,width=2); d.arc((x-r*.8,y-r*1.1,x+r*.6,y+r*.3),200,260,fill=CRM,width=2)
    for s in (-1,1):
        ex,ey=x+s*r*.32,y-r*.02; w=max(2,r*.17); d.ellipse((ex-w,ey-w,ex+w,ey+w),fill=K); d.point((ex-1,ey-1),fill=CRM)
        d.line((ex-s*w*1.6,ey-w*(.7 if mood=="war" else 2.4),ex+s*w*1.4,ey-w*(2.0 if mood=="war" else 1.3)),fill=K,width=2)
    if mood=="war": d.line((x-r*.2,y+r*.28,x+r*.2,y+r*.28),fill=K,width=2)
    else: d.line([(x+k,y+r*.3+(1.5 if (k//3+f)%2 else -1.5)) for k in range(-6,7,3)],fill=K,width=2)

# ---------------------------------------------------------------- outside
def flake(d,x,y,r,cc,w=2,a0=0):
    for k in range(6):
        a=a0+k*math.pi/3; q=lambda u,b=0:(x+u*r*math.cos(a)+b*math.cos(a+1.57),y+u*r*math.sin(a)+b*math.sin(a+1.57)); d.line((x,y,*q(1)),fill=cc,width=w)
        for u in (.5,.75): 
            for s in (-1,1): d.line((*q(u),*q(u+.2,s*r*.2)),fill=cc,width=max(1,w-1))
def snow(d,f,n,y1=480,seed=0):
    for i in range(n): z=1+i%3; x=(i*67+seed+f*(2+z)*1.3+8*math.sin(f*.2+i))%280-5; y=(i*41+f*(5+z*3))%(y1+10)-5; d.ellipse((x-z*.7,y-z*.7,x+z*.7,y+z*.7),fill=CRM)
def _street():
    a=flat(.15+YY/420+(noise(XX,YY*2,46,5)-.5)*.35,[1,3,13,13],.5); c=C(); c.a=a; c._im(); d=c.d; r=random.Random(4)
    for base,cc,wn in ((262,3,.3),(300,1,.55)):
        x=-8
        while x<276:
            w=r.randrange(40,66); h=r.randrange(60,130); d.rectangle((x,base-h,x+w,480),fill=cc,outline=K); d.polygon([(x-3,base-h),(x+w/2,base-h-24),(x+w+3,base-h)],fill=CRM,outline=K)
            for wx in range(x+8,x+w-10,14):
                for wy in range(base-h+12,base,20): d.rectangle((wx,wy,wx+7,wy+10),fill=GLD if r.random()<wn else K)
            x+=w+r.randrange(0,6)
    for x in (24,250):
        d.rectangle((x-3,250,x+3,340),fill=12,outline=K)
        for k in range(3): y=262-k*26; w=30-k*7; d.polygon([(x-w,y),(x+w,y),(x,y-38)],fill=4,outline=K); d.polygon([(x-w*.55,y-17),(x+w*.55,y-17),(x,y-38)],fill=CRM)
    a=c.arr(); m=YY>318+6*np.sin(XX/30)+3*np.sin(XX/11); a[m]=flat(.9-(YY-318)/260+(noise(XX,YY*2,20,8)-.5)*.4,[3,13,CRM,CRM],.4)[m]; return a
STREET=_street()
def hat(c,hx,hy,z,cc=15):
    P=lambda l:[(hx+x*z,hy+y*z) for x,y in l]; lx,ly=(XX-hx)/z,(YY-hy)/z
    m=mask_poly(smooth(P([(-52,-30),(-46,-70),(-10,-92),(24,-90),(48,-66),(52,-30),(0,-40)]),5)); c.put(m,flat(.75-(lx+10)/130+.18*np.sin(lx/3.2),[2,cc,cc,7],.2)); c.put(edge(m),K)
    m=mask_poly(smooth(P([(-55,-24),(-54,-44),(0,-54),(54,-44),(55,-24),(0,-36)]),5)); c.put(m,flat(.8-(lx+10)/160+.16*np.sin(lx/2.2),[3,13,CRM,CRM],.2)); c.put(edge(m),K)
    d=c.d; r=13*z; x,y=hx+4*z,hy-98*z; d.ellipse((x-r-1,y-r-1,x+r+1,y+r+1),fill=K); d.ellipse((x-r,y-r,x+r,y+r),fill=CRM); d.arc((x-r+2,y-r+2,x+r-2,y+r-2),10,120,fill=13,width=3)
def scarf(c,hx,hy,z,cc=15):
    P=lambda l:[(hx+x*z,hy+y*z) for x,y in l]; lx=(XX-hx)/z
    for l in ([(-44,52),(0,66),(44,52),(52,78),(0,96),(-52,78)],[(14,80),(36,76),(44,136),(20,140)]): m=mask_poly(smooth(P(l),5)); c.put(m,flat(.7-(lx)/160+.0*lx,[2,cc,cc,7],.3)); c.put(m&((XX+YY*.4)%17<4),CRM); c.put(edge(m),K)
def nose(d,hx,hy,z,cc=15): r=8*z; d.ellipse((hx-r,hy+(9)*z,hx+r,hy+23*z),fill=cc); d.arc((hx-r,hy+9*z,hx+r,hy+23*z),20,160,fill=2,width=2); d.rectangle((hx-r*.5,hy+11*z,hx-r*.5+2,hy+11*z+1),fill=CRM)
def s1(c,t,f):
    c.a=STREET.copy(); c._im(); j=(1,-1)[f%2]; bust(c,135+j,222,1.08,f,(0,-3) if t<1 else (3,0),10,1.1,"teeth","girl",9,blink=False); scarf(c,135+j,222,1.08); hat(c,135+j,222,1.08); nose(c.d,135+j,222,1.08); d=c.d; snow(d,f,60)
    for k in range(2):
        u=(t*1.2+k*.5)%1; r=5+u*13; x,y=150+u*46,266+u*10
        if u<.75: d.ellipse((x-r,y-r*.6,x+r,y+r*.6),fill=CRM if u<.5 else None,outline=13)
    y=66; d.ellipse((135-37,y-35,135+37,y+39),fill=K); d.ellipse((135-35,y-33,135+35,y+37),fill=1); flake(d,135,y+2,28,CRM,3,f*.03)
    q=t-(W0("سرما",1)-0)
    if q>0:
        u=ease(q/.18); L=24+22*(1-u); 
        for w,cc in ((13,K),(8,ORG)): [d.line((135-L,y+2-L*s,135+L,y+2+L*s),fill=cc,width=w) for s in (-1,1)]
def capsid(c,cx,cy,R,rot):
    """Icosahedral-ish shell built from protein bumps on a sphere."""
    n=150; i=np.arange(n)+.5; z=1-2*i/n; a=i*math.pi*(1+5**.5)+rot; s=np.sqrt(1-z*z); P=np.stack([s*np.cos(a),z,s*np.sin(a)],1); P=P[P[:,2]>-.25]; P=P[P[:,2].argsort()]; c.put(np.hypot(XX-cx,YY-cy)<R+3,K); c.put(np.hypot(XX-cx,YY-cy)<R,2); d=c.d
    for x,y,zz in P:
        l=-.55*x-.6*y+.5*zz; r=R*.125*(.65+.35*zz)+1; u,v=cx+x*R*.98,cy+y*R*.98; k=6 if l<0 else 7 if l<.45 else 8 if l<.85 else 11
        d.ellipse((u-r-1,v-r-1,u+r+1,v+r+1),fill=12); d.ellipse((u-r,v-r,u+r,v+r),fill=k); d.ellipse((u-r*.6,v-r*.7,u,v-r*.1),fill={6:7,7:8,8:11,11:CRM}[k])
def s2(c,t,f):
    a=np.full((H,W),13,np.uint8); a[YY>330]=5; a[(YY>326)&(YY<=330)]=K; c.a=a; c._im(); d=c.d
    for k in range(9): y=96+k*28; d.line((0,y,W,y),fill=3 if k%2 else 5,width=1 if k%2 else 2); [text(d,x,y-3,"%s"%("۳۰۲۵۲۰۱۵۱۰"[k:k+2]),12,5) for x in (16,254) if k%2==0 and k<10]
    cx,cy=135,196+2*math.sin(f*.7); R=70; m=np.hypot((XX-cx-12)/76,(YY-cy-10)/76)<1; c.put(m&(BAY<.5),3); capsid(c,cx,cy,R,t*.7); d=c.d; g=.6*math.sin(f*.5); lk=(-4,4,0)[(f//6)%3]
    for s in (-1,1):
        x,y=cx+s*25,cy-6; d.ellipse((x-16,y-14,x+16,y+16),fill=K); d.ellipse((x-14,y-12,x+14,y+14),fill=CRM); d.ellipse((x-6+lk,y-4,x+6+lk,y+8),fill=K); d.rectangle((x-3+lk,y-2,x-1+lk,y),fill=CRM); d.polygon([(x-s*18,y-3),(x+s*18,y-19),(x+s*16,y-10),(x-s*16,y+3)],fill=K)
    d.chord((cx-26,cy+2,cx+26,cy+42),12,168,fill=CRM,outline=K); d.line([(cx-20,cy+30),(cx,cy+31),(cx+20,cy+30)],fill=K); [d.line((cx+k,cy+26,cx+k,cy+39),fill=K) for k in (-12,-4,4,12)]
    tn=W0("راینوویروس")-2.25; y=303; d.line((cx-60,y-16,cx-40,cy+50),fill=K,width=3); d.line((cx+60,y-16,cx+40,cy+50),fill=K,width=3)
    rbox(d,cx-92,y-19,cx+92,y+23,K,5); rbox(d,cx-89,y-16,cx+89,y+20,1,4); d.rectangle((cx-84,y-12,cx+84,y+15),outline=CRM)
    if t>=tn-.05: text(d,cx,y+10,"راینوویروس",24,VIR,K,"m","Black")
    else: text(d,cx,y+10,"؟ ؟ ؟",24,CRM,K,"m","Black")
    for s in (-1,1): x=cx+s*88; d.ellipse((x-9,y-6,x+9,y+12),fill=K); d.ellipse((x-7,y-4,x+7,y+10),fill=8)
    for q in (.05,tn-.05):
        if q<=t<q+.1: c.a=np.full((H,W),CRM,np.uint8); c._im()
        elif q+.1<=t<q+.2: c.put(BAY<.5,CRM)
    d=c.d
    if t>tn+.35: lbl(d,186,84,"۳۰ نانومتر","هزاران بار ریزتر از مو",(176,146),GLD,True)
def hand(c,x,y,a,z=1.,cc=(6,7,8,8),pts=None):
    """Fist with the index finger out; (x,y) = fingertip, a = direction the finger points."""
    ca,sa=math.cos(a),math.sin(a); Q=lambda u,v:(x+(-u*ca-v*sa)*z,y+(-u*sa+v*ca)*z); lx=-(XX-x)*ca-(YY-y)*sa
    for l in ([(66,-24),(150,-30),(230,-34),(230,40),(150,34),(66,28)],[(34,-20),(62,-26),(92,-20),(96,14),(88,34),(56,36),(38,22)],[(0,-4),(6,-9),(44,-13),(60,-6),(56,10),(40,9),(6,7),(0,3)]):
        m=mask_poly(smooth([Q(*p) for p in l],5)); c.put(m,flat(.8-((YY-y)-(XX-x)*.2)/110+(noise(XX,YY,12,3)-.5)*.15,cc,.3)); c.put(edge(m),K)
    d=c.d
    for v in (6,18): d.line([Q(46,v+4),Q(58,v),Q(74,v+2)],fill=2,width=2)
    d.line([Q(4,-5),Q(12,-6)],fill=CRM,width=2); return Q
def s3(c,t,f):
    a=np.full((H,W),13,np.uint8); a[(XX%34<1)]=3; a[(noise(XX,YY,34,3)>.62)&(BAY<.12)]=CRM; c.a=a; c._im(); u=ease((t-.12)/.75); hx,hy=112,206; z=1.42
    bust(c,hx,hy,z,f,(3 if t>.3 else 0,3),9,.3,"flat","girl",0,blink=False); rub=t>.85; j=3*math.sin(f*2.2) if rub else 0; tx,ty=212-(212-(hx+12))*u+j,330-(330-(hy+26))*u
    if rub: nose(c.d,hx+j*.5,hy,z,7)
    Q=hand(c,tx,ty,-2.55,.95); a=c.arr()
    for k in range(16):
        q=(k*37%50)+4; v=((k*23)%17)-8
        if rub and k<9: w=ease((t-.9-k*.05)/.35); p=(hx+(k%3-1)*9*w+(1-w)*(tx-hx),hy+(16+k%4*3)*w*1.2+(1-w)*(ty-hy)-14*w*(k%2)); 
        else: p=Q(q,v)
        stamp(a,VS,*p)
    c.a=a; c._im(); d=c.d
    if t<.95: up(d,196,118,"روی دستت","از دستگیره، گوشی...",(196,118),VIR) if False else lbl(d,206,150,"ویروس روی دست","از دستگیره، گوشی",tuple(int(v) for v in Q(28,-2)),VIR,True)
    if t>1.15: k=ease((t-1.15)/.4); brackets(d,hx,hy+24,120-86*k,130-96*k)

# ---------------------------------------------------------------- inside the nose
CW=54
def epi(f,cold=False,top=206,sick=()):
    """Ciliated nasal lining: air, mucus, beating cilia, cells."""
    c=C(); X,Y=XX,YY; a=np.full((H,W),K,np.uint8); n=noise(X,Y,40,5); a[n>.52]=1; m=(Y>top-34+3*np.sin(X/20+f*.25))&(Y<top); a[m]=8; a[m&(noise(X+f*2,Y*2,14,3)>.6)&(BAY<.5)]=13; a[np.abs(Y-(top-34+3*np.sin(X/20+f*.25)))<1.3]=13
    c.a=a; c._im(); d=c.d
    for x in range(-4,276,6):                                                             # cilia beat in a travelling wave
        q=(5 if not cold else 1.5)*math.sin(f*(.9 if not cold else .3)-x*.09); p=[(x,top+4),(x+q*.35,top-9),(x+q,top-19)]; d.line(p,fill=K,width=4); d.line(p,fill=7,width=2)
    a=c.arr(); u=(X+18)%CW; k=np.floor((X+18)/CW); m=(Y>=top)&(Y<352); n=noise(X,Y,16,7); a[m]=5; a[m&(n>.5)]=6; a[m&(n>.42)&(n<=.5)&(BAY<.5)]=6
    a[m&(np.abs(((noise(X,Y,11,9)*4)%1)-.5)<.06)]=4; a[m&(Y<top+5)]=7; a[m&((u<2)|(u>CW-2))]=K; a[m&(((u>=2)&(u<5))|((u>CW-5)&(u<=CW-2)))]=7; a[(Y>=top-1)&(Y<top+1)]=K
    r=np.hypot((u-CW/2)/15,(Y-top-92)/21); a[m&(r<1.12)]=K; a[m&(r<1)]=4; a[m&(r<1)&(noise(X,Y,7,4)>.55)]=5; a[m&(np.hypot(u-CW/2+3,Y-top-88)<5)]=2
    for i in sick: q=m&(k==i)&(u>=5)&(u<=CW-5); a[q&(BAY<.45)]=12; a[q&(BAY<.2)]=VIR
    m=(Y>=352); a[m]=2; a[m&(noise(X,Y*2,14,6)>.55)]=4; a[(Y>=352)&(Y<355)]=K; a[(Y>=355)&(Y<358)]=3
    c.a=a; c._im(); return c
def rec(d,x,y,on,f):
    for s in (-1,1): p=[(x+s*2,y+8),(x+s*2,y-6),(x+s*7,y-13)]; d.line(p,fill=K,width=5); d.line(p,fill=GLD if on else 3,width=3)
def s4(c0,t,f):
    top=206; c=epi(f,top=top); d=c.d; RX=[36,90,144,198,252]; tl=[.32,.12,.48,.22,.62]
    for i,x in enumerate(RX): rec(d,x,top-2,t>tl[i],f)
    for i,x in enumerate(RX):
        u=min(1,max(0,(t+.35)/(tl[i]+.35))); y=40+(top-28-40)*u**1.6; X=x+18*math.sin(u*5+i)*(1-u); virus(d,X,y,11,f,"evil",i)
        q=t-tl[i]
        if 0<=q<.3:
            for k in range(8): a=k*.785; r=15+q*50; d.line((x+r*math.cos(a),top-26+r*math.sin(a),x+(r+7)*math.cos(a),top-26+(r+7)*math.sin(a)),fill=GLD,width=2)
    a=c.arr()
    for i in range(14): stamp(a,VS,(i*61+f*3)%280,60+(i*37+f*4)%110)
    c.a=a; c._im()
    if t>.35: lbl(c.d,204,112,"قفلِ سلول","ویروس کلیدشه",(198,top-6),GLD,True)
    return c
def _cell():
    c=C(); a=np.full((H,W),K,np.uint8); a[noise(XX,YY,40,5)>.52]=1; a[(XX<14)|(XX>256)]=4; a[((XX<14)|(XX>256))&(noise(XX,YY,14,3)>.5)]=5; a[(YY<96)]=np.where(noise(XX,YY,30,2)>.5,1,K)[YY<96]
    r=np.maximum(np.abs(XX-135)-86,0)**2+np.maximum(np.abs(YY-232)-94,0)**2+0*XX; m=r<30**2; n=noise(XX,YY,26,7); a[m]=5; a[m&(n>.5)]=6; a[m&(n>.42)&(n<=.5)&(BAY<.5)]=6; a[m&(np.abs(((noise(XX,YY,17,9)*4)%1)-.5)<.05)]=4
    for q,cc in ((30,K),(28.5,7),(25,4),(23.5,6)): a[(r<q**2)&(r>=(q-(1.5 if q in (30,25) else 3.5))**2)]=cc
    c.a=a; c._im(); d=c.d
    for x,y,an in ((60,300,.4),(212,176,-.6),(62,170,.9)):
        lx=(XX-x)*math.cos(an)+(YY-y)*math.sin(an); ly=-(XX-x)*math.sin(an)+(YY-y)*math.cos(an); q=np.maximum(np.abs(lx)-12,0)**2+ly**2; c.put(q<12**2,K); c.put(q<11**2,GLD); c.put(q<8**2,11); w=np.abs(((lx+2.5*np.sin(ly/2.5))%7)-3.5); c.put((q<8**2)&(w<1.4),GLD)
    rr=np.hypot((XX-176)/44,(YY-286)/36); c.put(rr<1.05,K); c.put(rr<1,4); c.put((rr<1)&(noise(XX,YY,10,4)>.55),5); c.put((rr<1)&(rr>.9),7); c.put(np.hypot(XX-184,YY-280)<12,2); d=c.d
    for k in range(4): d.arc((176-58-k*7,286-48-k*6,176+50+k*4,286+44+k*4),175,262,fill=7 if k%2 else 4,width=3)
    return c.arr()
CELL=_cell(); _p=np.random.default_rng(8); SPOT=[]
for _k in range(5000):
    x,y=_p.uniform(30,240),_p.uniform(118,344)
    if max(abs(x-135)-84,0)**2+max(abs(y-232)-92,0)**2<21**2 and all((x-a)**2+(y-b)**2>98 for a,b in SPOT): SPOT.append((x,y))
SPOT.sort(key=lambda p:(p[0]-118)**2+(p[1]-206)**2)
def s5(t,f):
    c=C(); tc=W0("هزارتا")-8.5; g=max(0,t-tc); n=0 if g<=0 else int(min(len(SPOT),1.5**(g*9.0))); full=n/len(SPOT); a=CELL.copy(); jx=(2,-2)[f%2] if full>.9 else 0
    if full>.25: r=np.maximum(np.abs(XX-135)-86,0)**2+np.maximum(np.abs(YY-232)-94,0)**2<23**2; a[r&(BAY<.5*full)&(a!=K)]=12
    c.a=np.roll(a,jx,1); c._im(); d=c.d
    if t<1.05:                                                                            # engulfed by the membrane, then it opens
        u=ease(t/.8); y=66+u*140; x=118; 
        if .25<t<.95: r=24; d.ellipse((x-r,y-r,x+r,y+r),fill=4,outline=K); d.ellipse((x-r+2,y-r+2,x+r-2,y+r-2),outline=7,width=2)
        virus(d,x,y,16,f)
    elif g<.45:
        w=ease((t-1.05)/.35)
        for s in (-1,1): d.pieslice((118-17+s*14*w,206-17,118+17+s*14*w,206+17),90 if s<0 else -90,270 if s<0 else 90,fill=12,outline=K); d.arc((118-15+s*14*w,206-15,118+15+s*14*w,206+15),90 if s<0 else -90,270 if s<0 else 90,fill=VIR,width=4)
        p=[(118+4*math.sin(k*1.1+f),206+(k-9)*3.2*w) for k in range(19)]; d.line(p,fill=K,width=5); d.line(p,fill=GLD,width=3)
        if g<.2: lbl(d,206,128,"ژنِ ویروس","دستورِ ساخت",(122,196),GLD,True)
    a=c.arr()
    for i,(x,y) in enumerate(SPOT[:n]): stamp(a,VS,x+jx+(i*7+f)%3-1,y+(i*5+f)%3-1)
    c.a=a; c._im(); d=c.d
    if g>0:
        num=min(1000,int(1.5**(g*9.0)*1000/len(SPOT)) if full>=1 else max(1,int(n*1000/len(SPOT)))); s="×"+"".join("۰۱۲۳۴۵۶۷۸۹"[int(q)] for q in str(num)); w=50; rbox(d,135-w,100-20,135+w,100+20,K,6); rbox(d,135-w+2,82,135+w-2,118,VIR,5); d.text((135,101),s,font=font(28,"Black"),fill=K,anchor="mm",direction="ltr")
    return c
def s6(t,f):
    """Alarm chemicals reach the vessel; white cells squeeze out and march to the infected cell."""
    c=C(); a=np.full((H,W),2,np.uint8); n=noise(XX,YY,28,4); a[n>.5]=4; a[(n>.43)&(n<=.5)&(BAY<.5)]=4; a[np.abs(((noise(XX,YY,30,11)*5)%1)-.5)<.03]=5
    ep=epi(f,top=30,sick=(2,)).arr(); a[:150]=ep[:150]; a[(YY>=148)&(YY<151)]=K; a[(YY>=151)&(YY<154)]=3; vy=YY-(302+4*np.sin(XX/40)); m=np.abs(vy)<44; a[m]=K; a[np.abs(vy)<42]=5; a[(np.abs(vy)<42)&(((XX+4*np.sin(YY))%26)<2)]=2; a[np.abs(vy)<36]=K; a[np.abs(vy)<34]=2; a[(np.abs(vy)<34)&(noise(XX-f*7,YY*2,14,8)>.58)]=15; a[(np.abs(vy)<34)&(noise(XX-f*7,YY*2,14,8)>.75)]=2
    for i in range(11): stamp(a,RBCI,(i*31+f*8)%300-15,302+((i*17)%50-25)+2*math.sin(f+i))
    c.a=a; c._im(); d=c.d; tl=W0("لشکر")-11.75
    for k in range(3):
        r=20+((f*7+k*26)%78); d.arc((117-r,84-r,117+r,84+r),25,155,fill=GLD,width=3)
    for i in range(18): u=(t*.75+i*.137)%1; x=117+(i*29%120-60)*u; y=96+u*160; d.rectangle((x-2,y-2,x+1,y+1),fill=GLD,outline=K)
    for i in range(9): virus(d,117+(i*19)%31-15,52+((i*23)%68),7,f,"evil",i) if i<5 else None
    TG=[(66,212),(118,204),(170,212),(222,226),(26,232)]
    for i,(gx,gy) in enumerate(TG):
        s0=.35+i*.18; u=(t-s0)/1.15
        if u<0: x=(i*50+t*110)%300-10; wbc(d,x,300,13,f,i,"war",False); continue
        u=ease(u); x=gx+(1-u)*-46; y=300+(gy-300)*u-(t>tl)*abs(math.sin(f*1.57/2+i))*5; wbc(d,x,y,16,f,i,"war",u>.4)
    if t<tl-.05: lbl(d,212,196,"پیامِ کمک","از سلولِ مریض",(150,140),GLD,True)
    return c
RBCI=spr(["..ooo..",".obbbo.","obhbbbo","obddbbo","obbbbdo",".obddo.","..ooo.."],{".":-1,"o":2,"b":15,"h":7,"d":5})
def s7(t,f):
    """Head in section, facing left: vessels in the turbinates widen until the airway is shut."""
    c=C(); a=np.full((H,W),K,np.uint8); a[(XX%18<1)|(YY%18<1)]=1; c.a=a; c._im(); tk=W0("کیپ")-14.5; s=ease((t-.1)/1.5); blk=ease((t-tk+.15)/.3)
    prof=[(150,10),(92,22),(62,56),(52,98),(54,128),(60,148),(48,176),(24,214),(22,228),(36,238),(54,240),(50,254),(42,264),(50,274),(44,284),(52,296),(50,322),(72,344),(120,352),(136,400),(136,500),(290,500),(290,10)]
    m=mask_poly(smooth(prof,5)); c.put(m,flat(.75-(XX-40)/500+(noise(XX,YY,22,5)-.5)*.3,[5,6,7],.3)); e=erode(m,4); c.put(m&~e,7); c.put(edge(m),K)
    b=mask_poly(smooth([(150,24),(100,34),(76,64),(74,98),(96,116),(150,120),(200,126),(280,130),(280,20)],5)); q=(noise(XX,YY,17,21)*5)%1; c.put(b,5); c.put(b&(q>.35),6); c.put(b&(np.abs(q-.12)<.1),4); c.put(edge(b),K)      # brain
    cav=mask_poly(smooth([(34,224),(40,204),(62,176),(84,150),(130,140),(180,146),(206,172),(212,214),(214,300),(216,500),(188,500),(190,300),(186,246),(130,238),(70,236)],5)); c.put(cav,1); c.put(edge(cav),K); d=c.d
    mo=mask_poly(smooth([(52,268),(80,262),(140,262),(184,272),(188,300),(150,296),(90,300),(56,280)],5)); c.put(mo,2); c.put(edge(mo),K); tg=mask_poly(smooth([(64,286),(90,274),(140,272),(180,290),(184,330),(120,332),(74,310)],5)); c.put(tg,flat(.8-(YY-270)/70,[5,15,6])); c.put(edge(tg),K); d=c.d
    for y0 in (258,290): d.rounded_rectangle((54,y0,62,y0+13),2,fill=CRM,outline=K)
    if s<.93:                                                                             # air still moves
        for k in range(9):
            u=(t*.9+k/9)%1; y=(178,204,230)[k%3]; x=30+u*170; w=9; d.line((x,y,x+w,y),fill=13,width=2); d.line((x+w,y,x+w-4,y-3),fill=13); d.line((x+w,y,x+w-4,y+3),fill=13)
    for i,(cx,cy,L) in enumerate(((132,163,44),(126,191,54),(124,220,58))):
        th=6+9.5*s+(blk*1.5); x=np.clip(XX,cx-L,cx+L); r=np.hypot((XX-x)*.8,YY-cy-3*np.sin((XX-cx)/22)); mm=(r<th)&mask_dil(cav); c.put(mm,flat(.85-(YY-cy+th)/(2.6*th)*.6+(noise(XX,YY,8,i)-.5)*.3,[5,6,7])); c.put(edge(mm),K); d=c.d
        w=2+round(6*s); p=[(x,cy+3*math.sin((x-cx)/22)+1.5*math.sin(x/6)) for x in range(cx-L+2,cx+L,4)]; d.line(p,fill=2,width=w+2,joint="curve"); d.line(p,fill=ORG,width=w,joint="curve")
        for k in range(5): u=(t*.6+k/5+i*.1)%1; x,y=p[int(u*(len(p)-1))]; d.rectangle((x-1,y-1,x+1,y+1),fill=7)
    if blk>0:
        m=cav&(YY>240-100*blk)&(XX<204); a=c.arr(); q=m&(a==1); a[q]=GLD; a[q&(noise(XX,YY,6,3)>.6)]=CRM; c.a=a; c._im(); d=c.d
        u=ease((t-tk-.1)/.8); x,y=36,232; d.line((x,y,x-1,y+26*u),fill=K,width=9); d.line((x,y,x-1,y+26*u),fill=GLD,width=6); d.ellipse((x-6,y+26*u-5,x+5,y+26*u+8),fill=GLD,outline=K); d.rectangle((x-3,y+26*u-1,x-2,y+26*u+1),fill=CRM)
        X0,Y0=30,186; rbox(d,X0-11,Y0-11,X0+11,Y0+11,K,4); [d.line((X0-6,Y0-6*q,X0+6,Y0+6*q),fill=ORG,width=4) for q in (-1,1)]
    if t<tk-.15: lbl(d,192,82,"رگ‌ها","گشادتر، خونِ بیشتر",(160,163),ORG,True)
    else: lbl(d,216,82,"راهِ هوا","بسته شد!",(150,178),ORG,True)
    return c
def mask_dil(m):
    q=np.pad(m,3); return np.any([q[3+i:q.shape[0]-3+i,3+j:q.shape[1]-3+j] for i in (-3,0,3) for j in (-3,0,3)],0)
def s8(c,t,f):
    go=t>.12; a=np.full((H,W),13,np.uint8); an=np.arctan2(YY-226,XX-135); a[((an*7/math.pi+f*.25)%2)<1]=CRM if go else 13; c.a=a; c._im(); j=(3,-3,2,-2)[f%4] if go and t<.75 else 0; z=1.2+.12*ease(t/.15)
    bust(c,135+j,196+(6 if go else -6),z,f,(0,0),2 if go else 3,.9,"o" if not go else "flat","girl",10); hy=196+(6 if go else -6); d=c.d; nose(d,135+j,hy,z)
    if go:
        r=20; x,y=135+j,hy+40*z; d.ellipse((x-r-2,y-r*.8-2,x+r+2,y+r+2),fill=K); d.ellipse((x-r,y-r*.8,x+r,y+r),fill=2); d.rectangle((x-13,y-r*.8+2,x+13,y-r*.8+8),fill=CRM); d.ellipse((x-11,y+6,x+11,y+r-1),fill=ORG); g=np.random.default_rng(3); a=c.arr()
        for k in range(90):
            q=g.uniform(0,6.28); v=g.uniform(60,330); u=1-math.exp(-(t-.12)*3.2); X=x+math.cos(q)*v*u; Y=y+math.sin(q)*v*u+60*(t-.12)**2
            if k%3==0: stamp(a,VS,X,Y)
            else: w=1+k%3; a[max(0,int(Y)-w):max(0,int(Y)+w),max(0,int(X)-w):max(0,int(X)+w)]=1 if k%2 else CRM
        c.a=a; c._im(); d=c.d; u=ease((t-.12)/.12); text(d,135+j,64,"هاپچه!",round(30+16*u),ORG,K,"m","Black")
def s9(c,t,f):
    """Who makes you feel bad? A little the virus, mostly your own defence."""
    a=np.full((H,W),5,np.uint8); a[(noise(XX,YY,34,3)>.58)&(BAY<.3)]=4; a[(XX%34<1)]=4; c.a=a; c._im(); hx,hy=135,240; bust(c,hx,hy,.98,f,(0,-4) if t<1.4 else (0,0),6 if t<1.4 else 9,1.0 if t<1.6 else .5,"wob" if t<1.4 else "o","girl",6); scarf(c,hx,hy,.98); nose(c.d,hx,hy,.98); d=c.d
    x,y=172,281; d.line((x-18,y-6,x+34,y-30),fill=K,width=9); d.line((x-18,y-6,x+34,y-30),fill=CRM,width=6); d.line((x-14,y-8,x+16,y-22),fill=ORG,width=2)     # thermometer
    for s in (-1,1):
        for k in range(2): u=(t*.9+k*.5)%1; X=hx+s*62; d.arc((X-8+s*u*8,206-u*34,X+8+s*u*8,222-u*34),90 if s>0 else -90,270 if s>0 else 90,fill=ORG,width=2)
    tb=W0("کارِ".replace("ِ",""))-17.75; g=ease((t-.45)/.9); x0,x1,y0,y1=22,248,92,126; rbox(d,x0-3,y0-3,x1+3,y1+3,K,5); d.rectangle((x0,y0,x1,y1),fill=3); xm=x1-46*ease(t/.35); d.rectangle((xm,y0,x1,y1),fill=VIR); d.rectangle((xm-(xm-x0)*g,y0,xm,y1),fill=GLD); d.rectangle((xm-2,y0,xm,y1),fill=K); d.line((x0+2,y0+3,x1-2,y0+3),fill=CRM)
    virus(d,x1-23,109,11,f)
    if t>=tb-.1: wbc(d,46,111,12,f,0,"war",False); text(d,128,118,"واکنشِ بدن",22,K,None,"m","Black")
    elif g>.5: text(d,112,119,"؟",28,K,None,"m","Black")
    if t>=tb+.05:
        for k,(X,Y,q) in enumerate(((40,160,"آبریزش"),(230,160,"گرفتگی"),(36,196,"عطسه"))):
            if t>tb+.05+k*.18: w=(lambda b:b[2]-b[0])(tw(q,font(16)))//2+7; X=min(max(X,w+4),W-w-4); rbox(d,X-w,Y-14,X+w,Y+11,K,4); text(d,X,Y+3,q,16,GLD,None)
def s10(c,t,f):
    """Winter: everyone breathes the same closed room."""
    th=W0("همه")-20.5; a=np.full((H,W),11,np.uint8); a[(XX%30<1)]=12; a[(noise(XX,YY,34,3)>.6)&(BAY<.2)]=GLD; wx=(XX>52)&(XX<218)&(YY>86)&(YY<204); a[wx]=flat(.2+(YY-86)/150,[1,3,13],.4)[wx]; h=YY-(176+7*np.sin(XX/17)); a[wx&(h>0)]=CRM; c.a=a; c._im(); d=c.d
    for i in range(46): x=54+(i*53+f*3)%162; y=88+(i*31+f*(6+i%3*2))%114; d.rectangle((x,y,x+1+(i%3==0),y+1+(i%3==0)),fill=CRM)
    for x in (80,196): d.polygon([(x-14,182),(x+14,182),(x,146)],fill=4,outline=K)
    a=c.arr(); fr=(wx&~((XX>59)&(XX<211)&(YY>93)&(YY<197)))|(wx&((np.abs(XX-135)<4)|(np.abs(YY-145)<2))); a[fr]=12; a[fr&((XX+YY)%9<2)]=2; c.a=a; c._im(); c.put(edge(wx),K); c.put(edge(fr),K); d=c.d
    for s in (-1,1): p=[(135+s*88,78),(135+s*118,78),(135+s*122,216),(135+s*92,216)]; d.polygon(p,fill=ORG,outline=K); [d.line((135+s*(94+k*8),80,135+s*(97+k*8),214),fill=2,width=2) for k in range(4)]
    d.rectangle((6,74,264,80),fill=GLD,outline=K); d.arc((128,132,142,150),180,360,fill=K,width=5); d.arc((129,133,141,150),180,360,fill=3,width=3); rbox(d,124,142,146,160,K,3); rbox(d,126,144,144,158,GLD,2); d.rectangle((134,148,136,154),fill=K)
    m=mask_poly(smooth([(-10,250),(30,232),(240,232),(280,250),(286,420),(-16,420)],5)); c.put(m,flat(.8-(YY-232)/200+(noise(XX,YY,14,4)-.5)*.3,[2,2,15],.3)); c.put(edge(m),K)
    sn=.0; P=((52,266,.56,"doc",0),(135,262,.62,"girl",1),(218,266,.56,"girl",2)); an=(t*1.1)%1<.35 and t>th
    for x,y,z,k,i in P:
        bust(c,x,y,z,f+i*9,((3,0),(0,1),(-3,0))[i],(3 if an else 8) if i==1 else 8,.6,"o" if i==1 and an else "calm" if i else "calm",k,3); nose(c.d,x,y,z) if i==1 else None
        if i==2: hat(c,x,y,z)
    a=c.arr(); g=np.random.default_rng(5); q=max(0,t-th+.15)
    for i in range(70):
        s0=i*.022
        if q<s0: continue
        u=1-math.exp(-(q-s0)*2.4); an_=g.uniform(-3.1,.0); v=g.uniform(70,175); X=135+math.cos(an_)*v*u*1.1+4*math.sin(f*.3+i); Y=282+math.sin(an_)*v*u*1.25+3*math.cos(f*.4+i); stamp(a,VS if i%2 else VT,min(262,max(8,X)),max(94,Y))
    c.a=a; c._im(); d=c.d
    if t<th: u=ease(t/.25); flake(d,135,50,20*u,CRM,3,f*.05); text(d,206,62,"؟",40,CRM,K,"m","Black"); text(d,64,62,"؟",40,CRM,K,"m","Black")
    else: text(d,135,58,"هوای مشترک",20,CRM,K,"m","Black")
def s11(t,f):
    c=epi(f,True,top=236); d=c.d; j=(1,-1)[f%2]; u=t*30
    for x in range(20,270,34): h=16+(x*7)%17; d.polygon([(x-7,0),(x+7,0),(x,h+10)],fill=13,outline=K); d.line((x-2,1,x-1,h),fill=CRM)
    for i,(x,y) in enumerate(((68,168),(128,182))): wbc(d,x+j*(1 if i else -1),y,21,f,i,"cold",False); [d.line((x-26-k*5,y-8+k*3,x-24-k*5,y+8+k*2),fill=13,width=2) for k in range(2)]; [d.polygon([(x+k-3,y-19+abs(k)//4),(x+k+3,y-19+abs(k)//4),(x+k,y-9)],fill=13,outline=K) for k in (-9,0,9)]
    for i in range(5): p=(t*62+i*56)%330-30; virus(d,p,(104,222,128,226,96)[i]+4*math.sin(f*.7+i),(12,10,10,11,9)[i],f,"evil",i)
    a=c.arr(); 
    for i in range(16): stamp(a,VS,(i*47+f*5)%290-8,80+(i*29)%140)
    c.a=a; c._im(); d=c.d; x=236; d.rounded_rectangle((x-9,84,x+9,196),8,fill=K); d.rounded_rectangle((x-7,86,x+7,194),6,fill=CRM); lv=100+58*ease((t-.1)/1.1); d.ellipse((x-14,184,x+14,212),fill=K); d.ellipse((x-12,186,x+12,210),fill=ORG); d.rectangle((x-3,lv,x+3,192),fill=ORG); [d.line((x-7,y,x-3,y),fill=K) for y in range(94,184,9)]
    text(d,196,90,"دمای بینی",15,CRM,K); d.text((196,108),"۳۷°" if lv<120 else "۳۵°" if lv<142 else "۳۲°",font=font(20,"Black"),fill=GLD,anchor="mm",stroke_width=0)
    return c
def s12(c,t,f):
    a=np.full((H,W),13,np.uint8); a[((XX%36)<2)|((YY%36)<2)]=CRM; a[(noise(XX,YY,40,3)>.6)&(BAY<.2)]=3; m=YY>300; a[m]=flat(.8-(YY-300)/220+(noise(XX,YY*2,20,5)-.5)*.2,[3,CRM,CRM],.3)[m]; a[(YY>298)&(YY<=300)]=K; c.a=a; c._im(); d=c.d
    for w,cc in ((38,K),(34,3),(14,CRM)): d.line([(250,-6),(250,74),(236,92),(150,92),(138,104),(138,122)],fill=cc,width=w,joint="curve")
    d.rectangle((117,118,159,128),fill=K); d.rectangle((119,120,157,126),fill=3)
    x=np.abs(XX-138-1.5*np.sin(YY/9+f*1.6)); m=(x<13)&(YY>127)&(YY<300); c.put(m,1); c.put(m&(x<10),13); c.put(m&(np.abs(XX-133-2*np.sin(YY/13-f*1.3))<2.5),CRM)
    rb=5*math.sin(f*1.57)
    for s in (1,-1):                                                                      # two hands rubbing
        pt=[(-16,118),(28,150),(70,158),(116,170),(150,186),(160,200),(146,208),(104,204),(148,216),(156,230),(138,234),(98,224),(132,242),(134,254),(116,254),(74,240),(40,250),(-16,262)] ; pt=[(135+s*(x-125+s*rb*1.0),y+20+(s<0)*8+s*rb*.5) for x,y in pt]; m=mask_poly(smooth(pt,5)); c.put(m,flat(.85-(YY-140)/170+(noise(XX,YY,16,3)-.5)*.2,[6,7,8,8],.3)); c.put(edge(m),K)
        m=mask_poly([(135+s*(x-125),y+20+(s<0)*8) for x,y in ((-20,104),(6,116),(8,256),(-20,276))]); c.put(m,5); c.put(m&(XX%7<2),4); c.put(edge(m),K)
    d=c.d; g=np.random.default_rng(6)
    for k in range(46): x,y=g.uniform(56,214),g.uniform(150,262); r=g.uniform(4,12)+(k+f)%3; d.ellipse((x-r,y-r,x+r,y+r),fill=CRM,outline=13); d.arc((x-r+2,y-r+2,x+r-2,y+r-2),190,260,fill=3)
    a=c.arr()
    for k in range(26):
        u=(t*1.25+k*.071)%1; X=138+(k*31%120-60)*(1-u*.3); Y=214+u*150
        stamp(a,VS,X,Y)
    c.a=a; c._im(); d=c.d
    for k in range(9): u=(t*.6+k*.13)%1; r=4+(k%4)*3; x=30+(k*47)%220+6*math.sin(f*.5+k); y=230-u*200; d.ellipse((x-r,y-r,x+r,y+r),outline=CRM,width=2); d.point((x-r*.4,y-r*.4),fill=CRM)
    lbl(d,64,86,"آب و صابون","۲۰ ثانیه",(92,180),GLD,True)
def s13(t,f):
    """An antibiotic bounces off: it has nothing to grab on a virus."""
    c=C(); a=np.full((H,W),K,np.uint8); n=noise(XX,YY,40,5); a[n>.5]=1; a[(n>.43)&(n<=.5)&(BAY<.5)]=1; a[np.abs(((noise(XX,YY,48,12)*5)%1)-.5)<.03]=2; c.a=a; c._im(); d=c.d; th=.55; vx,vy=186,196; hit=t>=th
    q=t-th; u=min(1,t/th)**1.6; px,py=(-30+(vx-68+30)*u,150+(vy-150)*u) if not hit else (vx-68-34*ease(q/.35),vy+16*ease(q/.35)+3*math.sin(f*.8)); an=.5-.5*u if not hit else -.25-1.0*ease(q/.35)
    L,r=24,15; ca,sa=math.cos(an),math.sin(an); lx=(XX-px)*ca+(YY-py)*sa; ly=-(XX-px)*sa+(YY-py)*ca; m=np.maximum(np.abs(lx)-L*.7,0)**2+ly**2; c.put(m<(r+3)**2,K); c.put(m<r*r,GLD); c.put((m<r*r)&(lx>0),CRM); c.put((m<r*r)&(ly>5)&(lx<0),11); c.put((m<r*r)&(ly>5)&(lx>0),3); c.put((m<r*r)&(np.abs(ly+7)<1.6)&(np.abs(lx)<L*.8),CRM); c.put((m<r*r)&(np.abs(lx)<1.2),K); d=c.d
    for s in (-1,1): X,Y=px+s*8*ca+2*sa,py+s*8*sa-2*ca; d.ellipse((X-4,Y-4,X+4,Y+4),fill=CRM,outline=K); d.rectangle((X-1,Y-1,X+1,Y+1),fill=K)
    if hit: d.arc((px-6,py+5,px+6,py+14),200,340,fill=K,width=2)
    b=(2*math.sin(f*1.2) if t>1 else 0); virus(d,vx+(3 if 0<=q<.12 else 0),vy+b,44,f); 
    if hit:
        for k in range(3):
            rr=54+k*3
            if q<.45 or f%4<1: d.arc((vx-rr,vy-rr,vx+rr,vy+rr),130,230,fill=13 if k%2 else CRM,width=2)
        if q<.35:
            for k in range(9): a_=2.2+k*.24; R0=58+q*60; d.line((vx+R0*math.cos(a_),vy+R0*math.sin(a_),vx+(R0+12)*math.cos(a_),vy+(R0+12)*math.sin(a_)),fill=GLD,width=3)
    lbl(d,72,112,"آنتی‌بیوتیک","فقط برای باکتری",(int(px),int(py-r-2)),GLD,True) if t>.75 else None
    te=W0("اثر")-26.75
    if t>=te: u=ease((t-te)/.15); X0,Y0=px,py; L=20+16*(1-u); [[d.line((X0-L,Y0-L*s,X0+L,Y0+L*s),fill=cc,width=w) for s in (-1,1)] for w,cc in ((12,K),(7,ORG))]
    if t>1.9: text(d,vx,vy-66,"هه هه!",18,VIR,K,"m","Black")
    for i in range(12): x=(i*53+f*2)%290-10; y=66+(i*83)%270; (abs(x-vx)>62 or abs(y-vy)>62) and abs(y-112)>34 and abs(x-px)>42 and stampim(c,VS,x,y)
    return c
def stampim(c,s,x,y): a=c.arr(); stamp(a,s,x,y); c.a=a; c._im(); 
TP={2:("روزِ عادی","play"),3:("داخل دماغ","play"),4:("داخل سلول","play"),5:("یک روز بعد","ff"),6:("روز ۲","ff"),10:("هوای سرد","play")}
def draw(i,t):
    f=int(t*8+1e-6); T=T0[i]+t; c=C()
    if i in (0,1,2,7,8,9,11): (s1,s2,s3,None,None,None,None,s8,s9,s10,None,s12)[i](c,t,f); pal=MUG if i==1 else OUTC
    else: c=s4(c,t,f) if i==3 else {4:s5,5:s6,6:s7,10:s11,12:s13}[i](t,f); pal=INC if i==10 else INP
    if i in TP: tape(c.d,*TP[i],**({"y":46} if i in (4,) else {"y":22} if i in (5,6) else {"y":60} if i==10 else {}))
    capt(c.d,T); a=np.array(c.im); n=round(t*30)
    if i in (2,5,9) and n<4:
        r=random.Random(n+i)
        for _ in range(9): y=r.randrange(H-14); h=r.randrange(3,14); a[y:y+h]=np.roll(a[y:y+h],r.randrange(-26,27),1); a[y,::2]=CRM
    im=Image.fromarray(a); im.putpalette(pal); return im
