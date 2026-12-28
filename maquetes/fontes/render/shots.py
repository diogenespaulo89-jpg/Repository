"""Lista de imagens dos PDFs. Uso: shots.py built pasta escala amostras nome [nome...]"""
import json,sys,subprocess,re,os,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from looks import LOOK
H=[-385,-100,0,-165,100,80]; T=[-75,-75,0,75,75,222]; M=[165,-100,0,385,100,46]
XR=dict(casa=[-400,-140],torre=[-100,100],morro=[140,400])
ABRE=[["casa_cobertura",[0,0,122]],["casa_superior",[0,0,46]],["casa_painel",[0,0,46]],["casa_pergolado",[0,0,46]],["casa_guarda",[0,0,46]]]+[[q,[0,0,46]] for q in ("casa_vidro_b[1]","casa_vidro_b[2]","casa_vidro_c","casa_vidro_d[3]","casa_vidro_d[4]","casa_vidro_d[5]","casa_vidro_d[6]","casa_vidro_d[7]","pessoa[2]")]
TRIO=[[-385,-165,[-128,-70,0],14],[-75,75,[62,140,0],-8],[165,385,[165,-70,0],-10]]
S={
 'capa':dict(m=None,cam=dict(angle=[-8,16],lens=70,fit=1.30,shift=[-.10,.04]),arrange=TRIO,res=[2400,1350]),
 'porque':dict(m='casa',cam=dict(angle=[-24,7],lens=60,fit=1.0,box=[-300,-70,8,-190,-10,72],fstop=.5,focus=[-250,-16,30],shift=[-.16,.0]),res=[2400,1350]),
 'casa':dict(m='casa',cam=dict(angle=[-32,20],lens=80,fit=1.62,box=H,shift=[-.175,.01]),res=[2400,1350]),
 'casa_aberta':dict(m='casa',cam=dict(angle=[-28,40],lens=80,fit=1.04,box=[-385,-100,0,-165,100,200]),explode=ABRE,abre=1,res=[1300,1300]),
 'torre':dict(m='torre',cam=dict(angle=[-32,13],lens=80,fit=1.12,box=T,shift=[-.20,.0]),res=[2400,1350]),
 'torre_perto':dict(m='torre',cam=dict(angle=[-30,10],lens=80,fit=1.0,box=[-40,-20,95,40,0,170]),res=[1300,1300]),
 'morro':dict(m='morro',cam=dict(angle=[-26,27],lens=80,fit=1.68,box=M,shift=[-.18,.01]),res=[2400,1350]),
 'morro_perto':dict(m='morro',cam=dict(angle=[-40,18],lens=80,fit=1.0,box=[200,-60,14,275,20,34],fstop=.6,focus=[240,-20,20]),res=[1300,1300]),
 'trio_casa':dict(m='casa',cam=dict(angle=[-32,20],lens=80,fit=1.12,box=H),res=[1700,1300]),
 'trio_torre':dict(m='torre',cam=dict(angle=[-32,13],lens=80,fit=1.10,box=T),res=[1300,1700]),
 'trio_morro':dict(m='morro',cam=dict(angle=[-28,28],lens=80,fit=1.12,box=M),res=[1700,1300]),
 'd_vidro':dict(m='casa',cam=dict(angle=[24,13],lens=80,fit=1.0,box=[-250,-34,10,-208,20,66],fstop=.7,focus=[-240,-18,30]),res=[1000,1300]),
 'd_madeira':dict(m='casa',cam=dict(angle=[-34,9],lens=80,fit=1.0,box=[-366,-38,22,-316,-30,76],fstop=.7,focus=[-342,-36,52]),res=[1000,1300]),
 'd_verde':dict(m='casa',cam=dict(angle=[-20,14],lens=80,fit=1.0,box=[-330,-75,6,-282,-40,58],fstop=.7,focus=[-308,-58,25]),res=[1000,1300]),
 'd_placa':dict(m='torre',cam=dict(angle=[-62,30],lens=80,fit=1.02,box=[-56,-72,8,56,-52,14]),res=[1000,1300]),
}
if __name__=='__main__':
    built,pasta,esc,am=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]); os.makedirs(pasta,exist_ok=True)
    for n in sys.argv[5:]:
        d=S[n]; c=dict(built=built,out=os.path.abspath(f'{pasta}/{n}.png'),res=[int(x*esc) for x in d['res']],samples=am,look=LOOK,camera=d['cam'],transparent=True,shadow=True,sky='#fffaf2',light=d.get('light',1.0))
        if d['m']: c['xrange']=XR[d['m']]
        for k in('explode','arrange','hide'):
            if k in d: c[k]=d[k]
        f=f'{pasta}/{n}.cfg.json'; json.dump(c,open(f,'w')); t=time.time()
        r=subprocess.run(['venv/bin/python','-I','studio.py',f],capture_output=True,text=True)
        print(n,round(time.time()-t,1),'s',' '.join(l for l in (r.stdout+r.stderr).splitlines() if re.search('Error|error',l)))
