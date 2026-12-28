"""Gera o guia de montagem (A4) a partir dos modelos e das imagens. Uso: manual.py built projeto pasta_dg pasta_hd"""
import sys,json,os,html
sys.path.insert(0,'__PASTA__/render')
from pecas import carrega,contorno
from PIL import Image
import lista
built,proj,DG,HD=sys.argv[1:5]; O=carrega(built,proj); n=lambda k:O[k]['n']
CORES={'#f2eee6':'Branco','#b5835a':'Madeira','#bdb8ae':'Cinza','#8ea583':'Verde','#4f9db8':'Azul','#6b4a34':'Marrom'}
br=lambda v:f'{v:.1f}'.replace('.',',').replace(',0','')
dim=lambda k:' × '.join(br(float(x)) for x in O[k]['dim'])
# ---- codigos ----
import glob,re
ENT='__PASTA__/entrega'
IMP={'casa':['casa_base','casa_piso','casa_piscina','casa_terreo','casa_porta','casa_superior','casa_painel','casa_pergolado','casa_cobertura','casa_placa'],
 'torre':['torre_base','torre_calcada','torre_embasamento','torre_piscina','torre_corpo','torre_filete','torre_tampa_esq','torre_tampa_dir','torre_placa'],
 'morro':json.load(open('ordem_morro.json'))}
COD={}; ARQ={}
for m,l,pasta in (('casa','C','casa'),('torre','T','torre'),('morro','L','loteamento')):
    for i,k in enumerate(IMP[m]):
        COD[k]=f'{l}{i+1}'; g=sorted(glob.glob(f'{ENT}/{pasta}/impressao_stl/{pasta}_{i+1:02d}*.stl')); ARQ[k]=[os.path.basename(x) for x in g]
        if not g: print('SEM ARQUIVO',k,i+1)
ACR=['casa_vidro_a','casa_vidro_b','casa_vidro_c','casa_vidro_d','casa_guarda_lateral','casa_guarda_ponta','casa_agua','torre_vidro_frente_esq','torre_vidro_12','torre_vidro_frente_dir','torre_vidro_11','torre_vitrine','torre_agua','morro_agua']
COD['casa_grama']='G1'; COD['torre_grama']='G2'
CLARO=[k for k in ACR if 'agua' in k or 'guarda' in k]
B06=[k for k in IMP['casa']+IMP['torre']+IMP['morro'] if O[k]['camada']=='0.25']; B02=[k for k in IMP['casa']+IMP['torre']+IMP['morro'] if O[k]['camada']=='0.1']; B04=[k for k in IMP['casa']+IMP['torre']+IMP['morro'] if k not in B06+B02]
nome=lambda k:O[k]['nome'].split('· ')[-1]
MN={'casa':'Residência 1:100','torre':'Torre 1:200','morro':'Loteamento 1:1000'}; MC={'casa':'#F8D054','torre':'#AE4261','morro':'#5F6CB3'}
pg=[0]; P=[]
def pagina(titulo,corpo,cor='#2A2032',mod=None):
    pg[0]+=1; P.append(f'<section class="p"><header><b>{titulo}</b><span>{MN[mod] if mod else "Guia de montagem"}</span></header><div class="corpo">{corpo}</div><footer><img src="img/simbolo.png"><span>Lumina Lab</span><span class="n">{pg[0]+1}</span></footer></section>')
def jpg(f,o,bg='#FFFDF1',q=86,larg=None,fade=False):
    if not os.path.exists(f): print('FALTA',f); Image.new('RGBA',(760,560),'#ddd').save('__PASTA__/pdf/pv/falta.png'); f='__PASTA__/pdf/pv/falta.png'
    i=Image.open(f).convert('RGBA')
    if fade:
        import numpy as np; a=np.asarray(i).astype(float).copy(); H,W=a.shape[:2]; r=lambda n:np.clip(np.minimum(np.arange(n),n-1-np.arange(n))/(n*.05),0,1); a[...,3]*=np.minimum.outer(r(H),r(W)); i=Image.fromarray(a.round().astype('uint8'),'RGBA')
    if larg and i.width>larg: i=i.resize((larg,round(i.height*larg/i.width)),Image.LANCZOS)
    b=Image.new('RGBA',i.size,bg); b.alpha_composite(i); b.convert('RGB').save('img/'+o,quality=q,subsampling=0); return 'img/'+o
