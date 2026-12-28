from lib import *
import lib,random
lib.OFF[:]=[0,0]; lib.MIR[0]=1; random.seed(4)
T='Condomínio'; Z=10
base('cond',T,220,200,[('tray',2,[R(-106.3,-76.3,106.3,96.3)])],-87,['Encaixe do terreno, das ruas e das calçadas.'])
placa('cond',T,'CONDOMÍNIO 1:300',-87)
f=.15
rua=[R(-106,-4,106,18),R(62,-76,96,-3)]
calc=[(-106,18,106,22),(-106,-8,58,-4),(58,-76,62,-4),(96,-76,100,-4),(100,-8,106,-4)]
Peca('cond_ruas',T+' · Ruas',ASPH).add('streets','Rua interna e avenida de entrada.',8,9.6,rua,[R(74,-70,84,-22,3)]).fim()
lotes=[-84.8,-42.4,0,42.4,84.8]
deck=R(-104,-73,-27,-33,1); quadra=R(-19,-71,11,-13); play=R(19,-40,53,-13,2)
praca=[R(17,-59,55,-55),R(34,-73,38,-41)]
entr=[(-14.9,-3.2,56.9),(4,12.6,35.3),(-14.8,-4.2,45.1),(4.8,13.6,35.3),(3.2,14.9,56.9)]   # entrada de carros de cada lote
Cz=Peca('cond_calcadas',T+' · Calçadas e decks',TILE)
Cz.add('walks','Calçadas, acessos dos lotes, deck da piscina e caminhos.',8,10.4,[R(*q) for q in calc]+[R(cx+a,21,cx+b,e) for cx,(a,b,e) in zip(lotes,entr)]+[deck,R(-79,-11.5,-73,-7),R(12,-12,18,-7)]+praca+[C(36,-57,13)]+[R(cx-9,73,cx+11,91,.6) for cx in lotes]+[R(74,-70,84,-22,3)],
 [R(-98,-67,-46,-47,2),C(-36.5,-58,15)]+[R(cx-5.6,78,cx+7.6,86.6,1) for cx in lotes]); Cz.fim()
# ---------------- casas
B=Peca('cond_casas',T+' · Casas',WHITE); M=Peca('cond_madeira',T+' · Madeira das fachadas',WOOD); G_=Peca('cond_vidros_casas',T+' · Janelas das casas','#5d7f8e'); K=Peca('cond_cobertura_escura',T+' · Telhados escuros',GRAPH); L=Peca('cond_telha',T+' · Telhado cerâmico',CLAY); S=Peca('cond_pedra',T+' · Volumes de pedra',STONE)
def jf(p,y,*rs):    # janelas na frente (plano y)
    for x0,z0,x1,z1 in rs: p.furo(f'xz({n(-(y-.05))})',1.05,Q(x0,z0,x1,z1)); G_.cxs('Vidros.',(x0,y+.5,z0,x1,y+1,z1))
def jd(p,x,*rs):    # janelas na lateral direita (plano x)
    for y0,z0,y1,z1 in rs: p.furo(f'yz({n(x+.05)})',1.05,Q(y0,z0,y1,z1)); G_.cxs('Vidros.',(x-1,y0,z0,x-.5,y1,z1))
