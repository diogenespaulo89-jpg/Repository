"""Gera o guia de montagem (A4), versao sobria, com casa, torre e condominio.
Uso: manual_n.py built projeto pasta_dos_passos pasta_das_fotos"""
import sys,json,os,re,glob,math
W='__PASTA__/'; sys.path.insert(0,W+'render'); sys.path.insert(0,W+'cond')
import numpy as np
from PIL import Image
from pecas import carrega,contorno
import lista_n as lista
from mesas_n import M as MK
built,proj,DG,HD=sys.argv[1:5]; O=carrega(built,proj); NB={}
for b_ in json.load(open(built))['bodies']: k_=b_['id'].split('#')[-1].split('[')[0]; NB[k_]=NB.get(k_,0)+1
n=lambda k:NB[k] if k in NB else O[k]['n']; ENT=W+'entrega2'; IMG='img2'
INK,SOFT,RULE,STUDIO,ACC='#20252b','#58616b','#d3d8dd','#eef0f2','#3b4a86'
CORES={'#f2eee6':'Branco','#8a674c':'Madeira','#bdb8ae':'Cinza','#4b5054':'Grafite','#b8694a':'Terracota','#7d9a5b':'Verde','#4f9db8':'Azul','#6b4a34':'Marrom'}; HEX={v:k for k,v in CORES.items()}
MOD=dict(casa=('C','casa','Residência 1:100','22 × 20 × 8 cm'),torre=('T','torre','Torre 1:200','15 × 15 × 22 cm'),cond=('D','condominio','Condomínio 1:300','22 × 20 × 4 cm'))
br=lambda v:f'{v:.1f}'.replace('.',',').replace(',0','')
dim=lambda k:' × '.join(br(float(x)) for x in O[k]['dim'])
nome=lambda k:O[k]['nome'].split('· ')[-1]
junta=lambda l:(', '.join(l[:-1])+' e '+l[-1]) if len(l)>1 else l[0]
cap=lambda t:t[0].upper()+t[1:]
# ---- pecas impressas, codigos e arquivos ----
IMP=dict(casa=['casa_base','casa_piso','casa_piscina','casa_terreo','casa_porta','casa_superior','casa_painel','casa_pergolado','casa_cobertura','casa_placa'],
 torre=['torre_base','torre_calcada','torre_embasamento','torre_piscina','torre_corpo','torre_filete','torre_tampa_esq','torre_tampa_dir','torre_placa'],
 cond=['cond_base','cond_terreno','cond_quadra','cond_trave','cond_casa1_terreo','cond_casa5_terreo','cond_miolo_moderna','cond_casa1_superior','cond_casa5_superior','cond_casa2_corpo','cond_casa2_telhado','cond_casa3_terreo','cond_miolo_em_l','cond_casa3_superior','cond_pergolado','cond_casa4_corpo','cond_casa4_telhado','cond_portao','cond_salao','cond_colunata','cond_salao_laje','cond_solar','cond_guarita','cond_marquise','cond_cancela','cond_escorregador','cond_balanco','cond_guarda_sol','cond_carro_branco','cond_placa'])
JUNTO=dict(cond_terreno=['cond_terreno_verde','cond_terreno_grafite','cond_terreno_calcada'],cond_quadra=['cond_quadra_piso','cond_quadra_linhas'],cond_casa1_superior=['cond_casa1_cobertura'],cond_casa5_superior=['cond_casa5_cobertura'],cond_carro_branco=['cond_carro_grafite','cond_carro_cinza'],**{f'{m}_placa':[f'{m}_letras',f'{m}_marca'] for m in MOD})
NOVO=dict(cond_terreno='Terreno',cond_quadra='Quadra',cond_casa1_superior='Casa 1, andar de cima e cobertura',cond_casa5_superior='Casa 5, andar de cima e cobertura',cond_casa2_telhado='Casa 2, telhado',cond_casa4_telhado='Casa 4, telhado',cond_colunata='Salão, montantes',cond_marquise='Cobertura da portaria',cond_carro_branco='Carro',cond_salao='Salão, paredes',cond_miolo_em_l='Casa 3, miolo',cond_miolo_moderna='Casas 1 e 5, miolo')
CARROS=['cond_carro_branco','cond_carro_grafite','cond_carro_cinza']; q_=lambda k:sum(n(c) for c in CARROS) if k=='cond_carro_branco' else n(k)
COD={}; ARQ={}
for m,(l,pasta,_,_) in MOD.items():
    for i,k in enumerate(IMP[m]):
        COD[k]=f'{l}{i+1}'; ARQ[k]=[os.path.basename(x) for x in sorted(glob.glob(f'{ENT}/{pasta}/impressao_stl/{pasta}_{i+1:02d}*.stl'))]; assert ARQ[k],k
        for j in JUNTO.get(k,[]): COD[j]=COD[k]
        if k!='cond_carro_branco': assert len(ARQ[k])==1+len(JUNTO.get(k,[])),(k,ARQ[k])
COD.update(casa_grama='G1',torre_grama='G2'); TODAS=[k for m in MOD for k in IMP[m]]; NPE=sum(q_(k) for k in TODAS)
# toda peca impressa do projeto esta em um arquivo e em uma mesa, na quantidade certa
impressas={k for k,e in O.items() if e['camada']}; assert impressas==set(TODAS)|{j for v in JUNTO.values() for j in v},impressas^(set(TODAS)|{j for v in JUNTO.values() for j in v})
nm={}
for v in MK.values():
    for q in v: k,_,c=q.partition('*'); nm[k]=nm.get(k,0)+int(c or 1)
