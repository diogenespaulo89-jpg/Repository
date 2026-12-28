from lib import *
import lib
lib.OFF[:]=[0,0]; lib.MIR[0]=1
T='Prédio em corte'; S=-36; EARTH='#a27c5a'; ROCK='#8f877b'; SOIL='#6f4f38'
NIV=dict(gar=(13,36),ter=(40,72),a2=(75,102),a3=(105,132),cob=(135,159))
base('corte',T,220,130,[('tray',1.5,[R(-106.2,S-.2,106.2,61.2)])],-52,['Encaixe do terreno em corte.'])
placa('corte',T,'PRÉDIO 1:100',-52)
cav=R(-78.2,S-1,78.2,26.2)
Peca('corte_solo_rocha',T+' · Solo, camada de baixo',ROCK,ench=8,camada=.25).add('rock','Base do corte do terreno.',8.5,17,[R(-106,S,106,61)],[cav]).fim()
Peca('corte_solo_terra',T+' · Solo, camada do meio',EARTH,ench=8,camada=.25).add('earth','Terra em volta da garagem.',17,34.4,[R(-106,S,106,61)],[cav]).cut('grain','Marcas do corte.',f'xz({n(-S)})',.6,[Q(a,z,b,z+.8,.3) for z,l in((21,((-104,-92),(-88,-81),(82,96))),(25.4,((-99,-84),(86,104))),(29.6,((-104,-97),(-93,-82),(81,90),(94,103)))) for a,b in l]).fim()
Peca('corte_solo_topo',T+' · Solo, camada de cima',SOIL,ench=8,camada=.25).add('topsoil','Terra vegetal.',34.4,38.2,[R(-106,S,106,61)],[cav]).fim()
Peca('corte_grama',T+' · Grama',GRASS,feito='  material "Grass mat" (density: 200 kg/m3)\n  color "%s"\n  made by cut\n'%GRASS).add('mat','Grama em volta do prédio.',38.2,40,[R(-106,S+.2,-78.3,60.8),R(78.3,-8,106,60.8),R(-80,26.4,80,60.8)],[R(-107,-30,-96,40)]).fim()
Peca('corte_calcada',T+' · Calçada',TILE).add('walk','Entrada e caminho lateral.',38.2,40,[R(78.3,S,106,-8.2),R(-106,-29.8,-96.2,39.8)]).cut('joints','Juntas do piso.','xy(40 mm)',.4,[R(78,y-.2,107,y+.2) for y in range(-30,-8,6)]+[R(x-.2,S-1,x+.2,-8) for x in(85,92,99)]+[R(-107,y-.2,-96,y+.2) for y in range(-22,40,8)]).fim()
# ------------- bandejas: laje + paredes, cada nivel uma peca
ES=R(-24,S-1,4,-10); EL=R(7.6,S-1,20.4,-21)      # vaos da escada e do elevador
def bandeja(nome,tit,k,laje,fundo=True,div=(),jan=()):
    z0,z1=NIV[k]; p=Peca('corte_'+nome,T+' · '+tit,WHITE)
    p.add('slab','Laje do pavimento.',z0-laje,z0,[R(-78,S,78,26)]+([R(77,-30,88,12),R(-88,-30,-77,12)] if k in('a2','a3') else []),[] if k=='gar' else [ES,EL])
    p.add('walls','Fundo, laterais, caixa do elevador e divisórias.',z0-.2,z1,[R(-78,23,78,26),R(-78,S,-75,26),R(75,S,78,26),R(5.6,S,7.6,-19),R(20.4,S,22.4,-19),R(5.6,-21,22.4,-19),R(-26,S,-24,26),R(22.4,S,24.4,26),R(-24,-10,6,-8)]+[R(*q) for q in div])
    for i,(pl,pr,q) in enumerate(jan): p.furo(pl,pr,q)
    return p
