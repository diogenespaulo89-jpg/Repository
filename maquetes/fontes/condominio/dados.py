"""Medidas do condomínio 1:300, em mm. Origem no centro da base; z = 0 na face de baixo do terreno."""
from dsl import *
import math
TR=3.0                                   # profundidade do rebaixo da base
T1,T2,T3,W=1.8,2.4,2.8,3.4               # topo do azul, do verde, das ruas e das calcadas
H=10.4                                   # pe-direito com laje: 3,1 m
LOTES=[-84.8,-42.4,0.,42.4,84.8]
SITIO=(-106,-76,106,96)
F=.25                                    # folga por lado entre casca e miolo
# ---- areas do chao
RUA=[(-106,-4,106,18),(62,-76,96,-3.9)]
CALC=[(-106,18,106,22),(-106,-8,58,-4),(58,-76,62,-4),(96,-76,100,-4),(100,-8,106,-4)]
ILHA=(74,-70,84,-22,3)
ACESSO=[(-15.1,-3.2,57),(-17,-7.6,44.8),(-14.9,-6.1,46.8),(4.5,13.3,37),(3.2,15.1,57)]          # x0, x1, fundo, em cada lote
SOLEIRA=[[(-17.7,36.8,17.7,73.2)],[(-8.2,34.8,18.2,73.2),(-18.8,42.8,-7,67.2)],[(-18.2,34.8,18.2,73.2)],[(-16.2,34.8,16.2,71.2),(-17.2,31.8,3.2,36)],[(-17.7,36.8,17.7,73.2)]]
PISANTE=[(-1.6,2,[23.4,26.2,29,31.8]),(3.2,6.8,[23.4,26.2,29,31.8]),(-2.3,1.3,[23.4,26.2,29,31.8]),(-5.6,-2,[23.4,26.2,28.6]),(-2,1.6,[23.4,26.2,29,31.8])]
DECKC=(-104,-73,-27,-33,1)
PISC=(-98,-67,-46,-47,2); INF=(-36.5,-58,15)
PCASA=[(c-5.6,78,c+7.6,86.6,1) for c in LOTES]; DCASA=[(c-9,73,c+11,91,.6) for c in LOTES]
QUADRA=(-19,-71,11,-13); MEIOQ=(-20.2,-72.2,12.2,-11.8)
AREIA=(19,-40,53,-13,1); MEIOA=(18,-41,54,-12,1.6)
PRACA=(34,-57)
SALAO=(-100,-30,-52,-12); PSALAO=(-104.4,-33.5,-47.6,-9.6)
CAMINHO=[(-79,-10,-73,-7.6),(-27.5,-46,-19.8,-42),(-7,-12.2,-1,-7.6),(33,-12.4,39,-7.6),(11.8,-59,58.5,-55),(32.2,-52,35.8,-40.6),(55.2,-60,58.4,-40),(99.6,-60,102.8,-40)]
grow=lambda q,g:(q[0]-g,q[1]-g,q[2]+g,q[3]+g)+((max(q[4]+g,.05),) if len(q)>4 else ())
# ---- cercas-vivas: mureta impressa de 1,2 mm, coberta de espuma
SEBE=[(x-.6,40,x+.6,93.4) for x in(-63.6,-21.2,21.2,63.6)]+[(-105.3,93.4,105.3,94.6)]; SEBEF=[(-105.3,-75.3,57,-74.1)]
HS,HSF,CAPA=2.6,1.6,.7                   # altura da mureta acima da calcada, na frente, e espessura da espuma
# ---- arvores (x, y)
ARVG=[(-99,86.5),(-68.5,86.5),(-26.6,86.5),(15.8,86.5),(58.2,86.5),(99.5,86.5),(-34,-21.5)]
ARVP=[(-92,-5.8),(-62,-5.8),(-28,-5.8),(20,-5.8),(50,-5.8),(-63.6,20),(-21.2,20),(21.2,20),(63.6,20),(103,20),PRACA,(-29,28),(30.6,27.6),(17,-67),(49,-67),(98,-26),(79,-26.5)]
DG,DP=2.6,2.1                            # furos do terreno
ARB=[(-103.4,27),(-66,32.6),(-46.6,31.2),(-33,31.6),(-20.6,31.6),(19.4,31.6),(24,28.4),(60.6,31.6),(66,33),(103.4,33),(-43.6,-22),(-24,-32),(14.9,-20),(56,-22),(103.2,-34),(56,-68)]
# ---- mobiliario do clube
SOL=[(-90,-41),(-74,-41),(-58,-41),(-42,-41)]
ESPR=[x+d for x,_ in SOL for d in(-5.6,2.6)]; ESPY=-46        # cada espreguicadeira tem 2 x 6
MESA=[(-84,-70),(-66,-70),(-48,-70)]
# ---- portaria
GUAR=(74.6,-58,83.4,-42); PORT=[(56,-59,58,-41),(100,-59,102,-41)]; HP=12.   # muros que sustentam a marquise
CANC=[(82.,-59.7,1),(76.,-40.3,-1)]    # poste (x, y) e lado do braco
# ---- quadra e balanco
GOL=[-68.2,-15.8]; GOLX=(-8.4,.4)
BAL=(45.5,-34,-19)
# ---- casas: canto do nucleo etc.
def anel(x0,y0,x1,y1): return R(x0,y0,x1,y1)
def L(cx,e,a,b): return (min(cx+e*a,cx+e*b),max(cx+e*a,cx+e*b))
def cx_(cx,e,x0,y0,x1,y1): a,b=L(cx,e,x0,x1); return (a,y0,b,y1)
# contorno externo do terreo de cada casa (uniao de retangulos), em coordenadas do lote
TERREO={0:[(-3,38,16.5,72),(-16.5,58,-2.9,72)],1:[(-7,36,17,72)],2:[(-4,40,17,72),(-17,46,-3.9,72)],3:[(-15,36,15,70)]}
def dentro(rs,d):
    """Contorno recuado de d, para retangulos que se encostam por um lado comum."""
    if len(rs)==1: q=rs[0]; return [(q[0]+d,q[1]+d,q[2]-d,q[3]-d)]
    a,b=rs; return [(a[0]+d,a[1]+d,a[2]-d,a[3]-d),(b[0]+d,b[1]+d,a[0]+d+.1,b[3]-d)]
