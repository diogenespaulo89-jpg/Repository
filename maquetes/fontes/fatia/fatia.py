"""Fatia cada peca com parametros proximos aos da A1 e resume tempo, peso e avisos.
Uso: fatia.py built projeto saida.json [peca...]"""
import sys,os,re,json,subprocess,time
sys.path.insert(0,'__PASTA__/render')
import numpy as np
from pecas import carrega
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__))
BASE=dict(printer_technology='FFF',bed_shape='0x0,256x0,256x256,0x256',max_print_height=256,gcode_flavor='marlin2',machine_limits_usage='time_estimate_only',
 machine_max_acceleration_x='12000,12000',machine_max_acceleration_y='12000,12000',machine_max_acceleration_z='1500,1500',machine_max_acceleration_e='5000,5000',machine_max_acceleration_extruding='12000,12000',machine_max_acceleration_retracting='5000,5000',machine_max_acceleration_travel='9000,9000',
 machine_max_feedrate_x='500,500',machine_max_feedrate_y='500,500',machine_max_feedrate_z='30,30',machine_max_feedrate_e='30,30',machine_max_jerk_x='9,9',machine_max_jerk_y='9,9',machine_max_jerk_z='3,3',machine_max_jerk_e='3,3',
 filament_diameter=1.75,filament_density=1.26,temperature=220,first_layer_temperature=220,bed_temperature=65,first_layer_bed_temperature=65,
 retract_length=0.8,retract_speed=30,retract_lift=0.4,travel_speed=700,perimeter_generator='arachne',fill_pattern='grid',top_fill_pattern='monotoniclines',skirts=0,brim_width=0,brim_type='no_brim',support_material=0,
 slowdown_below_layer_time=6,min_print_speed=20,fan_always_on=1,cooling=1,bridge_speed=50,seam_position='aligned',gcode_comments=0,elefant_foot_compensation=0.075)
NOZ={'0.25':dict(nozzle_diameter=.6,layer_height=.25,first_layer_height=.25,extrusion_width=.62,perimeter_extrusion_width=.62,external_perimeter_extrusion_width=.62,infill_extrusion_width=.62,solid_infill_extrusion_width=.62,top_infill_extrusion_width=.62,first_layer_extrusion_width=.62,top_solid_layers=4,bottom_solid_layers=3,filament_max_volumetric_speed=21,external_perimeter_speed=150,perimeter_speed=200,infill_speed=250,solid_infill_speed=200,top_solid_infill_speed=150,first_layer_speed=50,small_perimeter_speed='50%'),
 '0.2':dict(nozzle_diameter=.4,layer_height=.2,first_layer_height=.2,extrusion_width=.45,perimeter_extrusion_width=.45,external_perimeter_extrusion_width=.42,infill_extrusion_width=.45,solid_infill_extrusion_width=.42,top_infill_extrusion_width=.42,first_layer_extrusion_width=.5,top_solid_layers=5,bottom_solid_layers=3,filament_max_volumetric_speed=21,external_perimeter_speed=200,perimeter_speed=300,infill_speed=270,solid_infill_speed=250,top_solid_infill_speed=200,first_layer_speed=50,small_perimeter_speed='50%'),
 '0.1':dict(nozzle_diameter=.2,layer_height=.1,first_layer_height=.1,extrusion_width=.22,perimeter_extrusion_width=.22,external_perimeter_extrusion_width=.22,infill_extrusion_width=.22,solid_infill_extrusion_width=.22,top_infill_extrusion_width=.22,first_layer_extrusion_width=.25,top_solid_layers=7,bottom_solid_layers=5,filament_max_volumetric_speed=2,external_perimeter_speed=120,perimeter_speed=150,infill_speed=100,solid_infill_speed=150,top_solid_infill_speed=150,first_layer_speed=40,small_perimeter_speed='50%')}