# ---- geral ----
compras=json.load(open('compras.json')); FAT=json.load(open('__PASTA__/fatia/final.json'))
tot=sum(n(k) for k in ACR); film=sum(n(k) for k in ACR if k not in CLARO)
TODAS=IMP['casa']+IMP['torre']+IMP['morro']
def seg(t):
    m=[int(x) for x in re.findall(r'(\d+)[dhms]',t)]; u=re.findall(r'\d+([dhms])',t); return sum(v*dict(d=86400,h=3600,m=60,s=1)[c] for v,c in zip(m,u))
def hh(x):
    x=max(5,round(x/300)*5); return f'{x//60} h {x%60:02d}' if x>=60 else f'{x} min'
def kg(x): return f'{round(x/10)*10} g' if x>=20 else ('menos de 5 g' if x<5 else f'{round(x)} g')
def soma(cor,troca=0): return sum(FAT[k]['g'] for k in TODAS if O[k]['cor']==cor and 'placa' not in k)+troca
BRANCO=soma('#f2eee6')+sum(FAT[k]['g'] for k in TODAS if 'placa' in k)
MESAS=[('0,6','Madeira',['casa_base']),('0,6','Madeira',['morro_base']),('0,6','Madeira',['torre_base']),('0,6','Verde',['morro_terreno']),
 ('0,4','Branco',['casa_superior','casa_cobertura']),('0,4','Branco',['casa_terreo','torre_embasamento']),('0,4','Branco',['torre_corpo']),
 ('0,4','Cinza',['casa_piso','torre_tampa_esq','torre_tampa_dir','morro_rua_3','morro_avenida']),('0,4','Cinza',['torre_calcada','morro_rua_1','morro_rua_2']),
 ('0,4','Azul',['casa_piscina','torre_piscina','morro_lago']),('0,4','Madeira',['casa_porta','casa_painel','casa_pergolado','torre_filete']),
 ('0,2','Branco',['morro_quadra_1','morro_quadra_2','morro_quadra_3']),('0,2','Branco e marrom',['casa_placa','torre_placa','morro_placa'])]
MF=json.load(open('__PASTA__/fatia/mesas.json')); AM=sorted(MF); DS=['Base da casa','Base do loteamento','Base da torre','Terreno do loteamento','Andar de cima e cobertura da casa','Térreo da casa e embasamento da torre','Torre inteira, em pé','Piso da casa, coberturas da torre, rua 3 e avenida','Calçada da torre, ruas 1 e 2','Fundos das piscinas e do lago','Porta, painel e pergolado da casa, filete da torre','Três quadras do loteamento','Três placas com nome e marca']; assert len(AM)==len(MESAS)
for (bi,c,ks),b in zip(MESAS,AM): assert f"bico_{bi.replace(',','.')}" in b and c.split(' ')[0].lower() in b and MF[b]['n']==len(ks) and not MF[b]['erro'],(b,ks)
assert sorted(k for m in MESAS for k in m[2])==sorted(TODAS), 'peca fora das mesas'
CX={v:k for k,v in CORES.items()}
et=[('Faça as encomendas','O acrílico, com o seu fornecedor, e a lista de compras da página 3. Comece por aqui, por causa do prazo.'),('Imprima as peças',f'{len(TODAS)} peças em {len(MESAS)} mesas, com duas trocas de bico: 0,6, depois 0,4 e por fim 0,2 mm.'),('Prepare vidros e grama','Aplique a película nos vidros e faça a grama com os moldes do fim do guia.'),('Monte uma maquete por vez','Siga os passos de cada modelo. Os vidros ficam para o fim.')]
itens=[('Acrílico cristal de 1 mm',f'{tot} peças cortadas','Com o seu fornecedor. Medidas na página 7'),
 ('Filamento PLA ou PETG',f'Branco {kg(BRANCO)}, madeira {kg(soma("#b5835a"))}, verde {kg(soma("#8ea583"))}, cinza {kg(soma("#bdb8ae"))}','De preferência fosco. De azul e marrom bastam sobras'),
 ('Paisagismo e figuras','Árvores, arbustos, grama, pessoas e carro','Links na página 3'),
 ('Película e colas','Insulfilm fumê, epóxi e cola branca','Links na página 3'),
 ('Papel cartão verde','1 folha A3','Papelaria. Fica embaixo da grama'),
 ('Lixa 220 e fita crepe','1 de cada','Papelaria ou loja de ferragens. Para riscar as faces de colagem e proteger a vitrine')]
