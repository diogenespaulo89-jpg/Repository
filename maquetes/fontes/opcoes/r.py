"""r.py built saida az el [k=v ...]  -> imagem de teste ou final"""
import json,sys,subprocess,re,os
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); from looks2 import LOOK
b,o,az,el=sys.argv[1:5]; kv=dict(a.split('=',1) for a in sys.argv[5:])
c=dict(built=b,out=os.path.abspath(o),res=[int(x) for x in kv.pop('res','960x700').split('x')],samples=int(kv.pop('samples','40')),look=LOOK,camera=dict(angle=[float(az),float(el)],lens=float(kv.pop('lens','80')),fit=float(kv.pop('fit','1.10'))),transparent=False,sky='#fffaf2')
for k,v in kv.items():
    v=json.loads(v)
    if k in('fstop','focus','target','box','ortho','shift'): c['camera'][k]=v
    else: c[k]=v
f=o.rsplit('.',1)[0]+'.cfg.json'; json.dump(c,open(f,'w'))
r=subprocess.run(['nice','-n','3',D+'/../render/venv/bin/python','-I',D+'/studio2.py',f],capture_output=True,text=True)
print('\n'.join(l for l in (r.stdout+r.stderr).splitlines() if re.search('render s|Error|error|corpos|normais',l)))