assert nm=={k:n(k) for k in impressas},{k for k in impressas if nm.get(k)!=n(k)}
# ---- acrilico ----
REG=[('casa_vidro_A','casa_vidro_a'),('casa_vidro_B','casa_vidro_b'),('casa_vidro_C','casa_vidro_c'),('casa_vidro_D','casa_vidro_d'),('casa_guarda_corpo_lateral','casa_guarda_lateral'),('casa_guarda_corpo_ponta','casa_guarda_ponta'),('casa_agua','casa_agua'),('torre_vidro_varandas_esquerda','torre_vidro_frente_esq'),('torre_vidro_varandas_direita','torre_vidro_frente_dir'),('torre_vidro_janelas_12','torre_vidro_12'),('torre_vidro_janelas_11','torre_vidro_11'),('torre_vitrine','torre_vitrine'),('torre_agua','torre_agua'),('condominio_vidro_salao','cond_vidro_salao'),('condominio_agua_piscina_clube','cond_agua_clube'),('condominio_agua_piscina_infantil','cond_agua_infantil'),('condominio_agua_piscinas_das_casas','cond_agua_casa')]
ACR=[k for _,k in REG]; assert set(ACR)=={k for k,e in O.items() if e['mat']=='Acrylic'}
CLARO=[k for k in ACR if 'agua' in k or 'guarda' in k]; DXF=sorted(glob.glob(f'{ENT}/*/acrilico_dxf/*.dxf')); DXK={os.path.basename(f):next(v for p,v in REG if os.path.basename(f).startswith(p)) for f in DXF}
assert sorted(DXK.values())==sorted(ACR)
for b,k in DXK.items(): assert int(re.search(r'_(\d+)un_',b)[1])==n(k),(b,n(k)); assert ('com_pelicula' in b)==(k not in CLARO),b
tot=sum(n(k) for k in ACR); film=sum(n(k) for k in ACR if k not in CLARO)
# ---- mesas ----
MF=json.load(open(W+'cond/mesas.json')); FC=json.load(open(W+'cond/final_cond.json')); AM=sorted(MF); assert AM==sorted(MK) and not any(MF[a]['erro'] for a in AM)
MF[AM[3]].update(tempo=FC['cond_terreno']['tempo'],g=FC['cond_terreno']['g'])   # a peca inteira, fatiada junta
MC=['madeira']*3+['azul, grafite, verde e cinza']+['branco']*4+['cinza']*2+['azul','azul, terracota e branco','madeira','branco e madeira','grafite','terracota','branco e marrom']   # na ordem das posicoes do AMS gravada nos 3MF
DS=['Base da casa','Base do condomínio','Base da torre','Terreno do condomínio','Andar de cima e cobertura da casa','Térreo da casa e embasamento da torre','Corpo da torre, em pé','Casas, salão, guarita e miudezas do condomínio','Piso da casa','Calçada e coberturas da torre; casa 3, laje e carros do condomínio','Fundos das piscinas da casa e da torre','Quadra do condomínio','Peças de madeira das três maquetes','Andar de cima das casas 1 e 5','Telhado da casa 2, miolos, placas solares e carros','Telhado da casa 4','As três placas, com nome e marca']
def seg(t): return sum(int(v)*dict(d=86400,h=3600,m=60,s=1)[c] for v,c in re.findall(r'(\d+)([dhms])',t))
def hh(x): x=max(5,round(x/300)*5); return (f'{x//60} h {x%60:02d}' if x%60 else f'{x//60} h') if x>=60 else f'{x} min'
def kg(x): return f'{round(x/10)*10} g' if x>=20 else ('menos de 5 g' if x<5 else f'{round(x)} g')
kc=lambda x:f'{math.ceil(x/10)*10} g'   # para comprar, arredonda para cima
def vol(k): P,F=O[k]['P'],O[k]['F']; return abs(np.einsum('ij,ij->i',P[F[:,0]],np.cross(P[F[:,1]],P[F[:,2]])).sum()/6)/1000*n(k)
TT=TG=0; GC={c:0 for c in CORES.values()}; LM=[]
for i,a in enumerate(AM):
    ks=[q.partition('*')[0] for q in MK[a]]; trocas=dict([(3,4),(11,2),(13,1),(16,1)]).get(i,0); t=seg(MF[a]['tempo'])+120*trocas; g=float(MF[a]['g']); TT+=t; TG+=g
    cs=sorted({CORES[O[k]['cor']].lower() for k in ks}); assert cs==sorted(re.split(', | e ',MC[i])),(a,cs)
    v=[vol(k) for k in ks]
    if i==3: v=[.50,.225,.22,.055]   # terreno: azul, verde, grafite e cinza, contados por camadas cheias
    for k,x in zip(ks,v): GC[CORES[O[k]['cor']]]+=g*x/sum(v)
    cd=sorted({COD[k] for k in ks},key=lambda x:('CTD'.index(x[0]),int(x[1:]))); LM.append((re.search(r'bico_([\d.]+)',a)[1].replace('.',','),MC[i],DS[i],', '.join(cd),t,g))
print('total',round(TT/3600,1),'h',round(TG),'g',{k:round(v) for k,v in GC.items()},'pecas',NPE,'acrilico',tot,'com pelicula',film)
# ---- numeros das paginas (conferidos no fim) ----
PL,PP,PM,PI,PA,PMAP,PG1=3,4,5,6,8,21,25; refs={}
pg=[0]; P=[]; compras=json.load(open('compras_n.json')); passos=json.load(open('passos_n.json'))
def pagina(titulo,corpo,mod=None,chave=None):
    pg[0]+=1; refs[chave or titulo]=pg[0]+1; P.append(f'<section class="p"><header><b>{titulo}</b><span>{MOD[mod][2] if mod else "Guia de montagem"}</span></header><div class="corpo">{corpo}</div><footer><span>Lumina Lab</span><i>{pg[0]+1}</i></footer></section>')
