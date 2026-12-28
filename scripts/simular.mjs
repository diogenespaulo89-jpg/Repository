// Uso: node scripts/simular.mjs [arquivo.json]
import { readFile, writeFile } from 'node:fs/promises';
import * as M from '../src/mega.js';

const arq = process.argv[2] ?? new URL('../dados/megasena.json', import.meta.url);
const dados = M.validarHistorico(JSON.parse(await readFile(arq, 'utf8')));
const sorteios = dados.map((c) => c.dezenas);
const estado = M.Estado.de(sorteios);
const proximo = dados.length + 1;
const f = (x, n = 3) => x.toFixed(n);

const jogos = M.gerarJogos(estado, { semente: proximo });
console.log(`Base: ${dados.length} concursos, até ${dados.at(-1).data}\n\n5 jogos para o concurso ${proximo}:`);
for (const j of jogos)
  console.log(`  ${j.dezenas.map((d) => String(d).padStart(2, '0')).join(' ')}   soma ${M.soma(j.dezenas)}  índice ${f(j.indice)}`);

const u = M.testeUniformidade(estado);
console.log(`\nUniformidade: qui² = ${f(u.quiQuadrado, 1)} (${u.gl} g.l.), p = ${f(u.p)}`);

console.log('\nBacktest walk-forward, 5 jogos por concurso (esperado ao acaso: 0,600 acerto/jogo)');
const resultados = {};
for (const [nome, est] of Object.entries(M.ESTRATEGIAS)) {
  const r = (resultados[nome] = M.backtest(sorteios, est));
  console.log(`  ${nome.padEnd(10)} média ${f(r.mediaPorJogo, 4)}  z ${f(r.z, 2).padStart(5)}  p ${f(r.p)}  [0..6 acertos] ${r.distribuicao.join(' ')}`);
}
const total = Object.values(resultados)[0].jogos;
console.log(`  ${'teórico'.padEnd(10)} média 0.6000${' '.repeat(19)}[0..6 acertos] ${Array.from({ length: 7 }, (_, h) => f(total * M.probAcertos(h), 1)).join(' ')}`);

if (!process.argv[2]) {
  const saida = { base: dados.length, ultimaData: dados.at(-1).data, concursoAlvo: proximo, jogos, uniformidade: u, backtest: resultados };
  await writeFile(new URL('../dados/projecao.json', import.meta.url), JSON.stringify(saida, null, 2) + '\n');
}
