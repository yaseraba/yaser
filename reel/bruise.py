"""«Why do we bruise, and why does the colour keep changing?»: 24 s.
Shots 3-8 are one continuous skin cross-section that evolves with time. Two 16-colour palettes: outside / inside.
Index names below keep the meaning the shared text helpers expect (0 dark, 3 dim text, 9 cream, 10 gold, 15 accent)."""
from kiss import *
from kiss import _tape
SLOW=1; T0=[0,2,4,6,9,12,15,18,20,24]; SHOTS=list(zip(T0[:-1],T0[1:]))
hexp=lambda s:[int(h[i:i+2],16) for h in s.split() for i in (0,2,4)]
#            0      1      2      3      4      5      6      7      8      9      10     11     12     13     14     15
PIN =hexp("0a1417 10262b 4a0a1e a84a62 54307c 8e1428 b23c70 cc7484 eea6b0 fbeed2 e8b84a a86c28 5a3018 f8e458 5c9c3c e43c4c")
POUT=hexp("141820 2c6468 93482f 56609a 623a72 a62c42 c67050 e49c74 f5c89c fbeed2 e9c65c a56e38 5f3a22 74b4a8 809c4c ea5a3e")
BG2,WINE,PD,PUR,RED,MG,PM,PL,YEL,GR,BRT=1,2,3,4,5,6,7,8,13,14,15
def flat(v,cols,soft=.0):
    """Cel shading: hard bands, with an optional thin dithered seam."""
    q=np.clip(v,0,.9999)*len(cols); i=np.minimum((q+(BAY-.5)*soft).clip(0).astype(int),len(cols)-1); return np.array(cols,np.uint8)[i]
def vor(px,py,P,asp=1.):
    d2=(px[:,None]-P[:,0])**2+((py[:,None]-P[:,1])*asp)**2; i=d2.argmin(1); two=np.sqrt(np.partition(d2,1,1)[:,:2]); two.sort(1); return i,two[:,0],two[:,1]-two[:,0]
