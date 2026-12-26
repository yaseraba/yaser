"""Pixel-art scenes. Canvas 270x480, 16 indexed colours. draw(shot, t) -> P image.
Character motion is quantised to 8 fps through f = int(t*8)."""
import os, math, random
from PIL import Image, ImageDraw, ImageFont
W, H = 270, 480
HEX = "1a1c2c 5d275d b13e53 ef7d57 ffcd75 a7f070 38b764 257179 29366f 3b5dc9 41a6f6 73eff7 f4f4f4 94b0c2 566c86 333c57".split()
K,PUR,RED,ORG,YEL,LIM,GRN,TEA,NAV,BLU,SKY,CYN,WHT,GRY,SLT,DRK = range(16)
PAL = [int(h[i:i+2],16) for h in HEX for i in (0,2,4)]
D = os.path.dirname(os.path.abspath(__file__))
_f = {}
def font(s, w="Black"):
    return _f.setdefault((s,w), ImageFont.truetype(f"{D}/fonts/Vazirmatn-{w}.ttf", s, layout_engine=ImageFont.Layout.RAQM))
# (start, end) seconds. Every cut sits on a beat of 120 BPM (0.5 s).
SHOTS = [(0,1.5),(1.5,3),(3,4),(4,5),(5,6.5),(6.5,7.5),(7.5,8.5),(8.5,10)]

def text(d, cx, cy, s, size, col, out=K, ow=2, w="Black", direction="rtl"):
    ft = font(size, w)
    b = d.textbbox((0,0), s, font=ft, direction=direction, anchor="ls")
    x, y = round(cx-(b[0]+b[2])/2), round(cy-(b[1]+b[3])/2)
    if out is not None:
        for dx in range(-ow, ow+1):
            for dy in range(-ow, ow+2):
                d.text((x+dx,y+dy), s, font=ft, fill=out, direction=direction, anchor="ls")
    d.text((x,y), s, font=ft, fill=col, direction=direction, anchor="ls")
