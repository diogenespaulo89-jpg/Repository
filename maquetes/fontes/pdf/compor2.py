"""Poe os renders sobre o cinza do estudio. uso: compor2.py pasta [pasta reserva]"""
import sys,os,numpy as np; from PIL import Image
S='#eef0f2'; P=sys.argv[1:]
for n in 'capa porque trio_casa trio_torre trio_cond casa casa_aberta torre torre_perto cond cond_perto cond_port cond_casas d_madeira d_vidro d_verde d_placa contato'.split():
    f=next((f'{p}/{n}.png' for p in P if os.path.exists(f'{p}/{n}.png')),None)
    if not f: print('FALTA',n); continue
    i=Image.open(f).convert('RGBA')
    if n.startswith('trio'):
        a=np.asarray(i).astype(float).copy(); H,W=a.shape[:2]; r=lambda n:np.clip(np.minimum(np.arange(n),n-1-np.arange(n))/(n*.05),0,1); a[...,3]*=np.minimum.outer(r(H),r(W)); i=Image.fromarray(a.round().astype('uint8'),'RGBA')
    t=(i.width,round(i.width/1.1)) if n.startswith('trio') else i.size   # mais respiro nas fotos da pagina 3
    b=Image.new('RGBA',t,S); b.alpha_composite(i,(0,(t[1]-i.height)//2)); b.convert('RGB').save(f'img2/{n}.jpg',quality=90,subsampling=0,optimize=True)
    if '/fin' not in f: print('previa',n)
