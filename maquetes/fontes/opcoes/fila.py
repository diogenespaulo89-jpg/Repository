"""fila.py pasta escala amostras nome [nome...]: imagens do estudo do terceiro modelo"""
import json,sys,subprocess,re,os,time
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); from looks2 import LOOK
X=dict(corte=[1500-400,1500-140],apto=[1500-130,1500+130],cond=[1500+140,1500+400],casa=[-400,-140],torre=[-100,100],morro=[140,400])
CX=dict(corte=1230,apto=1500,cond=1770)
def bx(k,x0,y0,z0,x1,y1,z1): return [CX[k]+x0,y0,z0,CX[k]+x1,y1,z1]
def trio(k,rz,dx=165,dy=-70): 
    a=[[-385,-165,[-128,-70,0],14],[-75,75,[62,140,0],-8]]; x=X[k]; a.append([x[0],x[1],[dx,dy,0],rz]); return a
TC=dict(angle=[-6,25],lens=80,fit=1.03,box=[-250,-180,0,285,215,215])
S={
 'hero_apto':dict(m=['apto'],cam=dict(angle=[34,33],lens=80,fit=1.38,box=bx('apto',-110,-100,0,110,100,66),shift=[-.19,.0]),res=[2400,1350]),
 'hero_cond':dict(m=['cond'],cam=dict(angle=[34,29],lens=80,fit=1.78,box=bx('cond',-110,-100,0,110,100,38),shift=[-.187,.0]),res=[2400,1350]),
 'hero_corte':dict(m=['corte'],cam=dict(angle=[27,12],lens=80,fit=1.27,box=bx('corte',-110,-65,0,110,65,165),shift=[-.19,.0]),res=[2400,1350]),
 'perto_apto':dict(m=['apto'],cam=dict(angle=[30,29],lens=80,fit=1.0,box=bx('apto',-22,-62,14,84,40,44),fstop=.9,focus=[1530,-20,22]),res=[1300,1500]),
 'perto_cond':dict(m=['cond'],cam=dict(angle=[30,20],lens=80,fit=1.0,box=bx('cond',-52,-8,10,42,70,36),fstop=.8,focus=[1765,28,18]),res=[1300,1500]),
 'perto_corte':dict(m=['corte'],cam=dict(angle=[22,9],lens=80,fit=1.0,box=bx('corte',12,-36,72,84,20,160),fstop=.9,focus=[1278,-20,112]),res=[1300,1500]),
 'trio_atual':dict(m=['casa','torre','morro'],arr=trio('morro',-10),cam=TC,res=[1900,1200]),
 'trio_apto':dict(m=['casa','torre','apto'],arr=trio('apto',-38,170,-78),cam=TC,res=[1900,1200]),
 'trio_cond':dict(m=['casa','torre','cond'],arr=trio('cond',-34,170,-78),cam=TC,res=[1900,1200]),
 'trio_corte':dict(m=['casa','torre','corte'],arr=trio('corte',-26,170,-78),cam=TC,res=[1900,1200]),
}
if __name__=='__main__':
    pasta,esc,am=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); os.makedirs(pasta,exist_ok=True)
    src=json.load(open(D+'/seis.json'))
    def mid(b): return b['matrix'][12]
    for n in sys.argv[4:]:
        d=S[n]; t=time.time()
        c=dict(built=D+'/seis.json',out=os.path.abspath(f'{pasta}/{n}.png'),res=[int(x*esc) for x in d['res']],samples=am,look=[],camera=d['cam'],transparent=True,shadow=True,sky='#fffaf2',light=d.get('light',1.0),faixas=[X[k] for k in d['m']])
        if 'arr' in d: c['arrange']=d['arr']
        f=f'{pasta}/{n}.cfg.json'; json.dump(c,open(f,'w'))
        r=subprocess.run(['nice','-n','5',D+'/../render/venv/bin/python','-I',D+'/studio2.py',f],capture_output=True,text=True)
        print(n,round(time.time()-t,1),'s',' '.join(l for l in (r.stdout+r.stderr).splitlines() if re.search('Error|error|corpos',l)),flush=True)
