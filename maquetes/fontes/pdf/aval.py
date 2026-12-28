"""Avaliacao do terceiro modelo: gera aval.html"""
import sys
IMG=sys.argv[1] if len(sys.argv)>1 else 'img/op'
css='''
@font-face{font-family:Bastia;src:url(fontes/bastia-bold.ttf)}@font-face{font-family:Inter;font-weight:400;src:url(fontes/Inter-Regular.ttf)}@font-face{font-family:Inter;font-weight:500;src:url(fontes/Inter-Medium.ttf)}@font-face{font-family:Inter;font-weight:600;src:url(fontes/Inter-SemiBold.ttf)}@font-face{font-family:Inter;font-weight:700;src:url(fontes/Inter-Bold.ttf)}
@page{size:1600px 900px;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font:400 25px/1.42 Inter,sans-serif;color:#2A2032;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.p{width:1600px;height:900px;position:relative;overflow:hidden;break-after:page;background:#FFFDF1}.p:last-child{break-after:auto}
h1,h2{font-family:Bastia,Georgia,serif;font-weight:400;line-height:1.03}h2{font-size:60px}b{font-weight:600}.n{white-space:nowrap}
.c{color:#FFFDF1}.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.r4{position:absolute;left:90px;right:90px;bottom:66px;display:grid;grid-template-columns:repeat(4,1fr);gap:38px;border-top:2px solid #2A2032;padding-top:28px}
.r4 b{display:block;font-size:26px;line-height:1.2;margin-bottom:10px}.r4 p{font-size:22.5px;line-height:1.42}
.t{position:absolute;left:90px;top:66px;width:556px;bottom:54px;display:flex;flex-direction:column}
.meta{display:flex;gap:42px;margin:22px 0 22px}.meta div{font-weight:600;font-size:29px;line-height:1.15;white-space:nowrap}.meta span{display:block;font-weight:500;font-size:21px;opacity:.9;margin-bottom:4px}
ul{list-style:none;display:grid;gap:12px;margin-top:20px}li{padding-left:28px;position:relative;line-height:1.36}li:before{content:"";position:absolute;left:0;top:15px;width:12px;height:4px;border-radius:2px;background:currentColor}
.t>ul{margin-bottom:22px}.pq{margin-top:auto;border-top:2px solid currentColor;padding-top:18px;font-size:22.5px;line-height:1.38;display:grid;gap:12px}
.f{position:absolute;left:90px;right:90px;bottom:40px;font-size:18px;line-height:1.45;color:#6d5f6b}.f a{color:inherit;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px}
.k{position:absolute;left:0;right:0;top:250px;height:500px;display:grid;grid-template-columns:1.13fr 1fr 1fr}.k>div{padding:42px 44px 0}.k>div:first-child{padding-left:90px}.k .g{font:400 92px/1 Bastia,Georgia,serif;margin-bottom:14px}.k p{line-height:1.4}.k p+p{margin-top:20px;font-weight:600}
.d{position:absolute;left:90px;right:90px;top:188px;display:grid;grid-template-columns:repeat(3,1fr);gap:26px}.d img{display:block;width:100%;height:536px;object-fit:cover;border-radius:14px}.d b{display:block;margin:20px 0 4px;font-size:26px}.d p{font-size:22.5px}
table{position:absolute;left:90px;top:122px;width:1420px;border-collapse:collapse;table-layout:fixed;font-size:22.5px;line-height:1.28}td,th{text-align:left;font-weight:400;vertical-align:top;padding:8px 14px 8px 0}th.l{width:140px;font-weight:500;color:#6d5f6b}
tr+tr td,tr+tr th{border-top:1.5px solid #e3dac8}td.s{background:#5F6CB3;color:#FFFDF1;padding-left:20px}td:not(.s){padding-left:20px}td img{display:block;width:100%;height:176px;object-fit:cover;object-position:50% 100%;margin-bottom:10px;border-radius:8px}td b{font-size:25px}tr:first-child td{padding-top:14px;border-top:0}
.z{position:absolute;left:90px;right:90px;bottom:36px;display:grid;grid-template-columns:1fr 1fr 1.08fr;gap:40px;font-size:21.5px;line-height:1.38}.z b{display:block;font-size:23.5px;margin-bottom:4px}
'''
def op(img,cor,cl,tit,esc,tam,h,g,intro,itens,fraco,quem,tw=556):
    li=''.join(f'<li>{x}</li>' for x in itens)
    return f'''<section class="p {cl}" style="background:{cor}"><img class="bg" src="{IMG}_{img}.jpg"><div class="t" style="width:{tw}px"><h2>{tit}</h2>
<div class="meta"><div><span>Escala</span>{esc}</div><div><span>Tamanho</span>{tam}</div></div>
<p>{intro}</p><ul>{li}</ul>
<div class="pq"><p><b>Ponto fraco:</b> {fraco}</p><p><b>Para quem:</b> {quem}</p></div></div></section>'''
P=[]
P.append(f'''<section class="p"><img src="{IMG}_trio_atual.jpg" style="position:absolute;right:34px;top:20px;width:850px"><div style="position:absolute;left:90px;top:84px;width:640px"><h1 style="font-size:78px">O loteamento não é o melhor terceiro modelo</h1>
<p style="font-size:28px;line-height:1.42;margin-top:30px;width:600px">Vocês têm razão. A recomendação é trocá-lo pelo <b>apartamento decorado 1:50</b> antes de enviar o portfólio. As próximas páginas trazem três opções para vocês escolherem.</p></div>
<div class="r4"><div><b>Parece um desenho em relevo</b><p>A peça tem 4 cm de altura. De longe, vira uma placa verde com três faixas claras.</p></div>
<div><b>Esconde o acabamento</b><p>Em 1:1000, cada casa é um bloco liso de 1 cm, sem vidro e sem interior.</p></div>
<div><b>Não representa um pedido real</b><p>A peça mostra 4,4 hectares. Um loteamento de 300 lotes pediria uns 34 × 34 cm, mais que a mesa da A1.</p></div>
<div><b>É a mais demorada das três</b><p>São 9h50 de impressão, contra 9h01 da residência e 8h17 da torre.</p></div></div></section>''')
P.append('''<section class="p"><h2 style="position:absolute;left:90px;top:76px;width:1380px">Em Uberlândia, prédio vende mais que lote, mas o lote também cresce</h2>
<div class="k"><div style="background:#5F6CB3" class="c"><div class="g">1.471</div><p>unidades em prédios vendidas de julho a setembro de 2026, num total de R$ 796 milhões. Em nove meses, 17 empreendimentos verticais chegaram à cidade.</p><p>Cada prédio tem plantas para mostrar: dá para vender torre e apartamento juntos.</p></div>
<div style="background:#F8D054"><div class="g">674</div><p>lotes vendidos no primeiro semestre de 2026, 25% a mais que um ano antes. Em Uberaba, a alta foi de 155%.</p><p>Loteadoras continuam sendo bons clientes. O que precisa mudar é a peça, não o público.</p></div>
<div style="background:#F07C56"><div class="g">6</div><p>empresas de maquetes já mostram apartamento ou planta de interiores no site: 360° Arquitetura, Usina, PD Studio, Neron, Sumo Design e Realize Lab.</p><p>É um produto que o cliente já conhece e sabe pedir.</p></div></div>
<div class="f">Fontes: Sinduscon-TAP e Aelo-MG, em <a href="https://regionalzao.com.br/mercado-imobiliario/vendas-de-imoveis-movimentam-quase-r-800-milhoes-em-uberlandia-entre-julho-e-setembro-4fdba3aa">Regionalzão (prédios)</a>, <a href="https://regionalzao.com.br/mercado-imobiliario/venda-de-lotes-dispara-no-triangulo-mineiro-e-cresce-155-em-uberaba-no-primeiro-semestre-de-2026/">Regionalzão (lotes)</a> e <a href="https://imprensaemidia.com.br/noticia/mercado-imobiliario-de-uberlandia-movimenta-r-796-milhoes-em-vendas-no-terceiro-trimestre-de-2026">Imprensa &amp; Mídia</a>; sites de <a href="https://360arquitetura.com.br/solucoes/detalhamentos-e-interiores/">360°</a>, <a href="https://usinamaquetes.com.br/">Usina</a>, <a href="https://www.pdstudio.com.br/en/maquetes">PD Studio</a>, <a href="https://neronoi.com.br/3d">Neron</a>, <a href="https://www.sumodesign3d.com.br/7th-project">Sumo Design</a> e <a href="https://realizelab.com.br/maquetes-3d-recife-olinda-paulista/">Realize Lab</a>. Dados lidos nos resumos da busca, sem abrir as páginas: confiram antes de citar para clientes.</div></section>''')
P.append(op('hero_apto','#5F6CB3','c','1. Apartamento decorado','1:50','22 × 20 × 7 cm',11,470,'<b>É a recomendada.</b> Mostra 80 m² com duas suítes, escritório, sala, cozinha com ilha e varanda gourmet.',
 ['Vende junto com a torre: uma mostra o prédio, a outra mostra a unidade','Paredes inteiras ao fundo e móveis coloridos dão cara de ambiente','No próximo pedido, os móveis já estão prontos: mudam só as paredes e os pisos'],
 'é a mais próxima de uma planta, e a residência já mostra ambientes mobiliados.','construtoras, imobiliárias, arquitetos e designers de interiores.'))
