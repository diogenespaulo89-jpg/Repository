import json,sys,subprocess,re,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from looks import *
# uso: one.py built saida modelo az el [k=v ...]
built,out,model,az,el=sys.argv[1:6]; kv=dict(a.split('=',1) for a in sys.argv[6:])
c=dict(built=built,out=out,res=[int(x) for x in kv.pop('res','960x640').split('x')],samples=int(kv.pop('samples','40')),look=LOOK,camera=dict(angle=[float(az),float(el)],lens=float(kv.pop('lens','85')),fit=float(kv.pop('fit','1.12'))))
XR=dict(casa=[-400,-140],torre=[-100,100],morro=[140,400])
if model in XR: c['xrange']=XR[model]
c.update(transparent=True,shadow=True)
for k,v in kv.items():
    v=json.loads(v)
    if k in('fstop','focus','target','box','ortho','shift'): c['camera'][k]=v
    else: c[k]=v
f=out.rsplit('.',1)[0]+'.cfg.json'; json.dump(c,open(f,'w'))
r=subprocess.run(['venv/bin/python','-I','studio.py',f],capture_output=True,text=True)
print('\n'.join(l for l in (r.stdout+r.stderr).splitlines() if re.search('render s|Error|error|corpos|normais',l)))
