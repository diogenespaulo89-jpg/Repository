"""Lista de compras do guia: itens comprados fora, com link, preco visto e QR."""
import segno,io,re
DATA='28 e 29/12/2026'
AM='https://www.amazon.com.br/dp/'; EH='https://www.estacaohobby.com.br/'; FA='https://frutodearte.com.br/products/'; ML='https://lista.mercadolivre.com.br/'
L=dict(
 arv_alta=AM+'B0D3QRR89X', arv_baixa=AM+'B0DYK5VMSC', arv_baixa10=AM+'B0DYK536YL', pess_300=AM+'B00QGNA6VS', grama3=AM+'B0HNTG9HGD', espuma=EH+'vegetacao/grama-turf-verde-musgo-mh108-magica-hobby', tufos=AM+'B0HL4TJ72W', musgo=AM+'B0H4HRZGJ8',
 grama=EH+'vegetacao/grama-fina-verde-musgo-mh106-magica-hobby', manta=AM+'B07MFCSLZM', grama2=FA+'grama-artificial-para-maquete-802-minitec-30g',
 pess_100=AM+'B0DZD4CQ4K', pess_200=AM+'B0HVQ1DVH9', pess_200b=FA+'figuras-para-maquetes-1-200-2311-minitec-08-pecas',
 carro=FA+'miniatura-de-carros-1-100-1108-minitec-03-pecas',
 filme=AM+'B0DD1F4RCM', epoxi=AM+'B0DNGJT2YN', cola=AM+'B07M9PMQLJ', cola2=AM+'B075X4K638',
 ml_arv=ML+'arvore-para-maquete-1-100', ml_arb=ML+'arbustos-para-maquete', ml_pes=ML+'pessoa-maquete', ml_car=ML+'carros-maquete-1:100')
rs=lambda v:'R$ '+f'{v:,.2f}'.replace(',','x').replace('.',',').replace('x','.')
a=lambda k,t:f'<a href="{L[k]}">{t}</a>'
def qr(k):
    u=L[k]; q=segno.make(u,error='l' if len(u)>60 else 'm',micro=False); b=io.BytesIO(); q.save(b,kind='svg',border=0,dark='#20252b',light=None,xmldecl=False,svgns=True,omitsize=True,nl=False); return f'<a class="qr" href="{u}">{b.getvalue().decode()}</a>'
