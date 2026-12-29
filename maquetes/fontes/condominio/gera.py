"""Condomínio 1:300: peças para impressão, corte e paisagismo."""
from dados import *
N='Condomínio'; r=lambda q:R(*q)
# ================= base
b=Peca('cond_base',N+' · Base',WOOD,camada='0.25',ench=12,par='  param h = 10 mm in 10..16 mm "Altura da base"\n')
b.raw(f'''  // Corpo da base.
  sketch base_plan on xy {{ outline = rect(220 mm, 200 mm, corner: 6 mm) }}
  slab = extrude(base_plan, h)
  // Quina superior suave.
  rim = chamfer(edges(slab.top, slab.sides), 1 mm)
  // Rebaixo da placa de identificação.
  sketch plate_plan on xy(h) {{ plate = rect(110.6 mm, 14.6 mm, center: [0, -87 mm], corner: 2.3 mm) }}
  plate_slot = cut(plate_plan, depth: 1.2 mm)
  // Rebaixo que centraliza o terreno.
  sketch tray_plan on xy(h) {{ tray = rect(212.6 mm, 172.6 mm, center: [0, 10 mm]) }}
  tray = cut(tray_plan, depth: {n(TR)})
  // Continuação dos furos das árvores.
  sketch big_plan on xy(h - {n(TR)}) {{ holes = repeat(circle(d: 3 mm), at: [{', '.join(pt(p) for p in ARVG)}]) }}
  big_holes = cut(big_plan, depth: 3.6 mm)
  sketch small_plan on xy(h - {n(TR)}) {{ holes = repeat(circle(d: 2.5 mm), at: [{', '.join(pt(p) for p in ARVP)}]) }}
  small_holes = cut(small_plan, depth: 3.6 mm)
  frame plate_seat = place(origin: [0, -87 mm, h - 1.2 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame piso = place(origin: [0, 0, h - {n(TR)}], z: [0, 0, 1], x: [1, 0, 0])''').fim('slab.bottom')
# ================= placa
for f,t,c,k in(('placa','Placa',WHITE,'  // Placa; as letras e a marca entram por cima, em outra cor.\n  sketch plan on xy { outline = rect(110 mm, 14 mm, corner: 2 mm) }\n  plate = extrude(plan, 2 mm)'),
               ('letras','Letras da placa',BROWN,'  // Letras em relevo, na segunda cor.\n  sketch plan on xy(2 mm) { words = text("CONDOMÍNIO 1:300", height: 4 mm, font: bold, at: [-51 mm, -2 mm]) }\n  letters = extrude(plan, 0.6 mm)'),
               ('marca','Marca na placa',BROWN,'  // Marca em relevo, em peça própria: pode ser retirada sem mexer no resto.\n  sketch plan on xy(2 mm) { mark = import("lumina_lab.svg", width: 36.1 mm, at: [33 mm, 0]) }\n  mark = extrude(plan, 0.6 mm)')):
    Peca('cond_'+f,f'{N} · {t}',c,camada='0.1',peca='cond_placa').raw(k).fim('plate.bottom' if f=='placa' else None)
# ================= terreno, uma peca em quatro cores trocadas por altura
furos=[C(x,y,DG) for x,y in ARVG]+[C(x,y,DP) for x,y in ARVP]
cegos=[C(x,y,2.1) for x,y in SOL]+[RC(x,y,2.4,2.0) for x,y,_ in CANC]
bal=[RC(BAL[0],y,1.8,1.8) for y in(BAL[1]+.7,BAL[2]-.7)]
agua=[r(PISC),C(*INF)]+[r(q) for q in PCASA]
fundo=[r(grow(PISC,-.8)),C(INF[0],INF[1],INF[2]-1.6)]+[r(grow(q,-.8)) for q in PCASA]
acesso=[(c+a,21.9,c+b_,e) for c,(a,b_,e) in zip(LOTES,ACESSO)]
soleira=[(c+q[0],q[1],c+q[2],q[3]) for c,s in zip(LOTES,SOLEIRA) for q in s]
pisante=[(c+a,y,c+b_,y+1.7) for c,(a,b_,ys) in zip(LOTES,PISANTE) for y in ys]
calcada=[r(q) for q in CALC]+[r(ILHA)]+[r(q) for q in acesso+soleira+pisante+CAMINHO+DCASA]+[r(DECKC),r(PSALAO),r(MEIOQ),r(MEIOA),C(*PRACA,15)]
sebe=[r(q) for q in SEBE+SEBEF]
canteiro=[C(*PRACA,5.4)]
vazado=[r(QUADRA),r(AREIA)]+agua
t1=Peca('cond_terreno',N+' · Terreno, fundo das piscinas',BLUE,peca='cond_terreno')
t1.add('slab','Chapa do terreno; o azul aparece no fundo das piscinas.',0,T1,[r(SITIO)],furos).pe('slab')
t1.cutz('deep','Profundidade das piscinas; a borda apoia o acrílico.',T1,.8,fundo).cutz('court','Rebaixo da quadra.',T1,1.2,[r(QUADRA)]).cutz('sockets','Encaixes dos guarda-sóis, das cancelas e do balanço.',T1,1.0,cegos+bal)
CHAO=lambda x,y: any(q[0]<=x<=q[2] and q[1]<=y<=q[3] for q in CALC+[ILHA])   # arvore na calcada ou na grama
def lugar(nome,l):
    for i,(x,y,z,a) in enumerate(l): t1.frame(f'{nome}_{i}',(x,y,z),x=(math.cos(math.radians(a)),math.sin(math.radians(a)),0))
