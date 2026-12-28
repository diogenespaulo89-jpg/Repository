from lib import *
import lib
# Apartamento decorado 1:50 (1 m = 20 mm). Coordenadas do apartamento: x 0..192, y 0..168; piso pronto em z = 12.
lib.OFF[:]=[-96,-74]; lib.MIR[0]=-1; F=12; H=F+24; T=F+54; T_='Apartamento'
base('apto',T_,220,200,[('pocket',2,[R(-.3,-.3,192.3,168.3)])],-87,['Encaixe da laje do apartamento.'])
placa('apto',T_,'APARTAMENTO 1:50',-87)
# ---------------- paredes
e,i=3,2.4
fora=[R(0,0,e,168),R(106,0,192,e)]
dentro=[R(106,0,108.4,78),R(106,98,108.4,168),R(3,37,8,39.4),R(100,37,108,39.4),
 R(108,62,111,64.4),R(127,62,133,64.4),R(147,62,190,64.4),R(108,100,111,102.4),R(127,100,164,102.4),R(178,100,190,102.4),
 R(129,64,131.4,101),R(159,64,161.4,101),R(27.6,117,30,136),R(27.6,151,30,166),R(2,116.6,30,119)]
altas=[R(0,165,192,168),R(189,0,192,168)]
p=Peca('apto_paredes',T_+' · Laje e paredes',WHITE)
p.add('slab','Laje do apartamento.',8,11,[R(0,0,192,168)])
p.add('low','Paredes cortadas a 1,20 m, para ver os ambientes por cima.',10.8,H-1,fora+dentro)
p.add('tall','Paredes do fundo e da lateral na altura total, com 2,70 m.',10.8,T-1,altas)
p.add('kerb','Mureta que recebe o guarda-corpo da varanda.',10.8,F+3,[R(2,0,107,3)])
p.cut('rail_slot','Canaleta do guarda-corpo.',f'xy({n(F+3)})',2,[R(3,1,106,2.4)])
p.cut('front_window','Janela da suíte, aberta até a linha de corte.',f'xy({n(H-1)})',13,[R(118,-1,160,4)])
p.cut('side_windows','Janelas da fachada lateral.','yz(-92 mm)',5,[Q(70-74,F+34,82-74,F+45),Q(118-74,F+23,142-74,F+45)])
p.fim()
def topo(l,z): return l
p=Peca('apto_corte',T_+' · Linha de corte',BROWN)
p.add('low','Topo das paredes baixas, na cor do corte.',H-1,H,fora+dentro,[R(118,-1,160,4),R(-1,165,200,170),R(189,-1,200,170)])
p.add('tall','Topo das paredes altas.',T-1,T,altas); p.fim()
# ---------------- pisos (encaixados entre as paredes, 1 mm)
f=.2
sala=[R(3+f,39.4+f,106-f,116.6-f),R(30+f,116,106-f,165-f),R(105,78+f,109,98-f)]
corr=[R(108.4+f,64.4+f,129-f,100-f),R(111+f,62,127-f,65),R(111+f,99,127-f,103)]
st1=[R(108.4+f,3+f,189-f,62-f)]; st2=[R(108.4+f,102.4+f,189-f,165-f)]
wc=[R(131.4+f,64.4+f,159-f,100-f),R(161.4+f,64.4+f,189-f,100-f),R(133+f,61.9,147-f,65),R(164+f,99,178-f,102.5)]
serv=[R(3+f,119+f,27.6-f,165-f),R(27,136+f,30,151-f)]; var=[R(3+f,3+f,106-f,37-f),R(8+f,36,100-f,39.4)]
tap=[R(24,43,67,76.4,1.5),R(136,7,178,53,1.5),R(136,107,178,149.5,1.5)]
p=Peca('apto_piso_madeira',T_+' · Piso de madeira',OAK); p.add('floor','Piso de madeira da sala, do corredor e das suítes.',11,F,sala+corr+st1+st2,[R(3,36,8.2,40)]+[R(27,136,30.2,151)])
juntas=[R(3,y-.2,189,y+.2) for y in range(43,165,5)]+[R(108,y-.2,189,y+.2) for y in range(7,40,5)]
p.cut('boards','Juntas das réguas.',f'xy({n(F)})',.35,juntas)
p.cut('rugs','Rebaixo dos tapetes.',f'xy({n(F)})',.6,tap); p.fim()
p=Peca('apto_piso_ceramica',T_+' · Piso cerâmico',TILE); p.add('floor','Piso da varanda, dos banheiros e da lavanderia.',11,F,wc+serv+var)
p.cut('joints','Juntas das placas.',f'xy({n(F)})',.35,[R(x-.2,0,x+.2,40) for x in range(13,106,10)]+[R(3,y-.2,106,y+.2) for y in(13,23,33)]+[R(131,y-.2,189,y+.2) for y in(70,76,82,88,94)]+[R(x-.2,64,x+.2,101) for x in(137,143,149,155,167,173,179,185)]+[R(3,y-.2,28,y+.2) for y in range(125,165,6)]+[R(x-.2,119,x+.2,165) for x in(9,15,21)]); p.fim()
Peca('apto_tapetes',T_+' · Tapetes',CREAM).add('rugs','Tapetes rentes ao piso.',F-.6,F+.2,[q.replace(', corner: 1.5 mm',', corner: 1.3 mm') for q in tap]).fim()
# ---------------- moveis em madeira
W=Peca('apto_madeira',T_+' · Móveis em madeira',WALNUT)
def cad(x,y,t,w=8,d=8):   # cadeira: assento e encosto
    ax,ay=rot(0,d/2-.7,x,y,t); return RT(x,y,w,d,t,1), RT(ax,ay,w,1.4,t,.5)