lat=lambda z,a=-26,b=6,h=21:('yz(78.5 mm)',4,Q(a,z+.6,b,z+h)); late=lambda z,a=-26,b=6,h=21:('yz(-74.5 mm)',4,Q(a,z+.6,b,z+h))
bandeja('garagem','Garagem','gar',4.5).fim()
bandeja('terreo','Térreo','ter',4,jan=[lat(40,-28,-10,26),late(40,-28,10,24)]).fim()
bandeja('andar_2','2º andar','a2',3,div=[(53,S,55,26)],jan=[lat(75),late(75)]).fim()
bandeja('andar_3','3º andar','a3',3,div=[(-55,S,-53,26)],jan=[lat(105),late(105)]).fim()
z=135; p=Peca('corte_cobertura',T+' · Cobertura',WHITE)
p.add('slab','Laje da cobertura.',z-3,z,[R(-78,S,78,26)],[ES,EL]); p.add('head','Saída da escada e casa de máquinas.',z-.2,z+22,[R(-26,-8,24.4,26),R(5.6,S,7.6,-7),R(20.4,S,22.4,-7),R(-26,S,-24,-7)],[R(-24,-6,5,23.5)]); p.add('head_roof','Laje da saída.',z+22,z+24,[R(-28,S,26.4,27)])
p.add('pool_shell','Caixa da piscina, elevada sobre a laje.',z-.2,z+11,[R(-78,S,-32,4)],[R(-75.4,S-1,-34.6,1.4)]); p.add('pool_floor','Fundo da piscina.',z-.2,z+1.4,[R(-77,S,-33,3)]); p.add('kerb','Muretas.',z-.2,z+3,[R(-78,4,-76.6,26),R(-78,24.6,-26,26),R(76.6,S,78,26),R(24,24.6,78,26)])
p.add('tank','Caixa d’água.',z+24,z+30,[R(-20,6,-4,20,1)]).fim()
# ------------- moldura do corte: uma peca plana que cobre as juntas
def fita(z0,z1,x0=-78,x1=78): return Q(x0,z0,x1,z1)
fr=[fita(10,13),fita(36,40),Q(-78,72,78,75),Q(-88,102,88,105),Q(-88,72,88,75),Q(-78,132,78,135),Q(-78,13,-75,146),Q(75,13,78,138),Q(-26,13,-24,157),Q(22.4,13,24.4,157),Q(5.6,13,7.6,157),Q(20.4,13,22.5,157),Q(53,75,55,102),Q(-55,105,-53,132),Q(-78,135,-34.6,136.4),Q(-34.6,135,-32,146),Q(-28,157,26.4,159)]
vz=[Q(-24,14,5.6,156),Q(7.6,14,20.4,156)]
Peca('corte_moldura',T+' · Moldura do corte',BROWN).add('frame','Moldura plana que marca o corte e esconde as juntas entre os andares.',0,1,fr,vz,plano=f'xz({n(-S)})').fim()
# ------------- escada e elevador
E_=Peca('corte_escada',T+' · Escada',STONE)
for k,(z0,z1) in dict(g=(13,40),t=(40,75),d=(75,105),e=(105,135)).items():
    h=(z1-z0)/2; m=6; a=[(-23.6,z0)]; run=19.4/m
    for i in range(m): a+=[(-23.6+run*i,z0+h*(i+1)/m),(-23.6+run*(i+1),z0+h*(i+1)/m)]
    a+=[(5.4,z0+h),(5.4,z0+h-2.2),(-3,z0+h-2.2),(-20.4,z0)]
    b=[(5.4,z0+h),(-4.2,z0+h)]
    for i in range(m): b+=[(-4.2-run*i,z0+h+h*(i+1)/m),(-4.2-run*(i+1),z0+h+h*(i+1)/m)]
    b+=[(-23.6,z1-3),(-22,z1-3),(-4.4,z0+h-2.2),(5.4,z0+h-2.2)]
    E_.raw(f'  // Lances da escada.\n  sketch {k}1_plan on xz({n(-(S+1))}) {{ s = {V(a)} }}\n  {k}1 = extrude({k}1_plan, 12 mm, down: true)\n  sketch {k}2_plan on xz({n(-(S+12.8))}) {{ s = {V(b)} }}\n  {k}2 = extrude({k}2_plan, 12 mm, down: true)')
