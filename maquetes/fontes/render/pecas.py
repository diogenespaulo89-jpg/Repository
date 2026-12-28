"""Le os modelos exportados e devolve a lista de pecas, medidas e contornos do acrilico."""
import json,base64,re,glob,os,sys
import numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union
def carrega(built,proj):
    d=json.load(open(built)); S={}
    for k,s in d['shapes'].items():
        S[k]=(np.frombuffer(base64.b64decode(s['positions']),'<f4').reshape(-1,3).astype(float),np.frombuffer(base64.b64decode(s['indices']),'<u4').reshape(-1,3).astype(int))
    out={}
    for b in d['bodies']:
        f=b['file'].replace('.part',''); e=out.setdefault(f,dict(n=0)); e['n']+=1
        if e['n']>1: continue
        P,F=S[b['shape']]; t=open(f'{proj}/{f}.part.txt').read(); e.update(P=P,F=F,cor=b['color'],mat=b['material'],g=b.get('grams') or 0,dim=(P.max(0)-P.min(0)).round(1),nome=re.search(r'part "([^"]+)"',t).group(1),pr=b.get('print') or {})
        m=re.search(r'made by print\(([^)]*)\)',t); e['camada']=(re.search(r'layer: ([\d.]+)',m.group(1)) or [0,'0.2'])[1] if m else None; e['sup']=bool(m and re.search('supports: true',m.group(1)))
        q=re.search(r'designation "([^"]*)"',t); e['des']=q.group(1) if q else ''
    return out
def contorno(e):
    P,F=e['P'],e['F']; ax=int(np.argmin(P.max(0)-P.min(0))); uv=[a for a in range(3) if a!=ax]
    pol=unary_union([Polygon(P[t][:,uv]).buffer(.004) for t in F if abs(np.cross(P[t[1]]-P[t[0]],P[t[2]]-P[t[0]])[ax])>1e-6 and np.ptp(P[t][:,ax])<1e-4]); x0,y0,x1,y1=pol.bounds
    from shapely.affinity import translate
    return translate(pol.simplify(.02),-x0,-y0),round(x1-x0,1),round(y1-y0,1),round(float(np.ptp(P[:,ax])),2)
if __name__=='__main__':
    o=carrega(*sys.argv[1:3])
    for k,e in o.items():
        if e['mat']=='Acrylic': _,w,h,t=contorno(e); print(k,e['n'],e['nome'],w,h,t)
        else: print(k,e['n'],e['nome'],e['dim'].tolist(),e['pr'],e['camada'],e['sup'],e['des'],round(e['g'],1))