def moderna(cx,e,cor):   # caixa superior em balanco; e = 1 garagem a esquerda, -1 a direita
    X=lambda a,b:(min(cx+e*a,cx+e*b),max(cx+e*a,cx+e*b))
    a,b=X(-3,16.5); B.cxs('Térreo.',(a,38,Z,b,72,Z+10.4)); a,b=X(-16.5,-15.2); B.cxs('Muro da garagem.',(a,37.2,Z,b,62,Z+10.4)); a,b=X(-16.5,-3); B.cxs('Fundo da garagem.',(a,58,Z,b,72,Z+10.4))
    a,b=X(-17,8.5); cor.cxs('Pavimento superior em balanço.',(a,33,Z+10.4,b,66,Z+21.4)); B.cxs('Platibanda.',(a-.3,32.7,Z+21.4,b+.3,66.3,Z+22.4)); a,b=X(8.6,17); B.cxs('Marquise.',(a,35.4,Z+10.4,b,40,Z+11.4))
    a,b=X(8.5,16.5); B.cxs('Mureta do terraço.',(a,38,Z+10.4,b,72,Z+12)); a,b=X(1,14.6); jf(B,38,(a,Z+1,b,Z+9.4))
    a,b=X(-14.6,-6.4); c,d=X(-4,6); jf(cor,33,(a,Z+12.6,b,Z+20),(c,Z+12.6,d,Z+20))
    if e<0: jd(cor,cx+17,(38,Z+13,45,Z+19.4),(50,Z+13,60,Z+19.4))
    else: jd(B,cx+16.5,(43,Z+1.4,53,Z+9),(58,Z+1.4,68,Z+9)); jd(cor,cx+8.5,(39,Z+13,47,Z+19.4),(53,Z+13,62,Z+19.4))
    a,b=X(-15,-3.4); M.cxs('Portão da garagem.',(a,57,Z,b,58,Z+9.6))
def duas_aguas(cx,cor,lado=1):
    B.cxs('Corpo da casa.',(cx-13,36,Z,cx+13,72,Z+17)); B.cxs('Garagem lateral.',(cx-17,44,Z,cx-12.9,70,Z+9.4))
    B.raw(f'  // Oitões.\n  sketch gable{int(cx)%97}_plan on xz(-36 mm) {{ g = polygon([{pt((cx-13,Z+16.9))}, {pt((cx+13,Z+16.9))}, {pt((cx,Z+26))}]) }}\n  gable{int(cx)%97} = extrude(gable{int(cx)%97}_plan, 36 mm, down: true)')
    cor.raw(f'  // Duas águas com beiral.\n  sketch roof{int(cx)%97}_plan on xz(-34 mm) {{ r = polygon([{pt((cx-15.4,Z+15.6))}, {pt((cx,Z+26.35))}, {pt((cx+15.4,Z+15.6))}, {pt((cx+15.4,Z+17.2))}, {pt((cx,Z+27.95))}, {pt((cx-15.4,Z+17.2))}]) }}\n  roof{int(cx)%97} = extrude(roof{int(cx)%97}_plan, 40 mm, down: true)')
    cor.cxs('Cobertura da garagem.',(cx-17.6,43,Z+9.4,cx-13,71,Z+10.4)) if 0 else None
    jf(B,36,(cx-10,Z+1,cx-1,Z+8.6),(cx-9,Z+11,cx-2,Z+17),(cx+2,Z+11,cx+9,Z+17)); M.cxs('Porta e painel da fachada.',(cx+2,35.4,Z+.4,cx+10,36,Z+9)); jd(B,cx+13,(41,Z+1.4,52,Z+8.6),(57,Z+1.4,67,Z+8.6),(42,Z+11,50,Z+15.4),(58,Z+11,66,Z+15.4))
def em_l(cx):
    B.cxs('Térreo.',(cx-4,40,Z,cx+17,72,Z+10.4)); B.cxs('Garagem.',(cx-17,46,Z,cx-3.9,72,Z+10.4)); B.cxs('Marquise.',(cx-17,36,Z+10.4,cx+17,72,Z+11.4)); B.cxs('Pilar.',(cx-16.6,36.6,Z,cx-15,38.2,Z+10.5))
    S.cxs('Volume de pedra.',(cx-15,38,Z+11.4,cx+4,68,Z+21.6)); S.cxs('Platibanda.',(cx-15.4,37.6,Z+21.6,cx+4.4,68.4,Z+22.4))
    jf(B,40,(cx-1,Z+1,cx+15,Z+9.4)); jf(S,38,(cx-12.6,Z+13,cx-6,Z+20),(cx-4,Z+13,cx+2,Z+20)); jd(B,cx+17,(44,Z+1.4,56,Z+9),(60,Z+1.4,69,Z+9)); jd(S,cx+4,(42,Z+13,52,Z+20))
    M.cxs('Pergolado do terraço.',*[(cx+5.6,y,Z+19,cx+16.6,y+.9,Z+20) for y in range(42,68,3)],(cx+5.6,41,Z+18,cx+6.5,67.6,Z+19.1),(cx+15.7,41,Z+18,cx+16.6,67.6,Z+19.1),*[(x,y,Z+11.3,x+.9,y+.9,Z+18.1) for x in(cx+5.6,cx+15.7) for y in(41,66.7)]); M.cxs('Portão da garagem.',(cx-15,45.2,Z,cx-5,46,Z+9))
