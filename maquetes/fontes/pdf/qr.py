import segno
from urllib.parse import quote
u='https://wa.me/5534998663076?text='+quote('Olá! Vi o portfólio de maquetes da Lumina Lab e quero um orçamento.')
segno.make(u,error='m').save('img/qr.svg',scale=10,border=0,dark='#2A2032',light=None); open('wa.txt','w').write(u); print(u)
