import test from 'node:test';
import assert from 'node:assert/strict';
import * as M from '../src/mega.js';

const uniforme = (n, semente = 7) => {
  const rng = M.criarRng(semente);
  return Array.from({ length: n }, () => {
    const s = new Set();
    while (s.size < 6) s.add(1 + Math.floor(rng() * 60));
    return [...s];
  });
};

test('probabilidades exatas', () => {
  assert.equal(M.comb(60, 6), 50063860);
  assert.equal(Math.round(1 / M.probAcertos(4)), 2332);
  assert.equal(Math.round(1 / M.probAcertos(5)), 154518);
  const soma = [0, 1, 2, 3, 4, 5, 6].reduce((a, h) => a + M.probAcertos(h), 0);
  assert.ok(Math.abs(soma - 1) < 1e-12);
});

test('Estado: frequência, janela, atraso e pares', () => {
  const e = M.Estado.de([[1, 2, 3, 4, 5, 6], [1, 7, 8, 9, 10, 11], [12, 13, 14, 15, 16, 17]], 2);
  assert.equal(e.freq[1], 2);
  assert.equal(e.recente[1], 1);
  assert.equal(e.pares[1 * 61 + 2], 1);
  assert.equal(M.pontuarDezenas(e)[0].atraso, 1);
});

test('5 jogos válidos, disjuntos e reproduzíveis', () => {
  const e = M.Estado.de(uniforme(1000));
  for (let semente = 0; semente < 50; semente++) {
    const jogos = M.gerarJogos(e, { semente });
    assert.equal(new Set(jogos.flatMap((j) => j.dezenas)).size, 30);
    assert.ok(jogos.every((j) => M.formaValida(j.dezenas)));
    assert.deepEqual(jogos, M.gerarJogos(e, { semente }));
  }
});

test('backtest não vê o futuro', () => {
  const s = uniforme(520);
  const vistos = [];
  M.backtest(s, (e, t) => (vistos.push([e.n, t]), []));
  assert.equal(vistos.length, 20);
  assert.ok(vistos.every(([n, t]) => n === t));
});

test('dados uniformes: sem vantagem; dados viciados: vício é detectado', () => {
  const bom = uniforme(2500);
  assert.ok(M.testeUniformidade(M.Estado.de(bom)).p > 0.001);
  assert.ok(Math.abs(M.backtest(bom, M.ESTRATEGIAS.metodo).z) < 4);
  const ruim = bom.map((s, i) => (i % 3 ? s : [1, ...s.filter((d) => d !== 1)].slice(0, 6)));
  assert.ok(M.testeUniformidade(M.Estado.de(ruim)).p < 1e-6);
  assert.ok(M.backtest(ruim, M.ESTRATEGIAS.quentes).z > 4);
});

test('valor-p e validação', () => {
  assert.ok(Math.abs(M.pBilateral(1.96) - 0.05) < 1e-3);
  assert.throws(() => M.validarHistorico([{ concurso: 2, dezenas: [1, 2, 3, 4, 5, 6] }]));
  assert.throws(() => M.validarHistorico([{ concurso: 1, dezenas: [1, 1, 3, 4, 5, 6] }]));
});
