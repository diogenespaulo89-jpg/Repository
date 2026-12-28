"""Aplica as cores da marca aos renders e gera os logotipos em cores chapadas."""
import sys,os; from PIL import Image
src=sys.argv[1]
C=dict(capa='#5F6CB3',porque='#2A2032',casa='#F8D054',casa_aberta='#F8D054',torre='#AE4261',torre_perto='#AE4261',morro='#5F6CB3',morro_perto='#5F6CB3',trio_casa='#F8D054',trio_torre='#AE4261',trio_morro='#5F6CB3',d_vidro='#FBF6E4',d_madeira='#FBF6E4',d_verde='#FBF6E4',d_placa='#FBF6E4')
for n,c in C.items():
    f=f'{src}/{n}.png'
    if not os.path.exists(f): continue
    i=Image.open(f).convert('RGBA')
    if n.startswith('trio'):
        import numpy as np; a=np.asarray(i).astype(float).copy(); H,W=a.shape[:2]; r=lambda n:np.clip(np.minimum(np.arange(n),n-1-np.arange(n))/(n*.05),0,1); a[...,3]*=np.minimum.outer(r(H),r(W)); i=Image.fromarray(a.round().astype('uint8'),'RGBA')  # fade
    b=Image.new('RGBA',i.size,c); b.alpha_composite(i); b.convert('RGB').save(f'img/{n}.jpg',quality=88,subsampling=0,optimize=True)
def tint(f,c,o,h):
    a=Image.open(f).convert('RGBA').split()[3]; a=a.crop(a.getbbox()); i=Image.new('RGBA',a.size,c); i.putalpha(a); i.thumbnail((4000,h)); i.save(o)
tint('lumina-simbolo.png','#FFFDF1','img/simbolo_creme.png',420); tint('lumina-simbolo.png','#F7AB3E','img/simbolo.png',420)
l=Image.open('lumina-logomarca-dagua.png').convert('RGBA'); w=l.crop((0,640,1600,900)); w=w.crop(w.split()[3].getbbox()); w.save('img/nome.png'); a=w.split()[3]; k=Image.new('RGBA',a.size,'#FFFDF1'); k.putalpha(a); k.save('img/nome_creme.png')