lugar('jardim',[(x,y,T2+.7,(i*67)%360) for i,(x,y) in enumerate(ARVG)]); lugar('rua',[(x,y,W if CHAO(x,y) else T2+.7,(i*49)%360) for i,(x,y) in enumerate(ARVP)])
lugar('arbusto',[(x,y,T2+.6,(i*83)%360) for i,(x,y) in enumerate(ARB)]); lugar('pessoa',PESSOAS); [lugar('carro_'+k,v) for k,v in CARROS.items()]
lugar('sol',[(x,y,W,0) for x,y in SOL]); lugar('trave',[(sum(GOLX)/2,y,3.2,0) for y in GOL]); lugar('cancela',[(x,y,W,0 if l<0 else 180) for x,y,l in CANC]); lugar('portao',[(*q,0) for q in PORTOES])
lugar('miolo_moderna',[(LOTES[0]-4.25,49.5,W+H,0),(LOTES[4]+4.25,49.5,W+H,0)]); lugar('miolo_em_l',[(LOTES[2]-5.5,53,W+H,0)]); lugar('agua_casa',[(c+1,82.3,T1,0) for c in LOTES]); lugar('agua_infantil',[(INF[0],INF[1],T1,0)])
t1.frame('vidro_salao',(-76,-28,W),z=(0,-1,0))
t1.fim('slab.bottom')
Peca('cond_terreno_verde',N+' · Terreno, camada da grama',GRASS,peca='cond_terreno').add('lawn','Camada verde, por baixo da grama em pó.',T1,T2,[r(SITIO)],furos+cegos+bal+agua+[r(QUADRA)]).fim()
ch=Peca('cond_terreno_calcada',N+' · Terreno, calçadas e decks',STONE,peca='cond_terreno')
ch.add('walks','Calçadas, acessos, decks e bordas.',T3,W,calcada+sebe,furos+cegos+vazado+canteiro+[r(grow(SALAO,.25))])
faixa=[(x,6.6,x+6,7.4) for x in range(-104,56,12)]+[(98,6.6,104,7.4)]+[(x,-7.6,x+1.8,-4.4) for x in[63.2+3.4*i for i in range(10)]]+[(78.6,-19,79.4,-12)]
ch.add('marks','Faixas da rua e travessia de pedestres.',T3,T3+.2,[r(q) for q in faixa])
j=.5; jun=[(x-j/2,18.8,x+j/2,21.6) for x in range(-102,106,6)]+[(x-j/2,-7.6,x+j/2,-4.8) for x in range(-102,58,6)]+[(58.6,y-j/2,61.4,y+j/2) for y in range(-72,-8,6)]+[(96.6,y-j/2,99.4,y+j/2) for y in range(-72,-8,6)]
jun=[q for q in jun if not any(q[0]-1.6<x<q[2]+1.6 and q[1]-1.6<y<q[3]+1.6 for x,y in ARVP)]
ch.cutz('joints','Juntas das calçadas.',W,W-.4,[r(q) for q in jun])
dk=[(x-j/2,-72.4,x+j/2,-33.6) for x in range(-99,-28,6)]+[(-103.4,y-j/2,-27.6,y+j/2) for y in range(-69,-34,6)]
dentro_ag=[r(grow(PISC,1.4)),C(INF[0],INF[1],INF[2]+2.8)]+[C(x,y,4.6) for x,y in SOL+MESA]+[R(x-.6,ESPY-.6,x+2.6,ESPY+6.6) for x in ESPR]
ch.cutz('deck_joints','Juntas do deck do clube.',W,W-.4,[r(q) for q in dk],dentro_ag)
dc=[(c+x-j/2,73.6,c+x+j/2,90.4) for c in LOTES for x in(-7.4,9.4)]+[(c-8.4,y-j/2,c+10.4,y+j/2) for c in LOTES for y in(75.6,88.8)]
ch.cutz('yard_joints','Juntas do deck das casas.',W,W-.4,[r(q) for q in dc]).fim()
gr=Peca('cond_terreno_grafite',N+' · Terreno, ruas e miolos das casas',GRAPH,peca='cond_terreno')
gr.add('road','Ruas; por baixo das calçadas a camada continua.',T2,T3,[r(q) for q in RUA]+calcada+sebe,furos+cegos+vazado+canteiro)
mi={}
for i in range(5): mi.setdefault(ALTN[i],[]).extend(r(q) for q in nucleo(i))
for k,(h,q) in enumerate(mi.items()): gr.add(f'core{k}','Miolos: preenchem as casas e aparecem como vidro nas janelas.',W,W+h,q)
c2=LOTES[1]; gr.add('attic','Miolo do sótão da casa de duas águas.',W+16.5,W+22.2,[R(c2+3,37.45,c2+7,70.55)])
c4=LOTES[3]; gr.add('pins','Pinos que centralizam o telhado cerâmico.',W+16.9,W+19.2,[C(c4,45,2.2),C(c4,61,2.2)])
g=GUAR; gr.add('gate_core','Miolo da guarita.',W,W+8.7,[R(g[0]+T+F,g[1]+T+F,g[2]-T-F,g[3]-T-F)])
gr.add('gate_walls','Muros que sustentam a marquise.',W,W+HP,[r(q) for q in PORT])
gr.add('hedge_core','Muretas das cercas-vivas, que depois recebem a espuma.',W,W+HS,[r(q) for q in SEBE]).add('front_core','Mureta da frente.',W,W+HSF,[r(q) for q in SEBEF])
gr.add('tables','Mesas do deck.',W,W+2.2,[C(x,y,3.4) for x,y in MESA])
gr.add('benches','Bancos da praça.',W,W+1.5,[RC(PRACA[0]+5.5*math.cos(math.radians(a)),PRACA[1]+5.5*math.sin(math.radians(a)),1.4,4.4,0,a) for a in(45,135,225,315)])
x0=ESPR[0]
gr.ext('lounger','Espreguiçadeiras, com o encosto inclinado.',f'yz({n(x0)})',2,[G([(ESPY,W),(ESPY+6,W),(ESPY+6,W+2.2),(ESPY+4.2,W+.8),(ESPY,W+.8)])])
gr.raw(f'  loungers = repeat(lounger, at: [{", ".join(pt((x,0,0)) for x in ESPR)}])').fim()
# ================= quadra
q=grow(QUADRA,-.2); qd=Peca('cond_quadra',N+' · Quadra',BLUE,peca='cond_quadra')
pg=[RC(x,y,1.6,1.6) for y in GOL for x in(GOLX[0]+.6,GOLX[1]-.6)]
qd.add('court','Quadra; a borda fica azul.',1.2,3.0,[r(q)]).pe('court').cutz('sockets','Encaixes das traves.',3.0,1.8,pg).fim('court.bottom')
A=(-15.4,-67,7.4,-17)
Peca('cond_quadra_piso',N+' · Quadra, área de jogo',CLAY,peca='cond_quadra').add('court','Área de jogo.',3.0,3.2,[r(A)]).fim()
l=.6; X0,Y0,X1,Y1=A; my=(Y0+Y1)/2; mx=(X0+X1)/2
Peca('cond_quadra_linhas',N+' · Quadra, linhas',WHITE,peca='cond_quadra').add('lines','Linhas da quadra.',3.2,3.4,[R(X0,Y0,X1,Y0+l),R(X0,Y1-l,X1,Y1),R(X0,Y0,X0+l,Y1),R(X1-l,Y0,X1,Y1),R(X0,my-l/2,X1,my+l/2),R(mx-6,Y0,mx-6+l,Y0+9),R(mx+6-l,Y0,mx+6,Y0+9),R(mx-6,Y0+9-l,mx+6,Y0+9),R(mx-6,Y1-9,mx-6+l,Y1),R(mx+6-l,Y1-9,mx+6,Y1),R(mx-6,Y1-9,mx+6,Y1-9+l),f'({C(mx,my,10)} - {C(mx,my,10-2*l)})']).fim()
# trave, deitada na mesa; desenhada em pe, no plano da linha de fundo
gx=(GOLX[1]-GOLX[0])/2
Peca('cond_trave',N+' · Trave',WHITE).ext('goal','Trave de futebol; os pés entram nos furos da quadra.','xz(-0.6 mm)',1.2,[R(-gx,-1.3,-gx+1.2,6.6),R(gx-1.2,-1.3,gx,6.6),R(-gx,5.4,gx,6.6)]).fim('goal.back')
# ================= casas
def friso(x0,y0,x1,y1,larg=.6,seg=7.,solido=.9):
    """Friso interrompido: trechos curtos, que a impressora cobre sem ceder."""
    if x0>x1: x0,x1=x1,x0
    h=abs(x1-x0)>=abs(y1-y0); a,b=(x0,x1) if h else (y0,y1); k=max(1,round((b-a)/(seg+solido))); p=(b-a+solido)/k
    return [((a+i*p,y0,a+i*p+p-solido,y0+larg) if h else (x0,a+i*p,x0+larg,a+i*p+p-solido)) for i in range(k)]