pagina('Antes de começar','<div class="et">'+''.join(f'<div><i>{i+1}</i><b>{a}</b><p>{b}</p></div>' for i,(a,b) in enumerate(et))+'</div><h3>O que você vai precisar</h3><table class="tb co"><tr><th style="width:178px">Item</th><th>Quanto</th><th>Onde conseguir e para que serve</th></tr>'+''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a,b,c in itens)+'</table><h3>Ferramentas</h3><p>'+compras['ferramentas']+'</p><div class="av"><b>Cuidados com o acrílico</b><p>Não use cola instantânea perto dos vidros: o vapor embaça o acrílico. Para limpar, use microfibra com água e uma gota de detergente. Álcool e limpa-vidros trincam a peça.</p></div>')
def sombra(f):
    """apaga aos poucos a sombra do chao na beira da imagem, sem mexer nas pecas"""
    import numpy as np; i=Image.open(f).convert('RGBA'); a=np.asarray(i).astype(float).copy(); H,W=a.shape[:2]; al=a[...,3]/255
    rx=np.clip(np.minimum(np.arange(W),W-1-np.arange(W))/(W*.045),0,1); ry=np.clip((H-1-np.arange(H))/(H*.045),0,1)*np.clip(np.arange(H)/(H*.5),0,1); r=np.minimum.outer(ry,rx); k=np.clip((al-.55)/.3,0,1); a[...,3]=255*al*(k+(1-k)*r); o=f[:-4]+'_f.png'; Image.fromarray(a.round().astype('uint8'),'RGBA').save(o); return o
pagina('Lista de compras',lista.pag_lista(n))
pagina('Medidas e preparo',lista.pag_prep(n,json.load(open('../render/real_x.json')),jpg(sombra(f'{HD}/real.png'),'real.jpg',q=92),film))
bola=lambda c:f'<i class="cr" style="background:{CX[c]}"></i>'
def corm(c): return ' e '.join(bola(x.strip().capitalize())+(x.strip() if i else x.strip()) for i,x in enumerate(c.split(' e ')))
imp=compras['impressao']; TT=0; TG=0; h='<table class="tb pe"><tr><th>Mesa</th><th>Bico</th><th>Cor</th><th>Peças</th><th>Tempo</th><th>Peso</th></tr>'
for i,(bi,c,ks) in enumerate(MESAS):
    t=seg(MF[AM[i]]['tempo'])+(120 if 'marrom' in c else 0); g=float(MF[AM[i]]['g']); TT+=t; TG+=g
    h+=f'<tr><td class="cd">{i+1:02d}</td><td>{bi}</td><td style="white-space:nowrap">{corm(c)}</td><td><b>{DS[i]}</b> <small>{", ".join(sorted((COD[k] for k in ks),key=lambda x:(x[0],int(x[1:]))))}</small></td><td style="white-space:nowrap">{hh(t)}</td><td style="white-space:nowrap">{kg(g)}</td></tr>'
