"""5 s CG short, all geometry, fur, shading and animation from code (Blender's bpy + Cycles).
python film.py OUTDIR WIDTH SAMPLES first:last[:step]   (24 fps, 120 frames)"""
import bpy, sys, math, os, numpy as np
from mathutils import Vector, Matrix, Quaternion
FPS=24; NF=120; rng=np.random.default_rng(7); pi=math.pi
out,WID,SPP,span=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),[int(v) for v in sys.argv[4].split(":")]
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection
def ss(a,b,t): u=min(1,max(0,(t-a)/(b-a))); return u*u*(3-2*u)
def lerp(a,b,u): return a+(b-a)*u
def ring(t,t0,f=5,d=5): return math.sin((t-t0)*2*pi*f)*math.exp(-(t-t0)*d) if t>=t0 else 0
# ---------------------------------------------------------------- materials
def mat(name,rgb,rough=.4,sss=0,sssr=(1,.35,.2),scale=.25,coat=0,emit=None,es=0,sheen=0,trans=0,metal=0):
    m=bpy.data.materials.new(name); b=next(n for n in m.node_tree.nodes if n.type=="BSDF_PRINCIPLED"); I=b.inputs
    I["Base Color"].default_value=(*rgb,1); I["Roughness"].default_value=rough; I["Metallic"].default_value=metal
    I["Subsurface Weight"].default_value=sss; I["Subsurface Radius"].default_value=sssr; I["Subsurface Scale"].default_value=scale; I["Coat Weight"].default_value=coat; I["Coat Roughness"].default_value=.06; I["Sheen Weight"].default_value=sheen; I["Transmission Weight"].default_value=trans
    if emit: I["Emission Color"].default_value=(*emit,1); I["Emission Strength"].default_value=es
    return m,b
def nd(m,t,**k):
    n=m.node_tree.nodes.new(t)
    for a,v in k.items(): setattr(n,a,v)
    return n
def noise_color(m,b,c1,c2,scale=3,bump=.0,bscale=20,detail=5):
    L=m.node_tree.links; tc=nd(m,"ShaderNodeTexCoord"); n=nd(m,"ShaderNodeTexNoise"); n.inputs["Scale"].default_value=scale; n.inputs["Detail"].default_value=detail; L.new(tc.outputs["Object"],n.inputs["Vector"])
    r=nd(m,"ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.68; r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].color=(*c2,1); L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs["Base Color"])
    if bump:
        q=nd(m,"ShaderNodeTexNoise"); q.inputs["Scale"].default_value=bscale; q.inputs["Detail"].default_value=6; L.new(tc.outputs["Object"],q.inputs["Vector"]); u=nd(m,"ShaderNodeBump"); u.inputs["Strength"].default_value=bump; u.inputs["Distance"].default_value=.05; L.new(q.outputs[0],u.inputs["Height"]); L.new(u.outputs[0],b.inputs["Normal"])
# ---------------------------------------------------------------- geometry
def mesh(name,V,F,m=None,parent=None,smooth=True,loc=(0,0,0)):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,v)) for v in V],[],[tuple(map(int,f)) for f in F]); me.update(); o=bpy.data.objects.new(name,me); col.objects.link(o)
    if smooth: me.polygons.foreach_set("use_smooth",[True]*len(me.polygons))
    if m: me.materials.append(m)
    o.parent=parent; o.location=loc; return o
def empty(name,parent=None,loc=(0,0,0)): o=bpy.data.objects.new(name,None); col.objects.link(o); o.parent=parent; o.location=loc; return o
def lathe(prof,n=64):
    """prof: [(r,z)] revolved about z."""
    k=len(prof); V=[(r*math.cos(a),r*math.sin(a),z) for r,z in prof for a in np.arange(n)*2*pi/n]; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]; return V,F