W.add('kitchen','Armários da cozinha: bancada, torre da geladeira e aéreos.',F,F+17,[R(44,153.4,86,164.8),R(37,122.6,81,132.4)])
W.add('uppers','Armários aéreos e torre.',F+30,F+46,[R(44.2,158,57.4,164.8),R(68.6,158,86,164.8),R(30.4,151.6,44,164.8)])
W.add('fridge_sides','Laterais da torre da geladeira.',F,F+30.2,[R(43,151.6,44.2,164.8)])
W.add('entry','Porta de entrada.',F,F+42,[R(89,164,104,164.9)])
W.add('leaves','Portas internas abertas.',F,F+23,[R(111.2,46,112.4,61.8),R(111.2,102.6,112.4,118.4),R(133.2,64.8,134.4,78.4),R(164.2,86,165.4,99.8)])
W.add('rack','Rack da sala.',F,F+8,[R(3.4,44,11,77)]); W.add('slats','Painel ripado atrás da TV.',F+8,F+23,[R(3.2,y,4.4,y+2) for y in range(44,77,3)])
W.add('table_tops','Tampos: jantar, varanda, centro e escrivaninha.',F+13.6,F+15,[R(32,87,66,103,1.5),R(36,12.5,62,27.5,1.5),R(108.8,121,119,146,.6)])
W.add('table_feet','Pés das mesas.',F,F+13.7,[R(37,92,61,98,1),R(41,17,57,23,1),R(109,121.2,118.6,122.6),R(109,144.4,118.6,145.8)])
W.add('coffee','Mesa de centro.',F+.2,F+7,[C(49,58,13),C(57,66,8)])
W.add('closet','Guarda-roupa da suíte 1, cortado com as paredes.',F,F+23,[R(108.6,3.4,120.6,44)]); W.cut('closet_lines','Portas do guarda-roupa.',f'yz({n(-(120.6-96)+.6)})',.6,[Q(y-74-.25,F+1,y-74+.25,F+24) for y in(13.5,23.7,33.8)])
W.add('closet2','Guarda-roupa da suíte 2, na parede alta.',F,F+47,[R(114,153,150,164.8)]); W.cut('closet2_lines','Portas do guarda-roupa.',f'xz({n(-(153-74))})',.6,[Q(96-x-.25,F+1,96-x+.25,F+46) for x in(123,132,141)])
W.add('beds','Base das camas.',F+.2,F+5,[R(148,14,187.4,46,.8),R(148,113,187.4,143,.8)])
W.add('heads','Cabeceiras.',F,F+21,[R(187.2,5,188.8,55),R(187.2,104.6,188.8,151.4)])
W.add('panel','Painel ripado da suíte 1, na altura da porta.',F+21,F+44,[R(187.8,y,189,y+2.2) for y in[5+3.4*i for i in range(15)]])
W.add('nights','Criados-mudos.',F+.2,F+8.6,[R(180.4,5.4,187.4,12.4,.6),R(180.4,47.6,187.4,54.6,.6),R(180.4,104.9,187.4,111.4,.6),R(180.4,144.6,187.4,151.2,.6)])
W.add('vanities','Gabinetes dos banheiros.',F+4,F+15.6,[R(149,64.8,158.8,75.4),R(179.4,89,188.8,99.6)]); W.add('vanity_feet','Apoio dos gabinetes.',F,F+4.2,[R(151,66,158.8,74.4),R(181.4,90,188.8,98.6)])
W.add('grill_box','Armário da churrasqueira.',F,F+17,[R(3.4,3.4,15,13),R(3.4,24,15,36.6)]); W.add('side_table','Mesa lateral da varanda.',F,F+8,[C(79.5,20.8,6)])
W.fim()
# ---------------- estofados verdes
S=Peca('apto_verde',T_+' · Estofados verdes',SAGE)
S.add('sofa_seat','Sofá com chaise.',F,F+8.2,[R(86,42,104.4,77.5,1.4),R(67.6,42,88,56,1.4)]); S.add('sofa_back','Encosto e braços.',F,F+15.6,[R(99.4,42,104.8,77.5,1.4)]); S.add('sofa_arms','Braço.',F,F+11.4,[R(86,74.2,104,77.5,1)])
S.add('blankets','Mantas das camas.',F+10,F+11,[R(147.6,13.6,169,46.4,.8)]); S.add('blanket_drop','Caída da manta.',F+5,F+10.2,[R(147,13.6,148,46.4,.4)])
ch=[cad(x,109,0) for x in(38.5,49,59.5)]+[cad(x,81.4,180) for x in(38.5,49,59.5)]
S.add('chairs','Cadeiras da mesa de jantar.',F,F+9,[c[0] for c in ch]); S.add('chair_backs','Encostos.',F,F+17,[c[1] for c in ch])
S.add('tiles','Revestimento da cozinha.',F+18,F+30,[R(44.2,164.3,86,164.9)]); S.add('showers','Piso dos boxes.',F,F+.6,[R(131.7,86.4,158.8,99.7),R(161.7,64.7,188.8,78)]); S.fim()
# ---------------- terracota
K=Peca('apto_terracota',T_+' · Estofados terracota',CLAY)
def polt(x,y,t):
    a=[RT(*rot(0,0,x,y,t),13,13,t,2)]; b=[RT(*rot(0,5,x,y,t),13,3.4,t,1.4),RT(*rot(-5.2,0,x,y,t),2.8,13,t,1.2),RT(*rot(5.2,0,x,y,t),2.8,13,t,1.2)]; return a,b