def parapeito(p,q,z,alt=1.,esp=1.):
    p.add('parapet','Platibanda.',z,z+alt,[r(q)],[r(grow(q,-esp))])
def moderna(i,k,e):
    """k numero da casa; e = 1 garagem a esquerda, -1 a direita"""
    cx=LOTES[i]; X=lambda *q:cx_(cx,e,*q); XR=lambda *q:r(X(*q)); jx=lambda qs:[X(*q) for q in qs]
    lado=('direita','esquerda') if e>0 else ('esquerda','direita'); fx=lambda a:cx+e*a
    p=Peca(f'cond_casa{k}_terreo',f'{N} · Casa {k}, térreo',WHITE); z=W
    p.add('slab','Laje do térreo, que também cobre a garagem.',z+H-1.6,z+H,[XR(-17,33,8.5,72),XR(-17,35.4,17,72)])
    p.add('walls','Paredes do térreo.',z,z+H-1.5,[XR(*q) for q in TERREO[0]],[XR(*q) for q in dentro(TERREO[0],T)])
    p.add('garage_wall','Muro da garagem aberta.',z,z+H-1.5,[XR(-16.5,37.2,-15.1,58.1)])
    vao(p,'front','Vidros e porta da frente.','frente',38,[q for q in jx(panos(3.4,14.8,z+.8,z+8,3))+[X(-1.4,z+.8,1.8,z+7.6)]])
    vao(p,'side','Vidros da lateral.',lado[0],fx(16.5),panos(42,52,z+.8,z+8,2)+panos(57,68,z+.8,z+8,2))
    vao(p,'back','Portas de vidro para a piscina.','fundo',72,jx(panos(1,14,z+.8,z+8,3))+[X(-12.6,z+3,-6,z+8)])
    vao(p,'garage_side','Janela dos fundos.',lado[1],fx(-16.5),[(62,z+3,68,z+8)])
    p.cutz('pins','Furos dos pinos do miolo de cima.',z+H,z+H-1.7,[C(fx(-10.25),49.5,2.7),C(fx(1.75),49.5,2.7)])
    p.cutz('line','Friso da platibanda, nos trechos que ficam à vista.',z+H,z+H-.4,[XR(*q) for q in friso(9.6,36.4,14.4,36.4)+friso(15.4,36.4,15.4,71)+friso(-14.4,70.4,14.4,70.4)+friso(-16,67.2,-16,71)])
    p.fim('slab.top')
    # pavimento de cima: madeira ripada, cobertura branca
    z=W+H; pe=f'cond_casa{k}_superior'; s=Peca(pe,f'{N} · Casa {k}, pavimento superior',WOOD,peca=pe); o=X(-17,33,8.5,66)
    s.add('walls','Paredes do pavimento superior.',z,z+9.6,[r(o)],[r(grow(o,-T))])
    js=lambda q:[(min(a[0] for a in q),q[0][1],max(a[2] for a in q),q[0][3])]
    f1=jx(panos(-14.6,-6.4,z+2,z+8.2,2)); f2=jx(panos(-4,6,z+2,z+8.2,2)); d1=panos(38,46,z+2,z+8.2,2); d2=panos(52,62,z+2,z+8.2,2); b1=jx(panos(-14,-5,z+2,z+8.2,2)); b2=jx(panos(-2,5.6,z+2,z+8.2,2)); l1=panos(40,45,z+4,z+8.2,1); l2=panos(54,61,z+4,z+8.2,2)
    vao(s,'front','Janelas da frente.','frente',33,f1+f2); vao(s,'back','Janelas dos fundos.','fundo',66,b1+b2)
    vao(s,'side','Janelas voltadas para o terraço.',lado[0],fx(8.5),d1+d2); vao(s,'far_side','Janelas da outra lateral.',lado[1],fx(-17),l1+l2)
    a0,a1=o[0],o[2]; g0,g1=z-.05,z+9.65
    vao(s,'front_slats','Ripado da frente.','frente',33,ripas(a0,a1,g0,g1,1.7,js(f1)+js(f2)),.4); vao(s,'back_slats','Ripado dos fundos.','fundo',66,ripas(a0,a1,g0,g1,1.7,js(b1)+js(b2)),.4)
    vao(s,'side_slats','Ripado da lateral.',lado[0],fx(8.5),ripas(33,66,g0,g1,1.7,js(d1)+js(d2)),.4); vao(s,'far_slats','Ripado da outra lateral.',lado[1],fx(-17),ripas(33,66,g0,g1,1.7,js(l1)+js(l2)),.4)
    s.cutz('relief','Alívio na primeira camada, para entrar no miolo.',z+.4,z-.05,[r(grow(o,-T+.3))]).fim('walls.bottom')
    c=Peca(f'cond_casa{k}_cobertura',f'{N} · Casa {k}, cobertura',WHITE,peca=pe); o=grow(o,.3)
    c.add('roof','Laje da cobertura.',z+9.6,z+10.6,[r(o)]); parapeito(c,o,z+10.6)
    c.add('units','Claraboia e condensadoras.',z+10.5,z+11.4,[XR(-12,54,-5,59),XR(1,58,2.6,60.4),XR(4,58,5.6,60.4)]).fim()
