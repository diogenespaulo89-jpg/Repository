import subprocess,re,os,numpy as np,trimesh; import fatia as F
from shapely.geometry import LineString; from shapely.ops import unary_union; from vaos import secoes
from PIL import Image,ImageDraw
src='__PASTA__/entrega/casa/impressao_stl/casa_10c_placa_marca_marrom.stl'; m=trimesh.load(src); m.merge_vertices(); c=[(m.bounds[0][0]+m.bounds[1][0])/2,(m.bounds[0][1]+m.bounds[1][1])/2,m.bounds[0][2]]; m.apply_translation([-c[0],-c[1],-c[2]]); m.export('mk.stl'); alvo=secoes(m,np.array([.35]))[0]
out=[]
for nome,ex in (('classico',dict(perimeter_generator='classic',thin_walls=0)),('arachne',dict(perimeter_generator='arachne'))):
    cfg={**F.BASE,**F.NOZ['0.1'],'perimeters':2,'fill_density':'15%',**ex}; open('mk.ini','w').write('\n'.join(f'{a} = {b}' for a,b in cfg.items()))
    subprocess.run(['prusa-slicer','--export-gcode','--center','128,128','--load','mk.ini','-o','mk.gcode','mk.stl'],capture_output=True); x=y=z=E=0.; L=[]; W=[]
    for l in open('mk.gcode'):
        if l.startswith(';Z:'): z=float(l[3:])
        if l.startswith('G92'): q=re.search(r'E(-?[\d.]+)',l); E=float(q[1]) if q else E
        if l.startswith('G1 ') and not re.search('[XY]',l): q=re.search(r' E(-?[\d.]+)',l); E=float(q[1]) if q else E
        if l.startswith('G1 ') and re.search('[XY]',l):
            a=re.search(r'X(-?[\d.]+)',l); b=re.search(r'Y(-?[\d.]+)',l); nx=float(a[1]) if a else x; ny=float(b[1]) if b else y; e=re.search(r' E(-?[\d.]+)',l)
            dE=float(e[1])-E if e else 0; E=float(e[1]) if e else E
            if dE>0 and abs(z-.4)<.01:
                d=((nx-x)**2+(ny-y)**2)**.5; larg=dE*2.405/.1/d+.1*(1-3.14159/4) if d>0 else .2; W.append(larg); L.append(LineString([(x-128,y-128),(nx-128,ny-128)]).buffer(max(.03,min(.35,larg/2))))
            x,y=nx,ny
    U=unary_union(L); out.append(U); falta=alvo.difference(U.buffer(.04)); print(nome,'larguras',np.percentile(W,[2,50,98]).round(2),'coberto %.1f%%'%(100*alvo.intersection(U).area/alvo.area),'maior falha mm2',round(max([g.area for g in (falta.geoms if hasattr(falta,'geoms') else [falta])] or [0]),3))
S=40; I=Image.new('RGB',(37*S,20*S),'white'); D=ImageDraw.Draw(I)
for r,(U,cor) in enumerate([(alvo,'#8a6a50'),(out[0],'#6b4a34'),(out[1],'#6b4a34')]):
    oy=3.3+r*6.6
    for g in (U.geoms if hasattr(U,'geoms') else [U]):
        D.polygon([((X+18.5)*S,(oy-Y)*S) for X,Y in g.exterior.coords],fill=cor); [D.polygon([((X+18.5)*S,(oy-Y)*S) for X,Y in h.coords],fill='white') for h in g.interiors]
I.save('marca.png')