def quatro_aguas(cx):
    B.cxs('Corpo da casa.',(cx-15,36,Z,cx+15,70,Z+17.6)); B.cxs('Varanda.',(cx-16,33,Z+9.2,cx+2,36.1,Z+10.4),(cx-15.6,33.2,Z,cx-14.4,34.4,Z+9.3),(cx+.6,33.2,Z,cx+1.8,34.4,Z+9.3))
    L.raw(f'  // Quatro águas com beiral.\n  sketch eave_plan on xy({n(Z+17.6)}) {{ e = rect(34.4 mm, 38.4 mm, center: [{n(cx)}, 53 mm]) }}\n  sketch ridge_plan on xy({n(Z+27)}) {{ e = rect(1.2 mm, 9 mm, center: [{n(cx)}, 53 mm]) }}\n  hip = loft([eave_plan, ridge_plan])\n  // Beiral.\n  sketch rim_plan on xy({n(Z+16.8)}) {{ e = rect(34.4 mm, 38.4 mm, center: [{n(cx)}, 53 mm]) - rect(30.1 mm, 34.1 mm, center: [{n(cx)}, 53 mm]) }}\n  rim = extrude(rim_plan, 0.9 mm)')
    jf(B,36,(cx-12.6,Z+1,cx-1,Z+8.4),(cx-12,Z+11,cx-5,Z+16.4),(cx-2.6,Z+11,cx+3.4,Z+16.4),(cx+6,Z+11,cx+12,Z+16.4)); jd(B,cx+15,(40,Z+1.4,49,Z+8.4),(55,Z+1.4,66,Z+8.4),(41,Z+11,48,Z+16),(56,Z+11,64,Z+16)); M.cxs('Portão da garagem.',(cx+4.6,35.4,Z+.4,cx+13.6,36,Z+8.6))