P.append(op('hero_cond','#F8D054','','2. Condomínio com clube','1:300','22 × 20 × 4 cm',6,280,'Troca o mapa de lotes pelo bairro pronto: cinco casas, clube com piscina, quadra, playground e portaria.',
 ['Mantém as loteadoras no portfólio, com uma peça que mostra acabamento','O comprador vê onde vai morar, e não só o tamanho do lote','É a mais rápida de imprimir, com cerca de 6 horas'],
 'também é baixa, e a montagem pede paciência, com 23 árvores, 15 pessoas e 7 carros.','loteadoras, urbanistas e construtoras de condomínios de casas.'))
P.append(op('hero_corte','#AE4261','c','3. Prédio em corte','1:100','22 × 13 × 17 cm',13,590,'Abre o prédio de frente: garagem, academia, lobby, dois andares mobiliados e cobertura com piscina.',
 ['É a que mais se afasta de uma planta: fica em pé e se entende de longe','Reúne subsolo, escada, elevador e interiores numa peça só','Rende boas fotos para feira, vitrine e rede social'],
 'leva cerca de 13 horas e mais cores. Nas buscas, não achei concorrente com essa linha: deve atrair mais olhares do que pedidos.','construtoras, incorporadoras e arquitetos.'))
P.append(f'''<section class="p" style="background:#FBF6E4"><h2 style="position:absolute;left:90px;top:76px">De perto</h2><div class="d">
<div><img src="{IMG}_perto_apto.jpg"><b>Apartamento 1:50</b><p>Móveis impressos por cor, piso com réguas e guarda-corpo em acrílico</p></div>
<div><img src="{IMG}_perto_cond.jpg"><b>Condomínio 1:300</b><p>Cinco casas, com telhado, laje, varanda e pergolado</p></div>
<div><img src="{IMG}_perto_corte.jpg"><b>Prédio em corte 1:100</b><p>A moldura marrom marca o corte. A luz de LED é opcional e não entrou na conta</p></div></div></section>''')
L=[('Altura','4 cm','7 cm','4 cm','17 cm'),('Impressão','9h50','cerca de 11 h','cerca de 6 h','cerca de 13 h'),('Filamento','380 g','cerca de 470 g','cerca de 280 g','cerca de 590 g'),
   ('Comprar por fora','64 árvores e 1 peça de acrílico','5 plantas, 1 pessoa e 8 peças de acrílico','23 árvores, 15 pessoas, 7 carros e grama','11 árvores, 8 pessoas, 4 carros, grama e 12 peças de acrílico'),
   ('Públicos','Os quatro, mas com uma peça fraca','Todos, menos as loteadoras','Os quatro','Todos, menos as loteadoras')]