def jpg(f,o,bg='#ffffff',q=88,larg=None,fade=False,alto=None):
    if not os.path.exists(f):
        r=[x for x in(f.replace('/dg/','/dgt/'),*[f.replace('/fin/',f'/{d}/') for d in('p5','p4','p3','p2','p1')]) if os.path.exists(x)]; print('PREVIA' if r else 'FALTA',os.path.basename(f)); f=r[0] if r else None
    i=Image.open(f).convert('RGBA') if f else Image.new('RGBA',(1000,740),'#dddddd')
    if fade: a=np.asarray(i).astype(float).copy(); H,L=a.shape[:2]; r=lambda n:np.clip(np.minimum(np.arange(n),n-1-np.arange(n))/(n*.05),0,1); a[...,3]*=np.minimum.outer(r(H),r(L)); i=Image.fromarray(a.round().astype('uint8'),'RGBA')
    if larg and i.width>larg: i=i.resize((larg,round(i.height*larg/i.width)),Image.LANCZOS)
    b=Image.new('RGBA',i.size,bg); b.alpha_composite(i); b.convert('RGB').save(f'{IMG}/g_{o}',quality=q,subsampling=0,optimize=True); return f'{IMG}/g_{o}'
# ---- 2 antes de comecar ----
et=[('Faça as encomendas',f'O acrílico, com o seu fornecedor, e a lista de compras da página {PL}. Comece por aqui, por causa do prazo.'),('Imprima as peças',f'{NPE} peças em {len(AM)} mesas, com duas trocas de bico: 0,6, depois 0,4 e por fim 0,2 mm.'),('Prepare vidros e grama','Aplique a película nos vidros, faça a grama e modele as árvores pequenas e os arbustos.'),('Monte uma maquete por vez','Siga os passos de cada modelo. Os vidros e as águas ficam para o fim.')]
itens=[('Acrílico cristal de 1 mm',f'{tot} peças cortadas',f'Com o seu fornecedor. Medidas na página {PA}'),
 ('Filamento PLA ou PETG',f'Branco {kc(GC["Branco"])}, madeira {kc(GC["Madeira"])}, cinza {kc(GC["Cinza"])}, azul {kc(GC["Azul"])}, grafite {kc(GC["Grafite"])} e verde {kc(GC["Verde"])}','De preferência fosco. A madeira é um marrom médio, tom nogueira. De terracota e marrom-escuro bastam sobras'),
 ('Paisagismo e figuras','Árvores, espuma, grama, pessoas e carro',f'Links na página {PL}'),
 ('Película e colas','Insulfilm fumê, epóxi e cola branca',f'Links na página {PL}'),
 ('Areia fina peneirada','1 colher de sopa','Para o playground do condomínio. Serve areia de aquário ou de construção, lavada e seca'),
 ('Papel cartão verde','1 folha A3','Papelaria. Fica embaixo da grama da casa e da torre'),
 ('Lixa 220 e fita crepe','1 de cada','Papelaria ou loja de ferragens. Para riscar as faces de colagem e proteger a vitrine')]
pagina('Antes de começar','<div class="et">'+''.join(f'<div><i>{i+1}</i><b>{a}</b><p>{b}</p></div>' for i,(a,b) in enumerate(et))+'</div><h3>O que você vai precisar</h3><table class="tb co"><tr><th style="width:168px">Item</th><th style="width:240px">Quanto</th><th>Onde conseguir e para que serve</th></tr>'+''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a,b,c in itens)+'</table><h3>Ferramentas</h3><p>'+compras['ferramentas']+'</p><div class="av"><b>Cuidados com o acrílico</b><p>Não use cola instantânea perto dos vidros: o vapor embaça o acrílico. Para limpar, use microfibra com água e uma gota de detergente. Álcool e limpa-vidros trincam a peça.</p></div>')
# ---- 3 e 4 compras e preparo ----
def sombra(f):
    """apaga aos poucos a sombra do chao na beira da imagem, sem mexer nas pecas"""
    i=Image.open(f).convert('RGBA'); a=np.asarray(i).astype(float).copy(); H,L=a.shape[:2]; al=a[...,3]/255; rx=np.clip(np.minimum(np.arange(L),L-1-np.arange(L))/(L*.045),0,1); ry=np.clip((H-1-np.arange(H))/(H*.045),0,1)*np.clip(np.arange(H)/(H*.5),0,1); r=np.minimum.outer(ry,rx); k=np.clip((al-.55)/.3,0,1); a[...,3]=255*al*(k+(1-k)*r); o=f[:-4]+'_f.png'; Image.fromarray(a.round().astype('uint8'),'RGBA').save(o); return o