moderna(0,1,1); moderna(4,5,-1)
def miolo(f,nome,w,d,px): Peca(f,nome,GRAPH,ench=10).add('block','Miolo que aparece como vidro nas janelas.',0,8.6,[RC(0,0,w,d)]).add('pins','Pinos que centralizam a peça na laje.',-1.2,.1,[C(-px,0,2.2),C(px,0,2.2)]).fim('block.top')
miolo('cond_miolo_moderna',N+' · Miolo das casas 1 e 5',25.5-2*(T+F),33-2*(T+F),6)
# casa 2: duas aguas
cx=LOTES[1]; z=W; p=Peca('cond_casa2_corpo',N+' · Casa 2, paredes',WHITE); X=lambda *q:(cx+q[0],q[1],cx+q[2],q[3]); jx=lambda qs:[X(*q) for q in qs]
p.add('walls','Paredes da casa.',z,z+17,[r(X(*q)) for q in TERREO[1]],[r(X(*q)) for q in dentro(TERREO[1],T)])
for nm,y in(('front_gable',36),('back_gable',72-T)): p.ext(nm,'Oitão.',f'xz({n(-y)})',T,[G([(cx-7,z+16.9),(cx-7,z+17),(cx+5,z+26),(cx+17,z+17),(cx+17,z+16.9)])],mais=', down: true')
p.add('garage','Garagem lateral.',z,z+8.5,[r(X(-17.6,44,-6.9,66))],[r(X(-16.4,45.2,-7,64.8))]).add('garage_roof','Laje da garagem.',z+8.4,z+9.6,[r(X(-17.9,43.7,-6.9,66.3))])
vao(p,'front','Vidros e porta da frente.','frente',36,jx(panos(-4.6,1.8,z+1,z+8,2)+[(3.4,z+1,6.6,z+7.6)]+panos(8.2,14.6,z+1,z+8,2)+panos(-3.6,2.8,z+11,z+16,2)+panos(7.2,13.6,z+11,z+16,2)+[(3.6,z+19,6.4,z+22)]))
vao(p,'side','Janelas da lateral.','direita',cx+17,panos(41,51,z+1,z+8,2)+panos(56,67,z+1,z+8,2)+panos(42,50,z+11,z+15.6,2)+panos(58,66,z+11,z+15.6,2))
vao(p,'far_side','Janelas acima da garagem.','esquerda',cx-7,panos(46,52,z+11,z+15.6,2)+panos(58,64,z+11,z+15.6,2))
vao(p,'back','Portas de vidro e janelas dos fundos.','fundo',72,jx(panos(-3,13,z+1,z+8,4)+panos(-3.6,2.8,z+11,z+16,2)+panos(7.2,13.6,z+11,z+16,2)))
p.cut('door_seat','Rebaixo do portão.',f'xz({n(-43.95)})',.55,[r(X(-16.7,z-.05,-7.9,z+8.1))]).cutz('relief','Alívio na primeira camada, para entrar no miolo.',z+.4,z-.05,[r(grow(X(*dentro(TERREO[1],T)[0]),.3))]).fim('walls.bottom')
def telha(x0,z0,x1,z1,k,s=.35):
    """perfil em degraus de telha, do beiral para a cumeeira"""
    o=[]; dx,dz=(x1-x0)/k,(z1-z0)/k; m=math.hypot(dx,dz); nx,nz=(-dz/m,dx/m) if dx>0 else (dz/m,-dx/m)
    for i in range(k): o+=[(x0+i*dx+nx*s,z0+i*dz+nz*s),(x0+(i+1)*dx,z0+(i+1)*dz)]
    return o
