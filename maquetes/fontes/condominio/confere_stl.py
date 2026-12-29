"""Confere os STL entregues do condominio: malha fechada, medidas, apoio na mesa, e fatia cada um."""
import sys,json,os,re
W='__PASTA__/'; sys.path[:0]=[W+'cond',W+'fatia',W+'render']
import numpy as np,trimesh,fatia as F
from pecas import carrega
from exporta import N,E,JUNTO
from concurrent.futures import ThreadPoolExecutor
F.D=W+'cond/fats'; os.makedirs(F.D,exist_ok=True); O=carrega(W+'cond/so_built.json',W+'cond/so'); bad=0; gr={}
for k,f in N.items():
    m=trimesh.load(E+'condominio_'+f+'.stl'); m.merge_vertices(); o=O['cond_'+k]; ok=m.is_watertight and m.is_winding_consistent and m.volume>0 and max(m.extents[:2])<=250
    dif=max(abs(a-b) for a,b in zip(sorted(m.extents),sorted(o['P'].max(0)-o['P'].min(0)))); g=re.match(r'\d\d',f)[0]; gr.setdefault(g,[]).append((k,m))
    if not ok or dif>.12: bad+=1; print('PROBLEMA',k,m.is_watertight,m.is_winding_consistent,round(m.volume,1),m.extents.round(2),'dif',round(dif,2))
    vol=abs(m.volume-trimesh.Trimesh(o['P'],o['F']).volume)
    if vol>max(1,.01*m.volume): bad+=1; print('VOLUME',k,vol,m.volume)
jobs=[]
for g,l in gr.items():
    M=trimesh.util.concatenate([m for _,m in l]) if len(l)>1 else l[0][1]
    if abs(M.bounds[0][2])>.011: bad+=1; print('FORA DA MESA',g,M.bounds.round(2).tolist())
    b=M.bounds; M.apply_translation([-(b[0][0]+b[1][0])/2,-(b[0][1]+b[1][1])/2,-b[0][2]]); k='cond_'+l[0][0]; M.export(f'{F.D}/{k}.stl'); jobs.append(k)
print('arquivos',len(N),'grupos',len(gr),'com problema',bad)
with ThreadPoolExecutor(3) as x: R=dict(x.map(lambda k:F.fatia(k,O[k]),jobs))
json.dump(R,open(W+'cond/final_cond.json','w'),ensure_ascii=False,indent=1)
def seg(t): return sum(int(a)*dict(d=86400,h=3600,m=60,s=1)[b] for a,b in re.findall(r'(\d+)([dhms])',t))
n=lambda k:7 if 'carro' in k else O[k]['n']; T=sum(seg(v['tempo'])*n(k) for k,v in R.items()); print('tempo total %dh%02d'%(T//3600,T%3600//60),'peso',round(sum(v['g']*n(k) for k,v in R.items())),'g; sem tempo:',[k for k,v in R.items() if not v['tempo']])