pagina('Lista de compras',lista.pag_lista(n))
R=W+'render/n/real/'; pagina('Medidas e preparo',lista.pag_prep(n,json.load(open(R+'x.json')),jpg(sombra(R+'real.png'),'real.jpg',q=92),film,PA,f'{PG1} e {PG1+1}'))
# ---- 5 plano de impressao ----
AMSO=dict(cond_terreno='Azul Grafite Verde Cinza',cond_casa1_superior='Branco Madeira',cond_casa5_superior='Branco Madeira')   # mesma ordem das posicoes do AMS, na pagina 5
bola=lambda c:f'<i class="cr" style="background:{HEX[c.capitalize()]}"></i>'
corm=lambda c:'<span class="cs">'+''.join(bola(x) for x in re.split(', | e ',c))+'</span>'+cap(c)
imp=compras['impressao']; h='<table class="tb pe"><tr><th>Mesa</th><th>Bico</th><th style="width:158px">Cor</th><th>Peças</th><th>Tempo</th><th>Peso</th></tr>'+''.join(f'<tr><td class="cd">{i+1:02d}</td><td>{b}</td><td>{corm(c)}</td><td><b>{d}</b> <small>{k}</small></td><td class="nw">{hh(t)}</td><td class="nw">{kg(g)}</td></tr>' for i,(b,c,d,k,t,g) in enumerate(LM))+'</table>'
pagina('Plano de impressão',f'<p class="in">{imp["intro"]}</p>{h}<p class="nt nl">Total aproximado: {round(TT/3600)} horas de máquina e {f"{TG/1000:.1f}".replace(".",",")} kg de filamento. São estimativas de fatiador, com ajustes próximos aos da A1. Confira no Bambu Studio.</p><div class="av"><b>Posição das cores no AMS Lite</b><p>O arquivo guarda a posição de cada cor, mas não a cor. Nas mesas 04, 12, 14 e 17, carregue os filamentos na ordem em que aparecem na tabela, a partir da posição 1.</p></div><div class="bi"><div><b>Bico 0,6 mm</b><p>{imp["b06"]}</p></div><div><b>Bico 0,4 mm</b><p>{imp["b04"]}</p></div><div><b>Bico 0,2 mm</b><p>{imp["b02"]}</p></div></div>',chave='plano')
# ---- 6 e 7 pecas impressas ----
def linha(k):
    e=O[k]; bi={'0.25':'0,6','0.2':'0,4','0.1':'0,2'}[e['camada']]; cs=[CORES[O[x]['cor']] for x in [k]+JUNTO.get(k,[])]; cs=sorted(dict.fromkeys(cs),key=lambda x:AMSO.get(k,'').find(x)); c=''.join(bola(x) for x in cs)+(cs[0] if len(cs)==1 else f'{len(cs)} cores')
    if k in('cond_terreno','cond_casa1_superior','cond_casa5_superior','cond_quadra'):
        z=lambda x:(O[x]['P'].min(0),O[x]['P'].max(0)); X=[z(x) for x in [k]+JUNTO[k]]; v=np.max([b for _,b in X],0)-np.min([a_ for a_,_ in X],0)
    else: v=e['dim']
    return f'<tr><td class="cd">{COD[k]}</td><td><b>{NOVO.get(k,nome(k))}</b></td><td class="nw">{q_(k)}</td><td class="nw">{c}</td><td>{bi}</td><td>{e["camada"].replace(".",",")}</td><td class="nw">{e["pr"].get("walls")} e {e["pr"].get("infill")}%</td><td class="nw">{" × ".join(br(float(x)) for x in v)}</td></tr>'
def tabela(ms): return '<table class="tb pe ar"><tr><th></th><th>Peça</th><th>Qtd.</th><th>Cor</th><th>Bico</th><th>Camada</th><th>Paredes e<br>enchimento</th><th>Medidas (mm)</th></tr>'+''.join((f'<tr class="gr"><td colspan="8">{MOD[m][2]}</td></tr>' if len(ms)>1 else '')+''.join(linha(k) for k in IMP[m]) for m in ms)+'</table>'
pagina('Peças impressas',f'<p class="in">O número do código é o mesmo do arquivo STL: a peça C6 está em {ARQ["casa_superior"][0]} e a T3, em {ARQ["torre_embasamento"][0]}.</p>'+tabela(['casa','torre'])+f'<p class="nt">{imp["placas"]}</p><div class="av"><b>{imp["dica_t"]}</b><p>{imp["dica"]}</p></div>',chave='pecas')
pagina('Peças impressas',f'<p class="in">Aqui também o código segue o arquivo: a peça D11 está em {ARQ["cond_casa2_telhado"][0]}. As casas são contadas da esquerda para a direita, vistas de frente.</p>'+tabela(['cond']),mod='cond',chave='pecas2')
# ---- 8 acrilico em escala 1:2 ----
MN2=dict(casa='Casa',torre='Torre',cond='Condomínio')
def desenho(k,rot=None):
    from shapely.affinity import rotate,translate
    pol,w,h,t=contorno(O[k]); rot=h>w if rot is None else rot
    if rot: pol=rotate(pol,-90,origin=(0,0)); a=pol.bounds; pol=translate(pol,-a[0],-a[1]); w,h=h,w
    return (pol.geoms if hasattr(pol,'geoms') else [pol]),w,h
def acr(k):
    g,w,h=desenho(k); z=.4*96/25.4; Wd,Hd=w*z,h*z; d=''.join('M'+'L'.join(f'{x*z:.1f},{Hd-y*z:.1f}' for x,y in r.coords)+'Z' for q in g for r in [q.exterior,*q.interiors]); claro=k in CLARO; m=k.split('_')[0]; nn=nome(k)
    return f'<div class="ac"><div class="at"><b>{MN2[m]}: {nn[0].lower()+nn[1:]}</b><span>{n(k)} {"peça" if n(k)==1 else "peças"}, {"sem película" if claro else "com película"}</span></div><svg width="{Wd+44:.0f}" height="{Hd+22:.0f}" viewBox="-2 -2 {Wd+44:.0f} {Hd+22:.0f}"><path d="{d}" fill="{"#eef0f2" if claro else "#c3ccd6"}" stroke="{INK}" stroke-width=".9" fill-rule="evenodd"/><text x="{Wd/2:.0f}" y="{Hd+14:.0f}" text-anchor="middle">{br(w)}</text><text x="{Wd+6:.0f}" y="{Hd/2+4:.0f}">{br(h)}</text></svg></div>'