def stl(P,F,f):
    t=P[F].astype('<f4'); n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
    a=np.zeros(len(F),dtype=[('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]); a['n']=n; a['v']=t
    with open(f,'wb') as h: h.write(b'\0'*80+np.uint32(len(F)).tobytes()+a.tobytes())
def vira(k,P):
    if k in('casa_pergolado','casa_painel','casa_porta'): return P*np.array([1,-1,-1])      # face de cima na mesa
    if k=='morro_avenida': return np.stack([-P[:,2],P[:,1],P[:,0]],1)                        # deitada de lado
    return P
def pontes(g):
    """Maiores trechos de ponte e balanco, por altura: (comprimento, tipo, z, x, y)."""
    z=x=y=0.; tp=''; o=[]; at=None
    for l in g.splitlines():
        if l.startswith(';TYPE:'): tp=l[6:]; continue
        if l.startswith(';Z:'): z=float(l[3:]); continue
        if l.startswith('G1 ') and ('X' in l or 'Y' in l):
            mx=re.search(r'X(-?[\d.]+)',l); my=re.search(r'Y(-?[\d.]+)',l); nx=float(mx[1]) if mx else x; ny=float(my[1]) if my else y; me=re.search(r' E(-?[\d.]+)',l)
            if me and float(me[1])>0 and tp in('Bridge infill','Overhang perimeter'): o.append((round(((nx-x)**2+(ny-y)**2)**.5,1),tp,z,round((nx+x)/2-128,1),round((ny+y)/2-128,1),nx-x,ny-y))
            x,y=nx,ny
    return o
def fatia(k,e,ex=None):
    c={**BASE,**NOZ[e['camada']],'perimeters':e['pr'].get('walls',2),'fill_density':f"{e['pr'].get('infill',15)}%",**(ex or {})}
    p=f'{D}/{k}'; open(p+'.ini','w').write('\n'.join(f'{a} = {b}' for a,b in c.items()))
    if not os.path.exists(p+'.stl'): Q=vira(k,e['P']); stl(Q-np.array([(Q[:,0].min()+Q[:,0].max())/2,(Q[:,1].min()+Q[:,1].max())/2,Q[:,2].min()]),e['F'],p+'.stl')
    t=time.time(); r=subprocess.run(['nice','-n','5','prusa-slicer','--export-gcode','--center','128,128','--threads','2','--load',p+'.ini','-o',p+'.gcode',p+'.stl'],capture_output=True,text=True); s=r.stdout+r.stderr
    g=open(p+'.gcode').read() if os.path.exists(p+'.gcode') else ''; q=lambda x:(re.search(x,g) or [0,''])[1]
    av=[l.strip() for l in s.splitlines() if l.strip() and not re.match(r'\d+ =>|Slicing result',l.strip())]
    pt=sorted(pontes(g),reverse=True); os.path.exists(p+'.gcode') and os.remove(p+'.gcode')
    return k,dict(tempo=q(r'estimated printing time \(normal mode\) = (.*)'),g=float(q(r'total filament used \[g\] = ([\d.]+)') or q(r'filament used \[g\] = ([\d.]+)') or 0),cor=e['cor'],camada=e['camada'],aviso=av,ponte=[q[:5] for q in pt[:6]],s=round(time.time()-t,1))
if __name__=='__main__':
    O=carrega(*sys.argv[1:3]); ks=sys.argv[4:] or [k for k,e in O.items() if e['camada'] and not re.search('letras|marca',k)]
    with ThreadPoolExecutor(2) as x: R=dict(x.map(lambda k:fatia(k,O[k]),ks))
    old=json.load(open(sys.argv[3])) if os.path.exists(sys.argv[3]) else {}; old.update(R); json.dump(old,open(sys.argv[3],'w'),ensure_ascii=False,indent=1)
    for k,v in R.items(): print(k,v['tempo'],v['g'],'g',v['s'],'s',' | '.join(v['aviso'][2:])[:200],'\n      pontes',v['ponte'][:3])