e=2.2; za=z+17-e*.75+.1; zc=z+26.1; esp=1.7
esq=telha(cx-7-e,za+esp,cx+5,zc+esp,7); dir_=[(2*(cx+5)-a,b_) for a,b_ in esq][::-1]
Peca('cond_casa2_telhado',N+' · Casa 2, telhado de duas águas',GRAPH,paredes=3).ext('roof','Duas águas com beiral; impresso em pé.','xz(-34 mm)',40,[G([(cx-7-e,za)]+esq+dir_[1:]+[(cx+17+e,za),(cx+5,zc)])],mais=', down: true').fim('roof.front')
# casa 3: em L, volume de pedra e pergolado
cx=LOTES[2]; p=Peca('cond_casa3_terreo',N+' · Casa 3, térreo',WHITE); z=W
p.add('slab','Laje do térreo com marquise.',z+H-1.6,z+H,[r(X3) for X3 in[(cx-17,36,cx+17,72)]])
p.add('walls','Paredes do térreo.',z,z+H-1.5,[r((cx+q[0],q[1],cx+q[2],q[3])) for q in TERREO[2]],[r((cx+q[0],q[1],cx+q[2],q[3])) for q in dentro(TERREO[2],T)])
p.add('post','Pilar da marquise.',z,z+H-1.5,[R(cx-16.7,36.4,cx-14.9,38.2)])
X=lambda *q:(cx+q[0],q[1],cx+q[2],q[3]); jx=lambda qs:[X(*q) for q in qs]
vao(p,'front','Vidros e porta da frente.','frente',40,jx([(-2.1,z+.8,1.1,z+7.6)]+panos(3,15.2,z+.8,z+8,3)))
vao(p,'side','Vidros da lateral.','direita',cx+17,panos(44,56,z+.8,z+8,3)+panos(60,69,z+.8,z+8,2)); vao(p,'far_side','Janelas altas da garagem.','esquerda',cx-17,panos(50,56,z+4.6,z+8,2)+panos(60,66,z+4.6,z+8,2))
vao(p,'back','Portas de vidro para a piscina.','fundo',72,jx(panos(1,14,z+.8,z+8,3)+panos(-13,-5,z+3,z+8,2)))
p.cut('door_seat','Rebaixo do portão.',f'xz({n(-45.95)})',.55,[r(X(-14.9,z-.05,-6.1,z+8.1))])
PG=(5.6,41,16.6,67.6); PP=[(cx+x,y) for x in(PG[0]+1.3,PG[2]-1.3) for y in(PG[1]+1.3,PG[3]-1.3)]
p.cutz('pins','Furos dos pinos do miolo de cima.',z+H,z+H-1.7,[C(cx-10.5,53,2.7),C(cx-.5,53,2.7)]).cutz('post_seats','Encaixe dos pés do pergolado.',z+H,z+H-1,[C(x,y,2.2) for x,y in PP])
p.cutz('line','Friso da platibanda, no terraço.',z+H,z+H-.4,[r(X(*q)) for q in friso(5.4,37,14.4,37)+friso(15.4,37,15.4,71)+friso(-14.4,70.4,14.4,70.4)]).fim('slab.top')
z=W+H; o=X(-15,38,4,68); s=Peca('cond_casa3_superior',N+' · Casa 3, volume superior',STONE)
s.add('walls','Paredes do volume superior.',z,z+9.7,[r(o)],[r(grow(o,-T))]).add('roof','Laje da cobertura.',z+9.6,z+10.6,[r(grow(o,.3))]); parapeito(s,grow(o,.3),z+10.6)
s.add('units','Claraboia e condensadoras.',z+10.5,z+11.4,[r(X(-11,58,-5,63)),r(X(-1,60,.6,62.4))])
vao(s,'front','Janelas da frente.','frente',38,jx(panos(-12.8,-6.4,z+2,z+8.2,2)+panos(-4.6,1.8,z+2,z+8.2,2))); vao(s,'side','Portas do terraço.','direita',cx+4,panos(42,53,z+1,z+8.2,3)+panos(58,64,z+3,z+8.2,2))
vao(s,'far_side','Janelas da outra lateral.','esquerda',cx-15,panos(43,49,z+3,z+8.2,2)+panos(56,62,z+3,z+8.2,2)); vao(s,'back','Janelas dos fundos.','fundo',68,jx(panos(-12,-6,z+2,z+8.2,2)+panos(-4,2,z+2,z+8.2,2)))
s.cutz('relief','Alívio na primeira camada, para entrar no miolo.',z+.4,z-.05,[r(grow(o,-T+.3))]).fim('walls.bottom')
miolo('cond_miolo_em_l',N+' · Miolo da casa 3',19-2*(T+F),30-2*(T+F),5)
g=Peca('cond_pergolado',N+' · Casa 3, pergolado',WOOD); q=X(*PG); zt=z+7
g.add('beams','Vigas do pergolado, impressas de cabeça para baixo.',zt,zt+1.4,[r(q)],[r(grow(q,-1.4))])
g.add('slats','Ripas do pergolado.',zt,zt+1.4,[R(q[0]+.5,y,q[2]-.5,y+1.2) for y in[43.9+3.0*i for i in range(8)]]).add('pads','Reforço dos cantos.',zt,zt+1.4,[RC(x,y,2.6,2.6) for x,y in PP])
g.add('posts','Pés, que entram na laje.',z-.9,zt+.1,[C(x,y,1.8) for x,y in PP]).fim('beams.top')
# casa 4: quatro aguas
cx=LOTES[3]; z=W; p=Peca('cond_casa4_corpo',N+' · Casa 4, paredes',WHITE)
p.add('walls','Paredes da casa.',z,z+17.6,[r(X4) for X4 in[(cx-15,36,cx+15,70)]],[R(cx-13.8,37.2,cx+13.8,68.8)])
p.add('porch','Cobertura da varanda.',z+9,z+10.2,[R(cx-16,33,cx+2,36),R(cx-14.9,35.5,cx+1.9,36.2)]).add('porch_posts','Pilares da varanda.',z,z+9.1,[R(cx-15.8,33.2,cx-14.2,34.8),R(cx+.2,33.2,cx+1.8,34.8)])
X=lambda *q:(cx+q[0],q[1],cx+q[2],q[3]); jx=lambda qs:[X(*q) for q in qs]
vao(p,'front','Vidros e porta da frente.','frente',36,jx(panos(-12.8,-6.4,z+1,z+8,2)+[(-5,z+1,-1.8,z+7.6)]+panos(-12.6,-6.2,z+11.6,z+16.4,2)+panos(-3.2,3.2,z+11.6,z+16.4,2)+panos(6.2,12.6,z+11.6,z+16.4,2)))
for ld,fx,nm in(('direita',cx+15,'side'),('esquerda',cx-15,'far_side')): vao(p,nm,'Janelas da lateral.',ld,fx,panos(40,50,z+2.4,z+8,2)+panos(56,66,z+2.4,z+8,2)+panos(41,49,z+11.6,z+16.4,2)+panos(57,65,z+11.6,z+16.4,2))
vao(p,'back','Portas de vidro e janelas dos fundos.','fundo',70,jx(panos(-12,1,z+1,z+8,3)+panos(4.6,11.6,z+3,z+8,2)+panos(-12,-5,z+11.6,z+16.4,2)+panos(5,12,z+11.6,z+16.4,2)))
p.cut('door_seat','Rebaixo do portão.',f'xz({n(-35.95)})',.55,[r(X(4.5,z-.05,13.3,z+8.1))]).cutz('relief','Alívio na primeira camada, para entrar no miolo.',z+.4,z-.05,[R(cx-14.1,36.9,cx+14.1,69.1)]).fim('walls.bottom')
zt=z+17.6
Peca('cond_casa4_telhado',N+' · Casa 4, telhado cerâmico',CLAY).raw(f'''  // Beiral.
  sketch eave_plan on xy({n(zt)}) {{ e = {RC(cx,53,34.4,38.4)} }}
  eave = extrude(eave_plan, 1 mm)
  // Quatro águas; as camadas da impressão lembram fiadas de telha.
  sketch low_plan on xy({n(zt+.95)}) {{ e = {RC(cx,53,34.4,38.4)} }}
  sketch ridge_plan on xy({n(zt+9.6)}) {{ e = {RC(cx,53,1.4,8)} }}
  hip = loft([low_plan, ridge_plan])''').cut('pins','Furos dos pinos do miolo.',f'xy({n(zt+2.2)})',2.25,[C(cx,45,2.7),C(cx,61,2.7)]).fim('eave.bottom')