OA=['casa_vidro_a','casa_vidro_b','casa_vidro_c','casa_vidro_d','casa_guarda_lateral','casa_guarda_ponta','casa_agua','torre_agua','torre_vitrine','torre_vidro_frente_esq','torre_vidro_12','torre_vidro_frente_dir','torre_vidro_11','cond_vidro_salao','cond_agua_clube','cond_agua_infantil','cond_agua_casa']; assert sorted(OA)==sorted(ACR)
pagina('Acrílico para o fornecedor',f'<p class="in">Acrílico cristal de 1 mm, {tot} peças, com a proteção nos dois lados. Envie os arquivos DXF: eles estão em milímetros e no tamanho final. Aqui os desenhos aparecem reduzidos, com as medidas em mm. As peças em tom mais escuro recebem película.</p><div class="acs">'+''.join(acr(k) for k in OA)+'</div>',chave='acrilico')
# ---- vistas explodidas ----
def explodida(m,rot,iw):
    f=f'{DG}/{m}_x.png'; f=f if os.path.exists(f) else f.replace('/dg/','/dgt/'); A=json.load(open(f[:-4]+'.ver.json')); im=Image.open(f); src=jpg(f,f'{m}_x.jpg'); L_=690; ih=iw*im.height/im.width; x0=(L_-iw)/2; E=[]; D=[]
    for bid,cod,txt in rot:
        b0=bid.split('[')[0]; q=[r for k,r in A.items() if k.split('#')[-1].split('[')[0]==b0 and r['ver']]
        if '[' in bid: q=[r for k,r in A.items() if k.split('#')[-1]==bid and r['ver']] or q
        if not q: print('sem ancora',bid); continue
        x,y=max(q,key=lambda r:r['raio'])['ver']; (E if x<.5 else D).append([x0+x*iw,y*ih,COD.get(b0,''),txt,b0 in ACR])
    while abs(len(E)-len(D))>(4 if m=='torre' else 1):   # equilibra as duas colunas com as pecas do meio
        a,b=(E,D) if len(E)>len(D) else (D,E); z=min(a,key=lambda q:abs(q[0]-L_/2)); a.remove(z); b.append(z)
    hh_=max(ih,34*(max(len(E),len(D))-1)+30); dy=(hh_-ih)/2; ih=hh_
    for q in E+D: q[1]+=dy
    s=f'<div class="ex" style="width:{L_}px;height:{ih:.0f}px"><img src="{src}" style="left:{x0}px;top:{dy:.0f}px;width:{iw}px"><svg width="{L_}" height="{ih:.0f}">'; lab=''
    for lado,l in(('l',E),('r',D)):
        l.sort(key=lambda q:q[1]); g=min(36,(ih-28)/max(1,len(l)-1)); ys=[q[1] for q in l]
        for _ in range(400):
            for i in range(1,len(ys)):
                if ys[i]-ys[i-1]<g: d=(g-ys[i]+ys[i-1])/2; ys[i]+=d; ys[i-1]-=d
            if ys: ys[0]=max(ys[0],14); ys[-1]=min(ys[-1],ih-14)
        for (x,y,c,t,az),yy in zip(l,ys):
            xl=124 if lado=='l' else L_-124; s+=f'<path d="M{xl},{yy:.1f}L{x:.1f},{y:.1f}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="2.3"/>'; lab+=f'<div class="lb {lado}" style="top:{yy-10:.1f}px">'+(f'<b class="cd">{c}</b>' if c else '')+f'<span{" class=az" if az else ""}>{t}</span></div>'
    print(m,'rotulos',len(E),len(D)); return s+'</svg>'+lab+'</div>'
def separe(m):
    pl=lambda k,a,b:f'{n(k)} {a if n(k)==1 else b}'
    ac=dict(casa=[pl('casa_vidro_a','vidro A','vidros A'),pl('casa_vidro_b','vidro B','vidros B'),pl('casa_vidro_c','vidro C','vidros C'),pl('casa_vidro_d','vidro D','vidros D'),f"{n('casa_guarda_lateral')+n('casa_guarda_ponta')} guarda-corpos",'água da piscina'],torre=[f"{n('torre_vidro_frente_esq')+n('torre_vidro_frente_dir')} vidros das varandas",f"{n('torre_vidro_12')+n('torre_vidro_11')} vidros das janelas",'vitrine','água da piscina'],cond=['vidro do salão','água do clube','água infantil',f"{n('cond_agua_casa')} águas das casas"])[m]
    ot=dict(casa=['grama G1',f"{n('arvore_6')} árvores altas",f"{n('arvore_4')} árvores baixas",'15 arbustos de 8 mm','3 pessoas','1 carro'],torre=['grama G2',f"{n('arvore_3')} árvores baixas",'5 arbustos de 8 mm','4 pessoas'],cond=['grama fina','areia','espuma',f"{n('cond_arvore_jardim')} árvores de 3,5 cm",f"{n('cond_arvore_rua')} árvores pequenas",f"{n('cond_arbusto')} arbustos de 5 mm",f"{n('cond_pessoa')} pessoas"])[m]
    return f'<h3 class="sh">Separe antes de começar</h3><div class="sp"><div><b>Impressas</b><p>{COD[IMP[m][0]]} a {COD[IMP[m][-1]]}, {sum(q_(k) for k in IMP[m])} peças</p></div><div><b>Acrílico</b><p>{cap(junta(ac))}</p></div><div><b>Paisagismo e figuras</b><p>{cap(junta(ot))}</p></div></div>'