LIGHT={YEL}   # swatches that need dark text
def cap(d,lines,t,dur,y=372):
    """Word-by-word captions; a colour word sits on a swatch of its own colour (h = palette index, 1 = accent)."""
    ft=font(21,"Black"); n=sum(len(l) for l in lines); k=0; y+=max(0,round(6-t*30))
    for j,segs in enumerate(lines):
        ws=[(q,h,ft.getlength(q,direction="rtl",mode="1")) for q,h in segs]; sp=[13 if h>1 else 6 for _,h in segs]; tot=sum(w for *_,w in ws)+sum(sp[1:])+(6 if segs[0][1]>1 else 0)+(6 if segs[-1][1]>1 else 0); cy=y+j*34
        rbox(d,W//2-tot//2-9,cy-16,W//2+tot//2+9,cy+15,K,5); x=W/2+tot/2-(6 if segs[0][1]>1 else 0)
        for i,(q,h,w) in enumerate(ws):
            on=t>=k*dur*.45/n-1e-6; k+=1; cc=3
            if on: cc=ORG if h==1 else CRM
            if on and h>1: rbox(d,round(x-w)-5,cy-13,round(x)+4,cy+12,h,4); cc=K if h in LIGHT else CRM
            d.text((round(x-w),cy+6),q,font=ft,fill=cc,direction="rtl",anchor="ls"); x-=w+(sp[i+1] if i+1<len(ws) and (h<2) else 13)
def lbl(d,x,y,l1,l2,to,col=GLD,chip=False):
    if chip: q=max((lambda b:b[2]-b[0])(tw(l,font(16 if l==l1 else 15))) for l in (l1,l2) if l)//2+7; x=max(x,q+4); rbox(d,x-q,y-15,x+q,y+(28 if l2 else 10),K,4)
    a,b=text(d,x,y,l1,16,CRM,K); yy=y+6
    if l2: a2,b2=text(d,x,y+18,l2,15,col,K); a,b=min(a,a2),max(b,b2); yy=y+25
    sx=min(max(to[0],a+6),b-6)
    for o,c in ((-1,K),(1,K),(0,CRM)): d.line((sx+o,yy,to[0]+o,to[1]),fill=c)
    d.rectangle((to[0]-2,to[1]-2,to[0]+2,to[1]+2),fill=K); d.rectangle((to[0]-1,to[1]-1,to[0]+1,to[1]+1),fill=CRM)

# =============================== inside: the skin ===============================
SURF=168; VY=lambda x:326+5*np.sin(x/37+.6); CAPX=[26,70,114,158,202,246]; DUCT=[92,182]
def tube(d,p,w,o=WINE,b=RED,h=None):
    d.line(p,fill=o,width=w+3,joint="curve"); d.line(p,fill=b,width=w,joint="curve")
    if h is not None: d.line([(x-1,y) for x,y in p],fill=h,width=max(1,w//3),joint="curve")
def wob(x0,y0,x1,y1,a=3,k=2,n=14,ph=0): return [(x0+(x1-x0)*i/n+a*math.sin(i/n*math.pi*k+ph),y0+(y1-y0)*i/n) for i in range(n+1)]
def loop_path(x): return [(x-9,272),(x-8,252),(x-7,236),(x-4,228),(x,226),(x+4,228),(x+7,236),(x+8,252),(x+9,272)]
def build(broken):
    X,Y=XX,YY; a=np.full((H,W),K,np.uint8); a[(Y>96)]=BG2; a[(Y>88)&(Y<=96)&(BAY<.5)&(Y%2==0)]=BG2
    e=Y-(SURF+1.5*np.sin(X/40)); rg=np.random.default_rng(4); jn=56+5*np.cos((X-26)*2*math.pi/44)
    m=e>=jn; n=noise(X,Y*1.5,30,1); n2=noise(X*1.1,Y*1.8,17,2)                   # dermis with collagen swirls
    a[m]=PM; b=np.abs(((n*6)%1)-.5); a[m&(b<.045)]=PD; a[m&(np.abs(((n2*4)%1)-.5)<.05)&(n>.5)]=PL; a[m&(e<jn+7)&(BAY<.45)]=PL
    a[(Y>352)&m]=PD; a[(Y>352)&m&(np.abs(((n2*4)%1)-.5)<.06)]=PM; a[(Y>366)&m]=PM; a[(Y>366)&m&(b<.05)]=PD; a[(Y>388)&m]=PD
    c=C(); c.a=a; c._im(); d=c.d
    for x,y,rx,ry in [(rg.integers(4,266),rg.integers(240,392),rg.integers(4,9),rg.integers(2,4)) for _ in range(46)]: d.ellipse((x-rx,y-ry,x+rx,y+ry),outline=PD if y<352 or y>366 else PM)
    for x in DUCT:                                                                   # sweat ducts and glands
        p=wob(x,214,x-2,360,3,3); d.line(p,fill=BRN,width=11,joint="curve"); d.line(p,fill=OCH,width=9,joint="curve"); d.line(p,fill=GLD,width=6,joint="curve")
        for i in range(36):
            y=216+i*4; xx=x+3*math.sin((y-214)/146*math.pi*3)-1
            for s in (-3,2): d.point((xx+s+(i%2),y),fill=BRN)
        d.ellipse((x-15,354,x+13,374),fill=GLD,outline=BRN); d.ellipse((x-11,357,x+9,371),outline=OCH,width=2); d.ellipse((x-6,360,x+4,368),fill=CRM,outline=BRN); d.point((x-1,364),fill=BRN)
    for x,y in ((48,298),(228,296)):                                                 # touch corpuscles
        d.ellipse((x-9,y-8,x+9,y+8),fill=CRM,outline=BRN); d.ellipse((x-6,y-6,x+7,y+6),outline=OCH); d.pieslice((x-5,y-5,x+5,y+5),-60,120,fill=BRT); d.ellipse((x-3,y-3,x+2,y+3),fill=GLD,outline=OCH)
    for x in (48,136,224): tube(d,wob(x,274,x+8,320,4,1),6)
    tube(d,[(x,273+3*math.sin(x/17)) for x in range(-6,280,6)],5)
    for x in CAPX:
        p=loop_path(x)
        if broken and x in (114,158):
            tube(d,p[:3],5); tube(d,p[-2:],5)
            for q in (p[2],p[-2]):
                for k in range(5): an=-2.6+k*.5; d.line((q[0],q[1],q[0]+7*math.cos(an),q[1]+7*math.sin(an)),fill=BRT if k%2 else WINE,width=2)
        else: tube(d,p,5)
    a=c.arr()
    # epidermis: rounded keratinocytes, tall basal cells, stacked dead flakes on top
    P=np.array([(x+(r%2)*6.5+rg.uniform(-1.4,1.4),10+r*8.6+rg.uniform(-1.2,1.2)) for r in range(-1,6) for x in range(-6,280,13)]); m=(e>=9)&(e<47); i,d1,g=vor(X[m],e[m],P,1.15); q=np.full(i.shape,PL,np.uint8)
    dx=X[m]-P[i,0]; dy=e[m]-P[i,1]; q[(dx+dy*1.3>3.6)]=PM; q[(dx+dy<-5)&(g>3)]=CRM; q[d1<3.3]=PM; q[(d1<2.4)]=MG; q[(np.abs(dx+.6)<1)&(np.abs(dy+.6)<1)]=CRM; q[g<1.9]=MG; q[(e[m]>38)&(g<1.9)]=WINE; a[m]=q
    m=(e>=45)&(e<jn); u=((X+1.3*np.sin(Y/3))/8.2)%1; k=np.floor(X/8.2); v=(e-45)/(jn-45); a[m]=MG; a[m&(u>.55)]=RED; a[m&((u<.13)|(v<.08))]=WINE; a[m&(np.hypot((u-.45)*8,(v-.5)*9)<2.1)]=PL; a[m&(np.hypot((u-.45)*8,(v-.5)*9)<1.1)]=WINE
    m=(e>=jn)&(e<jn+1.6); a[m]=PL
    m=(e>=0)&(e<9.5); r=np.floor(e/3.2); u=((X+r*8+4*np.sin(r*5+np.floor(X/19)))/16)%1; v=(e/3.2)%1; a[m]=GLD; a[m&(v<.35)]=CRM; a[m&((v>.72)|(u<.07))]=OCH; a[(e>=-1.2)&(e<0)]=BRN
    # fat lobules
    P=np.array([(x+(r%2)*17+rg.uniform(-7,7),408+r*25+rg.uniform(-5,5)) for r in range(-1,5) for x in range(-20,300,35)]); m=(Y>398+2*np.sin(X/20)); i,d1,g=vor(X[m],Y[m],P,1.25); dx=X[m]-P[i,0]; dy=Y[m]-P[i,1]; li=-(dx*.7+dy*1.2)+3*np.sin(i*7.)
    q=np.full(i.shape,GLD,np.uint8); q[li<-7]=OCH; q[(li>7)&(((dx*1.0-dy*.8)%19)<13)]=CRM; q[g<5]=OCH; q[g<3.6]=PM; q[(g<1.2)]=PD; a[m]=q
    # the big vessel's wall
    w=Y-VY(X); s=np.floor((X+3*np.sin(Y))/13); a[np.abs(w)<19]=WINE; a[(w>-18)&(w<-13)]=PL; a[(w>-18)&(w<-16.5)&(np.sin(s*9)>-.2)]=CRM; a[(w>-13)&(w<-12)]=RED; a[(w>12)&(w<17)]=RED; a[(w>13)&(w<15)&(np.sin(s*7+1)>-.1)]=BRT
    a[(np.abs(w)<11.5)&(noise(X*1.7,Y*2,5,8)>.6)]=RED
    return a
BGOK,BGBR=build(False),build(True)
def spr(rows,m): return np.array([[m[ch] for ch in r] for r in rows])
_R=["..ooo..",".obbbo.","obhbbbo","obddbbo","obbbbso",".obsso.","..ooo.."]
RBC={k:spr(_R,v) for k,v in {"red":{".":-1,"o":WINE,"b":BRT,"h":CRM,"d":RED,"s":RED},"mid":{".":-1,"o":WINE,"b":RED,"h":BRT,"d":WINE,"s":WINE},"pur":{".":-1,"o":K,"b":PUR,"h":PM,"d":WINE,"s":WINE}}.items()}
PLT=spr(["..o..o..",".oggogo.","oghggggo",".oggggo.","ogggogo.",".oo.oo.."],{".":-1,"o":BRN,"g":GLD,"h":CRM})
NEU=spr(["...o..o...",".ooco.co..",".occcccco.","occmcmcco.",".ocmmcmcoo","occcmmcco.",".occccccoo","oo.occo.o.","...oo.o..."],{".":-1,"o":BRN,"c":CRM,"m":MG})
def stamp(a,s,x,y):
    h,w=s.shape; x=int(round(x))-w//2; y=int(round(y))-h//2; x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0: return
    t=s[y0-y:y1-y,x0-x:x1-x]; v=a[y0:y1,x0:x1]; v[t>=0]=t[t>=0]
rg=np.random.default_rng(11); BREAK=((106,238),(166,240),(121,250),(150,252)); CELLS=[]
while len(CELLS)<300:                                                              # where each escaped red cell ends up
    x,y=rg.uniform(38,234),rg.uniform(231,306); r=math.hypot((x-136)/94,(y-250)/50)
    if r>1-.25*rg.random() or any((x-c[0])**2+((y-c[1])*1.1)**2<34 for c in CELLS[-300:]):
        if rg.random()<.004: CELLS.append((x,y)) if r<1 else None
        continue
    CELLS.append((x,y))
CELLS=[(x,y,min(BREAK,key=lambda b:(b[0]-x)**2+(b[1]-y)**2),) for x,y in CELLS]
CELLS=[dict(x=x,y=y,b=b,t=5.08+math.hypot(x-b[0],y-b[1])/38+rg.random()*1.1,ox=9.2+rg.random()*2.0,ph=rg.integers(0,8),gone=99.) for x,y,b in CELLS]
MAC=[]
for k,x0 in enumerate((52,100,136,172,218,240)):
    cx=62+k*30; way=[(11.5+k*.16,x0,326),(12.1+k*.16,cx,300)]
    for j in range(7): way.append((12.8+k*.13+j*.78,cx+rg.uniform(-24,24),(246,276,240,290,256,282,250)[(j+k)%7]+rg.uniform(-6,6)))
    way+=[(18.6+k*.12,x0+6,304),(19.5+k*.1,x0+14,326)]; MAC.append(way)
def mpos(k,t):
    w=MAC[k]
    if t<=w[0][0]: return None
    for (ta,xa,ya),(tb,xb,yb) in zip(w,w[1:]):
        if t<tb: u=ease((t-ta)/(tb-ta)); return xa+(xb-xa)*u,ya+(yb-ya)*u
    return None
for t in np.arange(12,18.2,.125):
    for k in range(6):
        p=mpos(k,t)
        if p:
            for c_ in CELLS:
                if c_["gone"]>90 and (c_["x"]-p[0])**2+(c_["y"]-p[1])**2<200: c_["gone"]=t
for c_ in CELLS:
    if c_["gone"]>90: c_["gone"]=13.6+rg.random()*2.6
    c_["yel"]=max(c_["gone"]+.3,15.1+rg.random()*1.7); c_["out"]=17.7+rg.random()*1.5; c_["dx"],c_["dy"]=rg.uniform(-9,9),rg.uniform(-8,8)
def press(t):
    if t<4.86: return 0
    if t<5.12: return 42*ease((t-4.86)/.26)
    if t<5.75: return 42-3*math.sin((t-5.12)*30)*math.exp(-(t-5.12)*9)
    if t<6.4: return 42-50*ease((t-5.75)/.65)
    return -8*(1-ease((t-11)/6))
def macro(c,x,y,f,seed,load,r=17):
    """Macrophage: pseudopods, ruffled rim, kidney nucleus, whatever it has eaten."""
    lx,ly=XX-x,YY-y; an=np.arctan2(ly,lx); rr=np.hypot(lx/1.22,ly)
    R=r*(.82+.13*np.sin(an*5+seed+f*.55)+.1*np.sin(an*3-seed*2-f*.4)+.07*np.sin(an*11+seed*3+f)); m=rr<R; c.put(rr<R+1.6,BRN); v=.66-(lx+ly*1.5)/(r*4.2)-(rr/np.maximum(R,1))**4*.18+(noise(lx+50,ly+50,4,seed)-.5)*.35
    c.put(m,flat(v,[OCH,OCH,GLD,GLD,CRM])); c.put(m&(rr>R-1.8)&(lx+ly<0),CRM); d=c.d; d.ellipse((x-8,y-6,x+5,y+5),fill=BRN,outline=WINE); d.ellipse((x-6,y-4,x-1,y),fill=OCH); d.point((x-4,y-3),fill=GLD)
    for j,col in enumerate(load): q=j*1.7+seed; px,py=x+(r*.62)*math.cos(q)*1.2+1,y+(r*.6)*math.sin(q); d.ellipse((px-3,py-3,px+3,py+3),fill=col,outline=BRN); d.point((px-1,py-1),fill=CRM)
def table(c,by,f):
    """The table's edge, magnified: varnish, end grain, splinters."""
    x=XX-136; e=by-(np.abs(x)/50)**2.4*20-YY+1.2*np.sin(XX/3.1)*np.sin(XX/7.7); m=(e>0)&(np.abs(x)<92-np.maximum(0,30-e)*.3)
    g=np.sin((np.hypot(x*.55,(YY-by-60)*1.05)+9*noise(XX,YY-by+400,26,3))/3.1); q=flat(.55+.3*g+(noise(XX*2.2,(YY-by+400)*.7,6,4)-.5)*.5,[BRN,OCH,OCH,GLD]); c.put(m,q); c.put(m&(e<5),GLD); c.put(m&(e<2.6),CRM); c.put(m&(e>5)&(e<7),BRN); c.put(edge(m),K)
def heme(c,x,y,t,f):
    """Lens: the pigment molecule itself. Ring closed with iron -> opens (green) -> yellow."""
    r0=37; pop=ease((t-9.25)/.25)*(1-ease((t-17.75)/.2)); 
    if pop<=.05: return
    R=r0*pop; rr=np.hypot(XX-x,YY-y); c.put(rr<R+3.5,K); c.put(rr<R+2.2,CRM); c.put(rr<R,flat(.8-rr/(R*1.5)+(noise(XX,YY,9,4)-.5)*.3,[K,BG2,BG2])); c.put((rr<R-2)&(rr>R-4)&(XX+YY<x+y-20),PM)
    if pop<1: return
    d=c.d; op=ease((t-12.9)/.5); col=BRT if t<10.4 else PUR if t<13.1 else GR if t<15.7 else YEL; hi=CRM if col!=PUR else PL; ro=.06*math.sin(f*.7)
    pts=[]; 
    for k in range(4): b=math.radians(-90+45+90*k)*1; b=math.radians(90)+(math.radians(-135+90*k))*(1-.2*op)+ro; rad=18+3*op; pts.append((x+rad*math.cos(b),y+rad*math.sin(b),b))
    for k in range(3 if op>.3 else 4):
        p,q=pts[k],pts[(k+1)%4]; d.line((p[0],p[1],q[0],q[1]),fill=K,width=6); d.line((p[0],p[1],q[0],q[1]),fill=col,width=3)
    for px,py,b in pts:
        pg=[(px+8*math.cos(b+math.pi+j*2*math.pi/5),py+8*math.sin(b+math.pi+j*2*math.pi/5)) for j in range(5)]; d.polygon(pg,fill=col,outline=K); d.line(pg+[pg[0]],fill=K,width=2); d.ellipse((px-3,py-3,px+3,py+3),fill=K); d.point((px-4,py-5),fill=hi)
        ex,ey=px+13*math.cos(b),py+13*math.sin(b); d.line((px+7*math.cos(b),py+7*math.sin(b),ex,ey),fill=col,width=2); d.rectangle((ex-1,ey-1,ex+1,ey+1),fill=hi)
    fe=ease((t-13.3)/.9); fx,fy=x+fe*52,y-fe*34
    if fe<1 and math.hypot(fx-x,fy-y)<33:
        if op<.3:
            for px,py,b in pts: d.line((x,y,px-5*math.cos(b),py-5*math.sin(b)),fill=GLD)
        d.ellipse((fx-6,fy-6,fx+6,fy+6),fill=OCH,outline=K); d.ellipse((fx-4,fy-4,fx+1,fy+1),fill=GLD)
    o=ease((t-10.1)/.8)
    if o<.75:
        for s in (-1,1): ox,oy=x+s*4+o*24,y-8-o*34; d.ellipse((ox-4,oy-4,ox+4,oy+4),fill=CRM,outline=K); d.point((ox-1,oy-2),fill=PL)
def inside(t):
    f=int(t*8+1e-6); tq=f/8; c=C(); D=press(t); g=np.exp(-((XX-136)/54)**2); fall=np.clip(1-(YY-SURF)/230,0,1)**1.2; disp=D*g*fall
    src=np.clip(np.round(YY-disp),0,H-1).astype(int); bg=BGBR if 5.0<=t<18 else BGOK; a=bg[src,XX.astype(int)]
    if t>=5: a[(YY<SURF+disp+0)&(YY>SURF)&(src<SURF-1)]=BG2
    dp=lambda x,y:y+D*math.exp(-((x-136)/54)**2)*max(0,min(1,1-(y-SURF)/230))**1.2
    # stain spreading through the tissue, recoloured stage by stage
    rad=np.hypot((XX-136)/104,(YY-252)/62)+(noise(XX,YY,16,21)-.5)*.5; grow=1.02*ease((t-5.1)/3.2)*(1-.85*ease((t-17.6)/2)); tis=(a==PM)|(a==PD)|(a==PL)
    m=tis&(rad<grow)&(YY<310); n=noise(XX,YY,12,31); col=np.full((H,W),RED,np.uint8)
    for t0,cc in ((9.2,PUR),(12.6,GR),(15.4,YEL),(17.9,OCH)): col[((t-t0)/1.7>n*.8+rad*.25)]=cc
    dens=.62*(1-.55*ease((t-17.4)/1.6)); mm=m&(BAY<dens*np.clip((grow-rad)*4,0,1)); a[mm]=col[mm]
    # big vessel traffic
    for i in range(46): x=(i*37.7+tq*(26+i%5*3))%300-15; y=VY(x)+((i*7.3)%18-9); a[int(y):int(y)+2,max(0,int(x)):max(0,int(x)+3)]=BRT if i%4 else PL
    for i in range(5): x=(i*61+tq*22)%310-20; stamp(a,(PLT,NEU,PLT,NEU,NEU)[i],x,VY(x)+(i*5)%9-4)
    for i in range(60): x=(i*4.7+tq*14)%282-6; y=dp(x,273+3*math.sin(x/17)); a[min(H-1,int(y)),min(W-1,max(0,int(x)))]=BRT if i%3 else PL
    for cx in CAPX:
        if cx in (114,158) and 5<=t<18: continue
        for i in range(4): u=((tq*.5+i/4+cx*.13)%1)*8; p=loop_path(cx); k=min(7,int(u)); w_=u-k; x=p[k][0]+(p[k+1][0]-p[k][0])*w_; y=dp(x,p[k][1]+(p[k+1][1]-p[k][1])*w_); a[int(y):int(y)+2,int(x)]=PL if i%2 else BRT
    # escaped red cells
    for q in CELLS:
        if t<q["t"]: continue
        if t<q["gone"]:
            u=ease((tq-q["t"])/.8); x=q["b"][0]+(q["x"]-q["b"][0])*u; y=q["b"][1]+(q["y"]-q["b"][1])*u; j=((f+q["ph"])%8==0); stamp(a,RBC["red" if t<q["ox"] else "mid" if t<q["ox"]+.45 else "pur"],x+j,dp(x,y))
        elif t<q["out"]+1.1:
            u=min(1,(tq-q["gone"])/1.5); o=ease((tq-q["out"])/1.0); x=q["x"]+q["dx"]*u; y=q["y"]+q["dy"]*u; y+=(326-y)*o; cc=YEL if t>=q["yel"] else GR; s=1 if q["ph"]%2 else 2; xi,yi=int(x),int(y)
            if 2<xi<W-4: a[yi-s:yi+s+1,xi-s+1:xi+s]=cc; a[yi-s+1:yi+s,xi-s:xi+s+1]=cc; a[yi+s,xi-s+1:xi+s]=BRN if cc==YEL else K; a[yi-s+1,xi-s+1]=CRM
    # platelets plug the tears, fibrin threads hold them
    if 6.3<t<16.5:
        for i in range(26):
            b=BREAK[i%4]; r=np.random.default_rng(i); t0=6.3+i*.06; x,y=b[0]+r.uniform(-13,13),b[1]+r.uniform(-11,9)
            if t>t0 and t<13.6+i*.1: u=ease((tq-t0)/.5); stamp(a,PLT,x,y+(1-u)*34)
    c.a=a; c._im(); d=c.d
    if 7.4<t<14.2:
        r=random.Random(3)
        for i in range(int(min(1,(t-7.4)/1.4)*30*(1-ease((t-13)/1.2)))): b=BREAK[i%4]; q=r.uniform(0,3.14); L=r.uniform(9,22); d.line((b[0]-L*math.cos(q),b[1]-L*math.sin(q)*.7,b[0]+L*math.cos(q),b[1]+L*math.sin(q)*.7),fill=CRM if i%3 else GLD)
    a=c.arr()
    for i in range(9):                                                               # neutrophils arrive first
        t0=8.6+i*.22; x0=30+i*26; u=ease((tq-t0)/1.5); o=ease((tq-13.5-i*.12)/1.2)
        if tq>t0 and o<1: x=x0+(136-x0)*.35*u+2*math.sin(f*.6+i); y=326-u*(34+(i*17)%44)+o*70; stamp(a,NEU,x,min(y,326))
    c._im(); d=c.d
    for k in range(6):
        p=mpos(k,tq)
        if p:
            e_=max(0,min(5,int((tq-13+k*.1)*1.7))); cc=[PUR if tq<13.6 else GR if tq<16 else (YEL if j%2 else BRN) for j in range(e_)]
            if tq>17.6: cc=[BRN]*4
            macro(c,p[0],p[1],f,k*3+1,cc)
    if t>17.4:                                                                       # leftover iron grains
        r=random.Random(8)
        for i in range(34):
            x,y=r.gauss(136,42),r.gauss(256,18)
            if t<18.4+r.random()*1.8: c.d.rectangle((x,y,x+1,y+1),fill=BRN); c.d.point((x,y),fill=OCH)
    if t<6.6:
        by=(60+108*ease((t-4)/.86)) if t<4.86 else SURF+press(t) if t<5.75 else SURF+42-(t-5.75)**1.5*330
        if by>-10: table(c,by,f)
    d=c.d
    if 5<=t<5.4:                                                                     # shock through the tissue
        for k in range(3): r=(t-5)*330-k*16; d.arc((136-r,206-r*.6,136+r,206+r*.6),15,165,fill=CRM,width=2) if r>4 else None
        a=np.roll(c.arr(),((3,-3,2,-1)[int(t*30)%4]),0); c.a=a; c._im()
    heme(c,214,106,t,f); d=c.d
    # callouts
    if 4.35<=t<5: lbl(d,224,112,"لبه‌ی میز",None,(176,max(130,100+80*ease((t-4)/.86)-24)),chip=True)
    elif 5.35<=t<6.6: lbl(d,44,106,"مویرگ","ترکید!",(107,int(dp(107,240))),BRT,True)
    elif 6.7<=t<8.0: lbl(d,196,112,"گلبول قرمز","نشت می‌کنه",(152,236),BRT)
    elif 8.0<=t<9: lbl(d,66,108,"پلاکت","سوراخ رو می‌بنده",(108,240))
    elif 9.6<=t<12: lbl(d,76,108,"هموگلوبین","اکسیژنش پرید",(104,254),PM)
    elif 12.6<=t<15:
        p=mpos(1,tq) or (90,250); lbl(d,72,108,"ماکروفاژ","سلولِ رفتگر",(int(p[0]),int(p[1])-10))
    elif 15.8<=t<17.7: lbl(d,74,108,"بیلی‌روبین","رنگدانه‌ی زرد",(108,256),YEL)
    elif 18.2<=t<19.7: lbl(d,190,112,"هموسیدرین","ته‌مونده‌ی آهن",(150,254))
    if 9.6<=t<17.7: text(d,214,161,"هِم" if t<13.1 else "بیلی‌وردین" if t<15.7 else "بیلی‌روبین",14,(PL if t<13.1 else GR if t<15.7 else YEL),K)
    return c,f

# =============================== outside ===============================
SKD,DTX,SKS,SKM,SKL,WD,WDD,TL,TLD,ACC=2,3,6,7,8,11,12,13,1,15; YL=10
def bruise_paint(c,lx,ly,s,inside_):
    """Bruise in local coords (origin = impact). s: 0 none, 1 red, 2 purple, 3 green, 4 yellow, 5 gone. Zones follow the user's photo."""
    r=np.hypot((lx+ly*.42)/40,(ly-lx*.12)/58)+(noise(lx+200,ly+200,13,5)-.5)*.75+(noise(lx+200,ly+200,5,6)-.5)*.3
    keys=[(0,(None,0),(None,0),(None,0)),(1,(RED,.36),(ACC,.62),(SKS,.95)),(2,(PUR,.5),(RED,.68),(DTX,.86)),(3,(PUR,.24),(GR,.68),(YL,1.05)),(4,(GR,.2),(YL,.72),(YL,1.0)),(5,(SKS,.0),(YL,.0),(YL,.0))]
    i=min(4,int(s)); u=s-i; A,Bk=keys[i],keys[i+1]; pick=(noise(lx+90,ly+90,9,17)*.8+.1)<u
    for z in (3,2,1):
        for K_,sel in ((A,~pick),(Bk,pick)):
            col,R=K_[z]
            if col is None or R<=0: continue
            dens=np.clip((R-r)*3.4,0,(.95,.8,.55)[z-1]); m=inside_&sel&(dens>BAY); c.put(m,col)
def shin(c,f,s,dx=0,cap_sock=True):
    """Close-up of a lower leg, seen from the front."""
    a=np.full((H,W),TLD,np.uint8); a[(XX//22%2==0)]=TLD; a[(np.abs(XX%22-11)<1)]=TL; a[YY>300]=WDD; p=(YY-300)//26; a[(YY>300)&(((XX+p*47)%90)<1)|((YY>300)&((YY-300)%26<1.5))]=K; m=(YY>300)&(noise(XX*.35,YY*2.4,6,5)>.58); a[m]=WD
    c.a=a; c._im(); lx=XX-135-dx
    L=-92+14*np.sin((YY-20)/150)+YY*.055; R=88+12*np.sin((YY-60)/120)-YY*.05; m=(lx>L)&(lx<R); u=(lx-L)/(R-L)
    v=np.where(u<.5,.35+u*1.25,.98-(u-.5)*1.7)+(noise(XX-dx,YY*.5,26,3)-.5)*.16; c.put(m,flat(v,[SKD,SKS,SKM,SKM,SKL,SKL],.35)); hl=m&(np.abs(u-.40-.03*np.sin(YY/50))<.018)&(YY>40)&(YY<430)&(noise(XX,YY*.5,20,9)>.42); c.put(hl,CRM)
    c.put(m&(np.abs(u-.66-.02*np.sin(YY/40))<.006)&(YY>60)&(YY<360),SKS)
    bruise_paint(c,lx-4,YY-210,s,m&(u>.03)&(u<.97)); a=c.arr(); r=random.Random(6)
    for i in range(210):                                                             # fine hair and pores, as on real skin
        x,y=135+dx+r.randrange(-86,86),r.randrange(0,480)
        if 1<x<W-3 and 3<y<H-5 and m[y,x]: 
            if i%3: a[y,x]=SKS
            else: c.d; a[y,x]=SKD; a[y+1,x+(i%2)]=SKD; a[min(H-1,y+2),x+(i%2)]=SKS
    c._im(); c.put(edge(m),K); c.put(np.roll(edge(m),1,1)&m,SKD)
    m2=(YY>438+3*np.sin(XX/30))&(lx>L-6)&(lx<R+6); c.put(m2,flat(.7-np.abs(u-.45),[K,DTX,CRM])); c.put(m2&(XX%5<1),DTX); c.put(edge(m2),K)
def room(c,f):
    a=np.full((H,W),TL,np.uint8); a[(XX%34<2)]=TLD; a[(XX%34>=2)&(XX%34<4)&(BAY<.5)]=CRM; a[(YY>318)&(YY<=338)]=CRM; a[(YY>334)&(YY<=338)]=TLD; a[(YY>317)&(YY<=319)]=K
    fl=YY>338; pz=np.maximum(YY-300,1)/38; u=(XX-135)/pz/30+20; q=flat(.55+(noise((XX-135)/np.maximum(pz,.3)*1.2+300,YY*.5,7,5)-.5)*.9,[WDD,WD,WD,WD,YL]); a[fl]=q[fl]; row=np.floor(u); a[fl&((u%1<.05)|((((38/np.maximum(pz,.1))*2+row*1.7)%4)<.08))]=WDD
    c.a=a; c._im(); d=c.d; d.rectangle((18,64,92,150),fill=K); d.rectangle((21,67,89,147),fill=WD); d.rectangle((27,73,83,141),fill=CRM); d.rectangle((27,112,83,141),fill=GR); d.polygon([(27,120),(46,96),(60,114),(72,102),(83,116),(83,125),(27,128)],fill=TLD); d.ellipse((64,78,76,90),fill=ACC)
    m=np.hypot((XX-120)/120,(YY-392)/40)<1; c.put(m,DTX); c.put(m&(np.hypot((XX-120)/120,(YY-392)/40)>.86),YL); c.put(m&(np.abs(np.hypot((XX-120)/120,(YY-392)/40)-.6)<.05),CRM); c.put(edge(m),K)
def desk_side(c,sh):
    x0=184+sh; d=c.d
    for x in (x0+20,): m=(XX>x)&(XX<x+17)&(YY>262)&(YY<392); solid(c,m,[WDD,WD,WD,YL],"x")
    m=(XX>x0)&(YY>238)&(YY<264)&(XX-x0>np.abs(YY-251)*.25); g=noise(XX*.22-sh*.22,YY*2.2,5,7); c.put(m,flat(.8-(YY-238)/60+(g-.5)*.7,[WDD,WD,WD,YL])); c.put(m&(YY<243),YL); c.put(m&(YY<240),CRM); c.put(edge(m),K); d=c.d
    m=(np.abs(XX-236-sh)<13)&(YY>206)&(YY<238); solid(c,m,[TLD,TL,CRM]); d=c.d; d.arc((244+sh,212,260+sh,230),-90,90,fill=K,width=4)
def leg(c,kx,ky,ang,dark=False,s=0):
    """Side view: shorts, knee, shin, bare foot. ang: shin swing in radians."""
    ca,sa=math.cos(ang),math.sin(ang); P=lambda x,y:(kx+x*ca+y*sa,ky-x*sa+y*ca); S=lambda l:[P(*p) for p in l]; sk=[SKD,SKS,SKS,SKM] if dark else [SKD,SKS,SKM,SKM,SKL]
    m=mask_poly(smooth(S([(-28,146),(-26,158),(-22,172),(10,176),(44,176),(60,170),(56,160),(36,150),(24,138),(16,120),(-18,120)]),5)); lx=(XX-kx)*ca-(YY-ky)*sa; ly=(XX-kx)*sa+(YY-ky)*ca; c.put(m,flat(.95-(ly-120)/70+lx/300,sk,.3)); c.put(edge(m),K)
    for i in range(4): x,y=P(34+i*7,170-i*1); c.d.arc((x-4,y-5,x+4,y+4),180,350,fill=SKD)
    m=mask_poly(smooth(S([(-26,-14),(-34,20),(-38,52),(-30,90),(-20,126),(-20,146),(16,146),(19,120),(25,84),(28,44),(30,12),(26,-16)]),6)); u=(lx+36)/66; c.put(m,flat(np.where(u<.62,.25+u*1.1,.95-(u-.62)*.9)+(noise(lx+200,ly+200,16,3)-.5)*.12,sk,.35))
    if not dark:
        c.put(m&(np.abs(lx-9+ly*.03)<1.6)&(ly>22)&(ly<112),CRM if s<1 else SKL); c.put(m&(np.abs(lx+10+ly*.05)<.8)&(ly>40)&(ly<100),SKS)
        if s>0: r=np.hypot((lx-26)/17,(ly-82)/25)+(noise(lx+99,ly+99,7,5)-.5)*.6; c.put(m&(np.clip((s-r)*2.5,0,1)>BAY),ACC); c.put(m&(np.clip((s*.6-r)*2.5,0,.9)>BAY),RED)
    c.put(edge(m),K)
    m=mask_poly(smooth(S([(-30,-24),(-34,4),(-24,24),(4,30),(28,20),(34,-2),(28,-28)]),6)); c.put(m,flat(.95-np.hypot(lx-10,ly+4)/52,sk,.3)); 
    if not dark: c.d.arc((*P(-12,-6),*tuple(v+1 for v in P(18,20))) if P(-12,-6)[0]<P(18,20)[0] and P(-12,-6)[1]<P(18,20)[1] else (kx-12,ky-6,kx+18,ky+20),30,150,fill=SKS,width=2); c.put(m&(np.hypot(lx-13,(ly+8)*1.6)<6),CRM)
    d=c.d
def shorts(c,kx,ky,back=False):
    m=mask_poly([(kx-66,-12),(kx+52,-12),(kx+42,ky-26),(kx+38,ky-10),(kx-40,ky-4),(kx-46,ky-20)]); c.put(m,flat(.7+(XX-kx)/130+(noise(XX,YY*.4,12,4)-.5)*.4,[K,TLD,TLD] if back else [K,PUR,DTX,DTX],.3)); c.put(m&(YY>ky-17+(kx-XX)*.06)&(YY<ky-13+(kx-XX)*.06),YL); c.put(edge(m),K)
def b1(c,t,f):
    tq=f/8; hit=tq>=1; k=ease(tq/1.0) if not hit else 1; sh=0
    if hit: sh=(5,-4,3,-2,1,0)[min(5,int((t-1)*20))]
    room(c,f); rec=ease((tq-1)/.3) if hit else 0; bob=(0,-2,-3,-2,0,1,1,0)[f%8] if not hit else -8*math.sin(min(1,(tq-1)/.5)*math.pi)
    x=62+k*70-rec*16; ang=-.75+k*.98-rec*.42; back=.35-k*.7
    shorts(c,x-22,168+bob,True); leg(c,x-22,172+bob,back*.6-.1,True); desk_side(c,sh if hit else 0); leg(c,x,168+bob,ang,False,min(1.1,(t-1)*1.6) if hit else 0); shorts(c,x,168+bob)
    d=c.d
    if hit and t<1.45:
        ix,iy=183,250; r=26+(t-1)*90; pts=[(ix+(r if i%2 else r*.45)*math.cos(i*math.pi/9+.2),iy+(r if i%2 else r*.45)*math.sin(i*math.pi/9+.2)) for i in range(18)]
        if t<1.2: d.polygon(pts,fill=CRM); d.line(pts+[pts[0]],fill=ACC,width=3); text(d,ix-2,iy+9,"تَق!",27,ACC,K,w="Black")
        else:
            for i in range(9): q=i*.7; d.line((ix+r*math.cos(q),iy+r*math.sin(q),ix+(r+12)*math.cos(q),iy+(r+12)*math.sin(q)),fill=CRM,width=3)
    if hit and t>1.35:
        for i in range(3): q=f*.7+i*2.1; xx,yy=x+10+52*math.cos(q),142+15*math.sin(q); text(d,xx,yy,"✦" if False else "!",26,YL,K,w="Black")
    cap(d,[[("چرا وقتی",0),("ضربه",1),("می‌خوریم",0)],[("کبود",1),("میشیم؟",0)]],t,2,372)
def b2(c,t,f):
    s=.15+.85*ease(t/.9); jig=(2,-2,1,-1)[f%4] if t<.5 else 0; shin(c,f,s,jig); d=c.d
    if t<.7:
        for i in range(10): q=i*.63+.2; r=52+t*60; d.line((139+r*math.cos(q),210+r*1.1*math.sin(q),139+(r+14)*math.cos(q),210+(r+14)*1.1*math.sin(q)),fill=CRM,width=3)
    z=ease((t-.8)/.8); hw,hh=96-60*z,120-76*z; L=15
    if t>.7:
        for sx in (-1,1):
            for sy in (-1,1):
                x,y=139+sx*hw,210+sy*hh
                for o,cc,w in ((1,K,4),(0,CRM,2)): d.line((x+o,y+o,x-sx*L+o,y+o),fill=cc,width=w); d.line((x+o,y+o,x+o,y-sy*L+o),fill=cc,width=w)
    tape(d,"همون لحظه","play"); cap(d,[[("و چرا هی",0)],[("رنگش",1),("عوض میشه؟",1)]],t,2,372)
STG=[(0,"لحظه‌ی اول",1),(.5,"روز ۱",1.5),(1,"روز ۲",2),(1.5,"روز ۶",3),(2,"روز ۹",4),(2.75,"دو هفته بعد",5)]
def b9(c,t,f):
    s=1; name=""
    for (t0,n,v),nx in zip(STG,STG[1:]+[(4,"",5)]):
        if t>=t0: pv=s; name=n; s=pv+(v-pv)*ease((t-t0)/.35)
    shin(c,f,min(4.999,s)); d=c.d; tape(d,name,"ff")
    cols=[(ACC,"خون تازه"),(PUR,"بی‌اکسیژن"),(GR,"بیلی‌وردین"),(YL,"بیلی‌روبین")]; act=0 if s<1.6 else 1 if s<2.6 else 2 if s<3.5 else 3
    for i,(cc,n) in enumerate(cols):                                                 # colour key that fills as the bruise ages
        x=39+(3-i)*64; on=i<=act; h=14 if i==act and s<4.7 else 11; rbox(d,x-h-2,104-h-2,x+h+2,104+h+2,K,6); rbox(d,x-h,104-h,x+h,104+h,cc if on else TLD,5)
        if on: d.rectangle((x-h+4,104-h+3,x-h+7,104-h+5),fill=CRM); text(d,x,137,n,13,CRM,K)
        if i<3: d.line((x-20,104,x-44,104),fill=K,width=5); d.line((x-20,104,x-44,104),fill=CRM if i<act else TLD,width=2)
    if s>4.7:
        for i in range(5): q=i*1.26+f*.2; x,y=139+46*math.cos(q),216+52*math.sin(q); w=3+(f+i)%3; d.line((x-w,y,x+w,y),fill=CRM,width=2); d.line((x,y-w,x,y+w),fill=CRM,width=2)
    cap(d,[[("هر رنگ یعنی",0)],[("یه مرحله از",0),("ترمیم",1)]],t,2.6,372)
CAPS={2:([[("پوست سالمه",0)],[("ولی",0),("مویرگ‌ها",1),("می‌ترکن!",1)]],2),3:([[("خون",1),("میریزه زیر پوست",0)],[("اول",0),("قرمزه",RED)]],3),4:([[("اکسیژنش که بپره",0)],[("بنفش",PUR),("میشه",0)]],3),
 5:([[("رفتگرهای بدن می‌خورنش",0)],[("سبز",GR),("میشه",0)]],3),6:([[("سبز تجزیه میشه",0)],[("نوبتِ",0),("زرده",YEL)]],3),7:([[("آخرش",0),("آهنش",1),("می‌مونه",0)],[("اونم جمع میشه",0)]],2)}
TAPES={2:("آهسته","play"),3:("چند دقیقه بعد","ff"),4:("روز ۱ تا ۲","ff"),5:("روز ۵ تا ۷","ff"),6:("روز ۷ تا ۱۰","ff"),7:("دو هفته","ff")}
def draw(i,t):
    if i in (0,1,8): c=C(); (b1,b2,None,None,None,None,None,None,b9)[i](c,t,int(t*8+1e-6)); pal=POUT
    else:
        c,f=inside(T0[i]+t); n,k=TAPES[i]; (tape if i==2 else _tape)(c.d,"برگرد عقب" if i==2 and t<.6 else n,"rew" if i==2 and t<.6 else k); cap(c.d,*[CAPS[i][0],t,CAPS[i][1]],372); pal=PIN
    a=np.array(c.im); n=round(t*30)
    if i==2 and n<16:                                                                # VHS rewind noise
        r=np.random.default_rng(n); a[::3]=np.where(r.random((len(a[::3]),W))<.10,PM,a[::3]); 
        for _ in range(5): y=r.integers(0,H-12); h=r.integers(2,8); a[y:y+h]=np.roll(a[y:y+h],r.integers(-20,21),1); a[y+h]=np.where(r.random(W)<.6,CRM,a[y+h])
    if i==8 and n<3:
        r=random.Random(n)
        for _ in range(9): y=r.randrange(H-14); h=r.randrange(3,14); a[y:y+h]=np.roll(a[y:y+h],r.randrange(-26,27),1); a[y,::2]=CRM
    im=Image.fromarray(a); im.putpalette(pal); return im
