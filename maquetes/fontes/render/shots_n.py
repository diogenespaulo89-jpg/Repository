"""Fotos em estudio neutro. Uso: shots_n.py pasta escala amostras nome..."""
import json,sys,subprocess,re,os,time
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from looks_n import LOOK
H=[-385,-100,0,-165,100,80]; T=[-75,-75,0,75,75,222]; M=[165,-100,0,385,100,42]; X=275
XR=dict(casa=[-400,-140],torre=[-100,100],cond=[140,400])
ABRE=[["casa_cobertura",[0,0,122]],["casa_superior",[0,0,46]],["casa_painel",[0,0,46]],["casa_pergolado",[0,0,46]],["casa_guarda",[0,0,46]]]+[[q,[0,0,46]] for q in ("casa_vidro_b[1]","casa_vidro_b[2]","casa_vidro_c","casa_vidro_d[3]","casa_vidro_d[4]","casa_vidro_d[5]","casa_vidro_d[6]","casa_vidro_d[7]","#pessoa[2]")]
TRIO=[[-385,-165,[-150,-60,0],14],[-75,75,[40,150,0],-8],[165,385,[152,-60,0],-8]]
W=[2400,1350]; V=[1000,1240]
S=dict(
 capa=dict(m=None,cam=dict(angle=[-6,17],lens=70,fit=1.36,shift=[-.13,.03]),arrange=TRIO,res=W),
 porque=dict(m='casa',cam=dict(angle=[-24,8],lens=60,fit=1.0,box=[-300,-70,8,-190,-10,72],fstop=.5,focus=[-250,-16,30],shift=[-.17,.0]),res=W),
 trio_casa=dict(m='casa',cam=dict(angle=[-32,20],lens=80,fit=1.10,box=H),res=[1500,1250]),
 trio_torre=dict(m='torre',cam=dict(angle=[-32,13],lens=80,fit=1.10,box=T),res=[1500,1250]),
 trio_cond=dict(m='cond',cam=dict(angle=[-28,27],lens=80,fit=1.10,box=M),res=[1500,1250]),
 casa=dict(m='casa',cam=dict(angle=[-32,20],lens=80,fit=1.60,box=H,shift=[-.175,.01]),res=W),
 casa_aberta=dict(m='casa',cam=dict(angle=[-28,40],lens=80,fit=1.06,box=[-385,-100,0,-165,100,200]),explode=ABRE,res=[1400,1350]),
 torre=dict(m='torre',cam=dict(angle=[-32,13],lens=80,fit=1.12,box=T,shift=[-.20,.0]),res=W),
 torre_perto=dict(m='torre',cam=dict(angle=[-30,10],lens=80,fit=1.0,box=[-40,-20,95,40,0,170]),res=[1400,1350]),
 cond=dict(m='cond',cam=dict(angle=[-26,27],lens=80,fit=1.56,box=M,shift=[-.175,.01]),res=W),
 cond_clube=dict(m='cond',cam=dict(angle=[-32,24],lens=85,fit=.98,box=[X-104,-74,10,X-20,-6,28]),res=[1500,1000]),
 cond_casas=dict(m='cond',cam=dict(angle=[-24,17],lens=85,fit=1.0,box=[X-60,18,10,X+66,80,40]),res=[1500,1000]),
 cond_port=dict(m='cond',cam=dict(angle=[26,20],lens=85,fit=1.0,box=[X+30,-78,8,X+106,-16,28]),res=[1500,1000]),
 d_madeira=dict(m='casa',cam=dict(angle=[-34,9],lens=80,fit=1.0,box=[-366,-38,22,-316,-30,76],fstop=.7,focus=[-342,-36,52]),res=V),
 d_vidro=dict(m='casa',cam=dict(angle=[24,13],lens=80,fit=1.0,box=[-250,-34,10,-208,20,66],fstop=.7,focus=[-240,-18,30]),res=V),
 d_verde=dict(m='cond',cam=dict(angle=[-36,20],lens=85,fit=1.0,box=[X-46,-34,10,X+4,8,40],fstop=.7,focus=[X-34,-22,24]),res=V),
 d_placa=dict(m='torre',cam=dict(angle=[-62,30],lens=80,fit=1.02,box=[-56,-72,8,56,-52,14]),res=V),
)
S.update(
 capa_a=dict(m=None,cam=dict(angle=[-8,15],lens=85,fit=1.10,shift=[0,.105]),arrange=[[-385,-165,[-225,-20,0],16],[165,385,[38,-62,0],4],[-75,75,[238,52,0],-10]],res=W),
 capa_b=dict(m=None,cam=dict(angle=[-10,13],lens=85,fit=1.12,shift=[-.02,.10]),arrange=[[-385,-165,[-170,-10,0],22],[165,385,[84,-90,0],8],[-75,75,[232,96,0],-8]],res=W),
 porque=dict(m='casa',cam=dict(angle=[-24,9],lens=70,fit=1.0,box=[-262,-70,8,-176,-10,70],fstop=.8,focus=[-235,-16,30]),res=[1320,1350]),
 cond=dict(m='cond',cam=dict(angle=[-26,27],lens=80,fit=1.66,box=M,shift=[-.185,.01]),res=W),
 cond_perto=dict(m='cond',cam=dict(angle=[-34,24],lens=85,fit=1.0,box=[X-98,-70,8,X-4,40,44]),res=[1350,1350]),
 contato=dict(m='torre',cam=dict(angle=[-26,11],lens=80,fit=1.0,box=[-75,-75,0,75,-20,70],shift=[0,.0]),res=[1080,1350]),
 contato_b=dict(m='cond',cam=dict(angle=[24,17],lens=85,fit=1.0,box=[X+30,-78,8,X+106,40,40]),res=[1080,1350]),
)
WD='#8b6c51'
LOOK+=[[p,dict(color=WD)] for p in('_base','_painel','_porta','_pergolado','_filete','casa1_superior','casa5_superior','_portao','_colunata','_marquise','cond_escorregador','cond_balanco')]
S.update(
 capa=dict(m=None,cam=dict(angle=[-8,17],lens=85,fit=1.13,shift=[0,.064]),arrange=[[-385,-165,[-228,-8,0],16],[165,385,[36,-40,0],4],[-75,75,[238,60,0],-10]],res=W),
 porque=dict(m='casa',cam=dict(angle=[-26,10],lens=70,fit=1.0,box=[-322,-70,10,-190,-10,88],fstop=1.1,focus=[-262,-20,30]),res=[1320,1350]),
 cond=dict(m='cond',cam=dict(angle=[-26,27],lens=80,fit=1.68,box=M,shift=[-.186,.01]),res=W),
 cond_perto=dict(m='cond',cam=dict(angle=[-34,24],lens=85,fit=.94,box=[X-98,-66,14,X-4,36,42]),res=[1350,1350]),
 contato=dict(m='torre',cam=dict(angle=[-28,12],lens=80,fit=1.13,box=T,shift=[0,.012]),res=[960,1350]),
)
S.update(
 capa_guia=dict(m=None,cam=dict(angle=[-14,20],lens=85,fit=1.10,shift=[0,.03]),arrange=[[-385,-165,[-112,-70,0],16],[165,385,[128,-104,0],2],[-75,75,[62,110,0],-6]],res=[1588,1560]),
)
# fotos da torre com a camera no prumo (verticais paralelas)
TP=[-40,-20,62,40,10,150]
S.update(
 torre=dict(m='torre',cam=dict(angle=[-28,11],lens=100,fit=1.12,box=T,shift=[-.20,.0],prumo=1),res=W),
 trio_torre=dict(m='torre',cam=dict(angle=[-28,12],lens=100,fit=1.10,box=T,prumo=1),res=[1500,1250]),
 torre_perto=dict(m='torre',cam=dict(angle=[-20,1.5],lens=260,fit=1.05,box=TP,shift=[-.0523,0],prumo=1),res=[1400,1350]),
 contato=dict(m='torre',cam=dict(angle=[-26,11],lens=100,fit=1.13,box=T,shift=[0,.012],prumo=1),res=[960,1350]),
)
for k,sh in(('capa',[0,.055]),('capa_guia',[0,.03])): S[k]={**S[k],'cam':{**S[k]['cam'],'prumo':1,'shift':sh}}
if __name__=='__main__':
    pasta,esc,am=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); os.makedirs(pasta,exist_ok=True)
    for n in sys.argv[4:]:
        d=S[n]; c=dict(built=D+'/built.json',out=os.path.abspath(f'{pasta}/{n}.png'),res=[int(x*esc) for x in d['res']],samples=am,look=LOOK,camera=d['cam'],transparent=True,shadow=True,sky='#f4f5f7',light=d.get('light',1.0),ambient=.8)
        if d['m']: c['xrange']=XR[d['m']]
        for k in('explode','arrange','hide','show','key_side','key_height','key_size'):
            if k in d: c[k]=d[k]
        f=f'{pasta}/{n}.cfg.json'; json.dump(c,open(f,'w')); t=time.time()
        r=subprocess.run([D+'/../venv/bin/python','-I',D+'/studio_n.py',f],capture_output=True,text=True)
        print(n,round(time.time()-t,1),'s',' '.join(l for l in (r.stdout+r.stderr).splitlines() if re.search('Error|error',l)))
