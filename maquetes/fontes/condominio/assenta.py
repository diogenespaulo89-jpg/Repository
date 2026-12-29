"""Leva os conjuntos de varias cores para o centro e para z = 0, sem mudar a posicao de uma cor em relacao a outra."""
import sys,re
W='__PASTA__/'; sys.path[:0]=[W+'cond']
import numpy as np,trimesh
from exporta import N,E,JUNTO
gr={}
for k in N:
    if k in JUNTO: gr.setdefault(re.match(r'\d\d',N[k])[0],[]).append(k)
for g,l in gr.items():
    ms=[trimesh.load(E+'condominio_'+N[k]+'.stl',process=False) for k in l]; lo=np.min([m.bounds[0] for m in ms],0); hi=np.max([m.bounds[1] for m in ms],0); d=-np.array([(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]])
    for k,m in zip(l,ms): m.apply_translation(d); m.export(E+'condominio_'+N[k]+'.stl')
    print(g,l,'deslocado',d.round(2).tolist())
