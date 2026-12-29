"""Faixa em tamanho real das pecas compradas ou feitas a mao (tres modelos). uso: real_n.py px_por_mm amostras [calibra]"""
import json,base64,numpy as np,subprocess,sys,os
from PIL import Image
D=json.load(open('n/built.json')); W,H0,H1=182.6,-5.0,62.5; PX=int(sys.argv[1]); SM=int(sys.argv[2]); OUT='n/real/real.png'; os.makedirs('n/real',exist_ok=True)
X=dict(alta=20,baixa=50,arvp=69.5,p17=83.5,p8=96,p6=109,t8=121,t5=132.5,carro=160.3)
VERDE,VERD2,AZ='#7f9160','#7a8c58','#4d5f9e'
def malha(i):
    b=next(b for b in D['bodies'] if b['id'].split('#')[-1]==i); s=D['shapes'][b['shape']]
    P=np.frombuffer(base64.b64decode(s['positions']),'<f4').reshape(-1,3).copy(); N=np.frombuffer(base64.b64decode(s['normals']),'<f4').reshape(-1,3).copy(); F=np.frombuffer(base64.b64decode(s['indices']),'<u4').copy(); M=np.array(b['matrix'],float).reshape(4,4)
    if abs(M[3,:3]).sum()>1e-9 or abs(M[:3,3]).sum()<1e-12: M=M.T
    return P@M[:3,:3].T,N@M[:3,:3].T,F,b
ALVO=dict(alta=(60,11,35,'copa_alta',19.5),baixa=(29.5,4.8,20.6,'copa_baixa',11.8),arvp=(18,7.6,9.8,'copa_p',6.5),t8=(8,0,8.6,'torrao_t8',5.8),t5=(5,0,5.4,'torrao_t5',5))
FK='n/real/fator.json'; K=json.load(open(FK if os.path.exists(FK) else 'real_fator.json'))
def cena():
    sh={};bo=[]
    def poe(nome,P,N,F,cor,mat='Resin'):
        e=lambda a,t: base64.b64encode(np.asarray(a,t).tobytes()).decode(); sh[nome]=dict(positions=e(P,'<f4'),normals=e(N,'<f4'),indices=e(F,'<u4')); I=np.eye(4); I[:3,3]=[1e-6,0,0]; bo.append(dict(id='x#'+nome,shape=nome,matrix=I.ravel().tolist(),color=cor,material=mat))
    def caixa(nome,x,l,z0,z1,cor): poe(nome,np.array([[x+a*l/2,b*l/2,z] for a in(-1,1) for b in(-1,1) for z in(z0,z1)]),np.tile([0,0,1.],(8,1)),np.arange(6),cor)
    def peca(nome,i,x,giro,cor):
        P,N,F,b=malha(i); a=np.radians(giro); R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]); P=P@R.T; N=N@R.T; lo,hi=P.min(0),P.max(0); poe(nome,P-np.array([(lo[0]+hi[0])/2-x,(lo[1]+hi[1])/2,lo[2]]),N,F,cor); return (hi-lo).round(2)
    def copa(nome,x,z1,z0,l,cor):
        k=K.get(nome,[1,0,1]); h=(z1-z0)/.78*k[0]; b=z0-.2*h+k[1]; caixa(nome,x,l*1.16*k[2],b,b+h,cor)
    def tronco(nome,x,z1,d0,d1,cor='#6b4a32'):
        n=24; a=np.linspace(0,2*np.pi,n,endpoint=False); c=np.c_[np.cos(a),np.sin(a)]; P=np.r_[np.c_[c*d0/2+[x,0],np.zeros(n)],np.c_[c*d1/2+[x,0],np.full(n,z1)]]; N=np.r_[np.c_[c,np.zeros(n)],np.c_[c,np.zeros(n)]]; F=[]
        for i in range(n): m=(i+1)%n; F+=[i,m,n+m,i,n+m,n+i]
        poe(nome,P,N,np.array(F),cor)
    for n,(z1,z0,l,nome,_) in ALVO.items(): copa(nome,X[n],z1,z0,l,VERDE if n[0]!='t' else VERD2)
    tronco('tronco_alta',X['alta'],30,3.9,3.2); tronco('tronco_baixa',X['baixa'],15,2.1,2.0); tronco('tronco_p',X['arvp'],12,1.75,1.75)
    T=dict(p17=peca('pessoa17','pessoa[0]',X['p17'],20,AZ),p8=peca('pessoa8','pessoa_200[0]',X['p8'],20,AZ),p6=peca('pessoa6','cond_pessoa[0]',X['p6'],20,AZ),carro=peca('carro','carro',X['carro'],-90,'#8d979d'))
    json.dump(dict(shapes=sh,bodies=bo),open('n/real/built.json','w')); json.dump(X,open('n/real/x.json','w')); return T
def rende(px,sm):
    look=[['copa_',dict(kind='tree',color=VERDE,trunk=None)],['torrao_',dict(kind='tree',color=VERD2,trunk=None)],['tronco_',dict(rough=.8,bump=0)]]
    c=dict(built='n/real/built.json',out=os.path.abspath(OUT),res=[round(W*px),round((H1-H0)*px)],samples=sm,look=look,transparent=True,shadow=True,floor_z=0,sky='#ffffff',light=1.0,camera=dict(angle=[0,4],ortho=True,fit=1.0,box=[0,0,H0,W,0,H1]))
    json.dump(c,open('n/real/cfg.json','w')); r=subprocess.run(['venv/bin/python','-I','studio_real.py','n/real/cfg.json'],capture_output=True,text=True); print('\n'.join(l for l in (r.stdout+r.stderr).splitlines() if 'render s' in l or 'rror' in l)[-600:])
def mede(px,cal=False):
    q=np.asarray(Image.open(OUT)).astype(int); a=q[...,3]; verde=(q[...,1]>q[...,0]+6)&(q[...,1]>q[...,2]+10)
    for n,x in X.items():
        w=ALVO[n][4] if n in ALVO else dict(p17=4,p8=4,p6=4,carro=21.8)[n]; sl=slice(max(0,int((x-w)*px)),int((x+w)*px)); b=(a[:,sl]>225)&(verde[:,sl] if n in ALVO else True); r=np.where(b.sum(1)>=max(2,.05*px))[0]; c=np.where(b.sum(0)>=2)[0]; top,pe,lg=H1-r.min()/px,H1-(r.max()+1)/px,(c.max()-c.min()+1)/px
        print('%-6s topo %.2f pe %.2f larg %.2f'%(n,top,pe,lg),'alvo',ALVO.get(n,'')[:3])
        if cal and n in ALVO:
            z1,z0,l,k,_=ALVO[n]; o=K.get(k,[1,0,1]); h=(z1-z0)/.78*o[0]; bb=z0-.2*h+o[1]; p,t=(pe-bb)/h,(top-bb)/h; h2=(z1-z0)/(t-p); b2=z0-p*h2; K[k]=[h2/((z1-z0)/.78),b2-z0+.2*h2,o[2]*l/lg]
    if cal: json.dump(K,open(FK,'w'))
print(cena()); rende(PX,SM); mede(PX,len(sys.argv)>3)