# portao unico, usado nas casas 2, 3 e 4
Peca('cond_portao',N+' · Portão de garagem',WOOD).ext('leaf','Portão de garagem.','xz(0 mm)',1,[R(-4.2,0,4.2,7.8)],mais=', down: true').cut('slats','Frisos do portão.','xz(0 mm)',.3,[R(-4.3,y,4.3,y+.5) for y in(1.3,2.7,4.1,5.5,6.7)]).fim('leaf.back')
# ================= clube
q=SALAO; p=Peca('cond_salao',N+' · Salão de festas',WHITE)
p.add('floor','Piso do salão, encaixado no terreno.',T3,W+.6,[r(q)]).pe('floor')
p.add('walls','Paredes; a frente fica aberta para o vidro.',W+.5,W+12.4,[R(q[0],q[3]-1.4,q[2],q[3]),R(q[0],q[1],q[0]+1.4,q[3]),R(q[2]-1.4,q[1],q[2],q[3]),R(-72,-27.4,-70.8,q[3])])
p.add('furniture','Mesas e balcão.',W+.5,W+3.2,[C(-92,-22,4),C(-84,-19.5,4),C(-78,-23.5,4),R(-67,-19,-57,-16.8),R(-58.8,-24,-56.6,-16.8)])
vao(p,'back','Porta e janelas para a rua.','fundo',q[3],[(-78.4,W+.7,-73.6,W+9)]+panos(-96,-84,W+4.6,W+9.6,3)+panos(-67,-57,W+4.6,W+9.6,3),1.45); vao(p,'side','Janela lateral.','esquerda',q[0],panos(-24,-16,W+4.6,W+9.6,2),1.45)
p.cutz('glass_slot','Ranhura do vidro.',W+.6,W,[R(-98.7,-29.3,-53.3,-27.7)]).fim('floor.bottom')
q=(-104,-36,-48,-11); p=Peca('cond_salao_laje',N+' · Salão, laje',STONE)
p.add('slab','Laje com beiral.',W+12.4,W+14.4,[r(q)])
p.cutz('seats','Ranhuras que encaixam as paredes, o vidro e os montantes.',W+13,W+12.35,[R(-100.25,-30.25,-98.35,-11.75),R(-53.65,-30.25,-51.75,-11.75),R(-100.25,-13.65,-51.75,-11.75),R(-72.25,-29.3,-70.55,-11.75),R(-100.25,-29.3,-51.75,-27.7),R(-103.3,-35.0,-48.7,-33.3)])
p.cutz('solar_pins','Furos dos pinos das placas solares.',W+14.4,W+13.2,[C(-90,-22,2.7),C(-75,-22,2.7)]).fim('slab.top')
sp=Peca('cond_solar',N+' · Placas solares',GRAPH); sp.add('panel','Placas solares, em uma peça só.',W+14.4,W+15.4,[R(-97,-28,-68,-16)]).add('pins','Pinos que centralizam a peça na laje.',W+13.4,W+14.5,[C(-90,-22,2.2),C(-75,-22,2.2)])
u=29/6
sp.cutz('cells','Divisão das placas, em trechos curtos.',W+15.4,W+15,[R(-97+u*i-.25,a,-97+u*i+.25,b_) for i in range(1,6) for a,b_ in((-28.1,-22.7),(-21.3,-15.9))]+[R(-97+u*i+.7,-22.25,-97+u*i+u-.7,-21.75) for i in range(6)]).fim('panel.top')
xs=[-103+13.5*i for i in range(5)]
Peca('cond_colunata',N+' · Salão, montantes de madeira',WOOD).ext('frame','Montantes e viga da varanda, impressos deitados.','xz(33.5 mm)',1.3,[R(-103,W+11.2,-49,W+12.95)]+[R(max(x-.9,-103),W,min(x+.9,-49),W+11.3) for x in[-102.1]+xs[1:4]+[-49.9]]).fim('frame.back')
# ================= portaria
q=GUAR; p=Peca('cond_guarita',N+' · Guarita',WHITE); z=W
p.add('walls','Paredes da guarita.',z,z+9.7,[r(q)],[r(grow(q,-T))]).add('roof','Laje da guarita.',z+9.6,z+10.8,[r(q)])
vao(p,'left_glass','Vidros da esquerda.','esquerda',q[0],panos(-56,-44,z+3.2,z+8.2,3)); vao(p,'right_glass','Vidros da direita.','direita',q[2],panos(-56,-44,z+3.2,z+8.2,3))
vao(p,'front_glass','Vidros da frente.','frente',q[1],panos(76.6,81.4,z+3.2,z+8.2,1)); vao(p,'back_door','Porta dos fundos.','fundo',q[3],[(77.4,z+1,80.6,z+7.8)])
p.cutz('relief','Alívio na primeira camada, para entrar no miolo.',z+.4,z-.05,[r(grow(q,-T+.3))]).fim('walls.bottom')
q=(55,-60,103,-40); p=Peca('cond_marquise',N+' · Marquise da portaria',WOOD,paredes=2)
p.add('slab','Marquise de madeira.',W+HP-1,W+HP+1.4,[r(q)]).cutz('seats','Encaixe dos muros.',W+HP,W+HP-1.05,[r(grow(k,.2)) for k in PORT])
p.cutz('boards','Frisos das tábuas.',W+HP+1.4,W+HP+1,[R(q[0]-.1,y-.25,q[2]+.1,y+.25) for y in range(-58,-40,2)]).fim('slab.top')
Peca('cond_cancela',N+' · Cancela',WHITE).ext('arm','Cancela em uma peça; o pé entra no terreno.','xz(-0.8 mm)',1.6,[R(-1,-1.4,1,5),R(-12.6,3,1,4.4)]).fim('arm.back')
# ================= playground e deck
t=T2; p=Peca('cond_escorregador',N+' · Escorregador',WOOD)
p.add('tower','Torre com cobertura.',t,t+10,[R(24,-34,30,-28)])
for ld,face,(u0,u1) in(('frente',-34,(25.6,28.4)),('fundo',-28,(25.6,28.4)),('direita',30,(-32.4,-29.6)),('esquerda',24,(-32.4,-29.6))): vao(p,'arch_'+dict(frente='front',fundo='back',direita='right',esquerda='left')[ld],'Abertura rebaixada da torre.',ld,face,[(u0,t+6,u1,t+9)],.9)
p.raw(f'  // Telhado da torre.\n  sketch hut_low on xy({n(t+9.95)}) {{ e = {RC(27,-31,7,7)} }}\n  sketch hut_top on xy({n(t+13.4)}) {{ e = {RC(27,-31,.8,.8)} }}\n  hut = loft([hut_low, hut_top])')
p.ext('slide','Escorregador.','yz(25.2 mm)',3.6,[G([(-28.1,t),(-16.6,t),(-16.6,t+.6),(-28.1,t+5.6)])]).ext('rails','Bordas do escorregador.','yz(25.2 mm)',.8,[G([(-28.1,t),(-16.6,t),(-16.6,t+1.3),(-28.1,t+6.3)])])
p.raw('  rails_far = repeat(rails, count: 2, by: [2.8 mm, 0, 0])').ext('steps','Escada.','yz(25.2 mm)',3.6,[G([(-33.9,t),(-33.9,t+5.6),(-35.3,t+5.6),(-35.3,t+4.2),(-36.7,t+4.2),(-36.7,t+2.8),(-38.1,t+2.8),(-38.1,t+1.4),(-39.5,t+1.4),(-39.5,t)])]).fim('tower.bottom')
y0,y1=BAL[1],BAL[2]; k=(y1-y0)/3; vs=[y0+1.4+(y1-y0-2.8)*(i+.5)/3 for i in range(3)]
Peca('cond_balanco',N+' · Balanço',WOOD).ext('frame','Balanço, impresso deitado; os pés entram no terreno.',f'yz({n(BAL[0]-.7)})',1.4,[R(y0,1.1,y0+1.4,t+10),R(y1-1.4,1.1,y1,t+10),R(y0,t+8.6,y1,t+10)]+[R(v-1.7+.0,t+3.4,v-.9,t+8.7) for v in vs]+[R(v+.9,t+3.4,v+1.7,t+8.7) for v in vs]+[R(v-1.7,t+2.6,v+1.7,t+3.8) for v in vs]).fim('frame.right')
Peca('cond_guarda_sol',N+' · Guarda-sol',WHITE,paredes=3).raw(f'  // Copa, impressa virada para a mesa.\n  sketch cap_low on xy(7.6 mm) {{ e = circle(d: 8.4 mm) }}\n  sketch cap_top on xy(8.8 mm) {{ e = circle(d: 5.6 mm) }}\n  cap = loft([cap_low, cap_top])').add('pole','Haste, que entra no deck.',-2.1,7.7,[C(0,0,1.7)]).fim('cap.end')
# carros: um corpo, tres cores
def carro(f,nome,cor):
    Peca(f,nome,cor).ext('body','Carroceria.','yz(-3 mm)',6,[G([(-7.2,0),(-7.2,2.1),(-6.8,2.5),(-3.4,2.8),(6.6,3),(7.2,2.6),(7.2,0)])]).ext('cabin','Cabine.','yz(-2.6 mm)',5.2,[G([(-3.6,2.6),(-1.4,4.6),(3.8,4.6),(6.2,2.8)])])\
     .ext('wheels','Rodas.','yz(-3.25 mm)',6.5,[f'({C(y,1.2,2.8)} & {R(y-2,0,y+2,3)})' for y in(-4.4,4.2)])\
     .cut('glass_right','Vidros laterais.','yz(2.65 mm)',.35,[G([(-2.3,3.3),(-1.2,4.25),(.8,4.25),(.8,3.3)]),G([(1.6,3.3),(1.6,4.25),(3.6,4.25),(4.6,3.3)])]).cut('glass_left','Vidros laterais.','yz(-2.3 mm)',.35,[G([(-2.3,3.3),(-1.2,4.25),(.8,4.25),(.8,3.3)]),G([(1.6,3.3),(1.6,4.25),(3.6,4.25),(4.6,3.3)])]).fim('body.bottom')
