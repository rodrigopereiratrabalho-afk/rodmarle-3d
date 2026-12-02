# render da estaca de vedacao O90 (plastico reciclado): fundo branco, sem sombras, plastico mate rugoso
# uso: python3 src/estaca_render.py img/379.jpg
import sys, numpy as np
from PIL import Image, ImageFilter
S=1600; SS=2; N=S*SS
R=45.0; L=1300.0; TIP=150.0          # mm: raio, comprimento total, comprimento da ponta
# eixo da estaca em 3D (diagonal, ligeiramente para o observador)
ax=np.array([np.cos(np.radians(-32)),np.sin(np.radians(-32)),0.0]); ax=ax/np.linalg.norm(ax)
rot=np.radians(18); Rx=np.array([[1,0,0],[0,np.cos(rot),-np.sin(rot)],[0,np.sin(rot),np.cos(rot)]])
ax=Rx@ax
scale=N*0.86/(L*abs(ax[0])+2*R)       # px por mm
ys,xs=np.mgrid[0:N,0:N]
px=(xs-N/2)/scale; py=(N/2-ys)/scale  # mm no plano da imagem (camara ortografica a olhar -z)
P0=np.stack([px,py,np.full_like(px,500.0)],-1); D=np.array([0,0,-1.0])
c0=-ax*L/2                            # centro da base da ponta... origem do eixo na ponta
tip=c0; base_end=c0+ax*L
# intersecao raio-cilindro (parte reta: t_axial em [TIP, L])
w=P0-tip; dd=D-np.dot(D,ax)*ax; ww=w-(w@ax)[...,None]*ax
a=np.dot(dd,dd); b=2*(ww@dd); c=(ww*ww).sum(-1)-R*R
disc=b*b-4*a*c; hit=disc>=0; t=(-b-np.sqrt(np.maximum(disc,0)))/(2*a)
P=P0+t[...,None]*D; s=(P-tip)@ax
cyl=hit&(s>=TIP)&(s<=L)
# cone da ponta: raio r(s)=R*s/TIP, s em [0,TIP]
k=R/TIP; cos2=1/(1+k*k)
# cone com vertice em tip, eixo ax, semiangulo atan(k)
co=P0-tip; dv=np.dot(D,ax); cv=co@ax
A=dv*dv-cos2; B=2*(dv*cv-(co@D)*cos2); C=cv*cv-(co*co).sum(-1)*cos2
dc=B*B-4*A*C; hc=dc>=0
t1=(-B-np.sqrt(np.maximum(dc,0)))/(2*A); t2=(-B+np.sqrt(np.maximum(dc,0)))/(2*A)
def sval(tq): return ((P0+tq[...,None]*D)-tip)@ax
v1=hc&(sval(t1)>=0)&(sval(t1)<TIP); v2=hc&(sval(t2)>=0)&(sval(t2)<TIP)
ta=np.where(v1,t1,np.inf); tb=np.where(v2,t2,np.inf); tc=np.minimum(ta,tb); cone=np.isfinite(tc); tc=np.where(cone,tc,0)
# tampa do topo (disco em s=L)
den=np.dot(D,ax); tt=((base_end-P0)@ax)/den; Pt=P0+tt[...,None]*D; rr=Pt-base_end
cap=((rr*rr).sum(-1)<=R*R)&(np.dot(D,ax)<0)
# escolher superficie mais proxima
INF=1e9
tC=np.where(cyl,t,INF); tK=np.where(cone,tc,INF); tT=np.where(cap,tt,INF)
tm=np.minimum(np.minimum(tC,tK),tT); mask=tm<INF
Pm=P0+tm[...,None]*D; sm=(Pm-tip)@ax; radial=(Pm-tip)-sm[...,None]*ax
n=radial/np.maximum(np.linalg.norm(radial,axis=-1,keepdims=True),1e-6)
nk=(n-k*ax)/np.sqrt(1+k*k)            # normal do cone
n=np.where((tK==tm)[...,None],nk,n); n=np.where((tT==tm)[...,None],ax,n)
# luz suave de cima-esquerda + preenchimento; plastico mate escuro
Ld=np.array([-0.35,0.75,0.55]); Ld/=np.linalg.norm(Ld); L2=np.array([0.6,-0.2,0.75]); L2/=np.linalg.norm(L2)
diff=np.clip(n@Ld,0,1)*0.8+np.clip(n@L2,0,1)*0.3
rim=np.clip(1-abs(n[...,2]),0,1)**3
rng=np.random.default_rng(7)
noise=rng.normal(0,1,(N,N)); noise=np.array(Image.fromarray(((noise*20)+128).clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)),float)/128-1
fleck=(rng.random((N,N))>0.985)*rng.uniform(0.6,1.6,(N,N))
base=np.array([0.33,0.305,0.285])*255     # cinzento-escuro quase preto, como o plastico reciclado
val=(0.16+1.25*diff+0.15*rim)[...,None]*base[None,None,:]
val=val*(1+0.16*noise[...,None])+fleck[...,None]*22
img=np.where(mask[...,None],val,255.0)
# arestas finas (contorno)
m=mask.astype(np.uint8)*255; edge=np.array(Image.fromarray(m).filter(ImageFilter.FIND_EDGES))>0
from PIL import ImageFilter as F
edge=np.array(Image.fromarray((edge*255).astype(np.uint8)).filter(F.MaxFilter(5)))>0
img[edge]=18
out=Image.fromarray(img.clip(0,255).astype(np.uint8)).resize((S,S),Image.LANCZOS)
# recortar ao produto e centrar
a=np.array(out); yy,xx=np.where(a.min(2)<240); cr=out.crop((xx.min(),yy.min(),xx.max()+1,yy.max()+1))
kk=S*0.86/max(cr.size); cr=cr.resize((int(cr.size[0]*kk),int(cr.size[1]*kk)),Image.LANCZOS)
fin=Image.new('RGB',(S,S),(255,255,255)); fin.paste(cr,((S-cr.size[0])//2,(S-cr.size[1])//2)); fin.save(sys.argv[1],quality=90)
print(sys.argv[1], fin.size)
