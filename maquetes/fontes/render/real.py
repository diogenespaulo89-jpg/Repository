"""Faixa em tamanho real das pecas compradas. 12 px por mm, vista de frente quase rasante."""
import json,base64,numpy as np,subprocess,sys,os
D=json.load(open('final_src/built.json')); W,H0,H1=182.6,-5.0,62.5; PX=int(sys.argv[1]) if len(sys.argv)>1 else 12; SM=int(sys.argv[2]) if len(sys.argv)>2 else 96
def malha(i):
    b=next(b for b in D['bodies'] if b['id'].split('#')[-1]==i); s=D['shapes'][b['shape']]
    P=np.frombuffer(base64.b64decode(s['positions']),'<f4').reshape(-1,3).copy(); N=np.frombuffer(base64.b64decode(s['normals']),'<f4').reshape(-1,3).copy(); F=np.frombuffer(base64.b64decode(s['indices']),'<u4').copy(); M=np.array(b['matrix'],float).reshape(4,4)
    if abs(M[3,:3]).sum()>1e-9 or abs(M[:3,3]).sum()<1e-12: M=M.T
    return P@M[:3,:3].T,N@M[:3,:3].T,F,b
sh={};bo=[]
def poe(nome,P,N,F,cor,mat='Resin'):
    e=lambda a,t: base64.b64encode(np.asarray(a,t).tobytes()).decode(); sh[nome]=dict(positions=e(P,'<f4'),normals=e(N,'<f4'),indices=e(F,'<u4')); I=np.eye(4); I[3,3]=1; I[:3,3]=[1e-6,0,0]; bo.append(dict(id='x#'+nome,shape=nome,matrix=I.ravel().tolist(),color=cor,material=mat))
def caixa(nome,x,l,z0,z1,cor):   # so os limites importam: a copa e gerada no estudio
    P=np.array([[x+a*l/2,b*l/2,z] for a in(-1,1) for b in(-1,1) for z in(z0,z1)]); poe(nome,P,np.tile([0,0,1.],(8,1)),np.arange(6),cor)
def peca(nome,i,x,giro,cor,alt=None):
    P,N,F,b=malha(i); a=np.radians(giro); R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]); P=P@R.T; N=N@R.T; lo,hi=P.min(0),P.max(0); P=P-np.array([(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]]); P=P+np.array([x,0,0]); print(nome,(hi-lo).round(2)); poe(nome,P,N,F,cor)
K=json.load(open('real_fator.json')); H0,H1=-5.0,62.5
X=dict(alta=20,baixa=52.5,p17=73,p8=88.5,t8=104.5,t7=119.5,carro=159)
def copa(nome,x,z0,z1,l,cor): # copa sem tronco: z0 e z1 sao o pe e o topo que devem aparecer
    k=K.get(nome,[1,0,1]); h=(z1-z0)/.78*k[0]; b=z0-.2*h+k[1]; caixa(nome,x,l*1.16*k[2],b,b+h,cor)
def tronco(nome,x,z1,d0,d1,cor='#6b4a32'): # cone do chao ate dentro da copa
    n=24; a=np.linspace(0,2*np.pi,n,endpoint=False); c=np.c_[np.cos(a),np.sin(a)]; P=np.r_[np.c_[c*d0/2+[x,0],np.zeros(n)],np.c_[c*d1/2+[x,0],np.full(n,z1)]]; N=np.r_[np.c_[c,np.zeros(n)],np.c_[c,np.zeros(n)]]; F=[]
    for i in range(n): m=(i+1)%n; F+=[i,m,n+m,i,n+m,n+i]
    poe(nome,P,N,np.array(F),cor)
copa('copa_alta',X['alta'],11,60,35,'#7f9a55'); tronco('tronco_alta',X['alta'],30,3.9,3.2)
copa('copa_baixa',X['baixa'],4.8,29.5,20.6,'#7f9a55'); tronco('tronco_baixa',X['baixa'],15,2.1,2.0)
copa('torrao_t8',X['t8'],0,8,8.6,'#7a9450'); copa('torrao_t7',X['t7'],0,7,7.4,'#6f8a48')
peca('pessoa17','pessoa[0]',X['p17'],20,'#a85b45'); peca('pessoa8','pessoa_200[0]',X['p8'],20,'#a85b45'); peca('carro','carro',X['carro'],-90,'#8d979d')
json.dump(dict(shapes=sh,bodies=bo),open('real.built.json','w')); json.dump(X,open('real_x.json','w'))
look=[['copa_',dict(kind='tree',color='#7f9a55',trunk=None)],['torrao_',dict(kind='tree',color='#7a9450',trunk=None)],['torrao_t7',dict(color='#6f8a48')],['tronco_',dict(rough=.8,bump=0)]]
c=dict(built='real.built.json',out=os.path.abspath('final/real.png'),res=[round(W*PX),round((H1-H0)*PX)],samples=SM,look=look,transparent=True,shadow=True,floor_z=0,sky='#fffaf2',light=1.0,camera=dict(angle=[0,4],ortho=True,fit=1.0,box=[0,0,H0,W,0,H1]))
json.dump(c,open('final/real.cfg.json','w')); r=subprocess.run(['venv/bin/python','-I','studio_real.py','final/real.cfg.json'],capture_output=True,text=True); print('\n'.join(l for l in (r.stdout+r.stderr).splitlines() if 'render s' in l or 'rror' in l or 'corpos' in l)[-900:])
