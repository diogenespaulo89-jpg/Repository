# Metodologia de projeção

**Limite fundamental:** em um sorteio justo, toda combinação de 6 dezenas tem a mesma chance,
1 em 50.063.860, qualquer que seja o histórico. Um método estatístico só pode ajudar se o sorteio
tiver algum vício físico. O modelo abaixo procura esse vício, mede a evidência e só se afasta do
sorteio justo na proporção dela.

## 1. Modelo bayesiano (`src/bayes.js`)

Cada modelo dá um peso `w` a cada dezena, com `P(jogo) = Π w / e6(w)`, onde `e6` é o polinômio
simétrico elementar que normaliza a probabilidade. São 23 modelos:

| Família | Peso da dezena | Variações |
|---|---|---|
| Sorteio justo | igual para todas | 1 |
| Vício persistente | `log w = (f − 0,1n) / (0,0915n + 1/σ²)` | meia-vida ∞, 1000, 300 ou 100 concursos; σ de 2,5%, 5% ou 10% |
| Atraso | proporcional ao atraso, a favor ou contra | 4 |
| Repetição do concurso anterior | a favor ou contra | 4 |
| Regressão logística condicional | aprende os pesos de frequência, recência, atraso e repetição | 2 |

O sorteio justo começa com 50% da crença; os outros dividem o resto. A cada concurso, o peso de cada
modelo é multiplicado pela probabilidade que ele tinha dado ao resultado **antes** de vê-lo.

## 2. Montagem dos 5 jogos

Há dois conjuntos, ambos com no máximo uma dezena até 12 por jogo:

| Conjunto | Como monta | Sena, se o modelo estiver certo | Ao menos uma quadra |
|---|---|---|---|
| Sem repetir (`jogosOtimizados`) | distribui as dezenas mais prováveis em 5 jogos sem repetição | 1 em 9,23 milhões | 1 em 459 |
| Concentrado (`jogosConcentrados`) | as 5 combinações mais prováveis, que repetem dezenas | 1 em 8,47 milhões | 1 em 770 |

- Num sorteio justo, os dois têm a mesma chance de sena: 1 em 10,01 milhões. O concentrado troca uma perda
  certa na chance de quadra por um ganho em sena que depende de o vício ser real.
- No concurso 3100, o concentrado usa só 8 dezenas, e 10, 27, 37 e 53 estão nos cinco jogos. Uma busca
  exaustiva nas 50.063.860 combinações confirmou que são as 5 mais prováveis com esse limite.
- **Dezenas até 12:** não muda a chance de acerto; reduz a divisão do prêmio. Em 1.769 concursos até
  2016, houve ganhador em 16,5% quando não saiu nenhuma dezena até 12 e em 24,7% quando saíram duas
  (z = 3,35). O corte em 31, usado antes, não teve efeito significativo (z = 1,19).
- Os filtros de soma, paridade, consecutivos e faixas foram retirados: não aumentam a chance.

## 3. Evidência e desempenho (concursos 1 a 3099)

**Evidência de vício: 3,5 para 1.** É fraca (a partir de 20 para 1 começaria a convencer).
Em 1.050 históricos justos simulados, valor igual ou maior apareceu em 1,0%. Essa porcentagem é
otimista, porque a família "vício" foi escolhida depois de ver o desvio nas frequências.

| Modelo | Evidência acumulada (log) |
|---|---|
| Vício, meia-vida 1000, σ 5% (melhor) | +3,9 |
| Repetição −0,05 | +1,1 |
| Regressão logística (melhor) | +0,4 |
| Sorteio justo | 0 |
| Atraso a favor (0,025 / 0,05) | −8,6 / −26,6 |
| Índice v1, lido como probabilidade | −127 |

- Dar peso a dezenas atrasadas **piora** a previsão, e o índice v1 exagerava os desvios.
- Pares de dezenas não acrescentam nada além das dezenas isoladas (p = 0,63).
- Um vício de 10% está descartado: em 40 simulações com ele, a evidência mínima passou de 20.000 para 1.
  Um vício de 5% não: ele produziria a evidência observada em cerca de metade dos casos.

**Ganho estimado na sena com os 5 jogos sem repetir:** de 1 em 10,01 milhões para 1 em 9,23 milhões (+8%),
partindo de 50% de crença em vício. Partindo de 10%, +4%; de 1%, +0,6%.

Backtest, do concurso 501 ao 3099, cada um projetado só com os anteriores (12.995 jogos):

| Estratégia | Acertos/jogo | z | Quadras | Quinas | Senas |
|---|---|---|---|---|---|
| **Sem repetir** | 0,6100 | 2,18 | 3 | 0 | 0 |
| **Concentrado** | 0,6115 | 0,92 | 8 | 0 | 0 |
| Índice v1 | 0,6029 | 0,64 | 4 | 0 | 0 |
| Mais frequentes | 0,6109 | 2,38 | 8 | 0 | 0 |
| Menos frequentes | 0,5890 | −2,39 | 5 | 0 | 0 |
| Mais atrasadas | 0,5972 | −0,60 | 5 | 0 | 0 |
| Aleatória | 0,6019 | 0,42 | 5 | 0 | 0 |
| Teórico ao acaso | 0,6000 | | 5,6 | 0,1 | 0,0 |

O conjunto sem repetir ficou 1,7% acima do acaso em acertos, mas com menos quadras que o esperado. O
concentrado ficou 1,9% acima, com variação maior porque os jogos acertam e erram juntos: z = 0,92.
As 8 quadras dele vieram de 6 concursos (ao acaso, cerca de 3,4), também compatível com sorte. As diferenças para o índice v1 estão dentro do ruído. **Não há melhora comprovada na chance de ganhar.**

## 4. O que de fato aumenta a chance

Cobrir mais combinações. O custo por chance é sempre o mesmo: R$ 6 por combinação.

| Aposta | Preço (2026) | Chance de sena |
|---|---|---|
| 5 jogos de 6 | R$ 30 | 1 em 10.012.772 |
| 1 jogo de 7 | R$ 42 | 1 em 7.151.980 |
| 1 jogo de 8 | R$ 168 | 1 em 1.787.995 |
| 1 jogo de 9 | R$ 504 | 1 em 595.998 |
| 1 jogo de 10 | R$ 1.260 | 1 em 238.399 |

## 5. Índice v1 (`src/mega.js`)

Mantido só como comparação: 40% frequência total, 30% frequência em 50 concursos e 30% atraso, com
pesos fixados sem base nos dados e filtros de forma. `dados/projecao.json` guarda os três conjuntos.

## 6. Dados

`dados/megasena.json`: concursos 1 a 3099 (15/12/2026), do [ValorFinal](https://valorfinal.com.br/dados/loteria-megasena)
(CC BY 4.0, fonte declarada: Caixa). A API oficial recusou o servidor usado (HTTP 403). Conferências:

- 1.769 concursos até o 1824, um a um, com o pacote npm `mega-sena-cli`: sem divergência.
- Contagem histórica de 11 dezenas até o 3099, com as publicadas por outros sites: todas iguais.

Falta a conferência um a um dos concursos posteriores a 2016 com a planilha oficial.

## 7. Limitações

- O teste que vale é o futuro: cada concurso novo atualiza a evidência com os modelos já fixados.
- Os geradores são determinísticos: todos os visitantes do site receberiam os mesmos 5 jogos e, se
  ganhassem, dividiriam o prêmio. Falta variar por visitante.