KIT20,KIT10=41.70,27.90   # kits de arvores de 3,5 cm
TAG=dict(casa='Casa',torre='Torre',cond='Condomínio')
def itens(n):
    """(grupo, item, quanto, modelos, chave, produto, preco unitario, unidades, frete, loja, complemento, opcional)"""
    fol,f5,jd,pq=n('arbusto'),n('cond_arbusto'),n('cond_arvore_jardim'),n('cond_arvore_rua'); bx=n('arvore_4')+n('arvore_3')+jd
    return [
    ('Paisagismo','Árvores altas',f'{n("arvore_6")} na casa',['casa'],'arv_alta','10 árvores verdes de 8 cm',28.90,1,0,'Amazon',f'Corte a ponta do tronco, como na página 4. Sobram {10-n("arvore_6")}',False,'árvores'),
    ('Paisagismo','Árvores baixas',f'Casa {n("arvore_4")}, torre {n("arvore_3")}, condomínio {jd}',['casa','torre','cond'],'arv_baixa','20 árvores verdes de 3,5 cm',KIT20+KIT10,1,0,'Amazon',f'Leve também o {a("arv_baixa10","kit de 10")}. Só casa e torre: basta o de 20',False,'árvores'),
    ('Paisagismo','Espuma de folhagem',f'{pq} copas, {fol+f5} arbustos e cercas-vivas',['casa','torre','cond'],'espuma','Grama turf verde musgo MH108, 60 g',32.00,1,0,'Estação Hobby',f'Para moldar com cola. Mais barato: {a("musgo","musgo natural")}, {rs(MUSGO)}',False,'espuma para moldar'),
    ('Paisagismo','Grama fina','Jardins das três maquetes',['casa','torre','cond'],'grama','Grama fina verde musgo MH106, 60 g',32.00,1,0,'Estação Hobby',f'Mais baratas: {a("grama2","Minitec 802")}, {rs(GRAMA2)}, e {a("grama3","30 g na Amazon")}, R$ 15,90',False,'grama'),
    ('Pessoas e carro, opcionais','Pessoas da casa','3 de 17 mm, escala 1:100',['casa'],'pess_100','50 pessoas de 1,7 cm',22.90,1,0,'Amazon','Vêm pintadas, em poses variadas',True,'pessoas da casa'),
    ('Pessoas e carro, opcionais','Pessoas da torre','4 de 8,5 mm, escala 1:200',['torre'],'pess_200','100 pessoas de 0,9 cm',40.70,1,13.01,'Amazon',f'Chegam em 4 a 7 semanas. No Brasil: {a("pess_200b","8 da Minitec")}, R$ 170,71',True,'pessoas da torre'),
    ('Pessoas e carro, opcionais','Pessoas do condomínio',f'{n("cond_pessoa")} de 6,5 mm, escala 1:300',['cond'],'pess_300','100 pessoas brancas de 0,7 cm',98.86,1,8.90,'Amazon','Vêm do exterior, sem pintura. Confira prazo e estoque',True,'pessoas do condomínio'),
    ('Pessoas e carro, opcionais','Carro da casa','1 de até 5 × 2 cm, 1:100',['casa'],'carro','3 carros 1:100, Minitec 1108',104.83,1,0,'Fruto de Arte',f'Mais barato em kit: {a("ml_car","busca no Mercado Livre")}',True,'carro'),
    ('Vidros e colagem','Película fumê','50 × 50 cm',['casa','torre','cond'],'filme','Insulfilm fumê G20, 50 cm × 1 m',16.33,1,0,'Amazon','Dá para as três maquetes, com sobra',False,'película'),
    ('Vidros e colagem','Epóxi de 5 minutos','2 kits de 20 g',['casa','torre','cond'],'epoxi','Cola epóxi rápida, 5 minutos, 20 g',16.00,2,0,'Amazon','Para as peças impressas',False,'2 kits de epóxi'),
    ('Vidros e colagem','Cola branca','1 frasco, da que seca transparente',['casa','torre','cond'],'cola','Cola branca Tekbond PVA Extra, 250 g',21.99,1,0,'Amazon',f'Para todo o resto. Outra opção: {a("cola2","Cascorez Extra, 500 g")}, R$ 36,90',False,'cola branca')]
nb=lambda h:re.sub(r'(\d) (mm|cm|m|g|minutos|semanas|kits)\b','\\1\u00a0\\2',h).replace('R$ ','R$\u00a0')
def pag_lista(n):
    h=f'<p class="in">Toque no nome do produto ou aponte a câmera do celular para o código. Preços vistos em {DATA}. Confira preço, estoque, frete e medida antes de fechar.</p><div class="ls">'; g0=None
    for g,it,qt,ms,k,pr,v,u,fr,lo,c,op,cu in itens(n):
        if g!=g0: h+=f'<h3>{g}</h3>'; g0=g
        pc=(f'{rs(KIT20)} e {rs(KIT10)}' if k=='arv_baixa' else rs(v))+(' cada' if u>1 else '')+(f' e {rs(fr)} de frete' if fr else '')
        h+=f'<div class="li"><div class="iq"><b>{it}</b><p>{qt}</p></div><div class="pr"><a class="pn" href="{L[k]}">{pr}</a><p class="pv"><b>{pc}</b> na {lo}</p><p class="cp">{c}</p></div>{qr(k)}</div>'
    return nb(h)+f'</div><p class="nt nl">O Mercado Livre costuma ter kits mais baratos, com medidas que variam. Buscas prontas: {a("ml_arv","árvores")}, {a("ml_arb","arbustos")}, {a("ml_pes","pessoas")} e {a("ml_car","carros")}.</p>'
