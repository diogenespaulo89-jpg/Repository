"""Textos do guia de montagem: gera compras.json e passos.json."""
import json
compras=dict(
 itens=[],  # preenchido por manual.py com as quantidades do projeto e o peso medido no fatiador
 ferramentas='Estilete com lâminas novas, base de corte, régua de metal, esquadro, rodo pequeno ou cartão rígido, borrifador, pinça, pincel macio, alicate de corte, broca de 2,5 mm e fita crepe.',
 impressao=dict(
  intro='A pasta mesas_3mf traz as 13 mesas prontas, com as peças posicionadas e sem suporte. Escolha o bico no Bambu Studio e use “Abrir como projeto”, que mantém camada, paredes e enchimento. O programa avisa que o arquivo não é da Bambu Lab: é normal. PLA dá o melhor acabamento. Prefira PETG se a maquete for ficar em lugar quente.',
  b06='Peças grandes e sem detalhe fino: o bico largo encurta a impressão.',
  b04='Paredes, escadas, móveis e varandas. Deixe branco, cinza, madeira e azul no AMS Lite. Na mesa 08, ative o brim na avenida, que imprime de lado.',
  b02='Casinhas e letras com traços de cerca de 0,2 mm. Use filamento comum: os que levam madeira, fibra ou brilho entopem esse bico.',
  placas='Placas: as letras (b) e a marca (c) vêm separadas para receber o marrom. Se usar os STL, abra os três juntos como um objeto com várias partes. Há uma única troca de cor, a 2 mm de altura. Para entregar sem a marca Lumina Lab, deixe o arquivo c de fora.',
  dica_t='Teste o encaixe antes de imprimir tudo',
  dica='As folgas foram calculadas no projeto e ainda não foram testadas em peça impressa. No Bambu Studio, corte a torre a 33 mm de altura e imprima só esse trecho: em menos de uma hora você confere o encaixe do vidro na ranhura e o acabamento das varandas, que têm vãos de 27 mm sem suporte. Se o vidro ficar justo, ajuste a “Compensação de contorno XY”. As pontas redondas das ruas e os fundos de piscina têm só 0,1 mm de folga e podem pedir uma lixada leve na borda.'))
