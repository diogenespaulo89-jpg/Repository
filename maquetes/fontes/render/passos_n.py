"""Vistas explodidas e passos de montagem dos tres modelos, no estudio novo. Uso: passos_n.py pasta escala amostras nome..."""
import sys,os,json,subprocess,time,re
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); sys.path.insert(0,D+'/..')
from looks_n import LOOK as L0
import passos as V      # passos da casa e da torre, ja conferidos
XR=dict(casa=[-400,-140],torre=[-100,100],cond=[140,400]); X=275
WD='#8b6c51'; AZ='#4d5f9e'
L0=L0+[[p,dict(color=WD)] for p in('_base','_painel','_porta','_pergolado','_filete','casa1_superior','casa5_superior','_portao','_colunata','_marquise','cond_escorregador','cond_balanco')]+[['cond_grama',dict(color='#97a879')],['cond_sebe',dict(color='#6f8250')],['pessoa',dict(color=AZ)]]
def look():
    o=[]
    for a,r in L0:
        k=r.get('kind')
        if k in('grass','hedge'): r={**r,'kind':'plastic'}
        elif k=='glass': r={**r,'kind':'plastic','rough':.25,'color':'#8fb6c6' if a in('_vidro','_vitrine') else '#c5dde6'}
        o.append([a,r])
    return o
up=lambda z,*p:[[q,[0,0,z]] for q in p]
T=['cond_terreno']; Q=['cond_quadra']; PL=['cond_placa','cond_letras','cond_marca']; CH=['cond_grama','cond_areia','cond_sebe']; BR=['cond_trave','cond_escorregador','cond_balanco']
CA=['cond_casa1_terreo','cond_casa2_corpo','cond_casa3_terreo','cond_casa4_corpo','cond_casa5_terreo']; PO=['cond_portao']
SU=['cond_miolo','cond_casa1_superior','cond_casa1_cobertura','cond_casa5_superior','cond_casa5_cobertura','cond_casa3_superior','cond_casa2_telhado','cond_casa4_telhado','cond_pergolado']
SA=['cond_salao','cond_vidro_salao','cond_colunata','cond_solar']; GU=['cond_guarita','cond_marquise','cond_cancela']; AG=['cond_agua']; AV=['cond_arvore']; MI=['cond_arbusto','cond_guarda_sol','cond_carro']; PE=['cond_pessoa']
S1=['cond_base']+T; S2=S1+CH; S3=S2+Q+BR; S4=S3+CA+PO; S5=S4+SU; S6=S5+SA; S7=S6+GU; S8=S7+AG; S9=S8+MI; S10=S9+AV; S11=S10+PE
C={
 'd1':dict(show=S1,ghost=T,explode=up(28,*T)),
 'd2':dict(show=S2,ghost=CH,explode=up(16,*CH)),
 'd3':dict(show=S3,ghost=Q+BR,explode=up(18,*Q)+up(28,'cond_trave')+up(16,'cond_escorregador','cond_balanco'),box=[X-30,-76,0,X+70,0,44]),
 'd4':dict(show=S4,ghost=CA+PO,explode=up(26,*CA)+[['cond_portao',[0,-16,26]]],box=[X-110,0,0,X+110,96,58]),
 'd5':dict(show=S5,ghost=SU,explode=up(9,'cond_miolo')+up(30,'cond_casa1_superior','cond_casa1_cobertura','cond_casa5_superior','cond_casa5_cobertura','cond_casa3_superior','cond_casa2_telhado','cond_casa4_telhado')+up(40,'cond_pergolado'),box=[X-110,0,0,X+110,96,66]),
 'd6':dict(show=S6,ghost=SA,explode=up(14,'cond_salao')+[['cond_salao_laje',[0,0,32]]]+[['cond_vidro_salao',[0,0,14]]]+up(46,'cond_colunata')+up(60,'cond_solar'),box=[X-108,-46,0,X-40,-2,82]),
 'd7':dict(show=S7,ghost=GU,angle=[-22,36],explode=up(16,'cond_guarita')+up(46,'cond_marquise')+up(20,'cond_cancela'),box=[X+52,-76,0,X+108,-20,66]),
 'd8':dict(show=S8,ghost=AG,explode=up(18,*AG)),
 'd9':dict(show=S9,ghost=MI,explode=up(14,'cond_arbusto','cond_guarda_sol','cond_carro')),
 'd10':dict(show=S10,ghost=AV,explode=up(16,*AV)),
 'd11':dict(show=S10+PE,ghost=PE,explode=up(5,*PE),box=[X-106,-76,0,X+40,0,30]),
 'd12':dict(show=S11+PL,ghost=PL,explode=[[p,[0,-14,16]] for p in PL]),
 'cond_x':dict(res=[1000,1130],angle=[-30,32],hide=['arvore','arbusto','pessoa','grama','areia','sebe'],shadow=False,explode=up(30,*T)+up(64,'cond_quadra')+up(48,'cond_agua')+up(80,'cond_trave')+up(70,'cond_escorregador','cond_balanco')
   +up(112,*CA)+[['cond_portao',[0,-18,112]]]+up(138,'cond_miolo')+up(176,'cond_casa1_superior','cond_casa1_cobertura','cond_casa5_superior','cond_casa5_cobertura','cond_casa3_superior','cond_casa2_telhado','cond_casa4_telhado')+up(200,'cond_pergolado')
   +[['cond_salao',[-4,-10,52]],['cond_salao_laje',[0,0,34]],['cond_vidro_salao',[-4,-30,46]],['cond_colunata',[-4,-10,86]],['cond_solar',[-4,-10,106]]]+up(54,'cond_guarita')+up(92,'cond_marquise')+up(62,'cond_cancela')+up(48,'cond_guarda_sol','cond_carro')+[[p,[0,-24,0]] for p in PL]),
 'mapa':dict(res=[1540,1400],angle=[0,89.9],hide=['cond_pessoa'],shadow=False,fit=1.0,box=[X-110,-100,0,X+110,100,0]),
}
P={k:(m,r,kw) for k,(m,r,kw) in V.P.items() if not k[0]=='m'}
for k,kw in C.items(): P[k]=('cond',kw.get('res'),{a:b for a,b in kw.items() if a!='res'})
if __name__=='__main__':
    pasta,esc,am=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); os.makedirs(pasta,exist_ok=True)
    for n in sys.argv[4:]:
        m,r,k=P[n]; k=dict(k); r=[int(x*esc) for x in (r or [1000,740])]; cam=dict(angle=k.pop('angle',[-32,30] if m!='cond' else [-28,34]),ortho=True,fit=k.pop('fit',1.06))
        if 'box' in k: cam['box']=k.pop('box')
        c=dict(built=D+'/built.json',out=os.path.abspath(f'{pasta}/{n}.png'),res=r,samples=am,look=look(),camera=cam,transparent=True,shadow=k.pop('shadow',True),sky='#ffffff',ambient=1.0,style='diagram',ghost_color='#cfd4d8',xrange=XR[m],**k)
        f=f'{pasta}/{n}.cfg.json'; json.dump(c,open(f,'w')); t=time.time(); r=subprocess.run([D+'/../venv/bin/python','-I',D+'/studio_n.py',f],capture_output=True,text=True)
        print(n,round(time.time()-t,1),'s',' '.join(l for l in (r.stdout+r.stderr).splitlines() if re.search('Error|error',l)),flush=True)