cab=[('trio_atual','Loteamento (hoje)'),('trio_apto','Apartamento'),('trio_cond','Condomínio'),('trio_corte','Prédio em corte')]
s=lambda i:' class="s"' if i==1 else ''
tb='<tr><th class="l"></th>'+''.join(f'<td{s(i)}><img src="{IMG}_{a}{"_s" if i==1 else ""}.jpg"><b>{b}</b></td>' for i,(a,b) in enumerate(cab))+'</tr>'+''.join('<tr><th class="l">'+l[0]+'</th>'+''.join(f'<td{s(i)}>{v}</td>' for i,v in enumerate(l[1:]))+'</tr>' for l in L)
P.append(f'''<section class="p"><h2 style="position:absolute;left:90px;top:46px">O trio mais forte é com o apartamento</h2><table>{tb}</table>
<div class="z"><p><b>Loteadoras são prioridade agora?</b>Fiquem com o condomínio. Ou façam o apartamento agora e o condomínio como quarta peça.</p><p><b>Não querem outra peça baixa?</b>Fiquem com o prédio em corte, que tem 17 cm de altura e se entende de longe.</p><p><b>Depois da escolha</b>Desenvolvo os STL por cor, os encaixes e o acrílico, e troco a peça no portfólio e no guia. Imagens e números vêm do estudo digital: nada foi impresso ainda.</p></div></section>''')
open('aval.html','w').write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Avaliação do terceiro modelo · Lumina Lab</title><style>'+css+'</style></head><body>'+'\n'.join(P)+'</body></html>')
