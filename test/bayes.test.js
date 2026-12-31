import test from 'node:test';
import assert from 'node:assert/strict';
import { criarRng } from '../src/mega.js';
import { Previsor, jogosOtimizados } from '../src/bayes.js';

/** Sorteios com P(jogo) ∝ produto dos pesos (rejeição de dezenas repetidas). */
const sortear = (n, pesos, semente) => {
  const rng = criarRng(semente);
  const max = Math.max(...pesos);
  return Array.from({ length: n }, () => {
    for (;;) {
      const s = new Set();
      for (let i = 0; i < 6; i++) {
        let d;
        do d = Math.floor(rng() * 60);
        while (rng() * max > pesos[d]);
        s.add(d + 1);
      }
      if (s.size === 6) return [...s];
    }
  });
};
const JUSTO = new Array(60).fill(1);
const VICIADO = JUSTO.map((_, i) => (i < 30 ? 1.2 : 0.8));

test('a previsão é uma distribuição de probabilidade válida', () => {
  const p = Previsor.de(sortear(1500, VICIADO, 1));
  const pi = p.probabilidades();
  assert.ok(Math.abs(pi.reduce((a, b) => a + b) - 6) < 1e-9);
  // Sobre jogos uniformes, a razão média é 1 e, com a dezena d, vale 10·π_d.
  const jogos = sortear(60000, JUSTO, 2);
  let soma = 0;
  const com = new Array(60).fill(0);
  for (const j of jogos) {
    const r = p.razao(j);
    soma += r;
    for (const d of j) com[d - 1] += r;
  }
  assert.ok(Math.abs(soma / jogos.length - 1) < 0.01);
  com.forEach((c, i) => assert.ok(Math.abs(c / jogos.length - pi[i]) < 0.008));
});

test('avalia antes de aprender: no 1º sorteio ninguém tem vantagem', () => {
  const p = Previsor.de([[1, 2, 3, 4, 5, 6]]);
  p.logRazao.forEach((l) => assert.ok(Math.abs(l) < 1e-9));
  assert.ok(p.probabilidades()[0] > 0.1); // e só depois aprende
});

test('sorteio justo não gera evidência; vício real é detectado e explorado', () => {
  const justo = Previsor.de(sortear(3000, JUSTO, 3));
  assert.ok(justo.logEvidencia() < 2);
  const p = Previsor.de(sortear(3000, VICIADO, 4));
  assert.ok(p.logEvidencia() > 20);
  assert.ok(p.pesos()[0] < 1e-6);
  const dezenas = jogosOtimizados(p, 1)[0].dezenas;
  assert.ok(dezenas.filter((d) => d <= 30).length >= 5);
});

test('jogos otimizados: disjuntos, no máximo uma dezena até 12, determinísticos', () => {
  for (let s = 0; s < 20; s++) {
    const p = Previsor.de(sortear(200, JUSTO, 100 + s));
    const jogos = jogosOtimizados(p);
    assert.equal(new Set(jogos.flatMap((j) => j.dezenas)).size, 30);
    for (const { dezenas } of jogos) {
      assert.equal(dezenas.length, 6);
      assert.ok(dezenas.filter((d) => d <= 12).length <= 1);
    }
    assert.deepEqual(jogos, jogosOtimizados(p));
  }
  assert.throws(() => jogosOtimizados(new Previsor(), 6), RangeError);
});
