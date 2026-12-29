"""Para cada vista explodida, acha um ponto bem no meio da parte visivel de cada peca (z-buffer proprio) e grava em NOME.ver.json"""
import json,sys,base64,math,numpy as np
from scipy.ndimage import distance_transform_edt as DT
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/n"); from passos_n import P as PA
built,pasta=sys.argv[1:3]; d=json.load(open(built)); S={}
for k,s in d['shapes'].items(): S[k]=(np.frombuffer(base64.b64decode(s['positions']),'<f4').reshape(-1,3).astype(float),np.frombuffer(base64.b64decode(s['indices']),'<u4').reshape(-1,3).astype(int))
for n in sys.argv[3:]:
    m,res,k=PA[n]; A=json.load(open(f'{pasta}/{n}.pts.json')); ang=k.get('angle',[-32,30]); az,el=map(math.radians,ang); dv=np.array([math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])
    B=[]
    for b in d['bodies']:
        if b['id'] not in A: continue
        V,F=S[b['shape']]; M=np.array(b['matrix'],float).reshape(4,4)
        if abs(M[3,:3]).sum()>1e-9 or abs(M[:3,3]).sum()<1e-12: M=M.T
        off=np.zeros(3)
        for pat,v in k.get('explode',[]):
            if pat.lower() in b['id'].lower(): off+=v
        B.append((b['id'],V@M[:3,:3].T+M[:3,3]+off,F))
    C=np.array([np.r_[(p.min(0)+p.max(0))/2,1] for _,p,_ in B]); U=np.array([A[i]['center'] for i,_,_ in B]); X,e,rk,_=np.linalg.lstsq(C,U,rcond=None); err=np.abs(C@X-U).max()
    W,H=res[0]//2,res[1]//2; Z=np.full((H,W),-1e9); ID=np.full((H,W),-1)
    for j,(i,p,F) in enumerate(B):
        uv=np.c_[p,np.ones(len(p))]@X*[W,H]; z=p@dv
        for a,b_,c in F:
            q=uv[[a,b_,c]]; x0,y0=np.maximum(np.ceil(q.min(0)-.5).astype(int),0); x1,y1=np.minimum(np.floor(q.max(0)-.5).astype(int),[W-1,H-1])
            if x1<x0 or y1<y0: continue
            D=(q[1,0]-q[0,0])*(q[2,1]-q[0,1])-(q[2,0]-q[0,0])*(q[1,1]-q[0,1])
            if abs(D)<1e-9: continue
            gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5)
            l1=((gx-q[0,0])*(q[2,1]-q[0,1])-(q[2,0]-q[0,0])*(gy-q[0,1]))/D; l2=((q[1,0]-q[0,0])*(gy-q[0,1])-(gx-q[0,0])*(q[1,1]-q[0,1]))/D
            ok=(l1>=-1e-6)&(l2>=-1e-6)&(l1+l2<=1+1e-6)
            if not ok.any(): continue
            zz=z[a]+l1*(z[b_]-z[a])+l2*(z[c]-z[a]); s=ID[y0:y1+1,x0:x1+1]; t=Z[y0:y1+1,x0:x1+1]; g=ok&(zz>t); t[g]=zz[g]; s[g]=j
    R={}
    for j,(i,_,_) in enumerate(B):
        mk=np.pad(ID==j,1); t=DT(mk)[1:-1,1:-1]
        if t.max()<=0: R[i]=dict(ver=None,px=0); continue
        y,x=np.unravel_index(t.argmax(),t.shape); R[i]=dict(ver=[round((x+.5)/W,5),round((y+.5)/H,5)],px=int(mk.sum()),raio=round(float(t.max()),1))
    json.dump(R,open(f'{pasta}/{n}.ver.json','w')); print(n,'erro da projecao',round(err,5),'pecas',len(B),'invisiveis',[i.split('#')[1] for i,r in R.items() if not r['px']],'finas',[(i.split('#')[1],r['raio']) for i,r in R.items() if r['px'] and r['raio']<2.5 and 'mata' not in i])