def box(d, x0,y0,x1,y1, fill, out=K, C=3, w=2):
    """Rectangle with stair-stepped pixel corners."""
    def r(a,b,e,g,col):
        c = max(0, min(C, (g-b)//2, (e-a)//2))
        for i in range(c+1):
            d.rectangle((a+c-i, b+i, e-c+i, g-i), fill=col)
    r(x0,y0,x1,y1,out)
    if w: r(x0+w,y0+w,x1-w,y1-w,fill)
def dither(d, x0,y0,x1,y1, col, step=2):
    for y in range(int(y0),int(y1)):
        for x in range(int(x0)+(y%step), int(x1), step): d.point((x,y), fill=col)
def gradient(d, cols, y0=0, y1=H):
    """Vertical bands joined by ordered-dither strips."""
    n = len(cols); h = (y1-y0)/n
    for i,c in enumerate(cols):
        a = int(y0+i*h); d.rectangle((0,a,W,int(a+h)+1), fill=c)
        if i:
            dither(d,0,a,W,a+7,cols[i-1],2); dither(d,0,a+7,W,a+14,cols[i-1],4)
            dither(d,0,a-7,W,a,c,4)
def stars(d, f, n=40, seed=1, y1=300):
    r = random.Random(seed)
    for i in range(n):
        x,y = r.randrange(W), r.randrange(y1)
        c = (WHT,GRY,SLT)[(i+f//2)%3]
        d.point((x,y), fill=c)
        if i%9==0 and (i+f)%4: d.line((x-1,y,x+1,y),fill=c); d.line((x,y-1,x,y+1),fill=c)
def bubble(d, x0,y0,x1,y1, tail, fill=WHT):
    box(d,x0,y0,x1,y1,fill,K,5,2)
    tx,ty,sg = tail
    for i in range(10):
        d.rectangle((tx+(sg*i)-(10-i)//2-2, y1-1+i, tx+(sg*i)+(10-i)//2+2, y1-1+i), fill=K)
        if i<8: d.rectangle((tx+(sg*i)-(10-i)//2, y1-1+i, tx+(sg*i)+(10-i)//2, y1-1+i), fill=fill)

def robot(d, cx, by, mood="smile", f=0, larm="hip", rarm="hip", crown=False, light=None):
    bob = (0,0,1,2,2,1,0,0)[f%8]
    y = by-138+bob
    for a in (range(-34,35)): d.line((cx+a,by-3+abs(a)//12,cx+a,by+4-abs(a)//12),fill=K)  # shadow
    for s in (-1,1):                                    # legs
        box(d,cx+s*17-8,by-26,cx+s*17+8,by-4,SLT); box(d,cx+s*19-12,by-9,cx+s*19+12,by+1,BLU)
    def arm(s, pose):
        sx, sy = cx+s*32, y+82
        pts = {"hip":[(sx+s*17,sy+12),(sx+s*2,sy+25)], "up":[(sx+s*15,sy-3),(sx+s*19,sy-27)],
               "point":[(sx+s*14,sy+3),(sx+s*31,sy-9)], "down":[(sx+s*8,sy+13),(sx+s*9,sy+27)],
               "shrug":[(sx+s*10,sy+13),(sx+s*27,sy+3)]}[pose]
        p = [(sx,sy)]+pts
        for col,w in ((K,11),(GRY,7)):
            d.line(p,fill=col,width=w)
            q=p[1]; d.ellipse((q[0]-w//2,q[1]-w//2,q[0]+w//2,q[1]+w//2),fill=col)
        hx,hy = p[2]; box(d,hx-7,hy-7,hx+7,hy+7,CYN,K,3)
    arm(-1,larm); arm(1,rarm)
    box(d,cx-33,y+70,cx+33,by-19+bob,GRY,K,5); d.rectangle((cx-30,y+74,cx-26,by-26),fill=WHT)
    d.rectangle((cx+24,y+76,cx+30,by-26),fill=SLT)
    box(d,cx-17,y+79,cx+17,y+101,DRK,K,2)                # chest: three LEDs
    for i in range(3):
        c = light if light is not None else (LIM,YEL,CYN)[i]
        d.rectangle((cx-11+i*9,y+86,cx-7+i*9,y+93), fill=c if (f+i)%4 else SLT)
    box(d,cx-10,y+60,cx+10,y+74,SLT)
    if not crown:
        d.rectangle((cx-2,y-11,cx+2,y+2),fill=K); box(d,cx-6,y-20,cx+6,y-8,RED if f%4<2 else YEL,K,3)
    for s in (-1,1): box(d,cx+s*50-6,y+20,cx+s*50+6,y+44,BLU,K,2)
    box(d,cx-48,y,cx+48,y+64,GRY,K,7); box(d,cx-46,y+2,cx+46,y+8,WHT,WHT,3,0)
    d.rectangle((cx-40,y+58,cx+40,y+61),fill=SLT)
    box(d,cx-39,y+9,cx+39,y+55,NAV,K,5)
    d.rectangle((cx+22,y+14,cx+31,y+15),fill=BLU); d.rectangle((cx+30,y+15,cx+31,y+21),fill=BLU)
    blink = f%16==13
    def eye(s):
        ex = cx+s*18
        if mood=="cool": return
        if mood=="wide":
            d.rectangle((ex-7,y+17,ex+7,y+33),fill=CYN); d.rectangle((ex-2,y+22,ex+3,y+28),fill=K)
        elif mood=="happy":
            for i in range(8):
                d.rectangle((ex-8+i,y+29-i,ex-6+i,y+32-i),fill=CYN); d.rectangle((ex+6-i,y+29-i,ex+8-i,y+32-i),fill=CYN)
        elif blink: d.rectangle((ex-6,y+26,ex+6,y+28),fill=CYN)
        else:
            d.rectangle((ex-5,y+18,ex+5,y+33),fill=CYN); d.rectangle((ex-3,y+20,ex,y+24),fill=WHT)
    eye(-1); eye(1)
    if mood=="cool":
        d.rectangle((cx-36,y+17,cx+36,y+20),fill=K)
        for s in (-1,1):
            d.rectangle((cx+s*18-13,y+17,cx+s*18+13,y+30),fill=K); d.rectangle((cx+s*18-10,y+31,cx+s*18+10,y+33),fill=K)
            for i in range(5): d.rectangle((cx+s*18-7+i,y+27-i*2,cx+s*18-5+i,y+28-i*2),fill=SKY)
    if mood=="wide": d.rectangle((cx-6,y+41,cx+6,y+45),fill=CYN)
    elif mood=="talk" and f%2==0: box(d,cx-10,y+37,cx+10,y+49,CYN,CYN,3,0); d.rectangle((cx-5,y+43,cx+5,y+47),fill=RED)
    else:
        d.rectangle((cx-13,y+38,cx-10,y+42),fill=CYN); d.rectangle((cx+10,y+38,cx+13,y+42),fill=CYN); d.rectangle((cx-10,y+43,cx+10,y+46),fill=CYN)
    if crown:
        p=[(cx-27,y+4),(cx-31,y-22),(cx-15,y-9),(cx,y-29),(cx+15,y-9),(cx+31,y-22),(cx+27,y+4)]
        d.polygon(p,fill=YEL); d.line(p+[p[0]],fill=K,width=3); d.rectangle((cx-24,y-3,cx+24,y),fill=ORG)
        for s,c in ((-1,RED),(0,SKY),(1,RED)): d.rectangle((cx+s*14-2,y-8,cx+s*14+2,y-4),fill=c)

def human(d, cx, by, f=0, mood="ask"):
    b = (0,0,1,1)[f%4]; y = by-104+b
    for a in range(-24,25): d.line((cx+a,by-2,cx+a,by+3-abs(a)//10),fill=K)
    for s in (-1,1): box(d,cx+s*10-7,by-32,cx+s*10+7,by-5,NAV); box(d,cx+s*11-9,by-8,cx+s*11+9,by+1,WHT)
    box(d,cx-22,y+44,cx+22,by-24,ORG,K,5); box(d,cx-9,y+58,cx+9,y+70,YEL,ORG,2,1)
    for s in (-1,1): box(d,cx+s*25-6,y+48,cx+s*25+6,y+74,ORG,K,3)
    box(d,cx-23,y+4,cx+23,y+48,YEL,K,7)
    box(d,cx-26,y-5,cx+26,y+13,PUR,K,6); d.rectangle((cx-24,y+8,cx-19,y+26),fill=PUR); d.rectangle((cx-14,y-2,cx+2,y),fill=RED)
    for s in (-1,1):
        ex=cx+s*9+3
        d.rectangle((ex-2,y+21,ex+2,y+29),fill=K); d.point((ex-1,y+22),fill=WHT)
        if mood=="shock": d.rectangle((ex-4,y+14,ex+3,y+15),fill=K)
    if mood=="shock": box(d,cx-2,y+34,cx+9,y+43,RED,K,2)
    else: d.rectangle((cx-1,y+37,cx+8,y+39),fill=RED)
    box(d,cx-13,y+66,cx+1,y+88,K,K,2); d.rectangle((cx-11,y+69,cx-1,y+84),fill=CYN if f%8<6 else SKY)
    d.rectangle((cx-17,y+75,cx-12,y+82),fill=YEL)
def floor(d, y, a, b):
    d.rectangle((0,y,W,H),fill=a); d.rectangle((0,y,W,y+2),fill=K)
    for i in range(-8,9): d.line((W//2+i*22,y+3,W//2+i*62,H),fill=b)
    v=y
    for k in range(1,8): v+=k*5; d.line((0,v,W,v),fill=b)
def caption(d, lines, y=78, size=25, cols=(WHT,YEL), gap=35):
    for i,l in enumerate(lines): text(d, W//2, y+i*gap, l, size, cols[i%len(cols)])

def s1(d,t,f):
    gradient(d,[K,PUR,PUR,RED])
    for x in list(range(0,30,10))+list(range(240,270,10)): d.rectangle((x,0,x+7,345),fill=RED); d.rectangle((x+5,0,x+7,345),fill=PUR)
    for y in range(20,350): 
        h=int(16+(y-20)*0.24)
        for x in range(135-h+(y%2),135+h,2): d.point((x,y),fill=ORG if y>190 else RED)
    floor(d,345,PUR,RED); d.ellipse((62,352,208,390),fill=YEL,outline=K,width=2); d.ellipse((74,356,196,384),fill=WHT)
    robot(d,135,372,"talk",f,"hip","up")
    d.rectangle((186,248,190,262),fill=K); box(d,180,232,196,250,SLT,K,4)
    caption(d,["چرا ChatGPT","با اعتمادبه‌نفس","دروغ میگه؟"],82,29,(CYN,WHT,YEL),40)
def city(d,f,y=330):
    r=random.Random(4); x=0
    while x<W:
        w=r.randrange(22,40); h=r.randrange(50,125); d.rectangle((x,y-h,x+w,y),fill=NAV); d.rectangle((x+w-2,y-h,x+w,y),fill=K)
        for a in range(x+4,x+w-5,7):
            for b in range(y-h+6,y-5,10):
                if r.random()<.4: d.rectangle((a,b,a+2,b+4),fill=YEL if r.random()<.5 else BLU)
        x+=w
def s2(d,t,f):
    gradient(d,[K,K,DRK,NAV]); stars(d,f); city(d,f); floor(d,330,TEA,GRN)
    human(d,52,384,f); robot(d,186,384,"talk",f,"down","hip")
    bubble(d,8,122,168,164,(56,0,-1)); text(d,88,143,"پایتخت استرالیا؟",19,K,None)
    if t>.5: bubble(d,140,170,262,212,(200,0,-1),YEL); text(d,201,190,"سیدنی!",25,RED,None)
    if t>.75: text(d,W//2,92,"۱۰۰٪ مطمئن",31,LIM)
def s3(d,t,f):
    gradient(d,[RED,RED,PUR,PUR])
    for i in range(16):
        a=i*math.pi/8+f*.05
        d.polygon([(135,270),(135+400*math.cos(a),270+400*math.sin(a)),(135+400*math.cos(a+.18),270+400*math.sin(a+.18))],fill=ORG if i%2 else RED)
    floor(d,345,PUR,RED)
    human(d,48,392,f,"shock"); robot(d,182,392,"happy",f,"shrug","shrug")
    sh=(-2,2,0,0)[f%4]
    box(d,30+sh,68,240+sh,164,WHT,K,6,3)
    text(d,135+sh,92,"سیدنی",28,GRY,None); d.line((78+sh,94,192+sh,90),fill=RED,width=5)
    text(d,135+sh,136,"کانبرا",33,GRN,None)
    for col,w in ((K,15),(YEL,9)): 
        d.line((24+sh,170,58+sh,204),fill=col,width=w); d.line((58+sh,170,24+sh,204),fill=col,width=w)
    text(d,166+sh,192,"غلط بود!",29,WHT)
def s4(d,t,f):
    gradient(d,[K,DRK,DRK,K])
    box(d,14,132,256,398,NAV,GRY,8,5); box(d,20,138,250,392,DRK,K,6,2)   # inside the head
    for i,x in enumerate((36,140)):
        box(d,x,158,x+94,300,ORG,K,2); d.rectangle((x+6,164,x+88,294),fill=PUR)
        for y in (206,250): d.rectangle((x+2,y,x+92,y+5),fill=ORG); d.rectangle((x+2,y+5,x+92,y+6),fill=K)
    for i in range(0,28,6): d.line((42,164+i,42+28-i,164),fill=GRY); d.line((227,164+i,227-28+i,164),fill=GRY)
    d.line((42,164,60,182),fill=GRY); d.line((227,164,209,182),fill=GRY)
    sy=182+(f%8); d.line((212,166,212,sy),fill=GRY); box(d,208,sy,216,sy+7,K,K,2,0); d.point((210,sy+3),fill=RED); d.point((214,sy+3),fill=RED)
    text(d,87,188,"حقیقت",17,YEL,K,1); text(d,185,232,"خالی",17,GRY,K,1)
    for i,c in enumerate((SKY,LIM,RED)): d.rectangle((150+i*9,274,157+i*9,293),fill=c,outline=K)
    d.rectangle((22,364,248,390),fill=SLT); d.rectangle((22,364,248,366),fill=K)
    # tiny operator robot, shrugging
    cx,by=135,374; b=f//2%2
    for s in (-1,1):
        d.line((cx+s*15,by-26+b,cx+s*32,by-38+b*3),fill=K,width=7); d.line((cx+s*15,by-26+b,cx+s*32,by-38+b*3),fill=GRY,width=3)
        box(d,cx+s*8-5,by-12,cx+s*8+5,by,BLU)
    box(d,cx-16,by-34+b,cx+16,by-8,GRY); box(d,cx-26,by-72+b,cx+26,by-32+b,GRY,K,5); box(d,cx-20,by-66+b,cx+20,by-38+b,NAV,K,3)
    for s in (-1,1): d.rectangle((cx+s*9-3,by-58+b,cx+s*9+3,by-49+b),fill=CYN)
    d.rectangle((cx-4,by-45+b,cx+4,by-43+b),fill=CYN); text(d,cx+48,by-66,"؟",28,YEL); 
    caption(d,["دفترچه‌ی حقیقت","توی مغزش نیست!"],72,26)
def s5(d,t,f):
    gradient(d,[NAV,NAV,BLU,NAV]); dither(d,0,0,W,H,K,8)
    box(d,16,150,254,392,RED,K,8,3); box(d,24,158,246,196,K,YEL,4,2)
    text(d,135,177,"پایتخت استرالیا ...",19,YEL,None)
    for i in range(12): d.rectangle((28+i*19,144,33+i*19,149),fill=YEL if (i+f)%2 else ORG)
    p=min(1,t/.75)
    for i,(w,v,c) in enumerate((("سیدنی",62,LIM),("کانبرا",31,SKY),("نمی‌دونم",2,GRY))):
        y=206+i*58; box(d,26,y,244,y+50,WHT if i else YEL,K,4)
        text(d,204,y+15,w,20,K,None); q=round(v*p); text(d,48,y+15,("%d٪"%q).translate(str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹")),18,K,None)
        box(d,34,y+31,236,y+42,DRK,K,1,1); d.rectangle((234-max(2,int(198*q/100)),y+33,234,y+40),fill=c)
    if t>.75:
        o=(0,2)[f%2]
        for col,g in ((K,0),(WHT,3)): d.polygon([(4+g+o,211+g),(4+g+o,247-g),(27-g+o,229)],fill=col)
    d.rectangle((254,226,262,234),fill=SLT); d.rectangle((258,190,263,230),fill=SLT); box(d,252,176,268,192,YEL,K,4)
    caption(d,["فقط کلمه‌ی بعدی رو","حدس می‌زنه"],74,26,(WHT,CYN))
def s6(d,t,f):
    gradient(d,[TEA,TEA,TEA,TEA]); 
    box(d,8,56,262,300,ORG,K,3,2); d.rectangle((15,63,255,293),fill=TEA); dither(d,15,63,255,293,GRN,8)
    text(d,135,88,"توی امتحانش:",25,WHT)
    box(d,24,114,246,194,WHT,K,4); text(d,166,154,"«نمی‌دونم»",25,K,None); text(d,56,154,"۰",44,RED,K,1)
    box(d,24,204,246,284,YEL,K,4); text(d,166,244,"حدسِ شانسی",25,K,None); text(d,56,244,"+۱",36,GRN,K,1,direction="ltr")
    if t>.5:
        o=f%2; 
        for s in ((228,108),(26,290)): 
            for k in range(4): d.line((s[0]-7+o,s[1],s[0]+7-o,s[1]),fill=YEL,width=2); d.line((s[0],s[1]-7+o,s[0],s[1]+7-o),fill=YEL,width=2)
    d.rectangle((0,322,W,H),fill=DRK); d.rectangle((0,322,W,324),fill=K)
    robot(d,135,446,"happy" if t>.5 else "smile",f,"down","up")
    d.rectangle((0,400,W,H),fill=ORG); d.rectangle((0,400,W,403),fill=K); d.rectangle((0,404,W,408),fill=YEL)
    for y in (424,446,466): d.line((0,y,W,y),fill=RED)
    box(d,94,390,154,418,WHT,K,1); [d.line((102,y,146,y),fill=GRY) for y in (398,404,410)]
def s7(d,t,f):
    gradient(d,[PUR,PUR,NAV,K]); r=random.Random(7)
    for i in range(14):
        a=i*math.pi/7+f*.06
        d.polygon([(135,280),(135+400*math.cos(a),280+400*math.sin(a)),(135+400*math.cos(a+.2),280+400*math.sin(a+.2))],fill=RED if i%2 else PUR)
    floor(d,372,NAV,BLU)
    box(d,52,352,218,376,YEL,K,3); box(d,34,374,236,404,ORG,K,3); text(d,135,389,"استادِ حدس",19,WHT)
    robot(d,135,354,"cool",f,"hip","hip",crown=True)
    for i in range(46):
        x=r.randrange(W); y=(r.randrange(330)+f*7)%330; c=(YEL,LIM,CYN,WHT,ORG)[i%5]
        if 74<x<196 and 185<y: continue
        d.rectangle((x,y,x+(3 if (i+f)%2 else 1),y+3),fill=c)
    caption(d,["پس بلد نباشه هم","با اطمینان میگه!"],84,28,(WHT,YEL),38)
def s8(d,t,f):
    gradient(d,[K,NAV,BLU,SKY]); stars(d,f,30,3,180); floor(d,345,TEA,GRN)
    robot(d,184,392,"wide",f,"down","shrug",light=RED); human(d,38,392,f)
    mx=108+(0,1,2,1)[f//2%4]; my=262                      # magnifier
    for col,w in ((K,15),(ORG,9)): d.line((mx-14,my+28,mx-32,my+80),fill=col,width=w)
    d.ellipse((mx-35,my-35,mx+35,my+35),fill=K); d.ellipse((mx-32,my-32,mx+32,my+32),fill=YEL); d.ellipse((mx-26,my-26,mx+26,my+26),fill=CYN,outline=K,width=2)
    for col,w in ((K,11),(GRN,7)): d.line([(mx-13,my+1),(mx-4,my+11),(mx+14,my-11)],fill=col,width=w,joint="curve")
    d.line((66,346,76,336),fill=K,width=13); d.line((66,346,76,336),fill=ORG,width=8); box(d,70,325,84,339,YEL,K,3)
    caption(d,["مطمئن حرف زدن","یعنی درست گفتن؟ نه!"],80,24,(WHT,WHT),35)
    box(d,40,142,230,190,YEL,K,5,3); text(d,135,165,"همیشه چک کن",27,K,None)
FN=[s1,s2,s3,s4,s5,s6,s7,s8]
def draw(i,t):
    im=Image.new("P",(W,H),K); im.putpalette(PAL); d=ImageDraw.Draw(im); d.fontmode="1"
    FN[i](d,t,int(t*8+1e-6)); return im
