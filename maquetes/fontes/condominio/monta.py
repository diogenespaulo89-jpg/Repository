"""Troca o loteamento pelo condomínio na montagem geral."""
from dados import *
import re
ORIG='__PASTA__/cad-ee48/project/main.asm.txt'
a=open(ORIG).read(); S='same_way: true'
pc=['casa1_terreo','miolo_moderna*2','casa1_superior','casa1_cobertura','casa2_corpo','casa2_telhado','casa3_terreo','miolo_em_l','casa3_superior','pergolado','casa4_corpo','casa4_telhado','casa5_terreo','casa5_superior','casa5_cobertura','portao*3',
 'salao','vidro_salao~','colunata','salao_laje','solar','guarita','marquise','cancela*2','escorregador','balanco',f'guarda_sol*{len(SOL)}','agua_clube~','agua_infantil~','agua_casa~*5','grama','areia','sebe',f'arvore_jardim*{len(ARVG)}',f'arvore_rua*{len(ARVP)}']+[f'carro_{k}*{len(v)}' for k,v in CARROS.items()]
com=['base','placa','letras','marca','terreno','terreno_verde','terreno_grafite','terreno_calcada','quadra','quadra_piso','quadra_linhas','trave*2']+pc
u='  // Condomínio 1:300.\n'; cnt={}
for q in com:
    m=re.match(r'(\w+)(~?)(?:\*(\d+))?$',q); k,v,c=m[1],m[2],int(m[3] or 1); cnt[k]=c
    u+=f'  use cond_{k} = part("cond_{k}.part"'+(f', copies: {c}' if c>1 else '')+(', glass_t: glass_t' if v else '')+')\n'
u+=f'  use cond_arbusto = part("arbusto.part", copies: {len(ARB)}, h: 5 mm)\n  use cond_pessoa = part("pessoa.part", copies: {len(PESSOAS)}, h: 6.5 mm)\n'
i0,i1=a.index('  // Loteamento 1:1000.'),a.index('\n  // Posição de cada maquete.'); a=a[:i0]+u+a[i1:]
a=a.replace('morro_','cond_')
i0=a.index('  // Montagem do loteamento.'); j='  // Montagem do condomínio.\n'; f=lambda n,p,q,ex='':f'  joint {n} = fixed({p}, {q}, {S}{ex})\n'
j+=f('cond_terreno_on','cond_base.piso','cond_terreno.o')
fr={k:'trave' for k in()} ; fr.update(trave='trave',miolo_moderna='miolo_moderna',miolo_em_l='miolo_em_l',portao='portao',cancela='cancela',guarda_sol='sol',agua_infantil='agua_infantil',agua_casa='agua_casa',arvore_jardim='jardim',arvore_rua='rua',carro_branco='carro_branco',carro_grafite='carro_grafite',carro_cinza='carro_cinza')
for k,c in cnt.items():
    if k in('base','placa','letras','marca','terreno'): continue
    if k in fr:
        for i in range(c): j+=f(f'cond_{k}_{i}',f'cond_terreno.{fr[k]}_{i}',f'cond_{k}[{i}].o' if c>1 else f'cond_{k}.o')
    elif k=='vidro_salao': j+=f('cond_vidro_salao_on','cond_terreno.vidro_salao','cond_vidro_salao.o')
    elif k=='agua_clube': j+=f('cond_agua_clube_on','cond_terreno.o','cond_agua_clube.o',f', offset_a: place(origin: [0, 0, {n(T1)}], z: [0, 0, 1])')
    else: j+=f(f'cond_{k}_on','cond_terreno.o',f'cond_{k}.o')
for i in range(len(ARB)): j+=f(f'cond_arbusto_{i}',f'cond_terreno.arbusto_{i}',f'cond_arbusto[{i}].o')
for i in range(len(PESSOAS)): j+=f(f'cond_pessoa_{i}',f'cond_terreno.pessoa_{i}',f'cond_pessoa[{i}].o')
a=a[:i0]+j+'}\n'
open(P+'main.asm.txt','w').write(a); print(len(a),a.count('joint cond_'),'juntas do condomínio')