R=lambda *a:[list(x) for x in a]
passos=dict(
 casa=dict(resumo='Casa de dois andares. A cobertura e o andar de cima levantam para mostrar os ambientes.',
  rotulos=R(('casa_cobertura','','Cobertura'),('casa_superior','','Pavimento superior'),('casa_painel','','Painel ripado'),('casa_pergolado','','Pergolado'),('casa_guarda_lateral','','Guarda-corpo lateral'),('casa_guarda_ponta[1]','','Guarda-corpo da ponta'),('casa_vidro_b[2]','','Vidro B'),('casa_vidro_c[0]','','Vidro C'),('casa_vidro_d[5]','','Vidro D'),('casa_terreo','','Térreo'),('casa_vidro_a[0]','','Vidro A'),('casa_porta','','Porta de entrada'),('casa_piso','','Piso e garagem'),('casa_agua','','Água da piscina'),('casa_piscina','','Fundo da piscina'),('casa_grama','','Grama'),('casa_placa','','Placa'),('casa_base','','Base')),
  nota='Em azul, as peças de acrílico. Árvores, arbustos, carro e pessoas ficaram de fora para não esconder as peças.',
  passos=[
   dict(img='c1',t='Cole a grama',p='[casa_grama] na [casa_base]',d='Lixe de leve o rebaixo e espalhe cola branca. Assente a grama pronta e aperte do meio para as bordas, com papel-manteiga por cima.'),
   dict(img='c2',t='Cole o piso e o fundo da piscina',p='[casa_piso] e [casa_piscina] na [casa_base]',d='Passe uma camada fina de epóxi no rebaixo. O fundo azul entra no vão da piscina com a borda para cima.'),
   dict(img='c3',t='Cole a porta e o térreo',p='[casa_porta] no [casa_terreo], depois na [casa_base]',d='A porta desce no vão da entrada, com os frisos para fora e duas gotas de epóxi por dentro. Cole o térreo no rebaixo e confira o nível.'),
   dict(img='c4',t='Plante as árvores e os arbustos',p='3 árvores altas, 4 baixas e 15 torrões de 8 mm',d='Use cola branca. As árvores altas vão nos três furos maiores. Os arbustos ficam sobre a grama: sete na frente, três em cada lateral e dois nos fundos à direita.'),
   dict(img='c5',t='Cole o painel e o pergolado',p='[casa_painel] e [casa_pergolado] no [casa_superior]',d='Trabalhe com o andar na bancada. O painel fica centralizado na janela larga da frente. Os pés do pergolado entram nos quatro furos do terraço.'),
   dict(img='c6',t='Encaixe os vidros do andar de cima',p='2 vidros B, 2 vidros C, 5 vidros D e 3 guarda-corpos no [casa_superior]',d='Tire a proteção só agora. Desça cada vidro no rebaixo, com a película para dentro e um pingo de cola branca nos cantos de baixo. B vai nas janelas altas, C nas portas do terraço e D nas janelas pequenas. Os guarda-corpos entram na canaleta.'),
   dict(img='c7',t='Encaixe os vidros do térreo e a água',p='2 vidros A, 1 vidro B, 3 vidros D e a água da piscina no [casa_terreo]',d='Limpe os farelos com o pincel. Os vidros A vão na sala, o B nos fundos e os D nas janelas pequenas. A água só apoia no fundo azul, sem cola. As árvores ficaram fora do desenho.'),
   dict(img='c7b',t='Coloque o carro e as pessoas',p='1 carro e 3 pessoas de 17 mm',d='Um pingo de cola branca sob cada um. O carro fica entre as colunas da garagem. Duas pessoas ficam na entrada e junto às espreguiçadeiras. A terceira vai no terraço do andar de cima.'),
   dict(img='c8',t='Empilhe o andar de cima e a cobertura',p='[casa_superior] e [casa_cobertura]',d='Os pinos centralizam cada andar. Não use cola: eles precisam levantar para mostrar os ambientes.'),
   dict(img='c9',t='Cole a placa',p='[casa_placa] na [casa_base]',d='Passe um fio de cola branca no encaixe da frente. O nome e a marca já saem impressos na placa.')],
  confere=['O andar de cima e a cobertura sobem e descem sem forçar','Todos os vidros estão com a película para dentro','A água da piscina está nivelada e sem farelos']),
 torre=dict(resumo='Edifício de 12 andares com varandas, embasamento e área de lazer com piscina.',
  rotulos=R(('torre_tampa_esq','','Cobertura esquerda'),('torre_tampa_dir','','Cobertura direita'),('torre_vidro_12[1]','','Vidros das janelas, 12 andares'),('torre_vidro_frente_esq','','Vidro das varandas, 12 andares'),('torre_vidro_11[1]','','Vidros das janelas, 11 andares'),('torre_vidro_frente_dir','','Vidro das varandas, 11 andares'),('torre_corpo','','Corpo de 12 andares'),('torre_filete','','Filete amadeirado'),('torre_agua','','Água da piscina'),('torre_piscina','','Fundo da piscina'),('torre_embasamento','','Embasamento'),('torre_vitrine','','Vitrine do térreo'),('torre_calcada','','Calçada'),('torre_grama','','Grama'),('torre_placa','','Placa'),('torre_base','','Base')),
  nota='Em azul, as peças de acrílico. Árvores, arbustos e pessoas ficaram de fora para não esconder as peças.',
  passos=[
   dict(img='t1',t='Cole a grama e a calçada',p='[torre_grama] e [torre_calcada] na [torre_base]',d='Use cola branca na grama e epóxi na calçada.'),
   dict(img='t2',t='Encaixe a vitrine por baixo',p='Vidro da vitrine no [torre_embasamento]',d='Vire o embasamento e tire a proteção do vidro. Desça a vitrine na ranhura, com a película para dentro. Feche a ranhura com fita crepe e cubra as lojas por fora até o fim da montagem.'),
   dict(img='t3',t='Cole o embasamento na base',p='[torre_piscina] no [torre_embasamento], depois na [torre_base]',d='Cole antes o fundo azul da piscina. Passe epóxi no rebaixo da base. A marquise fica para a frente, sobre a calçada.'),
   dict(img='t4',t='Cole o filete com a torre deitada',p='[torre_filete] no [torre_corpo]',d='Deite a torre de costas sobre um pano, com as varandas para cima. Passe epóxi fino no rasgo e deixe os frisos para fora.'),
   dict(img='t5',t='Cole a torre no embasamento',p='[torre_corpo] no [torre_embasamento]',d='Segure pelas laterais, porque as varandas são finas. Passe epóxi no encaixe do topo e confira o prumo com o esquadro antes de a cola endurecer.'),
   dict(img='t6',t='Plante as árvores e os arbustos',p='13 árvores baixas e 5 torrões de 8 mm',d='Use cola branca nos furos. Dos arbustos da frente, quatro ficam à esquerda do acesso e um à direita.'),
   dict(img='t6b',t='Coloque as pessoas',p='4 pessoas de 8,5 mm',d='Um pingo de cola branca sob os pés. Duas ficam na calçada e duas na área de lazer.'),
   dict(img='t7',t='Desça os vidros pelo topo',p='2 vidros das varandas e 4 das janelas no [torre_corpo]',d='Tire os farelos e as proteções só agora. Os três vidros de 180,6 mm vão na lâmina esquerda e os três de 165,6 mm na direita, com a película para dentro. Os das varandas ficam na frente. As árvores e as pessoas ficaram fora deste desenho e do próximo.'),
   dict(img='t8',t='Feche o topo e coloque a água',p='[torre_tampa_esq], [torre_tampa_dir] e a água da piscina',d='As coberturas só encaixam: sem cola, os vidros saem para limpar. Apoie a água no fundo azul e tire a fita das lojas.'),
   dict(img='t9',t='Cole a placa',p='[torre_placa] na [torre_base]',d='Passe um fio de cola branca no encaixe da frente. O nome e a marca já saem impressos na placa.')],
  confere=['A torre está no prumo dos dois lados','Os seis vidros desceram até o fim','As coberturas saem na mão para a limpeza']),
 morro=dict(resumo='Terreno em curvas de nível, com três quadras, ruas, avenida, lago e mata.',
  rotulos=R(('mata[20]','','Mata'),('morro_quadra_3','','Quadra 3'),('morro_quadra_2','','Quadra 2'),('morro_quadra_1','','Quadra 1'),('morro_rua_3','','Rua 3'),('morro_rua_2','','Rua 2'),('morro_rua_1','','Rua 1'),('morro_avenida','','Avenida'),('morro_agua','','Água do lago'),('morro_lago','','Fundo do lago'),('morro_terreno','','Terreno'),('morro_placa','','Placa'),('morro_base','','Base')),
  nota='Em azul, a peça de acrílico. Cada rua e cada quadra só cabe no próprio lugar: o número 1 fica na frente e o 3 no alto.',
  passos=[
   dict(img='m1',t='Cole o terreno',p='[morro_terreno] na [morro_base]',d='Passe epóxi no rebaixo, com a parte alta para trás. Ponha livros em cima até endurecer.'),
   dict(img='m2',t='Cole a avenida, as ruas e o lago',p='[morro_avenida], [morro_rua_1], [morro_rua_2], [morro_rua_3] e [morro_lago]',d='Passe epóxi fino nos canais. A rua 1 vai na frente e a 3 no alto. O fundo azul do lago entra no vão da frente.'),
   dict(img='m3',t='Cole as três quadras',p='[morro_quadra_1], [morro_quadra_2] e [morro_quadra_3]',d='Passe epóxi fino nos rebaixos, com as casas para cima. A quadra 1 vai na frente e a 3 no alto.'),
   dict(img='m4',t='Cole a mata',p='{mata} torrões de 7 mm',d='Use cola branca. A maioria fica junta no topo do morro. O resto vai solto nas bordas e perto do lago. Guie-se pela imagem: não precisa medir.'),
   dict(img='m5',t='Coloque a água do lago',p='Água do lago no [morro_terreno]',d='Tire os farelos e a proteção. A lâmina só apoia no fundo azul, sem cola.'),
   dict(img='m6',t='Cole a placa',p='[morro_placa] na [morro_base]',d='Passe um fio de cola branca no encaixe da frente. O nome e a marca já saem impressos na placa.')],
  confere=['As ruas encostam na avenida sem degrau','As quadras estão bem assentadas nos rebaixos','A água do lago está nivelada e sem farelos']),
 fim=dict(transporte='Transporte a casa com a cobertura e o andar de cima presos com fita de baixa cola. Não deixe as maquetes no carro ao sol nem perto de lâmpadas quentes: o plástico amolece e entorta.'))
json.dump(compras,open('compras.json','w'),ensure_ascii=False,indent=1); json.dump(passos,open('passos.json','w'),ensure_ascii=False,indent=1)
