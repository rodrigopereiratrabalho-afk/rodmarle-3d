# limpa as fotos de produto: tira faixas pretas de falha do render (fundo/direita), recorta ao produto e centra em 1200x1200 branco
# uso: python3 fixphoto.py img/63.jpg ...  (escreve por cima e gera img/sizes/<id>_<tam>.jpg)
import sys, os
import numpy as np
from PIL import Image
for p in sys.argv[1:]:
    a=np.array(Image.open(p).convert('RGB')).astype(int); h,w,_=a.shape; g=a.mean(2)
    r=h-1
    while r>0 and g[r].mean()<200: a[r]=255; r-=1
    if r<h-1: a[r-2:r+1]=255
    c=w-1
    while c>0 and g[:,c].mean()<200: a[:,c]=255; c-=1
    if c<w-1: a[:,c-2:c+1]=255
    ys,xs=np.where(a.min(2)<235); crop=Image.fromarray(a[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.uint8))
    S=1200; k=int(S*0.86)/max(crop.size); crop=crop.resize((int(crop.size[0]*k),int(crop.size[1]*k)),Image.LANCZOS)
    out=Image.new('RGB',(S,S),(255,255,255)); out.paste(crop,((S-crop.size[0])//2,(S-crop.size[1])//2)); out.save(p,quality=88)
    i=os.path.basename(p).split('.')[0]; d=os.path.join(os.path.dirname(p),'sizes')
    for s in (1024,512,256,128): out.resize((s,s),Image.LANCZOS).save(os.path.join(d,'%s_%d.jpg'%(i,s)),quality=88)