E_.fim()
el=Peca('corte_elevador',T+' · Elevador',SKY); el.cxs('Cabine do elevador, parada no segundo andar.',(8.2,S+.6,75,19.8,-21.6,76),(8.2,-22.6,75,19.8,-21.6,98),(8.2,S+.6,75,9,-21.6,98),(19,S+.6,75,19.8,-21.6,98),(8.2,S+.6,97,19.8,-21.6,99.4),(13.4,S+2,99.4,14.6,S+3.2,157)); el.fim()
# ------------- interiores
M=Peca('corte_madeira',T+' · Madeira',WALNUT); G_=Peca('corte_verde',T+' · Verde',SAGE); K=Peca('corte_terracota',T+' · Terracota',CLAY); B=Peca('corte_claro',T+' · Claros',CREAM); D=Peca('corte_grafite',T+' · Eletros e equipamentos',GRAPH); W_=Peca('corte_piso',T+' · Pisos de madeira',OAK)
g,t,a,b,c=13,40,75,105,135; e=.6
W_.cxs('Pisos.',(-74.8,S+.2,a,-26.2,22.8,a+e),(24.6,S+.2,a,52.8,22.8,a+e),(-52.8,S+.2,b,-26.2,22.8,b+e),(24.6,S+.2,b,74.8,22.8,b+e),(24.6,S+.2,t,74.8,22.8,t+e),(-76.4,4.2,c,-26.2,24.4,c+e),(24.6,S+.2,c,76.4,24.4,c+e)); W_.fim()
B.cxs('Pisos frios.',(55.2,S+.2,a,74.8,22.8,a+e),(-74.8,S+.2,b,-55.2,22.8,b+e))
def sofa(p,x,y,z,w=22): p.cxs('Sofás.',(x,y,z,x+w,y+9,z+4,.8),(x,y+6.4,z,x+w,y+9,z+8,.8),(x,y,z,x+2.4,y+9,z+6,.8),(x+w-2.4,y,z,x+w,y+9,z+6,.8))
def mesa(x,y,z,w=14,d=8,cor=None,alt=7.4): M.cxs('Mesas.',(x,y,z+alt-.9,x+w,y+d,z+alt),(x+1,y+1,z,x+2,y+d-1,z+alt-.8),(x+w-2,y+1,z,x+w-1,y+d-1,z+alt-.8))
def cads(p,*l):
    for x,y,z,s in l: p.cxs('Cadeiras.',(x,y,z,x+4,y+4,z+4.4,.4),(x,y+(3.2 if s>0 else 0),z,x+4,y+(4 if s>0 else .8),z+8.6))
def cama(x,y,z,p): M.cxs('Camas.',(x,y,z,x+16,y+20,z+2.6),(x-4.6,y+19.4,z,x+20.4,y+20.4,z+10)); B.cxs('Colchões e travesseiros.',(x+.2,y+.2,z+2.6,x+15.8,y+19.2,z+5,.6),(x+1.4,y+14.4,z+5,x+7.4,y+18.6,z+6.6,.8),(x+8.6,y+14.4,z+5,x+14.6,y+18.6,z+6.6,.8)); p.cxs('Mantas.',(x-.2,y-.2,z+5,x+16.2,y+11,z+5.6,.4))
def coz(x,z,p):   # bancada no fundo
    M.cxs('Cozinhas.',(x,16.6,z,x+20,22.8,z+8.6),(x+6.4,19.4,z+14.6,x+20,22.8,z+21.6)); B.cxs('Tampos.',(x-.2,16.2,z+8.6,x+20.2,22.8,z+9.2)); D.cxs('Geladeiras e cooktops.',(x-6.6,16,z,x-.4,22.8,z+18),(x+10,17.6,z+9.2,x+15.6,21.6,z+9.5)); p.cxs('Revestimentos.',(x,22.5,z+9.2,x+20,22.9,z+14.6))
