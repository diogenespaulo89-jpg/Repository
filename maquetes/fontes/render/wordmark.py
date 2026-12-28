import numpy as np
from PIL import Image
from skimage import measure
from scipy import ndimage as nd
from shapely.geometry import Polygon
from shapely.ops import unary_union
W=36.0
a=np.array(Image.open('../site/lumina-logomarca-dagua.png').convert('RGBA'))[...,3].astype(float)/255
rows=np.where(a.max(1)>.5)[0]; print('linhas',rows.min(),rows.max())
gap=[r for r in range(rows.min(),rows.max()) if a[r].max()<.5]; print('vao',gap[:1],gap[-1:])
top=gap[-1]+1; t=a[top:rows.max()+2]; cols=np.where(t.max(0)>.5)[0]; t=t[:,cols.min():cols.max()+1]; t=np.pad(t,3)
k=W/(cols.max()-cols.min()+1); print('px',t.shape,'mm/px',round(k,4),'altura mm',round((t.shape[0]-6)*k,2))
polys=[]
for c in measure.find_contours(t,.5):
    p=Polygon([(x*k,(t.shape[0]-y)*k) for y,x in c]).buffer(0)
    if p.area>.01: polys.append((p,c))
polys.sort(key=lambda q:-q[0].area); out=None
for p,_ in polys: out=p if out is None else out.symmetric_difference(p)
out=out.buffer(.1).simplify(.012)
# espessura minima dos tracos, pela erosao
D=nd.distance_transform_edt(t>.5)*k*2; from skimage.morphology import skeletonize
sk=skeletonize(t>.5); v=D[sk]; print('traco mm: p2 %.2f p10 %.2f p50 %.2f'%tuple(np.percentile(v,[2,10,50])))
g=out.geoms if hasattr(out,'geoms') else [out]; H=(t.shape[0])*k; d=''
for p in g:
    for r in [p.exterior,*p.interiors]: d+='M'+'L'.join(f'{x:.3f},{H-y:.3f}' for x,y in r.coords[:-1])+'Z'
Wt=t.shape[1]*k
open('lumina_lab.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wt:.3f}mm" height="{H:.3f}mm" viewBox="0 0 {Wt:.3f} {H:.3f}"><path fill="#6b4a34" fill-rule="evenodd" d="{d}"/></svg>'); print('pecas',len(g),'pontos',d.count(','),'bytes',len(d))
# confere tracos e vazios depois do reforco
from PIL import ImageDraw
z=60; im=Image.new('L',(int((Wt+1)*z),int((H+1)*z)),0); dr=ImageDraw.Draw(im)
for p in g:
    dr.polygon([((x+.5)*z,(H-y+.5)*z) for x,y in p.exterior.coords],fill=255)
    for r in p.interiors: dr.polygon([((x+.5)*z,(H-y+.5)*z) for x,y in r.coords],fill=0)
b=np.array(im)>127; D=nd.distance_transform_edt(b)/z*2; v=D[skeletonize(b)]; print('traco final mm: p2 %.2f p10 %.2f'%tuple(np.percentile(v,[2,10])))
D2=nd.distance_transform_edt(~b)/z*2; s2=skeletonize(~b); v2=D2[s2]; print('vazio final mm: p2 %.2f p10 %.2f'%tuple(np.percentile(v2,[2,10])))
Image.fromarray(np.where(b,60,245).astype('uint8')).resize((im.width//2,im.height//2)).save('wordmark.png'); print('largura',round(Wt,2),'altura',round(H,2))
