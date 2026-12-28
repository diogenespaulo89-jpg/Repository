"""Aplica o fundo da marca nas imagens das opcoes; usa a final quando existe, senao a previa."""
import os,numpy as np; from PIL import Image
D='../opcoes/'
J=[('hero_apto','#5F6CB3',''),('hero_cond','#F8D054',''),('hero_corte','#AE4261',''),('trio_atual','#FFFDF1',''),('trio_apto','#5F6CB3','_s'),('trio_apto','#FFFDF1',''),('trio_cond','#FFFDF1',''),('trio_corte','#FFFDF1',''),('perto_apto','#E9DFCB',''),('perto_cond','#E9DFCB',''),('perto_corte','#E9DFCB','')]
for n,c,x in J:
    f=D+f'fin/{n}.png'; q='final'
    if not os.path.exists(f): f=D+f'prev/{n}.png'; q='previa'
    i=Image.open(f).convert('RGBA')
    if n.startswith('trio'):
        a=np.asarray(i).astype(float).copy(); H,W=a.shape[:2]; r=lambda n:np.clip(np.minimum(np.arange(n),n-1-np.arange(n))/(n*.05),0,1); k=np.minimum.outer(r(H),r(W)); k[a[...,3]>=250]=1; a[...,3]*=k; i=Image.fromarray(a.round().astype('uint8'),'RGBA')
    if n=='perto_corte': i=i.crop((0,0,int(i.width*.975),int(i.height*.975)))   # tira a ponta de uma arvore cortada na borda
    b=Image.new('RGBA',i.size,c); b.alpha_composite(i); b=b.convert('RGB')
    b.save(f'img/op_{n}{x}.jpg',quality=88,subsampling=0,optimize=True); print(n+x,q,b.size,end=' | ')
print()
