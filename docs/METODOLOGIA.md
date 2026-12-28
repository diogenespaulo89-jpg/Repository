# Metodologia de projeção

**Limite fundamental:** em um sorteio justo, toda combinação de 6 dezenas tem a mesma chance,
1 em 50.063.860, qualquer que seja o histórico. O método organiza a escolha; não prevê o resultado.

## 1. Índice por dezena

Com `n` concursos e `p = 6/60 = 0,1`, três desvios padronizados, limitados a ±3:

| Componente | Fórmula | Peso |
|---|---|---|
| Frequência total | `zF = (f − np) / √(np(1−p))` | 0,4 |
| Frequência nos últimos 50 | `zR = (r − 50p) / √(50p(1−p))` | 0,3 |
| Atraso (concursos sem sair) | `zA = (a − 9) / 9,49` (geométrica) | 0,3 |

`I = 0,4·zF + 0,3·zR + 0,3·zA`. Os pesos são convenção fixada antes do backtest, não foram ajustados.

## 2. Geração dos 5 jogos

1. Dezenas sorteadas com peso `exp(0,25·I)`, em até 300 candidatos por jogo.
2. Filtros de forma: soma de 131 a 235; 2 a 4 pares; no máximo 1 par consecutivo;
   no máximo 2 por faixa de dez; no máximo 4 dezenas até 31.
3. Fica o candidato com maior `média(I) + 0,1·z médio dos 15 pares`.
4. Suas dezenas saem do conjunto; repete-se. Os 5 jogos cobrem 30 dezenas sem repetição.

Os filtros **não** aumentam a chance de acerto. Limitar dezenas até 31 visa fugir de apostas
baseadas em datas, o que pode reduzir a divisão do prêmio; esse efeito não foi medido aqui.
A semente é o número do concurso, logo o resultado é reproduzível.

Chance dos 5 jogos juntos (exata, pois são disjuntos): quadra 1 em 466; quina 1 em 30.904;
sena 1 em 10.012.772. Quaisquer 5 jogos disjuntos têm as mesmas chances.

## 3. Avaliação

Backtest *walk-forward*: cada concurso, do 501 ao 3099, é projetado só com os anteriores
(2.599 concursos, 12.995 jogos por estratégia). Esperado ao acaso: 0,6 acerto por jogo.
`z = (acertos − 3T) / √(1,373·T)`, da hipergeométrica com 30 dezenas cobertas.

| Estratégia | Acertos/jogo | z | p | Quadras | Quinas | Senas |
|---|---|---|---|---|---|---|
| Método | 0,6029 | 0,64 | 0,525 | 4 | 0 | 0 |
| Mais frequentes | 0,6109 | 2,38 | 0,017 | 8 | 0 | 0 |
| Menos frequentes | 0,5890 | −2,39 | 0,017 | 5 | 0 | 0 |
| Mais atrasadas | 0,5972 | −0,60 | 0,547 | 5 | 0 | 0 |
| Aleatória | 0,6019 | 0,42 | 0,676 | 5 | 0 | 0 |
| Teórico | 0,6000 | | | 5,6 | 0,1 | 0,0 |

Com outras três sementes o método deu 0,6056, 0,6113 e 0,6060 (z de 1,22 a 2,46):
a variação entre sementes é do tamanho do suposto efeito.

## 4. Ponto em aberto: uniformidade

O qui-quadrado das frequências dá p = 0,003 (confirmado por Monte Carlo: 0,002).

- O desvio está na segunda metade (1550–3099, p < 0,001); na primeira, p = 0,31.
- As frequências das duas metades quase não se correlacionam (0,08; ao acaso, ±0,13),
  ou seja, não há sinal de dezenas favorecidas de forma persistente.
- São vários testes sobre a mesma base, o que torna p baixos menos surpreendentes.
- Mesmo tomado como real, o ganho seria de ~2% em acertos, sem peso prático na chance de sena.

Conclusão: não é evidência de previsibilidade. Convém conferir a base com a planilha oficial
e repetir o teste em concursos futuros, com a hipótese fixada antes.

## 5. Dados

`dados/megasena.json`: concursos 1 a 3099 (15/12/2026), do [ValorFinal](https://valorfinal.com.br/dados/loteria-megasena)
(CC BY 4.0, fonte declarada: Caixa). A API oficial recusou o servidor usado (HTTP 403).
Conferência independente: 1.769 concursos até o 1824, do pacote npm `mega-sena-cli`, sem divergência.
**Os concursos posteriores não passaram por conferência sistemática.**
