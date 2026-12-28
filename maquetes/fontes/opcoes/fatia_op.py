"""Estimativa de tempo e filamento dos estudos: fatia cada peca impressa, separando as colunas soltas por cor numa mesa."""
import sys,json,os,re,time
w='__PASTA__/'; sys.path[:0]=[w+'render',w+'fatia']
import numpy as np, fatia as F
from pecas import carrega
from concurrent.futures import ThreadPoolExecutor
D=w+'opcoes/fatia'; os.makedirs(D,exist_ok=True); F.D=D
O=carrega(w+'opcoes/built.json',w+'opcoes3d/project')
ks=[k for k,e in O.items() if e['camada'] and not re.search('_letras|_marca',k) and re.match('apto_|cond_|corte_',k)]
for k in [k for k in ks if len(sys.argv)<2 or k.startswith(sys.argv[1])]:
    for x in('.stl','.gcode'):
        if os.path.exists(f'{D}/{k}{x}'): os.remove(f'{D}/{k}{x}')
def assenta(P,Fc):
    """Cada corpo solto desce ate a mesa: moveis e janelas sao impressos no chao, nao flutuando."""
    import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components as cc
    q=np.round(P,3); u,i=np.unique(q,axis=0,return_inverse=True); i=i.ravel(); E=i[Fc]
    g=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,2]])),shape=(len(u),)*2); n,l=cc(g,directed=False); P=P.copy(); lv=l[i]
    for a in range(n):
        m=lv==a; P[m,2]-=P[m,2].min()
    return P,n
def um(k):
    e=O[k]; e=dict(e); P,n=assenta(e['P'],e['F'])
    if k=='corte_moldura': P=np.stack([P[:,0],P[:,2],P[:,1]],1); P[:,2]-=P[:,2].min(); e['F']=e['F'][:,::-1]
    if k=='corte_piscina': pass
    e['P']=P; r=F.fatia(k,e)[1]; r['corpos']=n; r['n']=O[k]['n']; return k,r
def seg(t): return sum(int(a)*dict(d=86400,h=3600,m=60,s=1)[b] for a,b in re.findall(r'(\d+)([dhms])',t))
t=time.time(); f=[k for k in ks if len(sys.argv)<2 or k.startswith(sys.argv[1])]
with ThreadPoolExecutor(2) as x: R=dict(x.map(um,f))
fo=D+f'/{sys.argv[1] if len(sys.argv)>1 else "tudo"}.json'; json.dump(R,open(fo,'w'),ensure_ascii=False,indent=1)
for pre in('apto_','cond_','corte_'):
    s=g=0
    for k,v in R.items():
        if k.startswith(pre): s+=seg(v['tempo']); g+=v['g']; print(k.ljust(26),v['tempo'].ljust(12),v['g'],'g corpos',v['corpos'],v['cor'],v['camada'],' | '.join(v['aviso'][2:])[:120])
    if s: print(pre,'TOTAL %dh%02d'%(s//3600,s%3600//60),round(g),'g')
print('s',round(time.time()-t))
