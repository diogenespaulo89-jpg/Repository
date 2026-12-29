"""Fatia cada peca do condominio na posicao de impressao: tempo, peso, pontes e malha fechada."""
import sys,os,json,re
sys.path.insert(0,'__PASTA__/fatia'); sys.path.insert(0,'__PASTA__/render')
import numpy as np,trimesh,fatia as F
from pecas import carrega
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__)); F.D=D+'/fat'; os.makedirs(F.D,exist_ok=True)
LADO=dict(cond_casa1_terreo='top',cond_casa3_terreo='top',cond_casa5_terreo='top',cond_marquise='top',cond_miolo_moderna='top',cond_miolo_em_l='top',cond_pergolado='top',cond_guarda_sol='top',cond_casa2_telhado='front',cond_trave='back',cond_portao='back',cond_colunata='back',cond_cancela='back',cond_balanco='right',cond_salao_laje='top',cond_solar='top')
JUNTAS=dict(cond_terreno=['cond_terreno','cond_terreno_verde','cond_terreno_grafite','cond_terreno_calcada'],cond_casa1_superior=['cond_casa1_superior','cond_casa1_cobertura'],cond_casa5_superior=['cond_casa5_superior','cond_casa5_cobertura'],cond_quadra=['cond_quadra','cond_quadra_piso','cond_quadra_linhas'])
def vira(P,l):
    x,y,z=P.T
    return {'bottom':P,'top':np.stack([x,-y,-z],1),'front':np.stack([x,-z,y],1),'back':np.stack([x,z,-y],1),'right':np.stack([z,y,-x],1),'left':np.stack([-z,y,x],1)}[l]
if __name__=='__main__':
    O=carrega(D+'/so_built.json',D+'/so'); tirar={q for l in JUNTAS.values() for q in l[1:]}; ks=sys.argv[1:] or [k for k,e in O.items() if e['camada'] and k.startswith('cond_') and not re.search('letras|marca$',k) and k not in tirar]
    for k in ks:
        ms=[]
        for q in JUNTAS.get(k,[k]):
            m=trimesh.Trimesh(vira(O[q]['P'],LADO.get(k,'bottom')),O[q]['F']); m.merge_vertices(); 
            if not(m.is_watertight and m.is_winding_consistent and m.volume>0): print('MALHA COM PROBLEMA',q,m.is_watertight,m.volume)
            ms.append(m)
        M=trimesh.util.concatenate(ms) if len(ms)>1 else ms[0]; b=M.bounds; M.apply_translation([-(b[0][0]+b[1][0])/2,-(b[0][1]+b[1][1])/2,-b[0][2]]); M.export(f'{F.D}/{k}.stl')
    with ThreadPoolExecutor(3) as x: R=dict(x.map(lambda k:F.fatia(k,O[k]),ks))
    a=json.load(open(D+'/fatias.json')) if os.path.exists(D+'/fatias.json') else {}; a.update(R); json.dump(a,open(D+'/fatias.json','w'),ensure_ascii=False,indent=1)
    for k,v in R.items(): print(k.ljust(24),O[k]['n'],v['tempo'].ljust(11),str(v['g']).ljust(6),'g',' | '.join(v['aviso'][2:])[:160],' pontes',[q[:3] for q in v['ponte'][:2]])
    print('total g',round(sum(v['g']*O[k]['n'] for k,v in a.items() if k in O)))
