# Maquetes de portfólio Lumina Lab 3D

Três maquetes de demonstração para a Bambu Lab A1: residência 1:100, torre 1:200 e condomínio com clube 1:300.

## O que tem aqui

| Pasta ou arquivo | Conteúdo |
|---|---|
| `portfolio_lumina_lab.pdf` | Apresentação executiva para enviar aos clientes |
| `guia_de_montagem.pdf` | Lista de compras com links, preparo dos materiais, plano de impressão, vistas explodidas, passos e imagem final sugerida |
| `mesas_3mf/` | 17 mesas prontas para o Bambu Studio, com as peças posicionadas e as cores |
| `casa/`, `torre/`, `condominio/` | Em `impressao_stl/`, um arquivo por peça. Em `acrilico_dxf/`, os cortes de 1 mm para o fornecedor |
| `avaliacao_terceiro_modelo.pdf` | Estudo que levou à troca do loteamento pelo condomínio. As outras duas opções seguem sem STL |
| `fontes/` | Arquivos de trabalho usados para gerar os modelos e os PDFs. Não são para imprimir |

Arquivos STL com o mesmo número e uma letra (`02a`, `02b`) são cores da mesma peça: abra todos juntos, como um objeto com várias partes. Quando o nome termina em `2x`, `3x`, `4x` ou `7x`, imprima essa quantidade.

## O que comprar fora

Árvores, espuma, grama, pessoas, carro, película e colas estão na página 3 do guia, com link, código QR e o preço visto em 28 e 29/12/2026. A página 4 mostra as peças em tamanho real, para conferir o que chegar.

Peça primeiro o acrílico e as pessoas da torre e do condomínio, que demoram mais. São 35 cortes de acrílico, 23 deles com película. A quantidade de cada corte está no nome do arquivo DXF, em milímetros.

## Ordem de impressão

1. Mesas 01 a 03, bico de 0,6 mm e camada de 0,25 mm
2. Mesas 04 a 16, bico de 0,4 mm e camada de 0,2 mm
3. Mesa 17, bico de 0,2 mm e camada de 0,1 mm

Escolha o bico no Bambu Studio e use "Abrir como projeto", que mantém camada, paredes e enchimento. O programa avisa que o arquivo não é da Bambu Lab: é normal. Nenhuma peça pede suporte. Nas mesas 08, 10, 13 e 15, confira se a aba (brim) está ativa.

Quatro mesas usam mais de uma cor. Carregue o AMS Lite nesta ordem:

| Mesa | Posição 1 | Posição 2 | Posição 3 | Posição 4 |
|---|---|---|---|---|
| 04, terreno do condomínio | azul | grafite | verde | cinza |
| 12, quadra | azul | terracota | branco | |
| 14, casas 1 e 5 | branco | madeira | | |
| 17, placas | branco | marrom | | |

## Antes de imprimir tudo

As folgas foram calculadas no projeto e ainda não foram testadas em peça impressa. Tempo e peso são estimativas do fatiador.

- **Torre:** corte o corpo a 33 mm de altura no Bambu Studio, imprima esse trecho e confira o encaixe de um vidro com película.
- **Condomínio:** comece pelas mesas 14 e 15. O andar de cima das casas 1 e 5 deve descer sobre o miolo sem forçar.