h+='</table>'; print('total',hh(TT),round(TG),'g')
pagina('Plano de impressão',f'<p class="in">{imp["intro"]}</p>{h}<p class="nt">Total aproximado: {round(TT/3600)} horas de máquina e {TG/1000:.1f} kg de filamento.'.replace('.',',',0)+f' Tempo e peso são estimativas de fatiador com ajustes próximos aos da A1: confira no Bambu Studio.</p><div class="bi"><div><b>0,6 mm</b><p>{imp["b06"]}</p></div><div><b>0,4 mm</b><p>{imp["b04"]}</p></div><div><b>0,2 mm</b><p>{imp["b02"]}</p></div></div><div class="av"><b>{imp["dica_t"]}</b><p>{imp["dica"]}</p></div>')
def linha(k):
    e=O[k]; bi={'0.25':'0,6','0.2':'0,4','0.1':'0,2'}[e['camada']]; c=CORES[e['cor']]+(', marrom' if 'placa' in k else ''); arq=ARQ[k][0][:-4] if len(ARQ[k])==1 else re.sub(r'a_placa.*','a, b e c',ARQ[k][0])
    return f'<tr><td class="cd">{COD[k]}</td><td style="white-space:nowrap"><b>{nome(k)}</b></td><td><small>{arq}</small></td><td style="white-space:nowrap">{c}</td><td>{bi}</td><td>{e["camada"].replace(".",",")}</td><td>{e["pr"].get("walls")} e {e["pr"].get("infill")}%</td><td style="white-space:nowrap">{dim(k)}</td></tr>'
h='<table class="tb pe ar"><tr><th></th><th>Peça</th><th>Arquivo STL</th><th>Cor</th><th>Bico</th><th>Camada</th><th>Paredes e enchimento</th><th>Medidas (mm)</th></tr>'
for m in('casa','torre','morro'): h+=f'<tr class="gr"><td colspan="8">{MN[m]}</td></tr>'+''.join(linha(k) for k in IMP[m])
pagina('Peças impressas',h+f'</table><p class="nt">{imp["placas"]}</p>')
# ---- acrilico em escala 1:2 ----
DXF=sorted(glob.glob(f'{ENT}/*/acrilico_dxf/*.dxf')); MC2={'casa':'Casa','torre':'Torre','morro':'Loteamento'}
REG=[('casa_vidro_A','casa_vidro_a'),('casa_vidro_B','casa_vidro_b'),('casa_vidro_C','casa_vidro_c'),('casa_vidro_D','casa_vidro_d'),('casa_guarda_corpo_lateral','casa_guarda_lateral'),('casa_guarda_corpo_ponta','casa_guarda_ponta'),('casa_agua','casa_agua'),('torre_vidro_varandas_esquerda','torre_vidro_frente_esq'),('torre_vidro_varandas_direita','torre_vidro_frente_dir'),('torre_vidro_janelas_12','torre_vidro_12'),('torre_vidro_janelas_11','torre_vidro_11'),('torre_vitrine','torre_vitrine'),('torre_agua','torre_agua'),('loteamento_agua','morro_agua')]
DXK={os.path.basename(f):next(v for p,v in REG if os.path.basename(f).startswith(p)) for f in DXF}
for f in DXF:
    b=os.path.basename(f); k=DXK[b]; assert int(re.search(r'_(\d+)un_',b)[1])==n(k),('quantidade',b,n(k)); assert ('com_pelicula' in b)==(k not in CLARO),b
def acr(k):
    pol,w,h,t=contorno(O[k]); rot=h>w
    if rot:
        from shapely.affinity import rotate,translate
        pol=rotate(pol,-90,origin=(0,0)); a=pol.bounds; pol=translate(pol,-a[0],-a[1]); w,h=h,w
    z=.5*96/25.4; W,H=w*z,h*z; g=pol.geoms if hasattr(pol,'geoms') else [pol]; d=''.join('M'+'L'.join(f'{x*z:.1f},{H-y*z:.1f}' for x,y in r.coords)+'Z' for q in g for r in [q.exterior,*q.interiors])
    claro=k in CLARO; pa={'casa':'casa','torre':'torre','morro':'loteamento'}[k.split('_')[0]]; f=[x for x in DXF if DXK[os.path.basename(x)]==k]
    if len(f)!=1: print('DXF?',k,f)
    return f'<div class="ac"><div class="at"><b>{MC2[k.split("_")[0]]}: {nome(k)[0].lower()+nome(k)[1:]}</b><span>{n(k)} {"peça" if n(k)==1 else "peças"}, {"sem película" if claro else "com película"}</span></div><svg width="{W+44:.0f}" height="{H+24:.0f}" viewBox="-2 -2 {W+44:.0f} {H+24:.0f}"><path d="{d}" fill="{"#e3f1f5" if claro else "#b9d3dc"}" stroke="#2A2032" stroke-width="1" fill-rule="evenodd"/><text x="{W/2:.0f}" y="{H+15:.0f}" text-anchor="middle">{br(w)}</text><text x="{W+6:.0f}" y="{H/2+4:.0f}">{br(h)}</text></svg></div>'
