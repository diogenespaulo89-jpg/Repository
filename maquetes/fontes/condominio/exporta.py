"""Exporta STL (na posicao de impressao) e DXF do condominio."""
import subprocess,os,json,re
from concurrent.futures import ThreadPoolExecutor
W='__PASTA__/'; E=W+'entrega/condominio/impressao_stl/'; os.makedirs(E,exist_ok=True)
N=dict(base='01_base',terreno='02a_terreno_azul',terreno_verde='02b_terreno_verde',terreno_grafite='02c_terreno_grafite',terreno_calcada='02d_terreno_cinza',quadra='03a_quadra_azul',quadra_piso='03b_quadra_terracota',quadra_linhas='03c_quadra_linhas_branco',trave='04_trave_2x',
 casa1_terreo='05_casa_1_terreo',casa5_terreo='06_casa_5_terreo',miolo_moderna='07_miolo_casas_1_e_5_2x',casa1_superior='08a_casa_1_superior_madeira',casa1_cobertura='08b_casa_1_cobertura_branco',casa5_superior='09a_casa_5_superior_madeira',casa5_cobertura='09b_casa_5_cobertura_branco',
 casa2_corpo='10_casa_2_paredes',casa2_telhado='11_casa_2_telhado',casa3_terreo='12_casa_3_terreo',miolo_em_l='13_miolo_casa_3',casa3_superior='14_casa_3_volume_superior',pergolado='15_casa_3_pergolado',casa4_corpo='16_casa_4_paredes',casa4_telhado='17_casa_4_telhado',portao='18_portao_de_garagem_3x',
 salao='19_salao',colunata='20_salao_montantes',salao_laje='21_salao_laje',solar='22_salao_placas_solares',guarita='23_guarita',marquise='24_portaria_marquise',cancela='25_cancela_2x',escorregador='26_escorregador',balanco='27_balanco',guarda_sol='28_guarda_sol_4x',carro_branco='29_carro_7x',
 placa='30a_placa_branco',letras='30b_placa_letras_marrom',marca='30c_placa_marca_marrom')
JUNTO={'terreno','terreno_verde','terreno_grafite','terreno_calcada','quadra','quadra_piso','quadra_linhas','casa1_superior','casa1_cobertura','casa5_superior','casa5_cobertura','placa','letras','marca'}
def um(k):
    o=E+'condominio_'+N[k]+'.stl'; j={'file':o,'body':'cond_'+k+('[0]' if re.search(r'_\dx$',N[k]) else '')}
    r=subprocess.run([W+'cad3/cad.sh','model.export' if k in JUNTO else 'buildIt.export',W+'cond/so',json.dumps(j)],capture_output=True,text=True,timeout=120); s=r.stdout+r.stderr
    return k,os.path.exists(o),' | '.join(l[:200] for l in s.splitlines() if l.startswith('ERROR'))
if __name__=='__main__':
    with ThreadPoolExecutor(4) as x: R=list(x.map(um,N))
    print(sum(r[1] for r in R),'de',len(N)); [print(r) for r in R if not r[1] or r[2]]
