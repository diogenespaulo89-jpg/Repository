# Projeção Mega-Sena

Motor estatístico (JavaScript, sem dependências) para sugerir jogos e medir o desempenho.
Sorteios são aleatórios: nenhuma sugestão aumenta a chance de ganhar. Veja [a metodologia](docs/METODOLOGIA.md).

```sh
npm run atualizar                    # baixa os concursos que faltam
npm run conferir -- 1 2 3 4 5 6      # confere os jogos com as dezenas sorteadas (antes de simular de novo)
npm run simular                      # gera os jogos + backtest; grava dados/projecao.json
npm test
```

No site:

```js
import { Previsor, jogosOtimizados, jogosConcentrados } from './src/bayes.js';
const previsor = Previsor.de(sorteios); // sorteios: [[4, 5, 30, ...], ...]
jogosOtimizados(previsor);   // 5 jogos sem repetir dezenas
jogosConcentrados(previsor); // as 5 combinações mais prováveis
```

Requer Node 22.21+ para os scripts.

Dados: [ValorFinal](https://valorfinal.com.br/dados/loteria-megasena), CC BY 4.0.
