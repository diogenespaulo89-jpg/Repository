"""Gerador dos estudos em Partdown: caixas agrupadas por altura, uma peca por cor."""
import math,os,re
P='__PASTA__/opcoes3d/project/'
WOOD='#b5835a';WHITE='#f2eee6';STONE='#bdb8ae';BLUE='#4f9db8';GLASS='#6f8f9c';CLEAR='#cfe3e8';GRASS='#7d9a5b';LEAF='#5f8248';BROWN='#6b4a34'
CLAY='#b8694a';SAGE='#8ea583';OAK='#cba57c';WALNUT='#94694a';GRAPH='#4b5054';TILE='#d6d1c5';CREAM='#efe4cd';ASPH='#8b8d8a';SAND='#dcc59a';SKY='#7f97a3'
OFF=[0.,0.]
MIR=[1]   # -1 espelha a opcao da esquerda para a direita
def n(v): return f'{round(v,3)+0:g} mm'
def pt(p): return '['+', '.join(n(v) for v in p)+']'
def R(x0,y0,x1,y1,c=0,t=0):
    a=OFF; t=t*MIR[0]; s=f'rect({n(x1-x0)}, {n(y1-y0)}, center: {pt((MIR[0]*((x0+x1)/2+a[0]),(y0+y1)/2+a[1]))}'
    return s+(f', corner: {n(c)}' if c else '')+(f', turn: {round(t,2):g} deg' if t else '')+')'
def RT(cx,cy,w,d,t=0,c=0): return R(cx-w/2,cy-d/2,cx+w/2,cy+d/2,c,t)
def C(x,y,d): return f'circle(d: {n(d)}, center: {pt((MIR[0]*(x+OFF[0]),y+OFF[1]))})'
def G(pts,c=0): return 'polygon(['+', '.join(pt((MIR[0]*(x+OFF[0]),y+OFF[1])) for x,y in pts)+']'+(f', corner: {n(c)}' if c else '')+')'
def V(pts,c=0): return 'polygon(['+', '.join(pt(p) for p in pts)+']'+(f', corner: {n(c)}' if c else '')+')'   # sem deslocamento, para planos verticais
def Q(u0,v0,u1,v1,c=0): return f'rect({n(u1-u0)}, {n(v1-v0)}, center: {pt(((u0+u1)/2,(v0+v1)/2))}'+(f', corner: {n(c)}' if c else '')+')'
def rot(lx,ly,cx,cy,t): a=math.radians(t); return cx+lx*math.cos(a)-ly*math.sin(a), cy+lx*math.sin(a)+ly*math.cos(a)
class Peca:
    def __init__(s,f,nome,cor,mat='PLA',camada=.2,paredes=2,ench=15,feito=None):
        s.f,s.nome,s.cor,s.b,s.k=f,nome,cor,[],0; s.cx={}; s.ct={}
        if feito: s.h=feito
        elif mat=='Acrylic': s.h='  material "Acrylic" (density: 1190 kg/m3)\n  color "%s"\n  made by laser\n  or made by cut\n'%cor
        else:
            m=f'made by print(walls: {paredes}, infill: {ench}, layer: {camada:g} mm)'; s.h=f'  material "{mat}"\n  color "{cor}"\n  {m}\n  or {m}, material "PETG"\n'
    def cont(s,nome,formas,sub=()):
        t=''.join(f'    s{i} = {q}\n' for i,q in enumerate(formas))
        if sub: t+=''.join(f'    c{i} = {q}\n' for i,q in enumerate(sub))+'    area = '+' + '.join(f's{i}' for i in range(len(formas)))+''.join(f' - c{i}' for i in range(len(sub)))+'\n'
        return t
    def add(s,nome,com,z0,z1,formas,sub=(),plano=None):
        """Extrusao para cima, de z0 a z1 (ou a partir do plano dado, com altura z1)."""
        pl=plano or f'xy({n(z0)})'; h=z1 if plano else z1-z0
        s.b.append(f'  // {com}\n  sketch {nome}_plan on {pl} {{\n{s.cont(nome,formas,sub)}  }}\n  {nome} = extrude({nome}_plan, {n(h)})\n'); return s
    def cut(s,nome,com,plano,prof,formas,sub=()):
        s.b.append(f'  // {com}\n  sketch {nome}_plan on {plano} {{\n{s.cont(nome,formas,sub)}  }}\n  {nome} = cut({nome}_plan, depth: {n(prof)})\n'); return s
    def raw(s,t): s.b.append(t.rstrip('\n')+'\n'); return s
    def cxs(s,com,*l):
        """Caixas (x0,y0,z0,x1,y1,z1[,canto]) reunidas por altura."""
        for q in l: s.cx.setdefault((com,round(q[2],3),round(q[5],3)),[]).append(R(q[0],q[1],q[3],q[4],q[6] if len(q)>6 else 0))
        return s
    def furo(s,plano,prof,forma): s.ct.setdefault((plano,prof),[]).append(forma); return s
    def fim(s):
        for (com,z0,z1),fs in s.cx.items(): s.k+=1; s.add(f'v{s.k}',com,z0,z1,fs)
        for (pl,pr),fs in s.ct.items(): s.k+=1; s.cut(f'v{s.k}','Vãos das janelas e portas.',pl,pr,fs)
        open(P+s.f+'.part.txt','w').write(f'partdown 3\npart "{s.nome}" {{\n{s.h}'+''.join(s.b)+'  // Ponto de montagem.\n  frame o = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n}\n'); return s
