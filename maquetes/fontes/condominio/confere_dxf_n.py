import sys,glob,os,re; sys.path.insert(0,'__PASTA__/render')
import ezdxf; from ezdxf import path as P; from pecas import carrega,contorno
w='__PASTA__/'; O=carrega(w+'render/final_src/built.json',w+'render/final_src/project'); O.update({k:v for k,v in carrega(w+'cond/so_built.json',w+'cond/so').items() if k.startswith('cond_')})
REG=[('condominio_vidro_salao','cond_vidro_salao'),('condominio_agua_piscina_clube','cond_agua_clube'),('condominio_agua_piscina_infantil','cond_agua_infantil'),('condominio_agua_piscinas_das_casas','cond_agua_casa'),('casa_vidro_A','casa_vidro_a'),('casa_vidro_B','casa_vidro_b'),('casa_vidro_C','casa_vidro_c'),('casa_vidro_D','casa_vidro_d'),('casa_guarda_corpo_lateral','casa_guarda_lateral'),('casa_guarda_corpo_ponta','casa_guarda_ponta'),('casa_agua','casa_agua'),('torre_vidro_varandas_esquerda','torre_vidro_frente_esq'),('torre_vidro_varandas_direita','torre_vidro_frente_dir'),('torre_vidro_janelas_12','torre_vidro_12'),('torre_vidro_janelas_11','torre_vidro_11'),('torre_vitrine','torre_vitrine'),('torre_agua','torre_agua'),('loteamento_agua','morro_agua')]
t=0
for f in sorted(glob.glob(w+'entrega2/*/acrilico_dxf/*.dxf')):
    d=ezdxf.readfile(f); b=os.path.basename(f); k=next(v for p,v in REG if b.startswith(p)); xs=[];ys=[]; tp={}; ly=set()
    for e in d.modelspace():
        tp[e.dxftype()]=tp.get(e.dxftype(),0)+1; ly.add(e.dxf.layer)
        try:
            for v in P.make_path(e).flattening(.01): xs.append(v.x); ys.append(v.y)
        except TypeError: pass
    W,H=max(xs)-min(xs),max(ys)-min(ys); _,pw,ph,pt=contorno(O[k]); q=int(re.search(r'_(\d+)un_',b)[1]); t+=q
    ok=abs(sorted((W,H))[0]-min(pw,ph))<.06 and abs(sorted((W,H))[1]-max(pw,ph))<.06 and q==O[k]['n']
    print('ok ' if ok else 'ERRO',b.ljust(66),f'{W:.2f}x{H:.2f}',f'projeto {pw}x{ph}x{pt}','un',d.header.get('$INSUNITS'),tp,ly)
print('pecas',t)
