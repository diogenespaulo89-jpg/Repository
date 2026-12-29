"""Pequena linguagem de apoio: escreve peças em Partdown."""
import math
P='__PASTA__/cad3/project/'
WOOD='#8a674c';WHITE='#f2eee6';STONE='#bdb8ae';BLUE='#4f9db8';GRASS='#7d9a5b';LEAF='#5f8248';BROWN='#6b4a34';GLASS='#6f8f9c';CLEAR='#cfe3e8'
CLAY='#b8694a';GRAPH='#4b5054';SAND='#dcc59a'
def n(v): return f'{round(v,3)+0:g} mm'
def pt(p): return '['+', '.join(n(v) for v in p)+']'
def R(x0,y0,x1,y1,c=0,t=0): return f'rect({n(x1-x0)}, {n(y1-y0)}, center: {pt(((x0+x1)/2,(y0+y1)/2))}'+(f', corner: {n(c)}' if c else '')+(f', turn: {round(t,2):g} deg' if t else '')+')'
def RC(cx,cy,w,d,c=0,t=0): return R(cx-w/2,cy-d/2,cx+w/2,cy+d/2,c,t)
def C(x,y,d): return f'circle(d: {n(d)}, center: {pt((x,y))})'
def G(p,c=0): return 'polygon(['+', '.join(pt(q) for q in p)+']'+(f', corner: {n(c)}' if c else '')+')'
O='  // Ponto de montagem.\n  frame o = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n'
class Peca:
    def __init__(s,f,nome,cor,camada='0.2',paredes=2,ench=15,peca=None,feito=None,par='',mat='PLA'):
        s.f,s.nome,s.b,s.fr=f,nome,[par],''
        if feito: s.h=feito
        else:
            m=f'made by print(walls: {paredes}, infill: {ench}, layer: {camada} mm'+(f', multicolor: true, piece: "{peca}"' if peca else '')+')'
            s.h=f'  material "{mat}"\n  color "{cor}"\n  {m}\n  or {m}, material "PETG"\n'
    def _sk(s,nome,plano,formas,sub):
        t=f'  sketch {nome}_plan on {plano} {{\n'
        t+=''.join(f'    s{i} = {q}\n' for i,q in enumerate(formas))
        if sub:
            t+=''.join(f'    c{i} = {q}\n' for i,q in enumerate(sub)); K=12
            def junta(l,k,m):   # somas curtas: a linguagem recusa expressoes longas
                a=[f'{l}{i}' for i in range(k)]
                if k<=K: return ' + '.join(a),''
                gs=[a[i:i+K] for i in range(0,k,K)]; return ' + '.join(f'{m}{i}' for i in range(len(gs))),''.join(f'    {m}{i} = {" + ".join(g)}\n' for i,g in enumerate(gs))
            A,ta=junta('s',len(formas),'a'); B,tb=junta('c',len(sub),'b'); t+=ta+tb+f'    area = {A} - ({B})\n'
        return t+'  }\n'
    def add(s,nome,com,z0,z1,formas,sub=()): s.b.append(f'  // {com}\n'+s._sk(nome,f'xy({n(z0)})',formas,sub)+f'  {nome} = extrude({nome}_plan, {n(z1-z0)})\n'); return s
    def ext(s,nome,com,plano,h,formas,sub=(),mais=''): s.b.append(f'  // {com}\n'+s._sk(nome,plano,formas,sub)+f'  {nome} = extrude({nome}_plan, {n(h)}{mais})\n'); return s
    def cut(s,nome,com,plano,prof,formas,sub=()): s.b.append(f'  // {com}\n'+s._sk(nome,plano,formas,sub)+f'  {nome} = cut({nome}_plan, depth: {n(prof)})\n'); return s
    def cutz(s,nome,com,z1,z0,formas,sub=()): return s.cut(nome,com,f'xy({n(z1)})',z1-z0,formas,sub)
    def raw(s,t): s.b.append(t.rstrip('\n')+'\n'); return s
    def pe(s,f,c=.4): return s.raw(f'  // Chanfro da primeira camada, para o encaixe não travar.\n  foot_rim = chamfer(edges({f}.bottom, {f}.sides), {n(c)})')
    def frame(s,nome,o,z=(0,0,1),x=(1,0,0)): s.fr+=f'  frame {nome} = place(origin: [{", ".join(v if isinstance(v,str) else n(v) for v in o)}], z: {list(z)}, x: {[round(v,4)+0 for v in x]})\n'; return s
    def fim(s,mesa=None):
        t=f'partdown 3\npart "{s.nome}" {{\n{s.h}'+''.join(s.b)+s.fr+O
        if mesa: t+=f'  // Face que vai na mesa da impressora.\n  frame print_bed = place({mesa}, at: [0, 0])\n'
        open(P+s.f+'.part.txt','w').write(t+'}\n'); return s
def folha(f,nome,cor,com,forma): Peca(f,nome,cor,feito=f'  material "Acrylic" (density: 1190 kg/m3)\n  color "{cor}"\n  made by laser\n  or made by cut\n',par='  param glass_t = 1 mm in 1..2 mm "Espessura do acrílico"\n').raw(f'  // {com}\n  sketch plan on xy {{ outline = {forma} }}\n  pane = extrude(plan, glass_t)').fim()
# ---- paredes com vãos. T = espessura da parede
T=1.2
def panos(u0,u1,v0,v1,k=1,m=.8):
    """k panos de vidro separados por montantes de m mm."""
    a=(u1-u0-(k-1)*m)/k; return [(u0+i*(a+m),v0,u0+i*(a+m)+a,v1) for i in range(k)]
PL=dict(frente=lambda y,d:(f'xz({n(-(y-.05))})',d+.05),fundo=lambda y,d:(f'xz({n(-(y-d))})',d+.05),direita=lambda x,d:(f'yz({n(x+.05)})',d+.05),esquerda=lambda x,d:(f'yz({n(x+d)})',d+.05))
def vao(p,nome,com,lado,face,q,prof=None):
    """Abre os retangulos q (u0,v0,u1,v1) na parede do lado dado, cuja face externa esta em face."""
    pl,d=PL[lado](face,(T+.05) if prof is None else prof); p.cut(nome,com,pl,d,[R(*r) for r in q])
def ripas(u0,u1,v0,v1,passo,jan,larg=.6):
    """Sulcos verticais entre u0 e u1, interrompidos onde ha janela (u0,v0,u1,v1 da janela inteira)."""
    k=round((u1-u0)/passo); st=(u1-u0)/k; o=[]
    for i in range(1,k):
        u=u0+i*st; w=[j for j in jan if j[0]-larg/2-.7<u<j[2]+larg/2+.7]   # deixa ao menos 0,7 mm de ripa ao lado da janela
        cs=sorted((j[1]-.4,j[3]+.4) for j in w); z=v0
        for a,b in cs:
            if a-z>.8: o.append((u-larg/2,z,u+larg/2,a))
            z=b
        if v1-z>.8: o.append((u-larg/2,z,u+larg/2,v1))
    return o