# 2o andar: sala e cozinha a esquerda; quarto e banheiro a direita
z=a+e; sofa(G_,-73.6,12.4,z,19.6); B.cxs('Tapetes.',(-73,-10,z,-50,11,z+.3,.6)); M.cxs('Mesa de centro.',(-66,-4,z+.3,-56,3,z+3.6,.6)); coz(-47,z,G_) if 0 else coz(-46.6,z,K); mesa(-52,-30,z,18,8.6); cads(K,(-49.6,-20.6,z,1),(-43,-20.6,z,1),(-49.6,-34.6,z,-1),(-43,-34.6,z,-1)); K.cxs('Quadros.',(-70,22.5,z+12,-58,22.9,z+20)); K.cxs('Almofadas.',(-69,16.4,z+4,-65,18.4,z+7.4,.6),(-61.4,16.4,z+4,-57.4,18.4,z+7.4,.6))
cama(31.6,2.2,z,G_); M.cxs('Criados-mudos.',(26,17,z,30.4,22.4,z+4.6),(48.2,17,z,52.4,22.4,z+4.6)); B.cxs('Abajures.',(27.2,18.6,z+4.6,29.2,20.6,z+8),(49.4,18.6,z+4.6,51.4,20.6,z+8)); M.cxs('Guarda-roupas.',(24.6,-20,z,30.4,0,z+22)); K.cxs('Quadros.',(33.6,22.5,z+13,45.6,22.9,z+20)); K.cxs('Poltronas.',(44,-26,z,52,-18,z+4,1),(50,-26,z,52,-18,z+8,.8))
B.cxs('Louças.',(68,-6,z,74.6,0,z+4.2,1.6),(72,-6.4,z,74.6,.4,z+7.6),(56,8,z,74.6,22.3,z+.4)); M.cxs('Gabinetes.',(68.6,-22,z,74.6,-10,z+8)); B.cxs('Cubas.',(68.2,-22.2,z+8,74.6,-9.8,z+8.8)); G_.cxs('Boxes.',(55.2,22.4,z,74.8,22.9,z+22))
# 3o andar: espelhado, com outras cores
z=b+e; sofa(K,49,12.4,z,24); B.cxs('Tapetes.',(49,-10,z,73,11,z+.3,.6)); M.cxs('Mesa de centro.',(56,-4,z+.3,66,3,z+3.6,.6)); coz(26.6+6,z,G_) if 0 else None
M.cxs('Cozinhas.',(24.8,-2,z,31,16,z+8.6),(24.8,-2,z+14.6,28,16,z+21.6)); B.cxs('Tampos.',(24.8,-2.2,z+8.6,31.4,16.2,z+9.2)); D.cxs('Geladeiras e cooktops.',(24.8,16.4,z,31.4,22.8,z+18),(26,4,z+9.2,30,10,z+9.5)); mesa(35,-26,z,20,9); cads(G_,(38,-16,z,1),(47,-16,z,1),(38,-31,z,-1),(47,-31,z,-1)); G_.cxs('Quadros.',(54,22.5,z+12,68,22.9,z+20)); G_.cxs('Almofadas.',(53,16.4,z+4,57,18.4,z+7.4,.6),(65,16.4,z+4,69,18.4,z+7.4,.6))
cama(-46.4,2.2,z,K); M.cxs('Criados-mudos.',(-52.4,17,z,-47.8,22.4,z+4.6),(-29.8,17,z,-26.4,22.4,z+4.6)); B.cxs('Abajures.',(-51,18.6,z+4.6,-49,20.6,z+8)); M.cxs('Escrivaninha.',(-38,-31,z+6.8,-26.4,-24,z+7.6),(-38,-31,z,-37,-24,z+7),(-27.4,-31,z,-26.4,-24,z+7)); D.cxs('Monitor e cadeira.',(-34,-28,z+7.6,-29,-27.4,z+12),(-34,-22,z,-30,-18,z+4.4),(-34,-18.8,z,-30,-18,z+8.6)); G_.cxs('Quadros.',(-44,22.5,z+13,-32,22.9,z+20))
B.cxs('Louças.',(-74.6,-6,z,-68,0,z+4.2,1.6),(-74.6,-6.4,z,-72,.4,z+7.6),(-74.6,8,z,-56,22.3,z+.4)); M.cxs('Gabinetes.',(-74.6,-22,z,-68.6,-10,z+8)); B.cxs('Cubas.',(-74.6,-22.2,z+8,-68.2,-9.8,z+8.8)); G_.cxs('Boxes.',(-74.8,22.4,z,-55.2,22.9,z+22))
# terreo: academia e lobby
G_.cxs('Piso da academia.',(-74.8,S+.2,t,-26.2,22.8,t+e)); z=t+e
for x in(-70,-58,-46): D.cxs('Esteiras.',(x,-2,z,x+7,16,z+1.8,.6),(x,14,z+1.6,x+1,15.4,z+11.6),(x+6,14,z+1.6,x+7,15.4,z+11.6),(x,13.6,z+11,x+7,15.6,z+13))
D.cxs('Banco e estante de pesos.',(-70,-24,z,-58,-19,z+4.4,.6),(-34,-4,z,-27,18,z+2),(-34,-4,z+6,-27,18,z+7),(-34,-4,z,-33,-3,z+7),(-34,17,z,-33,18,z+7)); K.cxs('Pesos.',*[(-32.6,y,z+2,-28.4,y+2.4,z+4.4,.4) for y in range(-2,17,4)],*[(-32.6,y,z+7,-28.4,y+2.4,z+9.4,.4) for y in range(-2,17,4)]); K.cxs('Bola.',(-47,-27,z,-42,-22,z+5,2.4))
M.cxs('Balcão da recepção.',(33,6,z,55,11,z+10.4,.4)); B.cxs('Tampo da recepção.',(32.4,5.4,z+10.4,55.6,11.6,z+11.2,.4)); M.cxs('Painel ripado do lobby.',*[(27+2.4*i,22,z,28.4+2.4*i,22.9,z+30) for i in range(19)]); K.cxs('Poltronas do lobby.',(28,-28,z,36,-20,z+4,1),(28,-28,z,30,-20,z+8,.8),(42,-28,z,50,-20,z+4,1),(48,-28,z,50,-20,z+8,.8)); M.cxs('Mesa do lobby.',(37.4,-26,z,40.6,-22,z+3.4,1)); B.cxs('Tapetes.',(25,-31,z,53,-16,z+.2,.6)) if 0 else None
# cobertura
z=c+e; M.cxs('Pergolado.',*[(x,-30,c+22,x+1.2,21,c+23.4) for x in range(32,74,4)],(30,-28.6,c+20.4,75,-27,c+22.2),(30,18,c+20.4,75,19.6,c+22.2),*[(x,y,z,x+1.8,y+1.6,c+20.6) for x in(31,72) for y in(-28.6,18)]); mesa(42,-14,z,22,9); cads(G_,(45,-4.4,z,1),(51.4,-4.4,z,1),(57.8,-4.4,z,1),(45,-18.6,z,-1),(51.4,-18.6,z,-1),(57.8,-18.6,z,-1)); B.cxs('Bancada gourmet.',(34,14,z,52,17.6,z+9),(34,14,z,40,17.6,z+17)); D.cxs('Placas solares.',(2,-28,c+24,22,-16,c+25),(2,-13,c+24,22,-1,c+25)); D.cxs('Churrasqueira.',(35,13.6,z+6,39,14,z+10))
M.cxs('Deck da piscina.',(-78,4,c+e,-60,12,c+4) if 0 else (-76.4,4.2,c+e,-40,10,c+5.6),(-76.4,10,c+e,-40,13,c+3)); B.cxs('Espreguiçadeiras.',(-74,14.4,z,-70,23.6,z+2,.4),(-66,14.4,z,-62,23.6,z+2,.4),(-58,14.4,z,-54,23.6,z+2,.4)); K.cxs('Guarda-sol.',(-49,16,z+15,-37,24,z+16,3.9),(-43.5,19.5,z,-42.5,20.5,z+15.2)); K.cxs('Vasos.',(66,8,z,72,14,z+5,1),(81,-34,40,86,-29,45,1))
for q in(M,G_,K,B,D): q.fim()
Peca('corte_piscina',T+' · Água da piscina',BLUE,mat='PETG').add('water','Água da piscina, vista em corte.',c+1.4,c+9.6,[R(-75.2,S+.2,-34.8,1.2)]).fim()
Peca('corte_guarda',T+' · Guarda-corpos',CLEAR,'Acrylic').add('roof','Guarda-corpos da cobertura.',c+3,c+13,[R(76.8,S+.4,77.8,25)]).add('pool','Guarda-corpo da piscina.',c+11,c+17,[R(-77.4,S+1,-76.4,3.4)]).add('b2','Guarda-corpos das varandas.',a,a+11,[R(86.6,-29.6,87.6,11.6),R(-87.6,-29.6,-86.6,11.6),R(78.2,-29.6,86.6,-28.6),R(-86.6,-29.6,-78.2,-28.6)]).add('b3','Guarda-corpos das varandas.',b,b+11,[R(86.6,-29.6,87.6,11.6),R(-87.6,-29.6,-86.6,11.6),R(78.2,-29.6,86.6,-28.6),R(-86.6,-29.6,-78.2,-28.6)]).fim()
Peca('corte_vidros',T+' · Vidros das varandas',GLASS,'Acrylic').add('g','Vidros do térreo.',t+.6,t+24,[R(76,-28,77,-19),R(-77,-28,-76,10)]).add('v2','Portas das varandas.',a+.6,a+21,[R(76,-26,77,-9),R(-77,-26,-76,-9)]).add('v3','Portas das varandas.',b+.6,b+21,[R(76,-26,77,-9),R(-77,-26,-76,-9)]).fim()
lz=lambda z,*xs:[R(x0,y,x1,y+2) for x0,x1 in xs for y in(-22,2)]
Peca('corte_luz',T+' · Fitas de LED (opcional)','#ffe2b0',mat='PETG').add('l0','Luz da garagem.',35,36,lz(0,(-70,-30),(30,70))).add('l1','Luz do térreo.',71,72,lz(0,(-70,-30),(30,70))).add('l2','Luz do segundo andar.',101,102,lz(0,(-70,-30),(28,50),(58,72))).add('l3','Luz do terceiro andar.',131,132,lz(0,(30,70),(-50,-30),(-72,-58))).fim()
c_=Conj('predio','Prédio em corte 1:100')
for k in['base','placa','letras','marca','solo_rocha','solo_terra','solo_topo','grama','calcada','garagem','terreo','andar_2','andar_3','cobertura','moldura','escada','elevador','madeira','verde','terracota','claro','grafite','piso','piscina','guarda','vidros','luz']: c_.peca(k,'corte_'+k)
CAR=dict(a=[(-62,-13,g),(60,-13,g)],b=[(-39,-13,g)],c=[(38,-13,g)])
c_.itens('vidro_a','carro_vidros','length: 42 mm',CAR['a']); c_.itens('carro_a','carro','length: 42 mm',[(-62,-13,g),(60,-13,g)]); c_.itens('vidro_b','carro_vidros','length: 42 mm',CAR['b']); c_.itens('carro_b','carro_claro','length: 42 mm',[(-39,-13,g)]); c_.itens('vidro_c','carro_vidros','length: 42 mm',CAR['c']); c_.itens('carro_c','carro_terracota','length: 42 mm',[(38,-13,g)])
c_.itens('morador','pessoa','h: 17 mm',[(44,15.6,t+e),(-54.5,3,t+2.4),(-30,-14,a+e,30),(61,-28,t+e,90),(92,-24,40,-70),(-50,8,c+e+0,20) if 0 else (30,2,c+e,60),(-30.6,-10,b+e,0) if 0 else (-61,-14,b+e,60),(66,-30,b+e,-40)])
c_.itens('arvore_grande','arvore','h: 50 mm',[(-92,42,40)]); c_.itens('arvore_media','arvore','h: 42 mm',[(93,27,40),(91,49,40,120),(-56,46,40),(0,46,40,70),(56,46,40,200)]); c_.itens('arvore_baixa','arvore','h: 27 mm',[(-88.5,-20,40,90),(-88.5,4,40,10)])
c_.itens('planta','arvore','h: 15 mm',[(69,11,c+5.6),(83.5,-31.5,45,20),(72,-20,b+e,20) if 0 else (70.4,-26,a+e,20)])
c_.fim()