pagina('Acrílico para o fornecedor',f'<p class="in">Acrílico cristal de 1 mm, {tot} peças, com a proteção nos dois lados. Envie os arquivos DXF: eles estão em milímetros e no tamanho final. Aqui os desenhos aparecem na metade do tamanho, com medidas em mm.</p><div class="acs">'+''.join(acr(k) for k in ['casa_vidro_a','casa_vidro_b','casa_vidro_c','casa_vidro_d','casa_guarda_lateral','casa_guarda_ponta','casa_agua','torre_agua','torre_vidro_frente_esq','torre_vitrine','torre_vidro_12','morro_agua','torre_vidro_frente_dir','torre_vidro_11'])+'</div>')
# ---- vistas explodidas ----
def explodida(m,rot):
    f=f'{DG}/{m}_x.png'; A=json.load(open(f'{DG}/{m}_x.ver.json')); im=Image.open(f); src=jpg(f,f'{m}_x.jpg'); W=690; H=W*im.height/im.width; CX=440; iw=470; ih=iw*im.height/im.width; x0=(W-iw)/2
    L=[];R=[]
    for bid,cod,txt in rot:
        q=[k for k in A if k.split('#')[-1]==bid]
        if not q: print('sem ancora',bid); continue
        x,y=max((A[k] for k in A if k.split('#')[-1].split('[')[0]==bid.split('[')[0]),key=lambda r:-r['ver'][1] if bid.startswith('mata') and r['ver'] else r.get('raio',0))['ver']; b0=bid.split('[')[0]; (L if x<.5 else R).append([x0+x*iw,y*ih,COD.get(b0,''),txt,b0 in ACR])
    s=f'<div class="ex" style="width:{W}px;height:{ih:.0f}px"><img src="{src}" style="left:{x0}px;width:{iw}px"><svg width="{W}" height="{ih:.0f}">'; lab=''
    for lado,l in (('l',L),('r',R)):
        l.sort(key=lambda q:q[1]); g=36; ys=[q[1] for q in l]
        for _ in range(200):
            for i in range(1,len(ys)):
                if ys[i]-ys[i-1]<g: d=(g-ys[i]+ys[i-1])/2; ys[i]+=d; ys[i-1]-=d
            if ys: ys[0]=max(ys[0],14); ys[-1]=min(ys[-1],ih-14)
        for (x,y,c,t,az),yy in zip(l,ys):
            xl=118 if lado=='l' else W-118; s+=f'<path d="M{xl},{yy:.1f}L{x:.1f},{y:.1f}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="2.6"/>'
            lab+=f'<div class="lb {lado}" style="top:{yy-10:.1f}px">'+(f'<b class="cd">{c}</b>' if c else '')+f'<span{" class=az" if az else ""}>{t}</span></div>'
    return s+'</svg>'+lab+'</div>'
passos=json.load(open('passos.json'))
def separe(m):
    pl=lambda k,a,b:f'{n(k)} {a if n(k)==1 else b}'
    imp_=f'{COD[IMP[m][0]]} a {COD[IMP[m][-1]]}, {len(IMP[m])} peças'
    ac={'casa':[pl('casa_vidro_a','vidro A','vidros A'),pl('casa_vidro_b','vidro B','vidros B'),pl('casa_vidro_c','vidro C','vidros C'),pl('casa_vidro_d','vidro D','vidros D'),f"{n('casa_guarda_lateral')+n('casa_guarda_ponta')} guarda-corpos",'água da piscina'],'torre':[f"{n('torre_vidro_frente_esq')+n('torre_vidro_frente_dir')} vidros das varandas",f"{n('torre_vidro_12')+n('torre_vidro_11')} vidros das janelas",'vitrine','água da piscina'],'morro':['água do lago']}[m]
    ot={'casa':['grama G1',f"{n('arvore_6')} árvores altas",f"{n('arvore_4')} árvores baixas",'15 torrões de 8 mm','3 pessoas','1 carro'],'torre':['grama G2',f"{n('arvore_3')} árvores baixas",'5 torrões de 8 mm','4 pessoas'],'morro':[f"{n('mata')} torrões de 7 mm"]}[m]
    J=lambda l:(lambda t:t[0].upper()+t[1:])((', '.join(l[:-1])+' e '+l[-1]) if len(l)>1 else l[0])
    return f'<h2 class="sh">Separe antes de começar</h2><div class="sp"><div><b>Impressas</b><p>{imp_}</p></div><div><b>Acrílico</b><p>{J(ac)}</p></div><div><b>Paisagismo e figuras</b><p>{J(ot)}</p></div></div>'
