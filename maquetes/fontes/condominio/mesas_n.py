"""Monta as 17 mesas 3MF (uma por bico e por cor). Uso: mesas_n.py [numeros...]"""
import os,sys,shutil,subprocess,re,json
from concurrent.futures import ThreadPoolExecutor
W='__PASTA__/'; P=W+'cad3/project/'; X=W+'cond/mesas/'; os.makedirs(X,exist_ok=True)
M={
'mesa_01_bico_0.6_madeira_casa_base':['casa_base'],
'mesa_02_bico_0.6_madeira_condominio_base':['cond_base'],
'mesa_03_bico_0.6_madeira_torre_base':['torre_base'],
'mesa_04_bico_0.4_quatro_cores_condominio_terreno':['cond_terreno','cond_terreno_verde','cond_terreno_grafite','cond_terreno_calcada'],
'mesa_05_bico_0.4_branco_casa_superior_e_cobertura':['casa_superior','casa_cobertura'],
'mesa_06_bico_0.4_branco_casa_terreo_e_torre_embasamento':['casa_terreo','torre_embasamento'],
'mesa_07_bico_0.4_branco_torre_corpo':['torre_corpo'],
'mesa_08_bico_0.4_branco_condominio_casas_e_clube':['cond_casa1_terreo','cond_casa5_terreo','cond_casa2_corpo','cond_casa3_terreo','cond_casa4_corpo','cond_salao','cond_guarita','cond_carro_branco*3','cond_guarda_sol*4','cond_trave*2','cond_cancela*2'],
'mesa_09_bico_0.4_cinza_casa_piso':['casa_piso'],
'mesa_10_bico_0.4_cinza_torre_e_condominio':['torre_calcada','torre_tampa_esq','torre_tampa_dir','cond_casa3_superior','cond_salao_laje','cond_carro_cinza*2'],
'mesa_11_bico_0.4_azul_fundos_das_aguas':['casa_piscina','torre_piscina'],
'mesa_12_bico_0.4_tres_cores_condominio_quadra':['cond_quadra','cond_quadra_piso','cond_quadra_linhas'],
'mesa_13_bico_0.4_madeira_detalhes_dos_tres_modelos':['casa_painel','casa_pergolado','casa_porta','torre_filete','cond_pergolado','cond_portao*3','cond_colunata','cond_marquise','cond_escorregador','cond_balanco'],
'mesa_14_bico_0.4_madeira_e_branco_condominio_casas_1_e_5':['cond_casa1_superior','cond_casa1_cobertura','cond_casa5_superior','cond_casa5_cobertura'],
'mesa_15_bico_0.4_grafite_condominio_telhado_e_miolos':['cond_casa2_telhado','cond_miolo_moderna*2','cond_miolo_em_l','cond_solar','cond_carro_grafite*2'],
'mesa_16_bico_0.4_terracota_condominio_telhado_casa_4':['cond_casa4_telhado'],
'mesa_17_bico_0.2_branco_e_marrom_placas':[f'{m}_{s}' for m in('casa','torre','cond') for s in('placa','letras','marca')],
}
PAI={**{f'cond_terreno_{c}':'cond_terreno' for c in('verde','grafite','calcada')},'cond_quadra_piso':'cond_quadra','cond_quadra_linhas':'cond_quadra','cond_casa1_cobertura':'cond_casa1_superior','cond_casa5_cobertura':'cond_casa5_superior',**{f'{m}_{s}':f'{m}_placa' for m in('casa','torre','cond') for s in('letras','marca')}}
def um(n):
    d=f'{X}{n}/project/'; shutil.rmtree(X+n,ignore_errors=True); os.makedirs(d); a='partdown 3\nassembly "Mesa" {\n'; b=''; i=0
    for q in M[n]:
        k,_,c=q.partition('*'); c=int(c or 1); shutil.copy(P+k+'.part.txt',d)
        a+=f'  use {k} = part("{k}.part"'+(f', copies: {c}' if c>1 else '')+')\n'
        if k in PAI: b+=f'  joint {k}_on = fixed({PAI[k]}.o, {k}.o, same_way: true)\n'; continue
        for j in range(c): b+=f'  frame at_{i} = place(origin: [{i*400} mm, 0 mm, 0 mm], z: [0, 0, 1], x: [1, 0, 0])\n  joint on_{i} = fixed(at_{i}, {k}'+(f'[{j}]' if c>1 else '')+'.o, same_way: true)\n'; i+=1
    if 'placas' in n: shutil.copy(P+'lumina_lab.svg.txt',d)
    open(d+'main.asm.txt','w').write(a+b+'}\n')
    for f in('printer.txt','manifest.txt'): shutil.copy(P+f,d)
    json.dump({"v":1,"title":"Mesa","units":"metric"},open(d+'design.json','w')); o=f'{X}{n}.3mf'
    for f in os.listdir(X):
        if f.startswith(n) and f.endswith('.3mf'): os.remove(X+f)
    r=subprocess.run([W+'cad3/cad.sh','buildIt.export',d,json.dumps({'file':o})],capture_output=True,text=True,timeout=170); s=r.stdout+r.stderr
    return n,[f for f in sorted(os.listdir(X)) if f.startswith(n) and f.endswith('.3mf')],[l[:230] for l in s.splitlines() if re.match('ERROR|WROTE',l)]
if __name__=='__main__':
    ns=[n for n in M if not sys.argv[1:] or n[5:7] in sys.argv[1:]]
    with ThreadPoolExecutor(4) as x:
        for n,f,m in x.map(um,ns): print(n,len(f),f if len(f)!=1 else '',m)
