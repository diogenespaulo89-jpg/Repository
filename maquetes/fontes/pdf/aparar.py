"""Ajusta a borda das paginas: tira a sobra de fracao de ponto do Chromium e sangra 1,5 pt o fundo das paginas coloridas,
para nenhum leitor mostrar um fio branco na beirada. uso: aparar.py arquivo.pdf largura_px altura_px titulo [paginas com sangria | todas]"""
import sys; from pypdf import PdfReader,PdfWriter,Transformation; from pypdf.generic import RectangleObject
f,w,h,t=sys.argv[1],float(sys.argv[2])*.75,float(sys.argv[3])*.75,sys.argv[4]; S=sys.argv[5] if len(sys.argv)>5 else 'todas'
W=PdfWriter(clone_from=PdfReader(f)); K=1+3/min(w,h)
for n,p in enumerate(W.pages,1):
    m=p.mediabox; top=float(m.top); l=float(m.left)
    if S=='todas' or str(n) in S.split(','):
        cx,cy=l+w/2,top-h/2; p.add_transformation(Transformation().translate(-cx,-cy).scale(K).translate(cx,cy))
    r=RectangleObject([l,top-h,l+w,top]); p.mediabox=r; p.cropbox=r; p.trimbox=r; p.bleedbox=r; p.artbox=r
W.add_metadata({'/Title':t,'/Author':'Lumina Lab 3D','/Creator':'Lumina Lab 3D'}); W.write(f)
