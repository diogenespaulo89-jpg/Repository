"""Fatia os STL entregues e confere cada um: malha fechada, medidas, mesa, avisos."""
import sys,json,glob,os,shutil,re
import trimesh,numpy as np
import fatia as F
from concurrent.futures import ThreadPoolExecutor
w='__PASTA__/'; O=F.carrega(w+'render/final_src/built.json',w+'render/final_src/project'); ENT=w+'entrega'
ORD={'casa':['casa_base','casa_piso','casa_piscina','casa_terreo','casa_porta','casa_superior','casa_painel','casa_pergolado','casa_cobertura','casa_placa'],'torre':['torre_base','torre_calcada','torre_embasamento','torre_piscina','torre_corpo','torre_filete','torre_tampa_esq','torre_tampa_dir','torre_placa'],'loteamento':json.load(open(w+'pdf/ordem_morro.json'))}
jobs=[]; bad=0
for p,l in ORD.items():
    for i,k in enumerate(l):
        fs=sorted(glob.glob(f'{ENT}/{p}/impressao_stl/{p}_{i+1:02d}*.stl')); ms=[trimesh.load(f) for f in fs]
        for f,m in zip(fs,ms):
            m.merge_vertices(); ok=m.is_watertight and m.is_winding_consistent and m.volume>0 and max(m.extents[:2])<=250 and m.extents[2]<=250; bad+=not ok
            if not ok: print('PROBLEMA',f,m.is_watertight,m.extents)
        a=sorted(ms[0].extents.round(1)); b=sorted(O[k]['dim'].tolist())
        if any(abs(x-y)>.15 for x,y in zip(a,b)): print('MEDIDA DIFERENTE',k,a,b); bad+=1
        if abs(ms[0].bounds[0][2])>.01: print('FORA DA MESA',k,ms[0].bounds[0]); bad+=1
        M=trimesh.util.concatenate(ms) if len(ms)>1 else ms[0]; M.apply_translation([-(M.bounds[0][0]+M.bounds[1][0])/2,-(M.bounds[0][1]+M.bounds[1][1])/2,-M.bounds[0][2]]); M.export(f'{F.D}/{k}.stl'); jobs.append(k)
print('arquivos',sum(len(glob.glob(f'{ENT}/{p}/impressao_stl/*.stl')) for p in ORD),'com problema',bad)
with ThreadPoolExecutor(2) as x: R=dict(x.map(lambda k:F.fatia(k,O[k]),jobs))
json.dump(R,open('final.json','w'),ensure_ascii=False,indent=1)
for k,v in R.items(): print(k.ljust(18),v['tempo'].ljust(12),v['g'],'g',' | '.join(v['aviso'][2:]))
print('total g',round(sum(v['g'] for v in R.values())))