def ball(r=1,n=48,sq=(1,1,1),lo=-pi/2,hi=pi/2):
    V,F=lathe([(max(1e-4,r*math.cos(a)),r*math.sin(a)) for a in np.linspace(lo,hi,n//2)],n); return [(x*sq[0],y*sq[1],z*sq[2]) for x,y,z in V],F
def sweep(P,R,n=40,wob=None):
    P=[Vector(p) for p in P]; V=[]; F=[]; up=Vector((0,1,0)); T=[(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized() for i in range(len(P))]
    for i,p in enumerate(P):
        a=T[i].cross(up).normalized(); b=a.cross(T[i]).normalized(); up=b*-1 if b.dot(up)<0 else b
        b=T[i].cross(a)
        for j in range(n): q=j*2*pi/n; r=R[i]*(1+(wob(i,q) if wob else 0)); V.append(p+(a*math.cos(q)+b*math.sin(q))*r)
        if i: F+=[((i-1)*n+j,(i-1)*n+(j+1)%n,i*n+(j+1)%n,i*n+j) for j in range(n)]
    return V,F
def spline(P,k=12):
    P=[np.array(p,float) for p in P]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(P)-2):
        for u in np.arange(k)/k: o.append(.5*(2*P[i]+(P[i+1]-P[i-1])*u+(2*P[i-1]-5*P[i]+4*P[i+1]-P[i+2])*u*u+(3*P[i]-P[i-1]-3*P[i+1]+P[i+2])*u**3))
    return o+[P[-2]]
ANIM=[]
def anim(o,fn): ANIM.append((o,fn))                          # fn(t) -> dict(loc=,rot=,scale=,quat=)
def key(path_owner,attr,fn,idx=-1): ANIM.append((path_owner,(attr,fn)))

# ================================================================ set
M_ground,b=mat("flesh",(.8,.25,.35),.45,.6,scale=.35,coat=.12); noise_color(M_ground,b,(.50,.07,.20),(.95,.33,.38),1.3,.22,7)
gx,gy=np.meshgrid(np.linspace(-9,9,200),np.linspace(-6.5,17,240)); 
def gh(x,y): r=np.hypot(x*.8,y*1.2); return (.28*np.sin(x*.9+1)*np.cos(y*.7)+.16*np.sin(x*2.1+y*1.3)+.06*np.sin(x*4.3-y*3))*np.clip((r-1.6)/2.5,0,1)+.05*np.clip(y-3,0,20)**1.35-.35*np.exp(-((y+6)/1.6)**2)
gz=gh(gx,gy); V=np.stack([gx,gy,gz],-1).reshape(-1,3); n=200; F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(239) for i in range(n-1)]; mesh("ground",V,F,M_ground)
MB=[]                                                          # little lipid heads growing out of the membrane
for k,(c,e) in enumerate((((1,.42,.42),0),((.95,.22,.40),0),((.62,.12,.42),0),((1,.62,.50),0))): m,_=mat(f"bead{k}",c,.22,.7,scale=.12,coat=.6); MB.append(m)
BM=[]
for m in MB: V,F=ball(1,32); o=mesh("bead",V,F,m); col.objects.unlink(o); BM.append(o.data)
cnt=0; placed=[]
while cnt<1150:
    x,y=rng.uniform(-7,7),rng.uniform(-5.6,13); r=rng.uniform(.05,.17)*(1+.05*max(0,y))
    if math.hypot(x+.75,y+.1)<1.25 or math.hypot(x-1.6,y-.35)<.7 or (-2.2<x<1.6 and -3.6<y<-.2 and r>.09): continue
    if any((x-a)**2+(y-b_)**2<(r+c)**2*.8 for a,b_,c in placed[-400:]): continue
    placed.append((x,y,r)); o=bpy.data.objects.new("b",BM[rng.integers(0,4)]); col.objects.link(o); o.location=(x,y,float(gh(x,y))+r*.45); o.scale=(r,r,r*1.15); cnt+=1
# background neurites with glowing buds
M_ner,b=mat("neurite",(.2,.12,.5),.45,.5,(.4,.3,1),.5,emit=(.16,.10,.55),es=.12); noise_color(M_ner,b,(.10,.05,.32),(.32,.18,.62),1.2,.4,6)
glow=[mat(f"glow{k}",c,.5,emit=c,es=e)[0] for k,(c,e) in enumerate((((1,.55,.18),7),((1,.25,.45),4.5),((.25,.65,1),5)))]
def branch(p,d,l,r,dep):
    P=[Vector(p)]; d=Vector(d)
    for k in range(5): d=(d+Vector(rng.normal(0,.22,3))).normalized(); P.append(P[-1]+d*l/5)
    S=spline(P,8); R=[lerp(r,r*.55,i/(len(S)-1))*(1+.10*math.sin(i*1.1)) for i in range(len(S))]; mesh("neurite",*sweep(S,R,20),M_ner)
    if dep>=3:
        V,F=ball(r*1.25,24); mesh("bud",V,F,glow[rng.integers(0,3)],loc=P[-1]); return
    for s in range(2): branch(P[-1],(d+Vector(rng.normal(0,.75,3))).normalized(),l*rng.uniform(.6,.85),r*.6,dep+1)
for p,d,l,r in (((-5.5,11,-1),(.35,0,1),5.5,.75),((5.8,12,-1),(-.3,0,1),6.5,.85),((.8,16,-1),(-.05,0,1),7,.8),((-3,15,8),(.4,-.1,.5),4,.5),((-7.5,8,4),(.7,.1,.35),3.2,.38)): branch(p,d,l,r,0)
for k in range(70):
    y=rng.uniform(6,20); V,F=ball(rng.uniform(.025,.10),16); o=mesh("mote",V,F,glow[rng.integers(0,3)]); p=(rng.uniform(-1,1)*(3+y*.35),y,rng.uniform(.8,12)); ph=rng.uniform(0,6); anim(o,lambda t,p=p,ph=ph:dict(loc=(p[0]+.15*math.sin(t*.8+ph),p[1],p[2]+.12*t+.1*math.sin(t+ph))))
for x,y,z,r in ((-1.75,-5.6,.35,.42),(1.95,-5.9,.15,.5),(-.9,-6.2,-.35,.4),(1.0,-6.3,-.45,.42)): V,F=ball(r,48); mesh("fg",V,F,MB[1],loc=(x,y,z))

# ================================================================ pump: a soft living vacuum pipe
PB=Vector((1.50,.38,-.25)); M_p,b=mat("pump",(.1,.6,.4),.3,.55,(.2,1,.5),.3,coat=.5); noise_color(M_p,b,(.02,.33,.30),(.20,.72,.36),2.2,.15,14)
M_lip,_=mat("lip",(.55,.95,.35),.25,.6,(.4,1,.3),.2,coat=.7); M_thr,bthr=mat("throat",(.02,.10,.09),.5,emit=(.15,1,.55),es=1.2)
path=spline([(0,0,0),(.28,0,.75),(.30,-.03,1.45),(.02,-.12,2.05),(-.36,-.24,2.52)],16); path=[Vector(p) for p in path]; MD=(path[-1]-path[-3]).normalized(); MOUTH=PB+path[-1]
N_=len(path); prof=[.62*(1-ss(0,.18,i/(N_-1)))+.36+.27*ss(.72,1,i/(N_-1)) for i in range(N_)]
rib=lambda i,q:.055*(math.sin(i*1.25)) *(1-ss(.78,.95,i/(N_-1)))
pump=empty("pump",loc=PB); PBODY=mesh("pbody",*sweep(path,prof,56,rib),M_p,pump)
tor=[]; R0,r0=.63,.10; V=[((R0+r0*math.cos(b_))*math.cos(a),(R0+r0*math.cos(b_))*math.sin(a),r0*1.2*math.sin(b_)) for a in np.arange(64)*2*pi/64 for b_ in np.arange(20)*2*pi/20]; F=[(i*20+j,((i+1)%64)*20+j,((i+1)%64)*20+(j+1)%20,i*20+(j+1)%20) for i in range(64) for j in range(20)]
LIP=mesh("lip",V,F,M_lip,pump,loc=path[-1]); LIP.rotation_mode="QUATERNION"; QM=MD.to_track_quat("Z","Y"); LIP.rotation_quaternion=QM
V,F=lathe([(.60,0),(.54,-.15),(.40,-.38),(.26,-.62),(.12,-.8),(.001,-.85)]); THR=mesh("throat",V,F,M_thr,pump,loc=path[-1]); THR.rotation_mode="QUATERNION"; THR.rotation_quaternion=QM
TP=1.72                                                         # moment of the plug
def suck(t): return ss(0,.25,t+.2)*(1-ss(TP-.02,TP+.03,t))
def pump_t(t):
    s=suck(t); w=ring(t,TP,4.2,4.2); return dict(rot=(.02*math.sin(t*23)*s,-.05*s+.10*w+.02*math.sin(t*2.2),.015*math.sin(t*31)*s),scale=(1+.035*math.sin(t*20)*s+.05*w,1+.035*math.sin(t*20)*s+.05*w,1+.05*s-.13*w))
anim(pump,pump_t); anim(LIP,lambda t:dict(scale=(1+.05*math.sin(t*26)*suck(t)+.10*ring(t,TP,5,5),)*2+(1,))); key(bthr.inputs["Emission Strength"],"default_value",lambda t:1.6*suck(t)+.05)

# ================================================================ eyes, shared by both characters
def eye_mat(name,c1,c2):
    m,b=mat(name,(1,1,1),.12,.15,scale=.05,coat=1); L=m.node_tree.links; b.inputs["Coat Roughness"].default_value=.0
    tc=nd(m,"ShaderNodeTexCoord"); sp=nd(m,"ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"],sp.inputs[0]); cb=nd(m,"ShaderNodeCombineXYZ"); L.new(sp.outputs[0],cb.inputs[0]); L.new(sp.outputs[2],cb.inputs[1]); ln=nd(m,"ShaderNodeVectorMath",operation="LENGTH"); L.new(cb.outputs[0],ln.inputs[0])
    r=nd(m,"ShaderNodeValToRGB"); e=r.color_ramp.elements; e[0].position=0; e[0].color=(.004,.003,.004,1); e[1].position=1; e[1].color=(.92,.90,.88,1)
    for p,c in ((.30,(.004,.003,.004)),(.325,c1),(.50,c2),(.575,tuple(v*.5 for v in c1)),(.615,(.02,.012,.01)),(.65,(.90,.88,.86))): q=e.new(p); q.color=(*c,1)
    # iris fibres
    at=nd(m,"ShaderNodeMath",operation="ARCTAN2"); L.new(sp.outputs[0],at.inputs[0]); L.new(sp.outputs[2],at.inputs[1]); c3=nd(m,"ShaderNodeCombineXYZ"); L.new(at.outputs[0],c3.inputs[0]); q=nd(m,"ShaderNodeTexNoise"); q.inputs["Scale"].default_value=9; q.inputs["Detail"].default_value=3; L.new(c3.outputs[0],q.inputs["Vector"]); ma=nd(m,"ShaderNodeMath",operation="MULTIPLY_ADD"); L.new(q.outputs[0],ma.inputs[0]); ma.inputs[1].default_value=.10; ma.inputs[2].default_value=-.05
    lt=nd(m,"ShaderNodeMath",operation="LESS_THAN"); L.new(sp.outputs[1],lt.inputs[0]); lt.inputs[1].default_value=0; ad=nd(m,"ShaderNodeMath",operation="ADD"); L.new(ln.outputs["Value"],ad.inputs[0]); L.new(ma.outputs[0],ad.inputs[1]); L.new(ad.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs["Base Color"]); return m
def make_eye(par,loc,r,m,lidm,lidr=1.045):
    h=empty("eyeh",par,loc); h.scale=(r,r,r); E=mesh("eye",*ball(1,64),m,h); up=mesh("lidU",*ball(lidr,64,lo=0),lidm,h); dn=mesh("lidD",*ball(lidr-.01,64,(1,1,1),-pi/2,0),lidm,h)
    for o in (up,dn): q=o.modifiers.new("s","SOLIDIFY"); q.thickness=.07; q.offset=1
    return E,up,dn
def mouth(par,R,shapes,m,el0):
    """Patch on a sphere of radius R; each shape: f(u)->(upper,lower) elevation, and half width in azimuth."""
    nu,nv=41,15
    def pts(sh):
        w,fu,fl=sh; P=[]
        for j in range(nv):
            for i in range(nu): u=i/(nu-1)*2-1; v=j/(nv-1); az=u*w; el=el0+lerp(fl(u),fu(u),v); rr=R*(1+.012*math.sin(pi*v)*(1-u*u)); P.append((rr*math.cos(el)*math.sin(az),-rr*math.cos(el)*math.cos(az),rr*math.sin(el)))
        return P
    F=[(j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i) for j in range(nv-1) for i in range(nu-1)]; names=list(shapes); o=mesh("mouth",pts(shapes[names[0]]),F,m,par); o.shape_key_add(name="Basis"); uv=o.data.uv_layers.new(name="uv")
    for l in o.data.loops: uv.data[l.index].uv=((l.vertex_index%nu)/(nu-1),(l.vertex_index//nu)/(nv-1))
    for nme in names[1:]:
        k=o.shape_key_add(name=nme)
        for q,p in zip(k.data,pts(shapes[nme])): q.co=p
    return o
def mouth_mat(teeth=True):
    m,b=mat("mouth",(.12,.01,.02),.25,.2,scale=.05,coat=.5); L=m.node_tree.links; uv=nd(m,"ShaderNodeUVMap"); s=nd(m,"ShaderNodeSeparateXYZ"); L.new(uv.outputs[0],s.inputs[0]); r=nd(m,"ShaderNodeValToRGB"); e=r.color_ramp.elements; e[0].position=0; e[0].color=(.85,.14,.17,1); e[1].position=1; e[1].color=(.95,.92,.86,1) if teeth else (.05,.004,.01,1)
    for p,c in ((.34,(.80,.12,.15)),(.42,(.10,.006,.015)),(.76,(.06,.004,.01)),(.80,(.95,.92,.86) if teeth else (.05,.004,.01))): q=e.new(p); q.color=(*c,1)
    x=nd(m,"ShaderNodeMath",operation="SUBTRACT"); L.new(s.outputs[0],x.inputs[0]); x.inputs[1].default_value=.5; x2=nd(m,"ShaderNodeMath",operation="MULTIPLY"); L.new(x.outputs[0],x2.inputs[0]); L.new(x.outputs[0],x2.inputs[1]); a=nd(m,"ShaderNodeMath",operation="MULTIPLY_ADD"); L.new(x2.outputs[0],a.inputs[0]); a.inputs[1].default_value=.9; L.new(s.outputs[1],a.inputs[2]); L.new(a.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs["Base Color"]); return m

# ================================================================ Sero: a small furry serotonin
RB=.86; root=empty("sero"); M_b,bb=mat("skin",(.95,.44,.05),.5,.5,(1,.45,.1),.25,emit=(1,.42,.05),es=.0); body=mesh("body",*ball(RB,96),M_b,root)
M_f=bpy.data.materials.new("fur"); nt=M_f.node_tree; nt.nodes.clear(); hb=nt.nodes.new("ShaderNodeBsdfHairPrincipled"); hb.parametrization="COLOR"; hb.inputs["Color"].default_value=(.98,.56,.10,1); hb.inputs["Roughness"].default_value=.42; hb.inputs["Radial Roughness"].default_value=.55
rn=[i for i in hb.inputs if i.name=="Random Roughness"]; em=nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value=(1,.40,.03,1); em.inputs[1].default_value=0; ad=nt.nodes.new("ShaderNodeAddShader"); oo=nt.nodes.new("ShaderNodeOutputMaterial"); hi=nt.nodes.new("ShaderNodeHairInfo"); rp=nt.nodes.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].color=(.90,.30,.015,1); rp.color_ramp.elements[1].color=(1,.60,.09,1)
mx=nt.nodes.new("ShaderNodeMath"); mx.operation="MULTIPLY_ADD"; nt.links.new(hi.outputs["Random"],mx.inputs[0]); mx.inputs[1].default_value=.5; ic=nt.nodes.new("ShaderNodeMath"); ic.operation="MULTIPLY"; nt.links.new(hi.outputs["Intercept"],ic.inputs[0]); ic.inputs[1].default_value=.55; nt.links.new(ic.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],rp.inputs[0]); nt.links.new(rp.outputs[0],hb.inputs["Color"])
df=nt.nodes.new("ShaderNodeBsdfDiffuse"); tl=nt.nodes.new("ShaderNodeBsdfTranslucent"); m1=nt.nodes.new("ShaderNodeMixShader"); m2=nt.nodes.new("ShaderNodeMixShader"); m1.inputs[0].default_value=.35; m2.inputs[0].default_value=.62   # glossy hair + soft golden fill
for q in (df,tl): nt.links.new(rp.outputs[0],q.inputs[0])
nt.links.new(df.outputs[0],m1.inputs[1]); nt.links.new(tl.outputs[0],m1.inputs[2]); nt.links.new(hb.outputs[0],m2.inputs[1]); nt.links.new(m1.outputs[0],m2.inputs[2]); nt.links.new(m2.outputs[0],ad.inputs[0]); nt.links.new(em.outputs[0],ad.inputs[1]); nt.links.new(ad.outputs[0],oo.inputs[0])
EX,EZ,ER=.295,.20,.275; EY=-math.sqrt(RB*RB-EX*EX-EZ*EZ)+.10; EL0=-.30
def fur(par,pos,nor,ln,rad,name="fur",K=6):
    """pos, nor: (n,3); strands bend down and clump a little."""
    n=len(pos); hc=bpy.data.hair_curves.new(name); hc.add_curves([K]*n); t=np.linspace(0,1,K)[None,:,None]; g=np.array([0,.15,-1.]); jit=rng.normal(0,.26,(n,3)); sw=np.stack([np.sin(pos[:,2]*7+pos[:,0]*3),np.cos(pos[:,0]*6),np.sin(pos[:,1]*5)],-1)*.22
    d0=nor+jit*.6+sw; d0/=np.linalg.norm(d0,axis=1,keepdims=True); L_=ln[:,None,None]; P=pos[:,None]+d0[:,None]*L_*t+(g+jit)[:,None]*L_*.55*t**2
    hc.attributes["position"].data.foreach_set("vector",P.reshape(-1).astype(np.float32)); a=hc.attributes.get("radius") or hc.attributes.new("radius","FLOAT","POINT"); r=np.broadcast_to(rad*(1-.86*t[...,0]**1.5),(n,K)).reshape(-1).astype(np.float32); a.data.foreach_set("value",r); hc.materials.append(M_f); o=bpy.data.objects.new(name,hc); col.objects.link(o); o.parent=par; return o
def sph(n): i=np.arange(n)+.5; z=1-2*i/n; a=i*pi*(1+5**.5); s=np.sqrt(1-z*z); return np.stack([s*np.cos(a),s*np.sin(a),z],-1)
u=sph(52000); u+=rng.normal(0,.004,u.shape); u/=np.linalg.norm(u,axis=1,keepdims=True); az=np.arctan2(u[:,0],-u[:,1]); el=np.arcsin(np.clip(u[:,2],-1,1)); P=u*RB
de=np.minimum(np.linalg.norm(P-[EX,EY,EZ],axis=1),np.linalg.norm(P-[-EX,EY,EZ],axis=1)); smile=(np.abs(az)<.50)&(el<EL0+.13+.14*(az/.5)**2)&(el>EL0-.36*np.sqrt(np.clip(1-(az/.5)**2,0,1))+.02)
face=np.exp(-(az/.75)**2-((el+.02)/.55)**2); ln=(.17-.105*face)*rng.uniform(.75,1.2,len(u)); keep=(de>ER*1.02)&~smile; fur(root,P[keep],u[keep],ln[keep],.0052)
q=rng.normal(0,1,(900,3))*[.13,.13,.0]; q[:,2]=np.sqrt(np.clip(RB**2-q[:,0]**2-q[:,1]**2,0,1)); q-=0; fur(root,q,np.stack([q[:,0]*2.4,q[:,1]*2+.1,np.ones(len(q))],-1),rng.uniform(.24,.42,len(q)),.006,"tuft",8)
ME=eye_mat("eyeS",(.30,.10,.02),(.75,.33,.06)); M_lid,_=mat("lidS",(.95,.42,.06),.55,.5,(1,.4,.1),.15,sheen=.4); SE=[make_eye(root,(s*EX,EY,EZ),ER,ME,M_lid) for s in (-1,1)]
M_br,_=mat("brow",(.36,.12,.02),.8); BR=[mesh("brow",*ball(1,24,(.135,.05,.036)),M_br,root) for s in (-1,1)]
SM=mouth(root,RB+.012,{"worry":(.17,lambda u:.055*math.sqrt(max(0,1-u*u))-.03*u*u,lambda u:-.12*math.sqrt(max(0,1-u*u))-.03*u*u),"shut":(.30,lambda u:.10*u*u-.03,lambda u:.10*u*u-.055+.02*u*u),"joy":(.46,lambda u:.115+.13*u*u-.13,lambda u:.115-.34*math.sqrt(max(0,1-u*u))+.13*u*u-.13)},mouth_mat(),EL0)
M_ft,_=mat("feet",(.82,.24,.05),.42,.5,(1,.4,.2),.15,coat=.2); FT=[mesh("foot",*ball(1,40,(.22,.33,.13)),M_ft,root) for s in (-1,1)]
def armg():
    P=[(-.05,0,0),(.16,0,0),(.32,0,0),(.42,0,0)]; S=spline(P,6); V,F=sweep([S[0]]+S+[S[-1]+np.array([.01,0,0])],[.001]+[.092]*len(S)+[.001],24); F=[f[::-1] for f in F]; V2,F2=ball(.15,32,(1.1,.75,1)); k=len(V); V=[tuple(v) for v in V]+[(x+.50,y,z) for x,y,z in V2]; F+= [tuple(a+k for a in f) for f in F2]; V3,F3=ball(.062,20,(1,1,1.5)); k=len(V); V+=[(x+.45,y-.03,z+.15) for x,y,z in V3]; F+=[tuple(a+k for a in f) for f in F3]; return V,F
AR=[mesh("arm",*armg(),M_ft,root) for s in (-1,1)]
for o in AR: q=o.modifiers.new("r","REMESH"); q.mode="VOXEL"; q.voxel_size=.018; q.use_smooth_shade=True; q=o.modifiers.new("s","SMOOTH"); q.factor=.5; q.iterations=8

# --- acting
G0=RB+.10
def sero(t):
    """position, tilt, stretch(+)/squash(-)"""
    x0=-.95
    if t<.85: k=ss(0,.85,t); x=x0+.22*k+.012*math.sin(t*41); return Vector((x,-.1,G0+.012*abs(math.sin(t*33)))),-.20-.10*k,.03+.05*k
    if t<TP+.35:
        k=ss(.85,1.62,t); hang=.05*ring(t,TP,3,4); p=Vector((lerp(x0+.22,-.36,k),lerp(-.1,-.35,k),G0+1.42*k+.05*math.sin(t*22)*(t<TP)*k+hang)); return p,lerp(-.30,.42,k)*(1-.8*ss(TP,TP+.2,t)),(.08+.13*k)*(1-ss(TP,TP+.08,t))
    f0,f1=TP+.35,TP+.64
    if t<f1: k=((t-f0)/(f1-f0))**2; return Vector((lerp(-.36,-.62,(t-f0)/(f1-f0)),-.35,G0+1.42*(1-k))),.08,.16*k
    def hop(t,a,b,h): u=(t-a)/(b-a); return h*4*u*(1-u) if 0<u<1 else 0
    J=((2.98,3.50,1.15),(3.72,4.08,.52)); z=sum(hop(t,*j) for j in J); s=-.28*math.exp(-(t-f1)*7)*math.cos((t-f1)*17) if t<2.75 else 0
    for a,b,h in J:
        s-=.22*ss(a-.24,a-.05,t)*(1-ss(a-.05,a+.03,t)); s+=.17*(math.cos((t-a)/(b-a)*2*pi)*.5+.5)*(a<t<b)
        if t>=b: s-=.21*math.exp(-(t-b)*8)*math.cos((t-b)*17)*(1 if h>1 and t<3.72 or h<1 else 0)
    tilt=.08*(1-ss(f1,f1+.2,t))+.10*math.sin((t-2.98)/.52*pi)*(2.98<t<3.5)-.09*math.sin((t-3.72)/.36*pi)*(3.72<t<4.08)+.07*ss(4.15,4.5,t)
    if t>4.1: s+=.018*math.sin((t-4.1)*9)
    return Vector((-.62-.12*ss(2.9,3.5,t),-.35,G0+z)),tilt,s
def yaw(t): return lerp(.55,.10,ss(TP+.05,TP+.25,t))+.28*ss(2.45,2.65,t)*(1-ss(2.9,3.1,t))+.12*ss(4.1,4.4,t)
def sero_t(t):
    p,a,s=sero(t); z=1+s; w=1/math.sqrt(z); air=p.z>G0+.03; p=p.copy()
    if not air: p.z-=G0*(1-z)
    return dict(loc=p,rot=(-.06-.10*ss(.9,1.6,t)*(1-ss(TP,2.2,t)),a,yaw(t)),scale=(w,w,z))
anim(root,sero_t)
key(em.inputs[1],"default_value",lambda t:.0+.03*ss(2.9,3.5,t)); key(bb.inputs["Emission Strength"],"default_value",lambda t:.12*ss(2.9,3.5,t))
def blink(t,*T): return max([0]+[max(0,1-abs(t-b)/.075) for b in T])
def look(t):                                                    # eye aim: x right, z up
    x=lerp(.42,.55,ss(.8,1.1,t)); z=lerp(.25,.10,ss(.8,1.1,t)); k=ss(1.30,1.40,t); x,z=lerp(x,.30,k),lerp(z,.62,k); k=ss(TP+.10,TP+.18,t); x,z=lerp(x,.0,k),lerp(z,-.02,k); k=ss(2.45,2.55,t); x,z=lerp(x,.42,k),lerp(z,.42,k); k=ss(4.05,4.2,t); return lerp(x,-.10,k),lerp(z,.05,k)
def lids(t):
    fear=1-ss(2.38,2.5,t); up=lerp(-.62,-1.10,fear); joy=ss(3.0,3.12,t)*(1-ss(3.55,3.7,t)); low=lerp(.75,-.02,joy)*1; up=lerp(up,-.62,joy); b=blink(t,2.02,2.43,4.0); return lerp(up,.10,b),lerp(low+.25*fear,.06,b)-.22*ss(4.1,4.3,t)*(1-b)
for i,s in enumerate((-1,1)):
    E,U,D=SE[i]
    anim(E,lambda t:dict(rot=(look(t)[1]*-.75,0,look(t)[0]*.75))); anim(U,lambda t,s=s:dict(rot=(lids(t)[0],s*-.10,0))); anim(D,lambda t:dict(rot=(lids(t)[1],0,0)))
    def brow(t,s=s):
        fear=1-ss(TP+.75,TP+.95,t); up=.06*fear+.09*ss(2.95,3.1,t)*(1-ss(3.9,4.2,t))+.03; return dict(loc=(s*(EX-.01),EY-.10+up*.45,EZ+ER+.055+up),rot=(.35,s*(.42*fear-.10*(1-fear)),s*.28))
    anim(BR[i],brow)
    def foot(t,s=s):
        p,_,q=sero(t); a=min(1,max(0,(p.z-G0)/.35)); k=math.sin(t*24+s*1.6)*.45*(.85<t<TP+.3); return dict(loc=(s*(.34-.04*a),-.40+.10*a,-RB+.02*(1-a)-.13*a+(.07*s*math.sin(t*30) if t<.85 else 0)*.4),rot=(.55*a+k,0,s*.22))
    anim(FT[i],foot)
    def arm(t,s=s):
        # angle above horizontal, plus forward swing
        base=lerp(.25,.95,ss(.7,1.2,t))+.5*math.sin(t*25+s)*(.85<t<TP)*.6; base=lerp(base,.05,ss(TP+.05,TP+.2,t)); base=lerp(base,1.15,ss(TP+.36,TP+.5,t)); base=lerp(base,-.75,ss(2.42,2.72,t)); up=ss(2.96,3.10,t)*(1-ss(4.15,4.5,t)); base=lerp(base,.80+.14*math.sin(t*26+s),up); 
        if s>0: base=lerp(base,.80+.32*math.sin((t-4.3)*17),ss(4.25,4.45,t))          # waves goodbye
        else: base=lerp(base,-.62,ss(4.2,4.5,t))
        a=base if s>0 else pi-base; return dict(scale=(1.28,)*3,loc=(s*(RB-.08),-.12,-.08),rot=(0 if s>0 else pi,-a,-.35*s))
    anim(AR[i],arm)
def sk(o,n,fn): key(o.data.shape_keys.key_blocks[n],"value",fn)
sk(SM,"shut",lambda t:ss(TP+.7,TP+.85,t)*(1-ss(2.9,3.02,t))); sk(SM,"joy",lambda t:ss(2.9,3.02,t))

# ================================================================ Cap: the capsule that saves the day
cap=empty("cap"); cap.rotation_mode="QUATERNION"; RC,HC=.50,.42
M_c1,_=mat("capA",(.93,.86,.76),.16,.35,scale=.15,coat=1); M_c2,_=mat("capB",(.92,.10,.09),.16,.35,scale=.15,coat=1)
A=[(max(1e-4,RC*math.cos(a)),HC+RC*math.sin(a)) for a in np.linspace(pi/2,0,28)]+[(RC,.02),(RC*.985,-.005),(RC*.95,-.01)]; B=[(RC*.95,.03),(RC*.955,-HC)]+[(max(1e-4,RC*.955*math.cos(a)),-HC-RC*.955*math.sin(a)) for a in np.linspace(0,pi/2,28)]
mesh("capTop",*lathe(A,96),M_c1,cap); mesh("capBot",*lathe(B,96),M_c2,cap)
MEc=eye_mat("eyeC",(.03,.16,.30),(.10,.46,.70)); ex,ez,er=.185,.42,.165; ey=-math.sqrt(RC*RC-ex*ex)+.055; M_lc,_=mat("lidC",(.90,.80,.68),.2,.35,scale=.1,coat=.8); CE=[make_eye(cap,(s*ex,ey,ez),er,MEc,M_lc) for s in (-1,1)]
ch,_=mat("cheek",(1,.33,.30),.5,.4); CB=[mesh("cbrow",*ball(1,24,(.085,.03,.024)),M_br,cap) for s in (-1,1)]
class _P: pass
cm=empty("cm",cap,(0,0,.42)); CM=mouth(cm,RC+.006,{"grin":(.36,lambda u:.02+.16*u*u,lambda u:.02-.20*math.sqrt(max(0,1-u*u))+.16*u*u),"oh":(.16,lambda u:.10*math.sqrt(max(0,1-u*u)),lambda u:-.14*math.sqrt(max(0,1-u*u)))},mouth_mat(),-.50)
for k in CM.data.shape_keys.key_blocks:                          # wrap from sphere to cylinder
    for q in k.data: v=q.co; r=math.hypot(v.x,v.y); q.co=(v.x/r*(RC+.006),v.y/r*(RC+.006),v.z*1.0)
SEAT=MOUTH+MD*.34
def cap_t(t):
    k=max(0,min(1,(t-1.12)/(TP-1.12))); d=(1-k*k)*7.5; p=SEAT+MD*d+Vector((0,0,1))*d*.25; spin=(1-k)*2.2
    w=ring(t,TP,4.2,4.2); 
    if t>=TP: p=SEAT+MD*(-.17*math.exp(-(t-TP)*9)*math.cos((t-TP)*24)); p=PB+Matrix.Rotation(pump_t(t)["rot"][1],3,"Y")@(p-PB); s=-.24*math.exp(-(t-TP)*8)*math.cos((t-TP)*24)
    else: s=.16*k
    s+=.05*math.sin((t-3.0)/.5*2*pi)*(3.0<t<4.0); z=1+s
    face=Quaternion((0,0,1),-.10+spin+.18*ss(4.1,4.4,t)); q=QM@face; q=Quaternion((0,1,0),.10*w+.05*math.sin((t-3)*2*pi*1.9)*(t>3)*(1-ss(4.1,4.4,t)))@FIX(q); return dict(loc=p,quat=q,scale=(1/math.sqrt(z),1/math.sqrt(z),z))
def FIX(q):                                                     # turn the face (-Y) toward the camera around the capsule's own axis
    ax=q@Vector((0,0,1)); f=q@Vector((0,-1,0)); want=Vector((-.18,-1,.05)); want=(want-ax*want.dot(ax)).normalized(); base=QM@Quaternion((0,0,1),0); f0=base@Vector((0,-1,0)); ang=math.atan2(f0.cross(want).dot(ax),f0.dot(want)); return Quaternion(ax,ang)@q
anim(cap,cap_t); sk(CM,"oh",lambda t:1-ss(TP+.45,TP+.6,t))
for i,s in enumerate((-1,1)):
    E,U,D=CE[i]
    def lk(t): k=ss(2.35,2.5,t)*(1-ss(4.05,4.2,t)); return lerp(0,-.55,k),lerp(-.05,-.42,k)
    anim(E,lambda t,lk=lk:dict(rot=(-lk(t)[1]*.75,0,lk(t)[0]*.75)))
    def cl(t,s=s): 
        w=ss(4.36,4.44,t)*(1-ss(4.68,4.78,t)) if s>0 else 0; b=max(blink(t,TP+.02,2.3,3.3),w); return lerp(lerp(-.95,-.62,ss(2.2,2.4,t)),.10,b),lerp(.8,.06,b)
    anim(U,lambda t,cl=cl:dict(rot=(cl(t)[0],0,0))); anim(D,lambda t,cl=cl:dict(rot=(cl(t)[1],0,0)))
    anim(CB[i],lambda t,s=s:dict(loc=(s*ex,-RC-.02+.05,ez+er+.05+.03*(1-ss(2.2,2.4,t))),rot=(.2,s*(.20+.2*(1-ss(TP+.4,TP+.6,t))),s*.36)))

# ================================================================ sparks: serotonin dust
M_s=mat("spark",(1,.6,.15),.4,emit=(1,.55,.12),es=9)[0]; SB=mesh("s",*ball(1,16),M_s); col.objects.unlink(SB)
for k in range(46):
    o=bpy.data.objects.new("spark",SB.data); col.objects.link(o); a,r,ph=rng.uniform(0,2*pi),rng.uniform(.8,2.6),rng.uniform(0,1); st=Vector((-1.4+rng.uniform(-1.4,1.0),rng.uniform(-1.2,1.0),rng.uniform(.3,3.4))); q=Vector((rng.uniform(-2.1,1.9),rng.uniform(-1.3,1.6),rng.uniform(.3,1.8))); sz=rng.uniform(.012,.032)
    def sp(t,st=st,ph=ph,q=q,sz=sz,a=a):
        if t<TP: u=((t*.85+ph)%1); e=u**2.2; p=st.lerp(MOUTH,e)+Vector((math.sin(a+u*9)*.22*(1-u)*u*2,0,math.cos(a+u*9)*.3*(1-u)*u*2)); return dict(loc=p,scale=(sz*min(1,u*6)*(1-.7*e),)*3)
        u=t-TP-.9-ph*.8; z=max(0,min(1,u*3)); return dict(loc=q+Vector((.15*math.sin(t*2+a),0,max(0,u)*.95)),scale=(sz*1.35*z*(.75+.25*math.sin(t*9+a)),)*3)
    anim(o,sp)
# impact puff
M_pf=mat("puff",(1,.92,.80),.9,.6,scale=.2)[0]
for k in range(16):
    V,F=ball(1,20); o=mesh("puff",V,F,M_pf); a=k*2*pi/16+rng.uniform(-.1,.1); d=QM@Vector((math.cos(a),math.sin(a),.35)); s0=rng.uniform(.05,.11)
    anim(o,lambda t,d=d,s0=s0:(lambda u:dict(loc=MOUTH+d*(.55+.75*(1-math.exp(-u*7))),scale=(max(.0001,s0*math.sin(min(1,max(0,u/.42))*pi)),)*3))(t-TP))

# ================================================================ light, camera, render
def area(name,loc,target,size,power,colr):
    l=bpy.data.lights.new(name,"AREA"); l.shape="DISK"; l.size=size; l.energy=power; l.color=colr; o=bpy.data.objects.new(name,l); col.objects.link(o); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); return l