def pag_prep(n,X,img,film,pagac,moldes):
    """faixa 1:1 + preparo + custo por loja. X: posicao em mm de cada peca na faixa"""
    med=dict(baixa='3,5 cm',arvp='2,4 cm',p17='17 mm',p8='8,5 mm',p6='6,5 mm',t8='8 mm',t5='5 mm',carro='44 mm'); G=62.5; f=lambda v:f'{v:.2f}'
    gr=[('Árvore baixa',['baixa']),('Pequena',['arvp']),('Pessoas',['p17','p8','p6']),('Arbustos',['t8','t5']),('Carro',['carro'])]
    lab=''.join(f'<div class="rl m" style="left:{X[k]}mm"><b>{b}</b></div>' for k,b in med.items())+''.join(f'<div class="rl g" style="left:{sum(X[k] for k in ks)/len(ks)}mm">{t}</div>' for t,ks in gr)
    x,y,q=X['alta'],X['baixa'],X['arvp']; I0='#20252b'
    sv=f'<svg class="rs" width="182.6mm" height="86mm" viewBox="0 0 182.6 86"><path d="M0,{G}H182.6" stroke="{I0}" stroke-width=".25" opacity=".55"/><rect x="{f(x-1.4)}" y="{G}" width="2.8" height="6" fill="#6b4a32"/><path d="M{f(x-1.4)},{G+6}V{G+20}H{f(x+1.4)}V{G+6}" fill="#6b4a32" fill-opacity=".14" stroke="#6b4a32" stroke-width=".3" stroke-dasharray="1 .8"/><path d="M{f(x-4)},{G+6}H{f(x+5)}" stroke="#3b4a86" stroke-width=".5"/><path d="M{f(y-1)},{G}V{G+5.2}Q{f(y)},{G+6.6} {f(y+1)},{G+5.2}V{G}Z" fill="#6b4a32"/><rect x="{f(q-.875)}" y="{G}" width="1.75" height="6" fill="#6b4a32"/></svg>'
    h=f'<div class="mp"><div class="real"><img src="{img}">{sv}{lab}<div class="rl e" style="left:{f(x-4.5)}mm"><b>8 cm</b>Árvore alta</div><div class="rc" style="left:{f(x+6)}mm">Corte aqui</div><div class="bz"><svg width="52mm" height="6mm" viewBox="-1 0 52 6"><path d="M0,.5V5.5M50,.5V5.5M0,3H50" stroke="{I0}" stroke-width=".4" fill="none"/></svg><p><b>Em tamanho real</b> Imprima em 100%. Se a barra acima medir 50 mm, encoste a peça no desenho para conferir. A linha marca o nível da grama.</p></div></div>'
    pp=[('Grama',f'Na casa e na torre, corte o papel cartão verde pelos moldes das páginas {moldes}. Espalhe cola branca, cubra com a grama fina e aperte com papel-manteiga. Seque sob um livro e bata para tirar a sobra. No condomínio, a grama vai direto na peça impressa.'),
        ('Árvores compradas','Altas: a ponta fina do tronco entra no furo. Deixe 6 mm dela e corte o resto, para ficar com 6 cm à vista. Baixas: entram inteiras. Na casa e na torre, alargue antes os furos menores, girando à mão uma broca de 2,5 mm. Apare a copa que encostar na parede.'),
        ('Árvores pequenas',f'Corte {n("cond_arvore_rua")} pedaços de 18 mm de filamento marrom. Misture espuma com cola branca e um pouco de água e modele uma copa de 10 mm em cada ponta, deixando 13 mm de tronco livres. Os últimos 6 mm entram no furo.'),
        ('Arbustos e cercas-vivas','Com a mesma mistura, aperte bolinhas de 8 mm para a casa e a torre e de 5 mm para o condomínio. Seque de um dia para o outro sobre papel-manteiga. Nas cercas-vivas, cubra a mureta impressa com cerca de 1 mm.'),
        ('Pessoas e carro','Para ficar como na imagem final, pinte as pessoas de branco e o carro de cinza, com spray fosco. As do condomínio já vêm brancas. Escolha figuras em pé, porque os kits misturam com sentadas.'),
        ('Película fumê',f'Vai nos {film} vidros que a página {pagac} marca “com película”. Tire a proteção de um lado só e borrife água com uma gota de detergente. Assente a película, passe o rodo do meio para as bordas e corte a sobra com estilete.')]
    h+='<h3>Como preparar</h3><div class="pp">'+''.join(f'<div><b>{t}</b><p>{x}</p></div>' for t,x in pp)+'</div>'
    I=itens(n); lojas=[]
    for i in I:
        if i[9] not in lojas: lojas.append(i[9])
    T=lambda f:sum(i[6]*i[7]+i[8] for i in I if f(i)); lojas.sort(key=lambda l:-T(lambda i:i[9]==l))
    def oq(l):
        x=list(dict.fromkeys('pessoas' if i[12].startswith('pessoas') else i[12] for i in I if i[9]==l))
        t=', '.join(x[:-1])+' e '+x[-1] if len(x)>1 else x[0]; return t[0].upper()+t[1:]
    h+='<h3>Quanto custa para as três maquetes</h3><table class="tb co cu"><tr><th style="width:128px">Loja</th><th>O que vem de lá</th><th style="width:150px">Valor</th></tr>'+''.join(f'<tr><td><b>{l}</b></td><td>{oq(l)}</td><td>{rs(T(lambda i:i[9]==l))}'+('' if l=='Amazon' else ' mais frete')+'</td></tr>' for l in lojas)+f'<tr class="tt"><td><b>Total</b></td><td>Sem pessoas e carro, {rs(T(lambda i:not i[11]))}</td><td><b>{rs(T(lambda i:True))}</b> mais frete</td></tr></table><p class="nt nl">A Amazon já soma {rs(sum(i[8] for i in I))} de frete das pessoas. Os outros fretes dependem do seu CEP. <b>Para gastar menos,</b> troque a espuma pelo musgo natural e a grama pela Minitec 802, da mesma loja do carro: são {rs(T(lambda i:i[9]!='Estação Hobby')+MUSGO+GRAMA2)} em duas lojas.</p></div>'
    assert {i[9] for i in I}=={'Amazon','Fruto de Arte','Estação Hobby'} and {i[4] for i in I if i[9]=='Estação Hobby'}=={'espuma','grama'}
    return nb(h)
