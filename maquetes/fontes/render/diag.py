import json,sys,subprocess,os,time,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from looks import LOOK; from shots import XR
def run(built,out,m,res,samples=24,**k):
    look=[[a,{**r,**({'kind':'plastic'} if r.get('kind')=='grass' else {'kind':'plastic','color':'#8fbccb','rough':.25} if r.get('kind')=='glass' and '_vidro' in a+'_vitrine'*('vitrine' in a) else {'kind':'plastic','color':'#8fbccb','rough':.25} if a=='_vitrine' else {'kind':'plastic','color':'#c9e2ea','rough':.25} if r.get('kind')=='glass' else {})}] for a,r in LOOK]
    c=dict(built=built,out=os.path.abspath(out),res=res,samples=samples,look=look,camera=dict(angle=k.pop('angle',[-32,30]),ortho=True,fit=k.pop('fit',1.06),**({'box':k.pop('box')} if 'box' in k else {})),transparent=True,shadow=k.pop('shadow',True),sky='#ffffff',ambient=1.0,style='diagram',xrange=XR[m],**k)
    f=out.rsplit('.',1)[0]+'.cfg.json'; json.dump(c,open(f,'w')); t=time.time()
    r=subprocess.run(['venv/bin/python','-I','studio.py',f],capture_output=True,text=True); print(out,round(time.time()-t,1),'s',' '.join(l for l in (r.stdout+r.stderr).splitlines() if re.search('Error|error',l)))
if __name__=='__main__':
    os.makedirs('dg',exist_ok=True)
    run('snap/built.json','dg/t_exp.png','casa',[700,1000],explode=[["casa_cobertura",[0,0,205]],["casa_superior",[0,0,120]],["casa_painel",[0,-45,120]],["casa_pergolado",[30,0,165]],["casa_guarda",[25,0,120]],["casa_vidro_c",[0,0,165]],["casa_terreo",[0,0,48]],["casa_porta",[0,-40,48]],["casa_piso",[0,0,20]],["casa_vidro_a",[0,0,88]]],hide=['arvore','arbusto'],shadow=False)
    run('snap/built.json','dg/t_passo.png','casa',[700,560],ghost=['casa_terreo','casa_porta'],show=['casa_base','casa_placa','casa_letras','casa_piso','casa_piscina','casa_agua','casa_terreo','casa_porta'],explode=[['casa_terreo',[0,0,45]],['casa_porta',[0,-30,45]]])