carro('cond_carro_branco',N+' · Carro branco',WHITE); carro('cond_carro_grafite',N+' · Carro grafite',GRAPH); carro('cond_carro_cinza',N+' · Carro cinza',STONE)
# ================= acrilico
a=.25   # folga por lado do acrílico
folha('cond_agua_clube',N+' · Água da piscina do clube',CLEAR,'Lâmina d’água da piscina do clube.',R(PISC[0]+a,PISC[1]+a,PISC[2]-a,PISC[3]-a,PISC[4]-a))
folha('cond_agua_infantil',N+' · Água da piscina infantil',CLEAR,'Lâmina d’água da piscina infantil.',f'circle(d: {n(INF[2]-2*a)})')
folha('cond_agua_casa',N+' · Água das piscinas das casas',CLEAR,'Lâmina d’água das piscinas dos quintais.',RC(0,0,13.2-2*a,8.6-2*a,1-a))
folha('cond_vidro_salao',N+' · Vidro do salão',GLASS,'Frente de vidro do salão, com película.',R(-22.4,0,22.4,12.6))
# ================= paisagismo
duro=[r(q) for q in RUA]+[r(grow(q,.1)) for q in CALC+acesso+soleira+pisante+CAMINHO]+[r(grow(q,.1)) for q in[ILHA,DECKC,MEIOA]+DCASA]+[r(grow(PSALAO,.1)),r(grow(MEIOQ,.1)),f'({C(*PRACA,15.2)} - {C(*PRACA,5.2)})']+[r(grow(q,CAPA)) for q in SEBE+SEBEF]
GR=lambda c:f'  material "Grass mat" (density: 200 kg/m3)\n  color "{c}"\n  made by cut\n'
Peca('cond_grama',N+' · Grama em pó',GRASS,feito=GR(GRASS)).add('turf','Grama em pó colada nos rebaixos verdes.',T2,T2+.7,[R(*grow(SITIO,-.1))],duro+[C(x,y,3) for x,y in ARVG]+[C(x,y,2.4) for x,y in ARVP]).fim()
esc=[R(23.8,-39.7,30.2,-16.4)]+[RC(BAL[0],y,2,2) for y in(BAL[1]+.7,BAL[2]-.7)]
Peca('cond_areia',N+' · Areia do playground',SAND,feito='  material "Sand" (density: 1500 kg/m3)\n  color "%s"\n  bought\n  designation "Areia fina, peneirada"\n'%SAND).add('sand','Areia fina colada no rebaixo do playground.',T2,T2+.6,[r(grow(AREIA,-.1))],esc).fim()
sb=Peca('cond_sebe',N+' · Cercas-vivas de espuma',LEAF,feito='  material "Foliage" (density: 60 kg/m3)\n  color "%s"\n  bought\n  designation "Espuma de folhagem, a mesma dos arbustos"\n'%LEAF)
sb.add('hedge','Espuma colada em volta das muretas.',T2,W+HS+.8,[r(grow(q,CAPA)) for q in SEBE]).add('front','Cerca-viva da frente.',T2,W+HSF+.8,[r(grow(q,CAPA)) for q in SEBEF])
sb.cutz('core','Mureta impressa.',W+HS,T2-.05,[r(q) for q in SEBE]).cutz('front_core','Mureta impressa da frente.',W+HSF,T2-.05,[r(q) for q in SEBEF]).fim()
esf=lambda i,x,y,z,q:f'  sketch b{i}_sec on xz({n(-y)}) {{ half = path([{n(x)}, {n(z-q)}], arc([{n(x)}, {n(z+q)}], through: [{n(x+q)}, {n(z)}])) }}\n  b{i} = revolve(b{i}_sec, axis: y, at: {n(x)})\n'
Peca('cond_arvore_rua',N+' · Árvore pequena',LEAF,feito='  material "Foliage" (density: 60 kg/m3)\n  color "%s"\n  bought\n  designation "Bolinha de espuma de 10 mm em filamento marrom de 1,75 mm"\n'%LEAF).raw('  // Tronco de filamento, que entra no furo da calçada.\n  sketch trunk_plan on xy(-6 mm) { trunk = circle(d: 1.75 mm) }\n  trunk = extrude(trunk_plan, 18 mm)\n  // Copa de espuma.\n'+''.join(esf(i,*q) for i,q in enumerate([(0,0,12.4,4.5),(1.5,.5,10.8,3.4),(-1.4,1,11.2,3.5),(-.2,-1.5,11,3.4),(.4,.2,14.8,3.2)]))+f'  color trunk.sides "{BROWN}"').fim()
Peca('cond_arvore_jardim',N+' · Árvore de 3,5 cm',LEAF,feito='  material "Foliage" (density: 60 kg/m3)\n  color "%s"\n  bought\n  designation "Árvore para maquete, 3,5 cm de altura, copa de 2 cm"\n'%LEAF).raw('  // Tronco, com a ponta que entra no furo.\n  sketch trunk_plan on xy(-5.5 mm) { trunk = circle(d: 1.8 mm) }\n  trunk = extrude(trunk_plan, 22 mm)\n  // Copa.\n'+''.join(esf(i,*q) for i,q in enumerate([(0,0,17,8.6),(3.6,1.2,13.6,6),(-3.3,2.4,14,6.2),(-.6,-3.6,13.6,6),(-1.6,-.8,22,6.4),(2.2,1.6,21,6)]))+f'  color trunk.sides "{BROWN}"').fim()
print('ok')