MUSGO,GRAMA2=14.50,12.47   # alternativas mais baratas, vistas em 28/12/2026
CSS='''a{color:#3b4a86}.ls h3{margin:11px 0 0;font-size:15.5px;border-bottom:1.5px solid #20252b;padding-bottom:5px}.ls h3:first-child{margin-top:10px}
.li{display:grid;grid-template-columns:232px 1fr 56px;gap:16px;padding:6px 0;border-bottom:1px solid #d3d8dd;align-items:center}.iq b{font-weight:600;font-size:14px;line-height:1.3}.iq p{font-size:12.6px;line-height:1.3}.tg{display:flex;gap:4px;margin-top:3px}.tg i{font-style:normal;font-size:10.8px;font-weight:600;line-height:1.45;padding:0 6px;border-radius:3px;background:#eef0f2;color:#454d56}
.pn{font-weight:600;font-size:14px;line-height:1.3;text-underline-offset:2px}.pv{font-size:12.8px;line-height:1.35}.pv b{font-weight:600}.cp{font-size:12px;line-height:1.35;color:#58616b;white-space:nowrap}.qr,.qr svg{display:block;width:56px;height:56px}.nl{font-size:12.8px;margin-top:12px}
.real{position:relative;height:83mm;margin-top:-2.5mm}.real img{position:absolute;left:0;top:0;width:182.6mm;height:67.5mm}.rs{position:absolute;left:0;top:0}.rl{position:absolute;top:70mm;transform:translateX(-50%);text-align:center;font-size:11.5px;line-height:1.3;white-space:nowrap}.rl.e{transform:translateX(-100%);text-align:right}.rl.g{top:74.6mm;font-size:12px}.rl.m b{font-size:12.4px;letter-spacing:-.01em}.rl b{display:block;font-weight:600;font-size:13px}.rc{position:absolute;top:66.6mm;font-size:11.5px;font-weight:600;color:#3b4a86;white-space:nowrap}
.bz{position:absolute;left:68mm;top:8mm;width:112mm}.bz svg{display:block;margin-left:-1mm}.bz p{font-size:13px;margin-top:5px}.bz b{display:block;font-weight:600;font-size:15px}.pp{display:grid;grid-template-columns:1fr 1fr;gap:12px 28px}.pp b{font-weight:600;font-size:14.5px}.pp p{font-size:12.7px;line-height:1.4}.cu td{font-size:13px}.cu tr>*{padding-top:5px!important;padding-bottom:5px!important}.nl b{font-weight:600;margin-right:4px}.mp h3{margin:13px 0 5px}.mp .pp{gap:9px 28px}.mp .nl{margin-top:9px}.mp .real{margin-top:-4mm}.tt td{border-bottom:0;border-top:1.5px solid #20252b}'''
