import json,struct,sys,numpy as np
path=sys.argv[1]
b=open(path,'rb').read()
n=struct.unpack('<I',b[12:16])[0]
j=json.loads(b[20:20+n])
off=20+n; bl=struct.unpack('<I',b[off:off+4])[0]; BIN=b[off+8:off+8+bl]
def acc(i):
    a=j['accessors'][i]; bv=j['bufferViews'][a['bufferView']]
    comp={'SCALAR':1,'VEC3':3,'VEC4':4}[a['type']]
    st=bv.get('byteOffset',0)+a.get('byteOffset',0)
    arr=np.frombuffer(BIN,dtype=np.float32,count=a['count']*comp,offset=st)
    return arr.reshape(a['count'],comp) if comp>1 else arr
nodes=j['nodes']; name={i:nd.get('name') for i,nd in enumerate(nodes)}; idx={v:k for k,v in name.items()}
par={}
for i,nd in enumerate(nodes):
    for c in nd.get('children',[]): par[c]=i
def q2m(q):
    x,y,z,w=q
    return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def local(i,ov):
    nd=nodes[i]
    t=np.array(ov.get((i,'translation'),nd.get('translation',[0,0,0])),float)
    r=np.array(ov.get((i,'rotation'),nd.get('rotation',[0,0,0,1])),float)
    s=np.array(nd.get('scale',[1,1,1]),float)
    M=np.eye(4); M[:3,:3]=q2m(r)*s; M[:3,3]=t; return M
def world(ov):
    W={}
    def f(i):
        if i in W: return W[i]
        M=local(i,ov)
        if i in par: M=f(par[i])@M
        W[i]=M; return M
    for i in range(len(nodes)): f(i)
    return W
anims={a['name']:a for a in j['animations']}
def pose(clip,frac):
    a=anims[clip]; ov={}
    for ch in a['channels']:
        s=a['samplers'][ch['sampler']]; T=acc(s['input']); V=acc(s['output'])
        t=T[0]+(T[-1]-T[0])*frac; k=int(np.searchsorted(T,t)); k=min(max(k,0),len(T)-1)
        ov[(ch['target']['node'],ch['target']['path'])]=V[k]
    return ov
rest=world(pose('A_TPose',0))
P=lambda W,n: W[idx[n]][:3,3]
# character forward in rest: foot->ball horizontal
fw=P(rest,'ball_r')-P(rest,'foot_r'); fw[1]=0; fw/=np.linalg.norm(fw)
up=np.array([0,1,0.])
def dirs(W,bone):
    R=W[idx[bone]][:3,:3]@np.linalg.inv(rest[idx[bone]][:3,:3])
    return R@fw
def deg(v,w): return np.degrees(np.arccos(np.clip(np.dot(v,w)/np.linalg.norm(v)/np.linalg.norm(w),-1,1)))
for clip in sys.argv[2:]:
    for frac in (0.0,0.5):
        W=world(pose(clip,frac))
        pel=P(W,'pelvis'); hd=P(W,'Head'); nk=P(W,'neck_01'); s1=P(W,'spine_01')
        sp=nk-s1
        cf=dirs(W,'spine_03'); hf=dirs(W,'Head')
        def pitch(v): return np.degrees(np.arcsin(np.clip(v[1]/np.linalg.norm(v),-1,1)))
        kl=P(W,'calf_l')[1]; kr=P(W,'calf_r')[1]
        print(f"{clip:22s} t={frac:.1f} pelvis_y={pel[1]:.2f} head_y={hd[1]:.2f} spine_tilt_from_vertical={deg(sp,up):5.1f} chest_face_pitch={pitch(cf):6.1f} head_face_pitch={pitch(hf):6.1f} knees_y=({kl:.2f},{kr:.2f})")

print('--- layered: legs and pelvis from A, spine/neck/head/arms from B')
upper=['spine_01','spine_02','spine_03','neck_01','Head','clavicle_l','clavicle_r','upperarm_l','upperarm_r','lowerarm_l','lowerarm_r','hand_l','hand_r']
def pel_pitch(W):
    v=dirs(W,'pelvis'); return np.degrees(np.arcsin(np.clip(v[1]/np.linalg.norm(v),-1,1)))
for A,fa in (('Crouch_Idle_Loop',0.5),('Fixing_Kneeling',0.5)):
    WA=world(pose(A,fa)); print(A,'pelvis facing pitch',round(pel_pitch(WA),1))
    for Bc in ('Pistol_Aim_Up','Idle_Loop'):
        ov=pose(A,fa); ob=pose(Bc,0.0)
        for k,v in ob.items():
            if name[k[0]] in upper and k[1]=='rotation': ov[k]=v
        W=world(ov); hd=P(W,'Head'); cf=dirs(W,'spine_03'); hf=dirs(W,'Head')
        pitch=lambda v: np.degrees(np.arcsin(np.clip(v[1]/np.linalg.norm(v),-1,1)))
        print(f"  {A}+{Bc}: head_y={hd[1]:.2f} chest_face_pitch={pitch(cf):6.1f} head_face_pitch={pitch(hf):6.1f}")
