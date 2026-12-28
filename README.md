# Projeção Mega-Sena

Motor estatístico (JavaScript, sem dependências) para sugerir jogos e medir o desempenho.
Sorteios são aleatórios: nenhuma sugestão aumenta a chance de ganhar. Veja [a metodologia](docs/METODOLOGIA.md).

```sh
npm run atualizar                    # baixa os concursos que faltam
npm run simular                      # 5 jogos + backtest; grava dados/projecao.json
npm run conferir -- 1 2 3 4 5 6      # confere os jogos com as dezenas sorteadas
npm test
```

No site: `import { Estado, gerarJogos } from './src/mega.js'`. Requer Node 22.21+ para os scripts.

Dados: [ValorFinal](https://valorfinal.com.br/dados/loteria-megasena), CC BY 4.0.
