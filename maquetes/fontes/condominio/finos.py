"""Nos STL finais (ja na posicao de impressao), procura em cada camada trechos mais finos que uma linha do bico."""
import sys,glob,os,numpy as np,trimesh
from shapely.ops import unary_union
from shapely.geometry import Polygon
from concurrent.futures import ProcessPoolExecutor
E='__PASTA__/entrega2/condominio/impressao_stl/'
def um(f):
    b=os.path.basename(f); lw=.21 if '_30' in b else .40; lh=.1 if '_30' in b else .2; m=trimesh.load(f); z0,z1=m.bounds[:,2]; zs=np.arange(z0+lh/2,z1,lh); tot=per=0; pior=(0,None,None)
    if len(zs)>70: zs=zs[::2]
    for s,z in zip(m.section_multiplane([0,0,0],[0,0,1],zs),zs):
        if s is None: continue
        T=s.to_2D()[1] if hasattr(s,'to_2D') else s.metadata.get('to_3D'); pol=unary_union([p for p in s.polygons_full if p.area>0]); 
        if pol.is_empty: continue
        r=lw/2-.012; ab=pol.buffer(-r).buffer(r*1.02); d=pol.difference(ab.buffer(.02)); g=[q for q in(d.geoms if hasattr(d,'geoms') else [d]) if q.area>.12]
        tot+=pol.area; per+=sum(q.area for q in g)
        for q in g:
            if q.area>pior[0]: c=q.centroid; pior=(q.area,round(float(z),2),[round(v,1) for v in q.bounds])
    return b,len(zs),100*per/max(tot,1e-9),pior
if __name__=='__main__':
    fs=sorted(glob.glob(E+'*.stl'))
    with ProcessPoolExecutor(3) as x:
        for b,n,p,q in x.map(um,fs): print(b[11:].ljust(38),'camadas',str(n).rjust(3),'fino %.2f%%'%p,'' if not q[1] else f'maior trecho {q[0]:.2f} mm2 em z {q[1]} {q[2]}')
