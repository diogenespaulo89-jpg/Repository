"""Abre cada mesa 3MF, confere posicao e colisao das pecas e fatia a mesa inteira."""
import glob,os,re,json,subprocess,zipfile,sys,time
import numpy as np
from xml.etree import ElementTree as ET
from shapely.geometry import MultiPoint,box
sys.path.insert(0,'__PASTA__/fatia'); sys.path.insert(0,'__PASTA__/render'); import fatia as F
from concurrent.futures import ThreadPoolExecutor
ENT='__PASTA__/cond/mesas'; F.D='__PASTA__/cond/fatm'; os.makedirs(F.D,exist_ok=True); ns={'m':'http://schemas.microsoft.com/3dmanufacturing/core/2015/02'}
def layout(f):
    r=ET.fromstring(zipfile.ZipFile(f).read('3D/3dmodel.model')); ob={o.get('id'):o for o in r.findall('.//m:object',ns)}
    def T(s): 
        a=np.array([float(x) for x in s.split()]).reshape(4,3) if s else np.vstack([np.eye(3),np.zeros(3)]); return a
    def pts(i,t):
        o=ob[i]; v=o.findall('.//m:vertex',ns)
        if v: P=np.array([[float(q.get(c)) for c in 'xyz'] for q in v]); return P@t[:3]+t[3]
        return np.vstack([pts(c.get('objectid'),T(c.get('transform')))@t[:3]+t[3] for c in o.findall('.//m:component',ns)])
    return [(ob[i.get('objectid')].get('name'),pts(i.get('objectid'),T(i.get('transform')))) for i in r.findall('.//m:item',ns)]
def um(f):
    b=os.path.basename(f)[:-4]; L=layout(f); bad=[]; H=[(n,MultiPoint(P[:,:2]).convex_hull) for n,P in L]
    for n,P in L:
        if P[:,0].min()<0 or P[:,1].min()<0 or P[:,0].max()>256 or P[:,1].max()>256: bad.append(('fora da mesa',n,P.min(0).round(1).tolist(),P.max(0).round(1).tolist()))
        if abs(P[:,2].min())>.01: bad.append(('nao encosta',n,round(float(P[:,2].min()),2)))
    g=min([H[i][1].distance(H[j][1]) for i in range(len(H)) for j in range(i)] or [99])
    bi=re.search(r'bico_([\d.]+)',b)[1]; cam={'0.6':'0.25','0.4':'0.2','0.2':'0.1'}[bi]; c={**F.BASE,**F.NOZ[cam]}
    K=4 if 'quatro' in b else 3 if 'tres_cores' in b else 2 if 'marrom' in b or 'madeira_e_branco' in b else 1
    if K>1: c['nozzle_diameter']=','.join([bi]*K); c['wipe_tower']=0; c['single_extruder_multi_material']=1
    ini=f'{F.D}/{b}.ini'; open(ini,'w').write('\n'.join(f'{a} = {v}' for a,v in c.items())); o=f'{F.D}/{b}.gcode'; t=time.time()
    r=subprocess.run(['nice','-n','5','prusa-slicer','--export-gcode','--dont-arrange','--threads','2','--load',ini,'-o',o,f],capture_output=True,text=True); G=open(o).read() if os.path.exists(o) else ''
    q=lambda x:(re.search(x,G) or [0,''])[1]; res=dict(tempo=q(r'estimated printing time \(normal mode\) = (.*)'),g=q(r'total filament used \[g\] = ([\d.]+)'),lh=q(r'; layer_height = (.*)'),per=q(r'; perimeters = (.*)'),inf=q(r'; fill_density = (.*)'),n=len(L),folga=round(g,1),erro=bad)
    if not G: res['saida']=(r.stdout+r.stderr)[-300:]
    os.path.exists(o) and os.remove(o); return b,res
if __name__=='__main__':
    fs=[f for f in sorted(glob.glob(ENT+'/*.3mf')) if not sys.argv[1:] or os.path.basename(f)[5:7] in sys.argv[1:]]
    with ThreadPoolExecutor(3) as x: R=dict(x.map(um,fs))
    a=json.load(open('mesas.json')) if os.path.exists('mesas.json') else {}; a.update(R); json.dump({k:a[k] for k in sorted(a)},open('mesas.json','w'),ensure_ascii=False,indent=1)
    for k,v in R.items(): print(k[:58].ljust(58),v)