moderna(lotes[0],1,M); duas_aguas(lotes[1],K); em_l(lotes[2]); quatro_aguas(lotes[3]); moderna(lotes[4],-1,M)
# ---------------- clube
B.cxs('Salão de festas.',(-100,-30,Z,-52,-12,Z+1),(-100,-14,Z,-52,-12,Z+13),(-100,-30,Z,-98.6,-12,Z+13),(-53.4,-30,Z,-52,-12,Z+13),(-72,-30,Z,-70.8,-12,Z+13)); B.cxs('Pilares.',*[(x,-32.6,Z,x+1,-31.6,Z+13) for x in(-101,-84,-68,-52)])
S.cxs('Laje do salão.',(-104,-35,Z+13,-48,-10,Z+14.6)); K.cxs('Placas solares.',*[(x,-28,Z+14.6,x+9,-16,Z+15.4) for x in(-100,-89.6,-79.2)])
G_.cxs('Fachada de vidro do salão.',(-98.6,-28.6,Z+1,-72,-28,Z+13),(-70.8,-28.6,Z+1,-53.4,-28,Z+13)); M.cxs('Montantes e forro.',*[(x,-29,Z+1,x+.8,-28.6,Z+13) for x in(-92,-85.4,-78.8,-64.4,-58.4)],(-104,-35,Z+12.2,-48,-34.2,Z+13))
# portaria
B.cxs('Guarita.',(74.6,-58,Z+.4,83.4,-42,Z+3.6),(74.6,-58,Z+8.6,83.4,-42,Z+12)); G_.cxs('Vidros da guarita.',(75.2,-57.4,Z+3.6,82.8,-42.6,Z+8.6)); M.cxs('Marquise da portaria.',(55,-60,Z+12,103,-40,Z+14)); S.cxs('Pórticos da portaria.',(56,-59,Z,57.8,-41,Z+12),(100.2,-59,Z,102,-41,Z+12)); 
M.cxs('Cancelas.',(62.4,-57,Z+2.6,74.6,-56.2,Z+3.6),(83.4,-45,Z+2.6,95.6,-44.2,Z+3.6)); S.cxs('Muro da frente.',(-106,-76,Z,57.6,-74.6,Z+4.4),(100.4,-76,Z,106,-74.6,Z+4.4))
for p in(B,M,G_,K,L,S): p.fim()
A=Peca('cond_piscinas',T+' · Piscinas',BLUE); A.add('pools','Piscina do clube, piscina infantil e piscinas das casas.',8,10,[R(-98+f,-67+f,-46-f,-47-f,1.8),C(-36.5,-58,14.7)]+[R(cx-5.6+f,78+f,cx+7.6-f,86.6-f,.9) for cx in lotes]); A.fim()
qd=Peca('cond_quadra',T+' · Quadra','#3f7f97').add('court','Quadra poliesportiva.',8,10.2,[quadra]).fim()
Peca('cond_quadra_centro',T+' · Área de jogo',CLAY).add('court','Área de jogo.',10.2,10.4,[R(-15.4,-67.4,7.4,-16.6)]).fim()
ln=.5
Peca('cond_linhas',T+' · Linhas e traves',WHITE).add('lines','Linhas da quadra.',10.4,10.6,[R(-15.4,-67.4,7.4,-67.4+ln),R(-15.4,-16.6-ln,7.4,-16.6),R(-15.4,-67.4,-15.4+ln,-16.6),R(7.4-ln,-67.4,7.4,-16.6),R(-15.4,-42.2,7.4,-41.8),R(-10,-67.4,-9.6,-58),R(1.6,-67.4,2,-58),R(-10,-58.4,2,-58),R(-10,-26,-9.6,-16.6),R(1.6,-26,2,-16.6),R(-10,-26,2,-25.6)]+[f'circle(d: 9 mm, center: [-4 mm, -42 mm]) - circle(d: 8 mm, center: [-4 mm, -42 mm])']).add('goals','Traves.',10.2,16.2,[R(-8,-69.4,-7.3,-68.7),R(-.7,-69.4,0,-68.7),R(-8,-15.3,-7.3,-14.6),R(-.7,-15.3,0,-14.6)]).add('bars','Travessões.',16.1,16.8,[R(-8,-69.4,0,-68.7),R(-8,-15.3,0,-14.6)]).add('marks','Faixas da rua.',9.6,9.8,[R(x,6.7,x+6,7.3) for x in range(-104,60,12)]+[R(x,6.7,x+6,7.3) for x in(98,)]+[R(x,-3,x+2,0) for x in range(64,96,4)]).fim()
Peca('cond_areia',T+' · Areia do playground',SAND).add('sand','Piso do playground.',8,10.2,[play]).fim()
Y=Peca('cond_play',T+' · Playground e guarda-sóis',CLAY); Y.cxs('Brinquedos.',(24,-34,10.2,30,-28,15,.6),(38,-34,10.2,39,-20,17),(48,-34,10.2,49,-20,17),(38,-27.6,16.6,49,-26.4,17.6)); Y.raw('  // Escorregador.\n  sketch slide_plan on yz(25 mm) { s = polygon([[-28.4 mm, 10.2 mm], [-18 mm, 10.2 mm], [-18 mm, 11 mm], [-28.4 mm, 15.4 mm]]) }\n  slide = extrude(slide_plan, 4 mm)\n  // Telhado da casinha.\n  sketch hut_plan on xz(28 mm) { s = polygon([[23 mm, 14.9 mm], [31 mm, 14.9 mm], [27 mm, 19.6 mm]]) }\n  hut = extrude(hut_plan, 6 mm)')
Y.add('umbrellas','Guarda-sóis.',17.4,18.4,[C(x,-70.4 if y else -42,7.6) for x,y in((-90,0),(-74,0),(-58,0),(-42,0))]).add('poles','Hastes.',10.4,17.5,[C(x,-42,.9) for x in(-90,-74,-58,-42)]); Y.fim()
Peca('cond_espreguicadeiras',T+' · Espreguiçadeiras',WHITE).add('beds','Espreguiçadeiras.',10.4,11.6,[R(x,-45.4,x+2,-39.4,.4) for x in(-94.6,-87.4,-78.6,-71.4,-62.6,-55.4,-46.6,-39.4)]).add('beds2','Mesas do deck.',10.4,12.6,[C(x,-70.2,3.4) for x in(-84,-66,-48)]).fim()
# grama e cercas-vivas
Peca('cond_grama',T+' · Grama',GRASS,feito='  material "Grass mat" (density: 200 kg/m3)\n  color "%s"\n  made by cut\n'%GRASS).add('mat','Manta de grama recortada em volta de ruas, casas e lazer.',8,10,[R(-106,-76,106,96)],
 [R(-107,-4-f,107,18+f),R(62-f,-77,96+f,-3)]+[R(a-f,b-f,c+f,d+f) for a,b,c,d in calc]+[R(cx+a-f,21,cx+b+f,e+f) for cx,(a,b,e) in zip(lotes,entr)]+[R(-104-f,-73-f,-27+f,-33+f,1),R(-79-f,-11.5,-73+f,-7),R(12-f,-12-f,18+f,-7),R(-19-f,-71-f,11+f,-13+f),R(19-f,-40-f,53+f,-13+f,2),R(17-f,-59-f,55+f,-55+f),R(34-f,-73-f,38+f,-41+f),C(36,-57,13.3)]+[R(cx-9-f,73-f,cx+11+f,91+f,.6) for cx in lotes]).fim()