def cods(t):
    import re; return re.sub(r'\[(\w+)\]',lambda m:COD.get(m.group(1),m.group(1)),t)
for m in('casa','torre','morro'):
    q=passos[m]
    im=jpg(f'{HD}/trio_{m}.png',f'final_{m}.jpg',bg=MC[m],q=90,fade=True); esc='#2A2032' if m=='casa' else '#FFFDF1'
    nac=sum(n(k) for k in ACR if k.startswith(m)); alt={'casa':'22 × 20 × 8 cm','torre':'15 × 15 × 22 cm','morro':'22 × 20 × 4 cm'}[m]
    pg[0]+=1; P.append(f'<section class="p cheia" style="background:{MC[m]};color:{esc}"><div class="ft"><h2>{MN[m]}</h2><p>{q["resumo"]}</p></div><img class="{"alta" if m=="torre" else "larga"}" src="{im}"><div class="esp"><div><span>Tamanho</span>{alt}</div><div><span>Impressas</span>{len(IMP[m])} peças</div><div><span>Acrílico</span>{nac} {"peça" if nac==1 else "peças"}</div></div><p class="leg">Imagem final sugerida</p></section>')
    pagina('Vista explodida',explodida(m,q['rotulos'])+f'<p class="nt" style="margin-top:4px">{cods(q["nota"])}</p>'+separe(m),mod=m)
    ps=q['passos']; por=4
    for a in range(0,len(ps),por):
        h='<div class="ps">'
        for i,z in enumerate(ps[a:a+por]): h+=f'<div><img src="{jpg(f"{DG}/{z["img"]}.png",z["img"]+".jpg",larg=1000)}"><h4><i>{a+i+1}</i>{z["t"]}</h4><p class="pc">{cods(z["p"]).replace("{mata}",str(n("mata")))}</p><p>{cods(z["d"])}</p></div>'
        h+='</div>'
        if a+por>=len(ps): h+='<div class="av cf"><b>Confira antes de expor</b><ul class="ck">'+''.join(f'<li>{x}</li>' for x in q['confere'])+'</ul></div>'+(f'<p class="nt">{passos["fim"]["transporte"]}</p>' if m=='morro' else '')
        pagina('Montagem',h,mod=m)
# ---- moldes da grama em tamanho real ----
def molde(k,rot):
    pol,w,h,t=contorno(O[k])
    if rot:
        from shapely.affinity import rotate,translate
        pol=rotate(pol,-90,origin=(0,0)); a=pol.bounds; pol=translate(pol,-a[0],-a[1]); w,h=h,w
    g=pol.geoms if hasattr(pol,'geoms') else [pol]; d=''.join('M'+'L'.join(f'{x:.2f},{h-y:.2f}' for x,y in r.coords)+'Z' for q in g for r in [q.exterior,*q.interiors])
    return f'<svg width="{w+2}mm" height="{h+2}mm" viewBox="-1 -1 {w+2} {h+2}" style="display:block;margin:0 auto"><path d="{d}" fill="#dfe9cf" fill-rule="evenodd" stroke="#2A2032" stroke-width=".25"/></svg>'
