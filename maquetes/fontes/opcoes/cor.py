"""cor.py pasta saida nome=#cor ...: aplica o fundo da marca"""
import sys; from PIL import Image; import numpy as np
p,o=sys.argv[1:3]
for a in sys.argv[3:]:
    n,c=a.split('='); i=Image.open(f'{p}/{n}.png').convert('RGBA'); b=Image.new('RGBA',i.size,c)
    if n.startswith('trio'):
        x=np.asarray(i).astype(float).copy(); H,W=x.shape[:2]; r=lambda n:np.clip(np.minimum(np.arange(n),n-1-np.arange(n))/(n*.05),0,1); x[...,3]*=np.minimum.outer(r(H),r(W)); i=Image.fromarray(x.round().astype('uint8'),'RGBA')
    b.alpha_composite(i); b.convert('RGB').save(f'{o}/{n}.jpg',quality=90,subsampling=0,optimize=True)
