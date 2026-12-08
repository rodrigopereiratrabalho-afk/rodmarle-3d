# GLB para RA (tamanho real) com grupos Banco (produto), Macicos (fixacao no chao), Cotas, CotasMacicos
import json, struct, sys
import numpy as np
cfg = json.load(open(sys.argv[1])); d = json.load(open(cfg['src'])); OUT = cfg['out']
up, ax_x, ax_z = cfg['up'], cfg['x'], cfg['z']      # eixos do Fusion: [indice, sinal]
G0 = cfg['ground']; C = cfg['center']                 # mm, no eixo de cima / centro em planta (fusion x-axis, z-axis)
def tf(v):
    return np.stack([ax_x[1]*(v[:,ax_x[0]]-C[0])/1000, up[1]*(v[:,up[0]]-G0)/1000, ax_z[1]*(v[:,ax_z[0]]-C[1])/1000], 1)
M=np.zeros((3,3))
for r,(ax,sg) in enumerate((ax_x,up,ax_z)): M[r,ax]=sg
FLIP=np.linalg.det(M)<0      # eixos espelhados: inverter a ordem dos vertices para as faces ficarem viradas para fora
def tfn(n): return np.stack([ax_x[1]*n[:,ax_x[0]], up[1]*n[:,up[0]], ax_z[1]*n[:,ax_z[0]]], 1)
j = {"asset":{"version":"2.0","generator":"RODMARLE"},"scene":0,"scenes":[{"nodes":[]}],"nodes":[],"meshes":[],"materials":[],
     "accessors":[],"bufferViews":[],"buffers":[{"byteLength":0}],"images":[],"textures":[],"samplers":[]}