A=[polt(34,50,122),polt(93.4,27.6,-12),polt(93.4,11.4,192),polt(131,13,150)]
K.add('arm_seats','Poltronas.',F+.2,F+8,sum((q[0] for q in A),[])); K.add('arm_backs','Braços e encostos.',F+.2,F+12.6,sum((q[1] for q in A),[]))
vc=[cad(42.5,31.4,0,7.6,7),cad(55.5,31.4,0,7.6,7),cad(42.5,8.6,180,7.6,7),cad(55.5,8.6,180,7.6,7)]
K.add('patio_chairs','Cadeiras da varanda.',F,F+9,[c[0] for c in vc]); K.add('patio_backs','Encostos.',F,F+16,[c[1] for c in vc])
K.add('blanket2','Manta da suíte 2.',F+10,F+11,[R(147.6,112.6,167,143.4,.8)]); K.add('blanket2_drop','Caída da manta.',F+5,F+10.2,[R(147,112.6,148,143.4,.4)])
K.add('cushions','Almofadas do sofá.',F+8.2,F+13.6,[R(95.6,60.6,99.4,67.6,1.2),R(95.6,44,99.4,51,1.2)]); K.fim()
# ---------------- brancos
B=Peca('apto_branco',T_+' · Camas, tampos e louças',CREAM)
B.add('mattress','Colchões.',F+5,F+10,[R(148,14,187.2,46,1.4),R(148,113,187.2,143,1.4)]); B.add('pillows','Travesseiros.',F+10,F+13,[R(177.4,16,186.4,29,2),R(177.4,31,186.4,44,2),R(177.4,114.6,186.4,127.2,2),R(177.4,128.8,186.4,141.4,2)])
B.add('tops','Tampos da cozinha e da churrasqueira.',F+17,F+18,[R(44.2,152.8,86.4,164.3),R(36.4,122,82,133),R(3.4,3.4,15.4,13),R(3.4,24,15.4,36.6)]); B.add('grill','Churrasqueira.',F,F+23,[R(3.4,13,15.4,24)]); B.cut('grill_mouth','Boca da churrasqueira.',f'yz({n(-(15.4-96)+9)})',9,[Q(15-74,F+11,22-74,F+19)])
B.add('sink_tops','Bancadas dos banheiros.',F+15.6,F+17,[R(148.6,64.6,158.8,75.8),R(179,88.6,188.8,99.8)],[C(153.6,70.2,6),C(184,94.2,6)])
B.add('toilets','Vasos sanitários.',F,F+8,[R(147,77.6,154,83.6,2.6),R(177,81,184,87,2.6)]); B.add('tanks','Caixas acopladas.',F,F+14,[R(153,77.2,158.8,84,.8),R(183,80.6,188.8,87.4,.8)])
B.add('laundry','Máquina de lavar e tanque.',F,F+17,[R(3.4,121,15.4,133,.8),R(3.4,134.4,14,144,.6)]); B.cut('laundry_mark','Porta da máquina e cuba do tanque.',f'xy({n(F+17)})',5,[R(5.4,136,12.4,142.4,1)])
B.add('curtains','Cortinas da suíte 2.',F+22,F+50,[R(187.6,y,189,y+1.6,.6) for y in(110.4,112.6,114.8,143.6,145.8,148)])
B.add('lamps','Abajures.',F+8.6,F+14.6,[C(184,9,4.2),C(184,51,4.2),C(184,108.2,4.2),C(184,148,4.2)]); B.fim()
# ---------------- grafite
D=Peca('apto_grafite',T_+' · Eletros e metais',GRAPH)
D.add('fridge','Geladeira.',F,F+29.8,[R(30.6,152,42.8,164.8,.4)]); D.add('hood','Coifa.',F+30,F+38,[R(58,158.6,68,164.8)]); D.add('hood_duct','Duto da coifa.',F+38,F+53,[R(61,161,65,164.8)])
D.add('cooktop','Cooktop e cuba.',F+18,F+18.5,[R(57,154.4,69,162,.4),R(50,124.6,61,130.6,.6)]); D.add('tv','TV.',F+10,F+22,[R(4.4,48,5.4,72.6)])
D.add('monitor','Monitor do home office.',F+17,F+25,[R(110.4,127,111.2,139.6)]); D.add('monitor_foot','Pé do monitor.',F+15,F+17.2,[R(109.8,131,113,135.6)])
D.add('office_chair','Cadeira do home office.',F,F+9,[C(125,133.5,8.4)]); D.add('office_back','Encosto.',F,F+17,[R(128.4,129.8,129.8,137.2,.5)]); D.add('burner','Grelha da churrasqueira.',F+11,F+12,[R(7,15.2,15,21.8)]); D.fim()
# ---------------- acrilico
Peca('apto_guarda',T_+' · Guarda-corpo da varanda',CLEAR,'Acrylic').add('pane','Guarda-corpo de acrílico.',F+1,F+22,[R(3.2,1.2,105.8,2.2)]).fim()
Peca('apto_vidros',T_+' · Vidros da sala e janelas',GLASS,'Acrylic').add('doors','Portas de correr da varanda.',F,F+23.5,[R(8.4,37,39,38),R(70,38.2,99.6,39.2)]).add('front','Janela da suíte.',F+10,F+23.5,[R(118.2,1,159.8,2)]).add('sides','Janelas da fachada lateral.',F+23,F+45,[R(190,118.2,191,141.8)]).add('bath','Janela do banheiro.',F+34,F+45,[R(190,70.2,191,81.8)]).fim()
Peca('apto_box',T_+' · Boxes dos banheiros',CLEAR,'Acrylic').add('panes','Boxes de acrílico.',F+.6,F+22,[R(141,85.4,158.6,86.4),R(161.8,78.2,179,79.2)]).fim()
Peca('apto_espelho',T_+' · Quadros e espelhos',SKY).add('mirror','Espelho do banheiro.',F+20,F+36,[R(188.4,90,189,99)]).fim()
c=Conj('apartamento','Apartamento decorado 1:50')
for k in['base','placa','letras','marca','paredes','corte','piso_madeira','piso_ceramica','tapetes','madeira','verde','terracota','branco','grafite','guarda','vidros','box','espelho']: c.peca(k,'apto_'+k)
c.itens('morador','pessoa','h: 34 mm',[(76,99,F,35)])
c.itens('planta','arvore','h: 26 mm',[(9.5,83,F),(68.6,29.5,F),(24,29.5,F,60)]); c.itens('vaso','arbusto','h: 10 mm',[(75,8.6,F),(26,8.4,F,90),(116,58,F,40)] if 0 else [(75,8.6,F),(26,8.4,F,90)])
c.fim()