Peca('cond_sebe',T+' · Cercas-vivas',LEAF,feito='  material "Foliage" (density: 60 kg/m3)\n  color "%s"\n  bought\n  designation "Folhagem em tira para cerca-viva, 3 mm"\n'%LEAF).add('hedge','Cercas-vivas entre os lotes e no fundo.',10,14.6,[R(x-1,40,x+1,95) for x in(-63.6,-21.2,21.2,63.6)]+[R(-105,93.4,105,95.4)]+[R(12,-74,54,-72.9)]).fim()
c=Conj('condominio','Condomínio de casas 1:300')
for k in['base','placa','letras','marca','ruas','calcadas','casas','madeira','vidros_casas','cobertura_escura','telha','pedra','piscinas','quadra','quadra_centro','linhas','areia','play','espreguicadeiras','grama','sebe']: c.peca(k,'cond_'+k)
c.itens('arvore_rua','arvore','h: 22 mm',[(x,-6,10.4,random.randint(0,350)) for x in(-38,-8,26,50)]+[(x,20,10.4,random.randint(0,350)) for x in(-63.6,-24,18,30,63.6,104)])
c.itens('arvore_jardim','arvore','h: 30 mm',[(-103,88,10),(-73,88,10,40),(-53,89,10,80),(-29,88,10,120),(-12,89,10,10),(12,89,10,200),(32,88,10,90),(55.4,89,10,30),(73,88,10,150),(101,88,10,60),(22.5,-67,10,20),(49.5,-67,10,70),(102.6,-20,10,5)])
c.itens('morador','pessoa','h: 6 mm',[(-60,-38,10.4),(-34,-42,10.4,50),(-30,-66,10.4,80),(-76,-37,10.4,20),(-7,-36.4,10.4,120),(1,-52,10.4,30),(-7.6,-29,10.4,200),(33,-23,10.2,80),(44,-17,10.2,10),(36,-52,10.4,90),(16,-6,10.4,45),(-50,20.4,10.4,10),(-47,20.4,10.4,190),(70,20,10.4,60),(-20,60,10.4,0) if 0 else (6,20.4,10.4,0)])
CAR=dict(a=[(-52,11.4,9.6,90),(67.5,-30,9.6),(lotes[0]-9.6,46,10.4,0)],b=[(30,2,9.6,-90),(lotes[2]-10,30.5,10.4,0)],c=[(89.5,-68,9.6,180),(lotes[3]+9.1,27,10.4,0)])
for k,q in dict(a='carro',b='carro_claro',c='carro_terracota').items(): c.itens('carro_'+k,q,'length: 15 mm',CAR[k]); c.itens('vidro_'+k,'carro_vidros','length: 15 mm',CAR[k])
c.fim()
