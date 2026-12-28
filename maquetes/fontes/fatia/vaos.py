"""Acha trechos sem apoio por camada na posicao de impressao. Uso: vaos.py arquivo.stl camada [angulo]"""
import sys,numpy as np,trimesh,math
from shapely.ops import unary_union
from shapely.geometry import Polygon
def secoes(m,zs):
    out=[]
    for s in m.section_multiplane([0,0,0],[0,0,1],zs): out.append(unary_union([p.buffer(0) for p in s.polygons_full]) if s is not None and len(s.polygons_full) else Polygon())
    return out
def acha(f,h,ang=45):
    m=trimesh.load(f); m.merge_vertices(); H=m.bounds[1][2]; zs=np.arange(h/2,H,h); S=secoes(m,zs); r=[]; pas=h*math.tan(math.radians(ang))+.02
    for i in range(1,len(S)):
        d=S[i].difference(S[i-1].buffer(pas,join_style=2))
        for g in (d.geoms if hasattr(d,'geoms') else [d]):
            if g.is_empty or g.area<.6: continue
            # maior distancia ate o apoio mais proximo = meio vao
            ap=S[i-1]; b=g.minimum_rotated_rectangle; c=np.array(b.exterior.coords); l=sorted([np.hypot(*(c[1]-c[0])),np.hypot(*(c[2]-c[1]))])
            pts=[g.representative_point()]+[g.centroid]; dist=max(p.distance(ap) for p in pts)
            r.append((round(dist,1),round(l[1],1),round(l[0],1),round(zs[i],1),round(g.centroid.x,1),round(g.centroid.y,1),round(g.area,1)))
    return m,sorted(r,reverse=True)
if __name__=='__main__':
    m,r=acha(sys.argv[1],float(sys.argv[2])); print(sys.argv[1].split('/')[-1],'fechada' if m.is_watertight else 'ABERTA',m.bounds.round(1).tolist(),'trechos',len(r)); 
    print('dist_ao_apoio, comprimento, largura, z, x, y, area'); [print(' ',q) for q in r[:int(sys.argv[3]) if len(sys.argv)>3 else 14]]