K_=area("key",(-4.2,-5.2,6.6),(0,0,1.6),2.6,620,(1,.83,.64)); area("fill",(4.8,-6.5,2.5),(0,0,1.5),5,210,(.62,.70,1)); R_=area("rim",(3.4,4.8,5.6),(0,0,1.6),2.2,900,(.40,.62,1)); area("rim2",(-4.4,3.8,3.4),(-.6,0,1.5),1.8,520,(1,.36,.55)); area("bg",(0,7,9),(0,13,3),7,900,(.45,.30,1))
warm=lambda t:ss(2.7,3.4,t); key(K_,"energy",lambda t:lerp(600,840,warm(t))); key(R_,"energy",lambda t:lerp(1050,820,warm(t)))
w=bpy.data.worlds.new("w"); sc.world=w; nt=w.node_tree; bg=next(n for n in nt.nodes if n.type=="BACKGROUND"); tc=nt.nodes.new("ShaderNodeTexCoord"); sp_=nt.nodes.new("ShaderNodeSeparateXYZ"); rp=nt.nodes.new("ShaderNodeValToRGB"); nt.links.new(tc.outputs["Generated"],sp_.inputs[0]); nt.links.new(sp_.outputs[2],rp.inputs[0]); e=rp.color_ramp.elements; e[0].position=0; e[0].color=(.30,.07,.22,1); e[1].position=.55; e[1].color=(.012,.016,.07,1); q=e.new(.2); q.color=(.10,.045,.24,1); nt.links.new(rp.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.75
key(bg.inputs[1],"default_value",lambda t:lerp(.6,1.15,warm(t)))
cd=bpy.data.cameras.new("cam"); cam=bpy.data.objects.new("cam",cd); col.objects.link(cam); sc.camera=cam; cd.sensor_fit="VERTICAL"; cd.sensor_height=36; cd.lens=46.5; cd.dof.use_dof=True; cd.dof.aperture_fstop=.55; cd.dof.focus_distance=10
def cam_t(t):
    k=ss(0,5,t); sh=.05*ring(t,TP,9,7)+.03*ring(t,TP+.64,9,9); p=Vector((lerp(-.75,.12,k),lerp(-10.4,-9.3,k),lerp(2.1,2.35,k)+sh)); up=.25*ss(1.0,1.6,t)*(1-ss(2.05,2.5,t)); tg=Vector((lerp(-.06,-.02,k),0,lerp(1.95,1.98,k)+up+sh*.5)); return dict(loc=p,rot=(tg-p).to_track_quat("-Z","Y").to_euler())
anim(cam,cam_t); key(cd.dof,"focus_distance",lambda t:-cam_t(t)["loc"].y-.85)
for f in range(-1,NF+2):
    t=f/FPS
    for o,fn in ANIM:
        if isinstance(fn,tuple): setattr(o,fn[0],fn[1](t)); o.keyframe_insert(fn[0],frame=f); continue
        d=fn(t)
        for k,a in (("loc","location"),("rot","rotation_euler"),("scale","scale"),("quat","rotation_quaternion")):
            if k in d: setattr(o,a,d[k]); o.keyframe_insert(a,frame=f)
sc.frame_start,sc.frame_end=0,NF-1; sc.render.fps=FPS; r=sc.render; r.engine="CYCLES"; r.resolution_x=WID; r.resolution_y=WID*16//9; r.use_motion_blur=True; r.motion_blur_shutter=.45; r.use_persistent_data=True
c=sc.cycles; c.device="CPU"; c.samples=SPP; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser="OPENIMAGEDENOISE"; c.max_bounces=7; c.diffuse_bounces=3; c.glossy_bounces=3; c.transmission_bounces=4; c.sample_clamp_indirect=4; c.caustics_reflective=False; c.caustics_refractive=False
try: sc.view_settings.view_transform="AgX"; sc.view_settings.look="AgX - Punchy"
except Exception as x: print("view",x)
sc.view_settings.exposure=.25; r.image_settings.file_format="PNG"; os.makedirs(out,exist_ok=True)
import time
V_=os.environ.get("VAR","sb")   # background SSS off, fewer bounces: same look, much faster
if "s" in V_:
    for m in bpy.data.materials:
        for n in m.node_tree.nodes:
            if n.type=="BSDF_PRINCIPLED" and m.name in ("flesh","bead0","bead1","bead2","bead3","neurite"): n.inputs["Subsurface Weight"].default_value=0
if "b" in V_: c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=2; c.transmission_bounces=2; c.use_fast_gi=False
if "h" in V_: m2.inputs[0].default_value=1
if "m" in V_: r.use_motion_blur=False
if "g" in V_: c.use_fast_gi=True; c.ao_bounces=1; c.ao_bounces_render=1
for f in range(*[span[0],span[1]+1]+span[2:]):
    p=f"{out}/{f:04d}.png"
    if os.path.exists(p): continue
    t0=time.time(); sc.frame_set(f); r.filepath=p[:-4]+".tmp.png"; bpy.ops.render.render(write_still=True); os.replace(r.filepath,p); print("frame",f,round(time.time()-t0,1),"s",flush=True)
