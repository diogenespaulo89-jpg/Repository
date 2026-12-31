// Gera os 5 jogos do próximo concurso e mede as estratégias no histórico.
// Uso: node scripts/simular.mjs [arquivo.json]   (com arquivo próprio, não grava nada)
import { readFile, writeFile } from 'node:fs/promises';
import * as M from '../src/mega.js';
import { Previsor, jogosConcentrados, jogosOtimizados } from '../src/bayes.js';

const arq = process.argv[2] ?? new URL('../dados/megasena.json', import.meta.url);
const dados = M.validarHistorico(JSON.parse(await readFile(arq, 'utf8')));
const sorteios = dados.map((c) => c.dezenas);
const proximo = dados.length + 1;
const f = (x, n = 3) => x.toFixed(n);
const milhar = (x) => Math.round(x).toLocaleString('pt-BR');

// O previsor avança junto com o backtest: antes do concurso t só conhece 1..t-1.
let previsor = new Previsor();
const ate = (t) => {
  if (previsor.n > t) previsor = new Previsor();
  while (previsor.n < t) previsor.adicionar(sorteios[previsor.n]);
  return previsor;
};
const { metodo: indice, ...simples } = M.ESTRATEGIAS;
const estrategias = {
  bayesiano: (_, t) => jogosOtimizados(ate(t)).map((j) => j.dezenas),
  concentrado: (_, t) => jogosConcentrados(ate(t)).map((j) => j.dezenas),
  'índice v1': indice,
  ...simples,
};
const backtest = Object.fromEntries(
  Object.entries(estrategias).map(([nome, e]) => [nome, M.backtest(sorteios, e)]),
);

ate(sorteios.length);
const estado = M.Estado.de(sorteios);
const conjuntos = {
  bayesiano: jogosOtimizados(previsor),
  concentrado: jogosConcentrados(previsor),
  'índice v1': M.gerarJogos(estado, { semente: proximo }),
};
const chance = (jogos) => M.comb(M.N, M.K) / jogos.reduce((a, j) => a + j.razao, 0);
const chanceSena = {
  justo: M.comb(M.N, M.K) / 5,
  bayesiano: chance(conjuntos.bayesiano),
  concentrado: chance(conjuntos.concentrado),
};
const evidencia = {
  aFavorDeVicio: Math.exp(previsor.logEvidencia()),
  pesoSorteioJusto: previsor.pesos()[0],
  modelos: previsor.nomes.map((nome, i) => ({ nome, logRazao: previsor.logRazao[i] })),
};
const uniformidade = M.testeUniformidade(estado);

console.log(`Base: ${dados.length} concursos, até ${dados.at(-1).data}\nJogos para o concurso ${proximo}`);
for (const [nome, titulo] of [['bayesiano', 'sem repetir dezenas'], ['concentrado', 'concentrados nas mais fortes']]) {
  console.log(`\n5 jogos ${titulo}: sena 1 em ${milhar(chanceSena[nome])} se o modelo estiver certo`);
  for (const j of conjuntos[nome])
    console.log(`  ${j.dezenas.map((d) => String(d).padStart(2, '0')).join(' ')}   razão ${f(j.razao)}`);
}
console.log(`\nNum sorteio justo, qualquer conjunto de 5 jogos: sena 1 em ${milhar(chanceSena.justo)}`);
console.log(`Evidência de vício nas dezenas: ${f(evidencia.aFavorDeVicio, 1)} para 1 (acima de 20 começaria a convencer)`);
console.log(`Uniformidade: qui² = ${f(uniformidade.quiQuadrado, 1)} (${uniformidade.gl} g.l.), p = ${f(uniformidade.p)}`);
console.log('\nBacktest, 5 jogos por concurso (ao acaso: 0,600 acerto/jogo)');
for (const [nome, r] of Object.entries(backtest))
  console.log(`  ${nome.padEnd(11)} média ${f(r.mediaPorJogo, 4)}  z ${f(r.z, 2).padStart(5)}  [0..6 acertos] ${r.distribuicao.join(' ')}`);
const total = backtest.bayesiano.jogos;
console.log(`  ${'teórico'.padEnd(11)} média 0.6000${' '.repeat(10)}[0..6 acertos] ${Array.from({ length: 7 }, (_, h) => f(total * M.probAcertos(h), 1)).join(' ')}`);

if (!process.argv[2]) {
  const saida = { base: dados.length, ultimaData: dados.at(-1).data, concursoAlvo: proximo, conjuntos, chanceSena, evidencia, uniformidade, backtest };
  await writeFile(new URL('../dados/projecao.json', import.meta.url), JSON.stringify(saida, null, 2) + '\n');
}