def nucleo(i):
    """retangulos do miolo do terreo, absolutos"""
    k,e=(0,-1) if i==4 else (i,1); return [cx_(LOTES[i],e,*q) for q in dentro(TERREO[k],T+F)]
ALTN=[H-2.0,16.6,H-2.0,17.0,H-2.0]       # altura dos miolos do terreo

# ---- lugares das pecas repetidas: (x, y, z, giro)
CARROS=dict(branco=[(LOTES[0]-9.3,46.5,W,0),(30,1.4,T3,90),(LOTES[4]+9.2,29,W,0)],grafite=[(-50,12.6,T3,-90),(LOTES[3]+8.9,27.6,W,0)],cinza=[(90,-68.2,T3,180),(LOTES[2]-10.5,31,W,0)])
PESSOAS=[(-66,-37.4,W,20),(-49.6,-37.6,W,200),(-31,-41,W,50),(-33,-70,W,80),(-101,-46,W,10),(-7,-37,3.2,120),(1,-52,3.2,30),(-9,-29,3.2,200),(37.5,-23,T2+.6,80),(41,-31,T2+.6,10),(28.6,-57,W,60),(-44.5,-6,W,45),(-47,20,W,10),(-44,20.2,W,190)]
PORTOES=[(LOTES[1]-12.3,43.5,W),(LOTES[2]-10.5,45.5,W),(LOTES[3]+8.9,35.5,W)]
