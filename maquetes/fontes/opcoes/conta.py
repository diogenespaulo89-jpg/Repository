import json,base64,numpy as np
from collections import Counter,defaultdict
import scipy.sparse as sp
from scipy.sparse.csgraph import connected_components as cc
d=json.load(open('__PASTA__/opcoes/built.json'))
C=defaultdict(Counter); H={}; L={}
for b in d['bodies']:
    s=b['id'].split('#')[-1].split('.')[0]; f=b['file'].replace('.part','')
    S=d['shapes'][b['shape']]; P=np.frombuffer(base64.b64decode(S['positions']),'<f4').reshape(-1,3); F=np.frombuffer(base64.b64decode(S['indices']),'<u4').reshape(-1,3).astype(int)
    M=np.array(b['matrix'],float).reshape(4,4).T; Q=P@M[:3,:3].T+M[:3,3]
    lo,hi=L.get(s,(np.full(3,1e9),np.full(3,-1e9))); L[s]=(np.minimum(lo,Q.min(0)),np.maximum(hi,Q.max(0)))
    if f in('arvore','arbusto','pessoa','carro','carro_claro','carro_terracota'): C[s][f if 'carro' not in f else 'carro']+=1
    if 'cryl' in (b.get('material') or ''):
        q=np.round(P,3); u,i=np.unique(q,axis=0,return_inverse=True); i=i.ravel(); E=i[F]; g=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,2]])),shape=(len(u),)*2); n,_=cc(g,directed=False); C[s]['acrilico']+=n
    if 'rass' in (b.get('material') or ''): C[s]['grama']+=1
for k in C: print(k,dict(C[k]),'tamanho',(L[k][1]-L[k][0]).round(1))