assert n('arbusto')==20
cods=lambda t:re.sub(r'\[(\w+)\]',lambda m:COD[m.group(1)],t).replace('{mapa}',str(PMAP))
def mapa():
    """planta vista de cima, com numero das casas e lugar de cada arvore, arbusto e pessoa"""
    d=json.load(open(built)); L_=690; Hh=L_*200/220; src=jpg(f'{DG}/mapa.png','mapa.jpg',larg=1540); s=''; cnt={}
    X=lambda x:(x-275+110)/220*L_; Y=lambda y:(100-y)/200*Hh; pos={}
    for b in d['bodies']:
        k=b['id'].split('#')[-1].split('[')[0]
        if k in('cond_arvore_jardim','cond_arvore_rua','cond_arbusto','cond_pessoa') or re.match(r'cond_casa\d_(terreo|corpo)',k):
            M=np.array(b['matrix'],float).reshape(4,4); M=M.T if abs(M[3,:3]).sum()>1e-9 or abs(M[:3,3]).sum()<1e-12 else M
            import base64; v=np.frombuffer(base64.b64decode(d['shapes'][b['shape']]['positions']),'<f4').reshape(-1,3)@M[:3,:3].T+M[:3,3]; pos.setdefault(k,[]).append(((v[:,0].min()+v[:,0].max())/2,(v[:,1].min()+v[:,1].max())/2))
    for k,r,t in(('cond_arvore_jardim',10,'A'),('cond_arvore_rua',8,'B'),('cond_arbusto',7,'C')):
        for x,y in pos[k]: s+=f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r}" fill="#fff" fill-opacity=".94" stroke="{INK}" stroke-width=".7"/><text x="{X(x):.1f}" y="{Y(y)+r*.42:.1f}" font-size="{r*1.18:.1f}">{t}</text>'
        cnt[t]=len(pos[k])
    for x,y in pos['cond_pessoa']: s+=f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="4.6" fill="{ACC}" stroke="#fff" stroke-width="1.3"/>'
    for k in sorted(pos):
        if 'casa' in k: x,y=pos[k][0]; s+=f'<rect x="{X(x)-13:.1f}" y="{Y(y)-13:.1f}" width="26" height="26" rx="3" fill="{INK}"/><text x="{X(x):.1f}" y="{Y(y)+5.6:.1f}" font-size="16" fill="#fff">{k[9]}</text>'
    assert (cnt['A'],cnt['B'],cnt['C'],len(pos['cond_pessoa']))==(n('cond_arvore_jardim'),n('cond_arvore_rua'),n('cond_arbusto'),n('cond_pessoa'))
    lg=[(f'<i class="lm">A</i>',f'Árvore de 3,5 cm ({cnt["A"]})'),('<i class="lm">B</i>',f'Árvore pequena ({cnt["B"]})'),('<i class="lm">C</i>',f'Arbusto ({cnt["C"]})'),('<i class="lm pe_"></i>',f'Pessoa ({len(pos["cond_pessoa"])})'),('<i class="lm nc">1</i>','Casa')]
    return f'<p class="in">Use esta planta nos passos 4 a 11. Ela mostra a maquete pronta, vista de cima, com a frente para baixo.</p><div class="mapa"><img src="{src}"><svg viewBox="0 0 {L_} {Hh:.1f}" width="{L_}" height="{Hh:.1f}">{s}</svg></div><div class="lg">'+''.join(f'<span>{a}{b}</span>' for a,b in lg)+f'</div><p class="nt">Carros e guarda-sóis aparecem no próprio desenho. Falta só o carro branco da casa 1, que fica dentro da garagem aberta.</p><h3 class="sh">Onde vai cada peça</h3><div class="on">'+''.join(f'<div><b>{a}</b><p>{b}</p><i>{junta(sorted({COD[k] for k in ks},key=lambda c:int(c[1:])))}</i></div>' for a,b,ks in ONDE)+'</div>'
ONDE=[('Casa 1','Moderna, garagem aberta',['cond_casa1_terreo','cond_miolo_moderna','cond_casa1_superior']),('Casa 2','Telhado de duas águas',['cond_casa2_corpo','cond_casa2_telhado','cond_portao']),('Casa 3','Em L, com pergolado',['cond_casa3_terreo','cond_miolo_em_l','cond_casa3_superior','cond_pergolado','cond_portao']),('Casa 4','Telhado de quatro águas',['cond_casa4_corpo','cond_casa4_telhado','cond_portao']),('Casa 5','Espelho da casa 1',['cond_casa5_terreo','cond_miolo_moderna','cond_casa5_superior']),
 ('Clube','Salão, piscinas e guarda-sóis',['cond_salao','cond_colunata','cond_salao_laje','cond_solar','cond_guarda_sol']),('Lazer','Quadra e playground',['cond_quadra','cond_trave','cond_escorregador','cond_balanco']),('Portaria','Guarita, cobertura e cancelas',['cond_guarita','cond_marquise','cond_cancela'])]
assert {k for *_,ks in ONDE for k in ks}|{'cond_base','cond_terreno','cond_placa','cond_carro_branco'}==set(IMP['cond'])
XW=dict(casa=470,torre=470,cond=478)
for m in MOD:
    q=passos[m]; im=jpg(f'{HD}/trio_{m}.png',f'final_{m}.jpg',bg=STUDIO,q=91,fade=True); nac=sum(n(k) for k in ACR if k.startswith(m))
    pg[0]+=1; P.append(f'<section class="p cheia"><div class="ft"><h2>{MOD[m][2]}</h2><p>{q["resumo"]}</p></div><img src="{im}"><p class="leg">Imagem final sugerida</p><div class="esp"><div><span>Tamanho</span><b>{MOD[m][3]}</b></div><div><span>Peças impressas</span><b>{sum(q_(k) for k in IMP[m])}</b></div><div><span>Peças de acrílico</span><b>{nac}</b></div></div><footer><span>Lumina Lab</span><i>{pg[0]+1}</i></footer></section>')
    pagina('Vista explodida',explodida(m,q['rotulos'],XW[m])+f'<p class="nt" style="margin-top:6px">{cods(q["nota"])}</p>'+separe(m),mod=m,chave=m+'_x')
    if m=='cond': pagina('Planta de montagem',mapa(),mod=m,chave='mapa')
    ps=q['passos']; por=4
    for a in range(0,len(ps),por):
        h='<div class="ps">'+''.join(f'<div><img src="{jpg(f"{DG}/{z["img"]}.png",z["img"]+".jpg",bg=STUDIO,larg=1000)}"><h4><i>{a+i+1}</i>{z["t"]}</h4><p class="pc">{cods(z["p"])}</p><p>{cods(z["d"])}</p></div>' for i,z in enumerate(ps[a:a+por]))+'</div>'
        if a+por>=len(ps): h+='<div class="av cf"><b>Confira antes de expor</b><ul class="ck">'+''.join(f'<li>{x}</li>' for x in q['confere'])+'</ul></div>'+(f'<p class="nt nl">{passos["fim"]["transporte"]}</p>' if m=='cond' else '')
        pagina('Montagem',h,mod=m,chave=f'{m}_m{a}')