def placa(pre,titulo,texto,y):
    pl=f'xy(8.8 mm)'
    Peca(pre+'_placa',titulo+' · Placa',WHITE,camada=.1).add('plate','Placa de identificação, encaixada na base.',8.8,10.8,[f'rect(110 mm, 14 mm, center: [0, {n(y)}], corner: 2 mm)']).fim()
    Peca(pre+'_letras',titulo+' · Letras da placa',BROWN,camada=.1).raw(f'  // Letras em relevo, na segunda cor.\n  sketch words_plan on xy(10.8 mm) {{ words = text("{texto}", height: 4 mm, font: bold, at: [-51 mm, {n(y-2)}]) }}\n  letters = extrude(words_plan, 0.6 mm)').fim()
    Peca(pre+'_marca',titulo+' · Marca na placa',BROWN,camada=.1).raw(f'  // Marca em relevo.\n  sketch mark_plan on xy(10.8 mm) {{ mark = import("lumina_lab.svg", width: 36.1 mm, at: [33 mm, {n(y)}]) }}\n  mark = extrude(mark_plan, 0.6 mm)').fim()
def base(pre,titulo,W,D,rebaixos,y,com):
    p=Peca(pre+'_base',titulo+' · Base',WOOD,camada=.25,ench=12)
    p.raw(f'  // Corpo da base.\n  sketch base_plan on xy {{ outline = rect({n(W)}, {n(D)}, corner: 6 mm) }}\n  slab = extrude(base_plan, 10 mm)\n  // Quina superior suave.\n  rim = chamfer(edges(slab.top, slab.sides), 1 mm)')
    p.cut('plate','Rebaixo da placa de identificação.','xy(10 mm)',1.2,[f'rect(110.6 mm, 14.6 mm, center: [0, {n(y)}], corner: 2.3 mm)'])
    for i,(nome,prof,formas) in enumerate(rebaixos): p.cut(nome,com[i],'xy(10 mm)',prof,formas)
    return p.fim()
class Conj:
    """Uma opcao: pecas desenhadas no lugar, mais itens comprados repetidos."""
    def __init__(s,f,nome): s.f,s.nome,s.u,s.j,s.c=f,nome,[],[],{}
    def peca(s,nome,arq):
        s.u.append(f'  use {nome} = part("{arq}.part")')
        if nome!='base': s.j.append(f'  joint {nome}_on = fixed(base.o, {nome}.o, same_way: true)')
    def itens(s,nome,arq,par,pos):
        """pos: (x,y,z,giro)"""
        if not pos: return
        s.u.append(f'  use {nome} = part("{arq}.part", copies: {len(pos)}'+(f', {par}' if par else '')+')' if len(pos)>1 else f'  use {nome} = part("{arq}.part"'+(f', {par}' if par else '')+')')
        for i,q in enumerate(pos):
            x,y,z=q[:3]; t=q[3] if len(q)>3 else 0; t=math.radians(t if MIR[0]>0 else 180-t); r=f'{nome}[{i}]' if len(pos)>1 else nome
            s.j.append(f'  frame {nome}_{i}_at = place(origin: [{n(MIR[0]*(x+OFF[0]))}, {n(y+OFF[1])}, {n(z)}], z: [0, 0, 1], x: [{round(math.cos(t),4)+0:g}, {round(math.sin(t),4)+0:g}, 0])\n  joint {nome}_{i}_on = fixed({nome}_{i}_at, {r}.o, same_way: true)')
    def fim(s): open(P+s.f+'.asm.txt','w').write(f'partdown 3\nassembly "{s.nome}" {{\n'+'\n'.join(s.u)+'\n'+'\n'.join(s.j)+'\n}\n')
