"""Folga lateral entre pecas que encaixam, medida em cortes horizontais do projeto montado."""
import json,base64,numpy as np,trimesh,itertools
from vaos import secoes
d=json.load(open('../render/final_src/built.json')); S=d['shapes']; M={}
for b in d['bodies']:
    P=np.frombuffer(base64.b64decode(S[b['shape']]['positions']),'<f4').reshape(-1,3).astype(float); F=np.frombuffer(base64.b64decode(S[b['shape']]['indices']),'<u4').reshape(-1,3).astype(int); T=np.array(b['matrix']).reshape(4,4); m=trimesh.Trimesh(P@T[:3,:3]+T[3,:3],F,process=False); m.merge_vertices(); M[b['id'].split('#')[1]]=m
def folga(a,b,n=7):
    A,B=M[a],M[b]; z0=max(A.bounds[0][2],B.bounds[0][2]); z1=min(A.bounds[1][2],B.bounds[1][2])
    if z1-z0<.05: return None
    zs=np.linspace(z0+.03,z1-.03,n); r=[]
    for z,sa,sb in zip(zs,secoes(A,zs),secoes(B,zs)):
        if sa.is_empty or sb.is_empty: continue
        r.append((round(sa.distance(sb),2),round(float(z-z0),1),round(sa.intersection(sb).area,3)))
    return (min(r)[0],'altura do encaixe',round(z1-z0,1),'sobreposicao',max(q[2] for q in r)) if r else None
P=[('casa_base','casa_piso'),('casa_base','casa_terreo'),('casa_piso','casa_piscina'),('casa_base','casa_placa'),('casa_terreo','casa_porta'),('casa_terreo','casa_superior'),('casa_superior','casa_cobertura'),('casa_superior','casa_pergolado'),('casa_superior','casa_guarda_lateral'),('casa_superior','casa_vidro_b[1]'),('casa_terreo','casa_vidro_a[0]'),('casa_piso','casa_agua'),('torre_base','torre_calcada'),('torre_base','torre_embasamento'),('torre_embasamento','torre_corpo'),('torre_corpo','torre_filete'),('torre_embasamento','torre_piscina'),('torre_embasamento','torre_vitrine'),('torre_corpo','torre_vidro_frente_esq'),('torre_corpo','torre_vidro_12[0]'),('torre_corpo','torre_vidro_11[0]'),('torre_corpo','torre_tampa_esq'),('torre_corpo','torre_tampa_dir'),('morro_base','morro_terreno'),('morro_terreno','morro_avenida'),('morro_terreno','morro_rua_1'),('morro_terreno','morro_rua_3'),('morro_terreno','morro_quadra_1'),('morro_terreno','morro_quadra_2'),('morro_terreno','morro_quadra_3'),('morro_terreno','morro_lago'),('morro_rua_1','morro_avenida'),('morro_rua_1','morro_quadra_1')]
for a,b in P: print(f'{a} x {b}'.ljust(44),folga(a,b))