# ---- moldes da grama em tamanho real ----
def molde(k,rot):
    g,w,h=desenho(k,rot); d=''.join('M'+'L'.join(f'{x:.2f},{h-y:.2f}' for x,y in r.coords)+'Z' for q in g for r in [q.exterior,*q.interiors])
    return f'<svg width="{w+2}mm" height="{h+2}mm" viewBox="-1 -1 {w+2} {h+2}" style="display:block;margin:0 auto"><path d="{d}" fill="#e6ebe0" fill-rule="evenodd" stroke="{INK}" stroke-width=".25"/></svg>'
for k,rot,m in(('casa_grama',True,'casa'),('torre_grama',False,'torre')):
    pg[0]+=1; refs[k]=pg[0]+1; P.append(f'<section class="p"><div style="padding-top:34px;display:flex;justify-content:space-between;align-items:end"><div><h3 style="margin:0;font-size:20px">Molde {COD[k]}: grama da {m}</h3><p>Imprima esta página em 100%. A barra ao lado deve medir 50 mm.</p></div><svg width="52mm" height="8mm" viewBox="-1 0 52 8"><path d="M0,1V6M50,1V6M0,3.5H50" stroke="{INK}" stroke-width=".4" fill="none"/></svg></div><div style="margin:22px -52px 0">{molde(k,rot)}</div><footer><span>Prenda o molde sobre o papel cartão, com a face verde para cima, e corte pelo contorno. Nos furos das árvores, faça um X.</span><i>{pg[0]+1}</i></footer></section>')
