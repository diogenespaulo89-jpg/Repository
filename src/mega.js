// Motor de projeção da Mega-Sena. Sem dependências; roda no navegador e no Node.
// Histórico: array em ordem cronológica de sorteios, cada um com 6 dezenas (1..60).
export const N = 60;
export const K = 6;
const P = K / N;

// Definidos a priori. NÃO ajustar olhando o backtest: isso seria sobreajuste.
export const PARAMETROS = {
  pesoFrequencia: 0.4,
  pesoRecente: 0.3,
  pesoAtraso: 0.3,
  pesoPares: 0.1,
  janela: 50,
  beta: 0.25,
  candidatos: 300,
};

export function comb(n, k) {
  if (k < 0 || k > n) return 0;
  let r = 1;
  for (let i = 1; i <= k; i++) r = (r * (n - k + i)) / i;
  return Math.round(r);
}

/** Probabilidade exata de uma aposta de 6 dezenas acertar h. */
export const probAcertos = (h) => (comb(K, h) * comb(N - K, K - h)) / comb(N, K);

/** Gerador pseudoaleatório com semente (mulberry32): resultados reproduzíveis. */
export function criarRng(semente) {
  let a = semente >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/** Contagens acumuladas, atualizáveis sorteio a sorteio. */
export class Estado {
  constructor(janela = PARAMETROS.janela) {
    this.janela = janela;
    this.n = 0;
    this.freq = new Array(N + 1).fill(0);
    this.recente = new Array(N + 1).fill(0);
    this.ultimo = new Array(N + 1).fill(0);
    this.pares = new Uint32Array((N + 1) * (N + 1));
    this.fila = [];
  }
  adicionar(dezenas) {
    this.n++;
    for (const d of dezenas) {
      this.freq[d]++;
      this.recente[d]++;
      this.ultimo[d] = this.n;
      for (const e of dezenas) if (e !== d) this.pares[d * (N + 1) + e]++;
    }
    this.fila.push(dezenas);
    if (this.fila.length > this.janela) for (const d of this.fila.shift()) this.recente[d]--;
  }
  static de(sorteios, janela) {
    const e = new Estado(janela);
    for (const s of sorteios) e.adicionar(s);
    return e;
  }
}

const limitar = (x) => Math.max(-3, Math.min(3, x));
const zBinomial = (obs, n, p) => (n ? (obs - n * p) / Math.sqrt(n * p * (1 - p)) : 0);

/** Índice de cada dezena: média ponderada de três desvios padronizados. */
export function pontuarDezenas(e, par = PARAMETROS) {
  const r = [];
  for (let d = 1; d <= N; d++) {
    const atraso = e.n - e.ultimo[d];
    const zF = limitar(zBinomial(e.freq[d], e.n, P));
    const zR = limitar(zBinomial(e.recente[d], e.fila.length, P));
    // Atraso ~ geométrica: média (1-p)/p = 9, desvio sqrt(1-p)/p = 9,49.
    const zA = limitar((atraso - (1 - P) / P) / (Math.sqrt(1 - P) / P));
    const indice = par.pesoFrequencia * zF + par.pesoRecente * zR + par.pesoAtraso * zA;
    r.push({ dezena: d, frequencia: e.freq[d], recente: e.recente[d], atraso, zF, zR, zA, indice });
  }
  return r;
}

export const soma = (j) => j.reduce((a, b) => a + b, 0);

/** Filtros de forma. Todos os jogos têm a mesma chance; ver docs/METODOLOGIA.md. */
export function formaValida(jogo) {
  const j = [...jogo].sort((a, b) => a - b);
  const s = soma(j);
  if (s < 131 || s > 235) return false; // 183 ± 1,28 desvio (40,6)
  const pares = j.filter((d) => d % 2 === 0).length;
  if (pares < 2 || pares > 4) return false;
  let consecutivos = 0;
  for (let i = 1; i < K; i++) if (j[i] === j[i - 1] + 1) consecutivos++;
  if (consecutivos > 1) return false;
  const faixas = new Array(6).fill(0);
  for (const d of j) faixas[Math.floor((d - 1) / 10)]++;
  if (Math.max(...faixas) > 2) return false;
  return j.filter((d) => d <= 31).length <= 4; // evita jogos "de aniversário"
}

function zPares(e, jogo) {
  const p = (K * (K - 1)) / (N * (N - 1));
  let t = 0;
  for (let i = 0; i < K; i++)
    for (let k = i + 1; k < K; k++) t += zBinomial(e.pares[jogo[i] * (N + 1) + jogo[k]], e.n, p);
  return t / 15;
}

function sortear(disponiveis, pesos, rng) {
  const restam = [...disponiveis];
  const jogo = [];
  let total = restam.reduce((a, d) => a + pesos[d], 0);
  while (jogo.length < K) {
    let x = rng() * total;
    let i = 0;
    while (i < restam.length - 1 && (x -= pesos[restam[i]]) >= 0) i++;
    const [d] = restam.splice(i, 1);
    total -= pesos[d];
    jogo.push(d);
  }
  return jogo.sort((a, b) => a - b);
}

/** Gera até 5 jogos SEM dezenas repetidas entre si (cobertura máxima). */
export function gerarJogos(e, { quantidade = 5, semente = 1, par = PARAMETROS } = {}) {
  if (!Number.isInteger(quantidade) || quantidade < 1 || quantidade > 5)
    throw new RangeError('quantidade deve ser um inteiro de 1 a 5');
  const rng = criarRng(semente);
  const indice = [0, ...pontuarDezenas(e, par).map((x) => x.indice)];
  const pesos = indice.map((s) => Math.exp(par.beta * s));
  for (let tentativa = 0; tentativa < 100; tentativa++) {
    let livres = Array.from({ length: N }, (_, i) => i + 1);
    const jogos = [];
    while (jogos.length < quantidade) {
      let melhor = null;
      for (let c = 0; c < par.candidatos; c++) {
        const dezenas = sortear(livres, pesos, rng);
        if (!formaValida(dezenas)) continue;
        const indiceJogo =
          dezenas.reduce((a, d) => a + indice[d], 0) / K + par.pesoPares * zPares(e, dezenas);
        if (!melhor || indiceJogo > melhor.indice) melhor = { dezenas, indice: indiceJogo };
      }
      if (!melhor) break;
      jogos.push(melhor);
      livres = livres.filter((d) => !melhor.dezenas.includes(d));
    }
    if (jogos.length === quantidade) return jogos;
  }
  throw new Error('não foi possível satisfazer os filtros');
}

// --- estratégias comparadas: cada uma devolve 5 jogos disjuntos -------------
const fatiar = (ordem) => Array.from({ length: 5 }, (_, i) => ordem.slice(i * K, i * K + K));
const porCampo = (campo, sinal) => (e) =>
  fatiar(
    pontuarDezenas(e)
      .sort((a, b) => sinal * (b[campo] - a[campo]) || a.dezena - b.dezena)
      .map((x) => x.dezena),
  );
export const ESTRATEGIAS = {
  metodo: (e, semente) => gerarJogos(e, { semente }).map((j) => j.dezenas),
  quentes: porCampo('frequencia', 1),
  frias: porCampo('frequencia', -1),
  atrasadas: porCampo('atraso', 1),
  aleatoria: (e, semente) => {
    const rng = criarRng(semente ^ 0x5bd1e995);
    const v = Array.from({ length: N }, (_, i) => i + 1);
    for (let i = N - 1; i > 0; i--) {
      const k = Math.floor(rng() * (i + 1));
      [v[i], v[k]] = [v[k], v[i]];
    }
    return fatiar(v);
  },
};

/** P(|Z| >= z), aproximação de Abramowitz-Stegun 7.1.26. */
export function pBilateral(z) {
  const x = Math.abs(z) / Math.SQRT2;
  const t = 1 / (1 + 0.3275911 * x);
  const q =
    t * (0.254829592 + t * (-0.284496736 + t * (1.421413741 + t * (-1.453152027 + t * 1.061405429))));
  return Math.min(1, q * Math.exp(-x * x));
}

/** Backtest walk-forward: o sorteio t só é previsto com os sorteios 1..t-1. */
export function backtest(sorteios, estrategia, inicio = 500) {
  const e = new Estado();
  const distribuicao = new Array(7).fill(0);
  let acertos = 0;
  let concursos = 0;
  let variancia = 0;
  sorteios.forEach((s, t) => {
    if (t >= inicio) {
      concursos++;
      const vezes = new Array(N + 1).fill(0); // em quantos jogos cada dezena aparece
      for (const jogo of estrategia(e, t)) {
        for (const d of jogo) vezes[d]++;
        const h = jogo.filter((d) => s.includes(d)).length;
        distribuicao[h]++;
        acertos += h;
      }
      // Variância dos acertos num sorteio sem reposição; vale com ou sem dezenas repetidas.
      const dispersao = vezes.reduce((a, v) => a + v * v, 0) - soma(vezes) ** 2 / N;
      variancia += ((P * (1 - P) * N) / (N - 1)) * dispersao;
    }
    e.adicionar(s);
  });
  const z = variancia ? (acertos - 3 * concursos) / Math.sqrt(variancia) : 0;
  return { concursos, jogos: concursos * 5, mediaPorJogo: acertos / (concursos * 5), z, p: pBilateral(z), distribuicao };
}

/** Uniformidade: qui-quadrado corrigido (sorteio sem reposição), 59 g.l. */
export function testeUniformidade(e) {
  const esp = e.n * P;
  let q = 0;
  for (let d = 1; d <= N; d++) q += (e.freq[d] - esp) ** 2 / esp;
  q *= (N - 1) / (N - K);
  const gl = N - 1; // valor-p por Wilson-Hilferty
  const z = (Math.cbrt(q / gl) - (1 - 2 / (9 * gl))) / Math.sqrt(2 / (9 * gl));
  const p = z >= 0 ? pBilateral(z) / 2 : 1 - pBilateral(z) / 2;
  return { quiQuadrado: q, gl, p };
}

export function validarHistorico(concursos) {
  concursos.forEach((c, i) => {
    if (c.concurso !== i + 1) throw new Error(`concurso ${i + 1} ausente ou fora de ordem`);
    const d = c.dezenas;
    if (d.length !== K || new Set(d).size !== K || d.some((x) => !Number.isInteger(x) || x < 1 || x > N))
      throw new Error(`dezenas inválidas no concurso ${c.concurso}`);
  });
  return concursos;
}