binb = bytearray()
exec(open('lib.py').read())
# textura do plastico reciclado: grao rugoso (normal map) + pintas de cor, repetida a cada TILE metros
TEX=cfg.get('texture',True); TILE=0.25
j['samplers'].append({"magFilter":9729,"minFilter":9987,"wrapS":33071,"wrapT":33071})   # 0: etiquetas
def plastic_textures(sz=256, seed=7):
    from PIL import Image
    rng=np.random.default_rng(seed); F=np.fft.fftfreq(sz)
    fx,fy=np.meshgrid(F,F); r=np.sqrt(fx**2+fy**2)
    def noise(sig):   # ruido periodico (repete sem costura) filtrado em frequencia
        w=np.exp(-(r*sz/sig)**2); x=np.real(np.fft.ifft2(np.fft.fft2(rng.standard_normal((sz,sz)))*w))
        return (x-x.mean())/x.std()
    h=0.55*noise(60)+0.35*noise(20)+0.25*noise(6)          # relevo: grao fino + ondulacao
    gy,gx=np.gradient(h); k=0.9
    n=np.dstack([-gx*k,-gy*k,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
    nm=Image.fromarray(((n*0.5+0.5)*255).astype(np.uint8))
    c=0.86+0.035*noise(25)+0.03*noise(4)                     # manchas suaves
    # sem pintas: pareciam cabecas de parafuso no tampo (Rodrigo 2026-11-28)
    cm=Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).convert('RGB')
    j['samplers'].append({"magFilter":9729,"minFilter":9987,"wrapS":10497,"wrapT":10497}); smp=len(j['samplers'])-1
    out=[]
    for im in (nm,cm):
        bio=io.BytesIO(); im.save(bio,'JPEG',quality=88)
        j['images'].append({"bufferView":addbuf(bio.getvalue()),"mimeType":"image/jpeg"})
        j['textures'].append({"sampler":smp,"source":len(j['images'])-1}); out.append(len(j['textures'])-1)
    return out
if TEX:
    tN,tC=plastic_textures()
    mP = mat("Perfil plastico reciclado", [0.032/0.78,0.026/0.78,0.021/0.78,1], 1.0, tex=tC)
    j['materials'][mP]['normalTexture']={"index":tN,"scale":0.35}
else:
    mP = mat("Perfil plastico reciclado", [0.032,0.026,0.021,1], 1.0)
def box_uv(P,N):   # projecao em caixa: cada face usa os dois eixos do seu plano
    P=np.asarray(P); a=np.abs(np.asarray(N)); d=a.argmax(1)
    u=np.where(d==0,P[:,2],P[:,0]); v=np.where(d==1,P[:,2],P[:,1])
    return np.stack([u,v],1)/TILE
TONES={'p':[],'q':[]}
mS = mat("Aco inox", [0.62,0.63,0.64,1], 0.4); j['materials'][-1]['pbrMetallicRoughness']['metallicFactor']=0.85
groups={'p':([],[],[]),'s':([],[],[]),'q':([],[],[]),'t':([],[],[])}
EDGES=[]; EDGESQ=[]
PIL=cfg.get('pillars',False)   # pilares verticais em grupo proprio (pergulas: chumbam-se primeiro, o resto monta-se depois)
def feature_edges(w, idx, ang=30):
    # arestas vivas de um corpo: fronteira ou angulo entre faces > ang graus
    key={}; P=[]
    def vid(p):
        t=tuple(np.round(p,5))
        if t not in key: key[t]=len(P); P.append(p)
        return key[t]
    T=[(vid(w[idx[a]]),vid(w[idx[a+1]]),vid(w[idx[a+2]])) for a in range(0,len(idx),3)]
    P=np.array(P); em={}
    for f,(a,b,c) in enumerate(T):
        nrm=np.cross(P[b]-P[a],P[c]-P[a]); l=np.linalg.norm(nrm)
        if l==0: continue
        nrm=nrm/l
        for e in ((a,b),(b,c),(c,a)):
            em.setdefault(tuple(sorted(e)),[]).append(nrm)
    cs=np.cos(np.radians(ang)); out=[]
    for (a,b),ns in em.items():
        if len(ns)==1 or (len(ns)==2 and np.dot(ns[0],ns[1])<cs) or len(ns)>2:
            out.append((P[a].tolist(),P[b].tolist()))
    return out
BODIES=[]
for o in d:
    v=np.array(o['v'],float).reshape(-1,3); n=np.array(o['n'],float).reshape(-1,3)
    w=tf(v)
    if w[:,1].max() <= 0.0005: continue                 # totalmente enterrado
    w[:,1]=np.maximum(w[:,1],0.0)                       # corta o que fica abaixo do chao (pecas retas)
    gk='s' if ('Aço' in o['mat'] or 'inox' in o['mat'].lower() or 'AÇO' in o['occ'] or 'BARRA' in o['occ'] or 'CANTONEIRA' in o['occ']) else 'p'
    if PIL and gk=='p' and (w[:,1].max()-w[:,1].min())>1.5 and min(np.ptp(w[:,0]),np.ptp(w[:,2]))<0.2 and w[:,1].min()<0.05: gk='q'
    g=groups[gk]
    k=len(g[0]); g[0].extend(w.tolist()); g[1].extend(tfn(n).tolist()); ii=o['i'] if not FLIP else [o['i'][a+d] for a in range(0,len(o['i']),3) for d in (0,2,1)]
    g[2].extend([x+k for x in ii])
    if gk in TONES: TONES[gk].extend([0.86+0.14*np.random.default_rng(len(TONES[gk])+k+(7 if gk=='q' else 0)).random()]*len(w))
    (EDGESQ if gk=='q' else EDGES).extend(feature_edges(w, o['i']))
    BODIES.append((w, tfn(n), o['i'], gk))
for b in cfg.get('extra',[]):   # pecas novas em mm [x0,x1,y0,y1,z0,z1] no referencial final
    p,nn,_,ii=box(*[a/1000 for a in b]); g=groups['p']; k=len(g[0]); g[0].extend(p); g[1].extend(nn); g[2].extend([x+k for x in ii])
# parafusos visiveis (furos do Fusion; se nao houver, unioes de lado entre perfis)
SCR=cfg.get('screws','auto')
if SCR:
    import screws as SC
    def vol(w,idx):
        t=np.array(idx).reshape(-1,3); a,b,c=w[t[:,0]],w[t[:,1]],w[t[:,2]]
        return abs(np.einsum('ij,ij->i',a,np.cross(b,c)).sum()/6)
    bx=[(w.min(0),w.max(0)) for w,_,_,_ in BODIES]
    for b in cfg.get('extra',[]): bx.append((np.array([b[0],b[2],b[4]])/1000,np.array([b[1],b[3],b[5]])/1000))
    items=[]
    if SCR in ('auto','holes'): items=SC.from_holes([(w,n,i) for w,n,i,_ in BODIES])
    if SCR=='contacts' or (SCR=='auto' and not items):
        sel=[k for k,(w,n,i,g) in enumerate(BODIES) if g=='p' and vol(w,i)>0.8*np.prod(np.ptp(w,0))]
        items=SC.from_contacts([bx[k] for k in sel],[int(np.argmax(np.ptp(BODIES[k][0],0))) for k in sel])
    items+= [(np.array(s_[:3])/1000,np.array(s_[3:6],float),s_[6]/1000 if len(s_)>6 else 0.006) for s_ in cfg.get('screws_add',[])]
    LOOK=cfg.get('screw_look','screw'); geos,nsc=SC.build(items,bx,look=LOOK); print('parafusos',nsc)
    if nsc:
        for gk_,geo in zip(('s','t'),geos):
            g=groups[gk_]; k=len(g[0]); g[0].extend(geo[0]); g[1].extend(geo[1]); g[2].extend([x+k for x in geo[3]])
prims=[]; primQ=None
mT = mat("Torx", [0.06,0.06,0.06,1], 0.8)
if cfg.get('screw_look')=='hole':
    j['materials'][mS]['name']='Furo escareado'; j['materials'][mS]['pbrMetallicRoughness'].update({"baseColorFactor":[0.045,0.045,0.047,1],"metallicFactor":0.0,"roughnessFactor":0.7})
    j['materials'][mT]['name']='Furo'; j['materials'][mT]['pbrMetallicRoughness'].update({"baseColorFactor":[0.004,0.004,0.004,1],"roughnessFactor":1.0})
for k,m in (('p',mP),('s',mS),('q',mP),('t',mT)):
    P,N,I=groups[k]
    if not P: continue
    if k in TONES and TEX:
        mi=mesh("Produto "+k,(P,N,box_uv(P,N).tolist(),I),m)
        tn=np.array(TONES[k]+[1.0]*(len(P)-len(TONES[k])),np.float32)
        j['meshes'][mi]['primitives'][0]['attributes']['COLOR_0']=addacc(np.stack([tn,tn,tn],1).astype(np.float32),"VEC3")
    else:
        mi=mesh("Produto "+k,(P,N,None,I),m)
    if k=='q': primQ=mi
    else: prims.append(mi)
A=np.array(groups['p'][0]+groups['q'][0]); print('bbox', A.min(0).round(4), A.max(0).round(4))
TH=0.008; X0,X1=A[:,0].min(),A[:,0].max(); Z=cfg['D']/2000; H=cfg['H']/1000; X=max(-X0,X1)
mC = mat("Cota linha", [0.043,0.188,0.224,1]); mF = mat("Fixacao", [0.40,0.40,0.38,1])
E2=0.008
def frame(x0,x1,z0,z1):
    return [box(x0-E2,x1+E2,0,0.006,z0-E2,z0), box(x0-E2,x1+E2,0,0.006,z1,z1+E2), box(x0-E2,x0,0,0.006,z0,z1), box(x1,x1+E2,0,0.006,z0,z1)]
fp=cfg['footprints']    # [[x0,x1,z0,z1] em mm, ja no referencial final]
fpm=[[a/1000 for a in f] for f in fp]
holes=mesh("Fixacao geo", merge([box(f[0],f[1],0,0.004,f[2],f[3]) for f in fpm]), mF)
hfr=mesh("Fixacao contorno", merge(sum([frame(*f) for f in fpm],[])), mC)
upv=(0,1,0); fw=(0,0,-1)
# cotas da fixacao: ao longo de X atras, ao longo de Z ao lado
PO,PI,QO,QI=[v/1000 for v in cfg['fix_x']+cfg['fix_z']]   # meias distancias fora/dentro
zc,zo=-Z-0.12,-Z-0.34; xc,xo=X+0.12,X+0.34
ml=merge([
  box(-PO,PO,0.001,0.0058,zc-TH/2,zc+TH/2), box(-PO,PO,0.001,0.0058,zo-TH/2,zo+TH/2),
  box(-PO-TH/2,-PO+TH/2,0.001,0.0058,zo-0.04,-QO), box(PO-TH/2,PO+TH/2,0.001,0.0058,zo-0.04,-QO),
  box(-PI-TH/2,-PI+TH/2,0.001,0.0058,zc-0.04,-QO), box(PI-TH/2,PI+TH/2,0.001,0.0058,zc-0.04,-QO),
  box(xc-TH/2,xc+TH/2,0.001,0.0058,-QO,QO), box(xo-TH/2,xo+TH/2,0.001,0.0058,-QO,QO),
  box(PO,xo+0.04,0.001,0.0058,-QO-TH/2,-QO+TH/2), box(PO,xo+0.04,0.001,0.0058,QO-TH/2,QO+TH/2),
  box(PI,xc+0.04,0.001,0.0058,-QI-TH/2,-QI+TH/2), box(PI,xc+0.04,0.001,0.0058,QI-TH/2,QI+TH/2)])
mcl=mesh("Cotas fix linhas", ml, mC)
L=cfg['labels']; s=cfg.get('ls',1.0)
mtx=[label("F1",L['xin'],0,0.004,zc-0.08*s,0.08*s,upv,fw), label("F2",L['xout'],0,0.004,zo-0.09*s,0.09*s,upv,fw),
     label("F3",L['zin'],xc+0.08*s,0.004,0,0.08*s,upv,(1,0,0)), label("F4",L['zout'],xo+0.09*s,0.004,0,0.09*s,upv,(1,0,0)),
     label("F5",L['note'],0,0.004,0,0.08*s,upv,fw)]
zf=Z+0.14; xs=X0-0.14
cl=mesh("Cotas linhas", merge([
  box(X0,X1,0.001,0.0058,zf-TH/2,zf+TH/2), box(X0-TH/2,X0+TH/2,0.001,0.0058,Z,zf+0.04), box(X1-TH/2,X1+TH/2,0.001,0.0058,Z,zf+0.04),
  box(xs-TH/2,xs+TH/2,0.001,0.0058,-Z,Z), box(xs-0.04,X0,0.001,0.0058,-Z-TH/2,-Z+TH/2), box(xs-0.04,X0,0.001,0.0058,Z-TH/2,Z+TH/2),
  box(xs-TH/2,xs+TH/2,0,H,Z-TH/2,Z+TH/2), box(xs-0.04,X0+0.25,H-TH/2,H+TH/2,Z-TH/2,Z+TH/2)]), mC)
lw=label("CW","%d mm"%cfg['W'],(X0+X1)/2,0.004,zf+0.09*s,0.12*s,upv,fw)
ld=label("CD","%d mm"%cfg['D'],xs-0.2*s,0.004,0,0.10*s,upv,(-1,0,0))
lh=label("CH","%d mm"%cfg['H'],xs,H/2,Z+0.01,0.10*s,(0,0,1),(0,1,0))
Nd=lambda dd:(j['nodes'].append(dd),len(j['nodes'])-1)[1]
bch=[Nd({"name":"Geo%d"%i,"mesh":m}) for i,m in enumerate(prims)]
mL=mat("Aresta", [0,0,0,1], 1.0)
def lines(E,name):
    LP=np.array([p for e in E for p in e],np.float32)
    j['meshes'].append({"name":"Arestas "+name,"primitives":[{"attributes":{"POSITION":addacc(LP,"VEC3",mm=True)},"mode":1,"material":mL}]})
    return Nd({"name":name,"mesh":len(j['meshes'])-1})
if EDGES and cfg.get('edges',True):
    bch.append(lines(EDGES,"Linhas")); print('arestas',len(EDGES))
if primQ is not None:
    pc=[Nd({"name":"GeoQ","mesh":primQ})]
    if EDGESQ and cfg.get('edges',True): pc.append(lines(EDGESQ,"LinhasQ"))
    bch.append(Nd({"name":"Pilares","children":pc})); print('pilares',len(groups['q'][0]))
g_b=Nd({"name":"Banco","children":bch})
hl=[[a/1000 for a in h] for h in cfg.get('holes',[])]
mHole=mat("Furo bucha", [0.05,0.05,0.05,1], 1.0)
ch=[Nd({"name":"FxGeo","mesh":holes}),Nd({"name":"FxFr","mesh":hfr})]
if hl: ch.append(Nd({"name":"FxHoles","mesh":mesh("Furos",merge([box(h[0]-0.015,h[0]+0.015,0.004,0.007,h[1]-0.015,h[1]+0.015) for h in hl]),mHole)}))
g_m=Nd({"name":"Macicos","children":ch})
g_c=Nd({"name":"Cotas","children":[Nd({"name":"CL","mesh":cl}),Nd({"name":"CWn","mesh":lw}),Nd({"name":"CDn","mesh":ld}),Nd({"name":"CHn","mesh":lh})]})
g_cm=Nd({"name":"CotasMacicos","children":[Nd({"name":"FL","mesh":mcl})]+[Nd({"name":"FT%d"%i,"mesh":m}) for i,m in enumerate(mtx)]})
j['scenes'][0]['nodes']=[g_b,g_m,g_c,g_cm]
while len(binb)%4: binb.append(0)
j['buffers'][0]['byteLength']=len(binb)
js=json.dumps(j,separators=(',',':')).encode()
while len(js)%4: js+=b' '
out=b'glTF'+struct.pack('<II',2,12+8+len(js)+8+len(binb))+struct.pack('<I',len(js))+b'JSON'+js+struct.pack('<I',len(binb))+b'BIN\x00'+bytes(binb)
open(OUT,'wb').write(out); print(OUT,len(out))