for k,rot,m in(('casa_grama',True,'casa'),('torre_grama',False,'torre')):
    pg[0]+=1; P.append(f'<section class="p"><div style="padding-top:34px;display:flex;justify-content:space-between;align-items:end"><div><h3 style="margin:0;font-size:20px">Molde {COD[k]}: grama da {"casa" if m=="casa" else "torre"}</h3><p>Imprima esta página em 100%. A barra ao lado deve medir 50 mm.</p></div><svg width="52mm" height="8mm" viewBox="-1 0 52 8"><path d="M0,1V6M50,1V6M0,3.5H50" stroke="#2A2032" stroke-width=".4" fill="none"/></svg></div><div style="margin:22px -52px 0">{molde(k,rot)}</div><footer><img src="img/simbolo.png"><span>Prenda o molde sobre o papel cartão, com a face verde para cima, e corte pelo contorno. Nos furos das árvores, faça um X.</span><span class="n">{pg[0]+1}</span></footer></section>')
capa=jpg(f'{HD}/capa.png','capa_manual.jpg',bg='#5F6CB3',q=90,fade=True)
css='''@font-face{font-family:Bastia;src:url(fontes/bastia-bold.ttf)}@font-face{font-family:Inter;font-weight:400;src:url(fontes/Inter-Regular.ttf)}@font-face{font-family:Inter;font-weight:500;src:url(fontes/Inter-Medium.ttf)}@font-face{font-family:Inter;font-weight:600;src:url(fontes/Inter-SemiBold.ttf)}@font-face{font-family:Inter;font-weight:700;src:url(fontes/Inter-Bold.ttf)}@page{size:794px 1123px;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font:400 13.5px/1.45 Inter,sans-serif;color:#2A2032;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.p{width:794px;height:1123px;position:relative;overflow:hidden;break-after:page;background:#FFFDF1;padding:0 52px}.p:last-child{break-after:auto}
header{display:flex;justify-content:space-between;align-items:baseline;padding-top:46px;padding-bottom:12px;border-bottom:2px solid #2A2032}header b{font:400 30px/1.1 Bastia,Georgia,serif}header span{font-weight:600}
.corpo{padding-top:20px}footer{position:absolute;left:52px;right:52px;bottom:26px;display:flex;align-items:center;gap:8px;font-size:12px}footer img{height:16px}.n{margin-left:auto;font-weight:600}
h3{font-size:17px;font-weight:600;margin:22px 0 8px}.in{font-size:14.5px}
.tb{width:100%;border-collapse:collapse;margin-top:8px}.tb th{text-align:left;font-size:11.5px;font-weight:600;padding:5px 8px 5px 0;border-bottom:1.5px solid #2A2032}.tb td{padding:6px 8px 6px 0;border-bottom:1px solid rgba(42,32,50,.16);vertical-align:top}.pe td{padding:5px 8px 5px 0;font-size:12.5px;line-height:1.35}.tb b{font-weight:600}.tb small{font-size:11.5px;color:#6d5f6b}
.cr{display:inline-block;width:11px;height:11px;border-radius:50%;border:1px solid rgba(42,32,50,.35);margin-right:5px;vertical-align:-1px}
.cd{display:inline-block;min-width:28px;text-align:center;font-weight:700;font-size:12px;background:#2A2032;color:#FFFDF1;border-radius:5px;padding:1px 5px;line-height:1.45}td.cd{display:table-cell;background:none;color:#5F6CB3;text-align:left;font-size:13px;padding-left:0}
.et{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}.et div{border-radius:12px;padding:16px 14px 14px;background:#5F6CB3;color:#FFFDF1}.et div:nth-child(2){background:#AE4261}.et div:nth-child(3){background:#F07C56;color:#2A2032}.et div:nth-child(4){background:#F7AB3E;color:#2A2032}.et i{font:400 26px/1 Bastia,serif;display:block;margin-bottom:8px}.et b{font-weight:600;font-size:15px;line-height:1.2;display:block;margin-bottom:5px}.et p{font-size:12.8px;line-height:1.4}
.av{margin-top:22px;background:#FCF2CE;border-radius:12px;padding:15px 18px}.av b{font-weight:600}.av p{margin-top:3px}
.acs{display:flex;flex-wrap:wrap;gap:16px 26px;margin-top:18px;align-items:flex-start}.at span{display:block;color:#6d5f6b;font-size:12.5px;margin:2px 0 6px}.at b{font-weight:600}.ac text{font:600 11.5px Inter,sans-serif;fill:#2A2032}.ac svg{display:block}
.ex{position:relative}.ex img{position:absolute;top:0}.ex svg{position:absolute;inset:0}.ex path{stroke:#2A2032;stroke-width:.8;fill:none;opacity:.6}.ex circle{fill:#AE4261}.lb{position:absolute;width:122px;font-size:12px;line-height:1.22;display:flex;gap:6px;align-items:flex-start}.lb.l{left:0;justify-content:flex-end;text-align:right;flex-direction:row-reverse;padding-right:6px}.lb.r{right:0;padding-left:6px}.lb.l{flex-direction:row;text-align:left;justify-content:flex-start}
.nt{margin-top:14px}.sh{font-size:18px;margin-top:26px;border-top:2px solid #2A2032;padding-top:16px}.sp{display:grid;grid-template-columns:.75fr 1.2fr 1.2fr;gap:22px;margin-top:10px}.sp b{font-weight:600;font-size:15px}.co td{padding:7px 10px 7px 0}.az{color:#4a57a8;font-weight:600}
.ps{display:grid;grid-template-columns:1fr 1fr;gap:20px 26px}.ps img{width:100%;display:block;border-radius:12px;background:#fff}.ps h4{font-size:16px;font-weight:600;line-height:1.2;margin:10px 0 3px;display:flex;gap:9px;align-items:center}.ps h4 i{flex:none;font-style:normal;width:25px;height:25px;border-radius:50%;background:#F7AB3E;display:grid;place-items:center;font-size:14px;font-weight:700}.pc{color:#5F6CB3;font-weight:600;font-size:12.8px;margin-bottom:3px}
.cheia{padding:0}.cheia img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.ft{position:absolute;left:52px;top:56px;right:52px}.ft h2{font:400 52px/1.04 Bastia,Georgia,serif}.ft p{font-size:17px;margin-top:12px;max-width:520px}.leg{position:absolute;left:52px;bottom:40px;font-weight:600}
.bi{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:20px}.bi b{font-weight:700;font-size:16px;color:#AE4261}.bi p{margin-top:2px}
.ar td{font-size:11.8px;padding:3.4px 7px 3.4px 0}.ar small{font-size:10.8px}.gr td{font-weight:700;padding-top:11px;font-size:13px;border-bottom:1.5px solid #2A2032}
.cheia .larga{inset:auto;left:0;top:250px;width:794px;height:auto}.cheia .alta{inset:auto;left:97px;top:168px;width:600px;height:auto}.esp{position:absolute;left:52px;right:52px;bottom:84px;display:flex;gap:48px;font-size:21px;font-weight:600}.esp span{display:block;font-size:13px;font-weight:500}
.cf ul{margin-top:9px;font-size:13.5px;gap:7px}.cf .ck li{padding-left:26px}.cf .ck li:before{width:14px;height:14px;background:#FFFDF1}
.ck{list-style:none;display:grid;gap:12px;font-size:15px}.ck li{padding-left:32px;position:relative}.ck li:before{content:"";position:absolute;left:0;top:2px;width:17px;height:17px;border:2px solid #5F6CB3;border-radius:5px}'''
cp=f'<section class="p cheia" style="background:#5F6CB3;color:#FFFDF1"><img src="{capa}" style="inset:auto;left:-196px;top:480px;width:975px;height:auto"><div style="position:absolute;left:52px;top:52px;display:flex;align-items:center;gap:13px"><img src="img/simbolo_creme.png" style="position:static;width:auto;height:44px"><img src="img/nome_creme.png" style="position:static;width:auto;height:26px"></div><div class="ft" style="top:138px"><h2 style="font-size:78px">Guia de montagem</h2><p style="font-size:20px;line-height:1.4">Residência 1:100, torre 1:200 e loteamento 1:1000, do arquivo de impressão à maquete pronta</p></div></section>'
open('manual.html','w').write(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Guia de montagem das maquetes · Lumina Lab</title><style>{css}{lista.CSS}</style></head><body>{cp}{"".join(P)}</body></html>'); print('paginas',len(P)+1,'acrilico',tot,'com pelicula',film)