assert (refs['Lista de compras'],refs['Medidas e preparo'],refs['plano'],refs['pecas'],refs['acrilico'],refs['mapa'],refs['casa_grama'])==(PL,PP,PM,PI,PA,PMAP,PG1),refs
capa=jpg(f'{HD}/capa_guia.png','capa.jpg',bg=STUDIO,q=92,fade=True)
css='''@font-face{font-family:Inter;font-weight:400;src:url(fontes/Inter-Regular.ttf)}@font-face{font-family:Inter;font-weight:500;src:url(fontes/Inter-Medium.ttf)}@font-face{font-family:Inter;font-weight:600;src:url(fontes/Inter-SemiBold.ttf)}@font-face{font-family:Inter;font-weight:700;src:url(fontes/Inter-Bold.ttf)}@page{size:794px 1123px;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font:400 13.5px/1.45 Inter,sans-serif;color:INK;-webkit-print-color-adjust:exact;print-color-adjust:exact}p,li,td{text-wrap:pretty}
.p{width:794px;height:1123px;position:relative;overflow:hidden;break-after:page;background:#fff;padding:0 52px}.p:last-child{break-after:auto}
header{display:flex;justify-content:space-between;align-items:baseline;padding-top:44px;padding-bottom:13px;border-bottom:1px solid INK}header b{font-weight:600;font-size:28px;line-height:1.1;letter-spacing:-.02em}header span{color:SOFT}
.corpo{padding-top:18px}footer{position:absolute;left:52px;right:52px;bottom:26px;display:flex;justify-content:space-between;gap:20px;font-size:12px;line-height:1.3;color:SOFT}footer i{font-style:normal;font-variant-numeric:tabular-nums}
h3{font-size:16.5px;font-weight:600;letter-spacing:-.01em;margin:24px 0 8px}.in{font-size:14px}.nw{white-space:nowrap}
.tb{width:100%;border-collapse:collapse;margin-top:8px}.tb th{text-align:left;font-size:11.5px;font-weight:500;color:SOFT;line-height:1.25;padding:5px 8px 5px 0;border-bottom:1px solid INK;vertical-align:bottom}.tb td{padding:6px 8px 6px 0;border-bottom:1px solid RULE;vertical-align:top}.pe td{padding:4.6px 9px 4.6px 0;font-size:12.4px;line-height:1.35}.tb b{font-weight:600}.tb small{font-size:11.3px;color:SOFT}
.cr{display:inline-block;width:11px;height:11px;border-radius:50%;border:1px solid rgba(32,37,43,.3);margin-right:3px;vertical-align:-1px}.cs{margin-right:3px}
.cd{display:inline-block;min-width:27px;text-align:center;font-weight:600;font-size:11.5px;background:STUDIO;color:INK;border-radius:3px;padding:1px 4px;line-height:1.45}td.cd{display:table-cell;background:none;color:ACC;text-align:left;font-size:12.5px;padding-left:0}
.et{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin-top:4px}.et i{font-style:normal;font-weight:600;font-size:22px;line-height:1;color:ACC;display:block;margin-bottom:9px}.et b{font-weight:600;font-size:15px;line-height:1.2;display:block;margin-bottom:5px}.et p{font-size:12.8px;line-height:1.4;color:SOFT}
.av{margin-top:20px;background:STUDIO;border-radius:4px;padding:14px 18px;font-size:13px}.av b{font-weight:600}.av>b{font-size:14px}.av p{margin-top:3px}
.acs{display:flex;flex-wrap:wrap;gap:15px 26px;margin-top:16px;align-items:flex-start}.at span{display:block;color:SOFT;font-size:12.3px;margin:1px 0 6px}.at b{font-weight:600}.ac text{font:500 11.3px Inter,sans-serif;fill:INK}.ac svg{display:block}
.ex{position:relative}.ex img{position:absolute;top:0}.ex svg{position:absolute;inset:0}.ex path{stroke:INK;stroke-width:.7;fill:none;opacity:.55}.ex circle{fill:INK}.lb{position:absolute;width:128px;font-size:11.8px;line-height:1.2;display:flex;gap:6px;align-items:flex-start}.lb.l{left:0;padding-right:4px}.lb.r{right:0;padding-left:8px}.lb.r .cd,.lb.l .cd{flex:none}
.az{color:ACC;font-weight:600}.nt{margin-top:13px}.sh{border-top:1px solid INK;padding-top:14px;margin-top:20px}.sp{display:grid;grid-template-columns:.75fr 1.1fr 1.4fr;gap:24px;margin-top:8px}.sp b{font-weight:600}.sp p{color:SOFT;margin-top:2px}.co td{padding:7px 12px 7px 0}
.ps{display:grid;grid-template-columns:1fr 1fr;gap:18px 26px}.ps img{width:100%;display:block;border-radius:3px}.ps h4{font-size:15.5px;font-weight:600;line-height:1.22;letter-spacing:-.005em;margin:11px 0 3px;display:flex;gap:9px;align-items:baseline}.ps h4 i{flex:none;font-style:normal;color:ACC;font-variant-numeric:tabular-nums}.pc{color:ACC;font-weight:500;font-size:12.4px;line-height:1.4;margin-bottom:3px}.ps p{font-size:13px}.ps .pc{font-size:12.4px}
.cheia{padding:0;background:STUDIO}.cheia img{position:absolute;left:0;top:226px;width:794px;height:auto}.ft{position:absolute;left:52px;top:62px;right:52px}.ft h2{font-weight:600;font-size:46px;line-height:1.06;letter-spacing:-.03em}.ft p{font-size:17px;line-height:1.42;margin-top:12px;max-width:560px;color:SOFT}.leg{position:absolute;left:52px;top:906px;color:SOFT}
.esp{position:absolute;left:52px;right:52px;bottom:78px;display:grid;grid-template-columns:repeat(3,1fr);gap:26px}.esp div{border-top:1px solid #b9c0c7;padding-top:10px}.esp span{display:block;color:SOFT}.esp b{font-weight:600;font-size:19px;letter-spacing:-.01em}
.bi{display:grid;grid-template-columns:.8fr 1.45fr 1fr;gap:22px;margin-top:17px}.bi b{font-weight:600;font-size:14px}.bi p{margin-top:2px;font-size:12.6px;line-height:1.42;color:SOFT}
.ar td{font-size:11.6px;padding:3.5px 7px 3.5px 0}.ar small{font-size:10.6px}.gr td{font-weight:600;padding-top:12px;font-size:13px;border-bottom:1px solid INK}
.cf{padding:13px 18px}.ck{list-style:none;display:grid;margin-top:8px;gap:6px;font-size:13px}.ck li{padding-left:24px;position:relative}.ck li:before{content:"";position:absolute;left:0;top:2px;width:13px;height:13px;border:1.4px solid ACC;border-radius:2px;background:#fff}
.mapa{position:relative;margin-top:14px}.mapa img{display:block;width:690px}.mapa svg{position:absolute;left:0;top:0}.mapa text{font-family:Inter,sans-serif;font-weight:600;text-anchor:middle;fill:INK}.mapa text[fill]{fill:#fff}.lg{display:flex;flex-wrap:wrap;gap:8px 26px;margin-top:14px}.lg span{display:flex;gap:7px;align-items:center}.lm{font-style:normal;font-weight:600;font-size:11px;width:20px;height:20px;border-radius:50%;border:1px solid INK;display:grid;place-items:center}.on{display:grid;grid-template-columns:repeat(4,1fr);gap:11px 20px;margin-top:6px}.on b{font-weight:600;font-size:13px}.on p{font-size:12px;line-height:1.35;color:SOFT}.on i{font-style:normal;font-size:12px;font-weight:500;color:ACC}.pe_{width:13px;height:13px;background:ACC;border:0}.nc{border-radius:3px;background:INK;color:#fff}'''
for a,b in(('INK',INK),('SOFT',SOFT),('RULE',RULE),('STUDIO',STUDIO),('ACC',ACC)): css=re.sub(rf'\b{a}\b',b,css)
cp=f'<section class="p cheia"><img src="{capa}" style="top:292px"><div style="position:absolute;left:52px;top:52px;display:flex;align-items:center;gap:12px"><img src="img/simbolo_escuro.png" style="position:static;width:auto;height:38px"><img src="img/nome_escuro.png" style="position:static;width:auto;height:23px"></div><div class="ft" style="top:150px"><h2 style="font-size:66px">Guia de montagem</h2><p style="font-size:19px;max-width:600px">Residência 1:100, torre 1:200 e condomínio 1:300, do arquivo de impressão à maquete pronta</p></div></section>'
open('manual_n.html','w').write(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Guia de montagem das maquetes · Lumina Lab</title><style>{css}{lista.CSS}</style></head><body>{cp}{lista.nb("".join(P))}</body></html>'); print('paginas',len(P)+1,refs)
