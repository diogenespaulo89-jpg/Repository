// Previsão bayesiana: mistura de modelos, cada um pesado pelo acerto preditivo passado.
// Cada modelo dá um peso w_d a cada dezena e P(jogo) = Π w_d / e6(w), onde e6 é o
// polinômio simétrico elementar. Com pesos iguais, volta ao sorteio justo.
import { N, K, comb } from './mega.js';

const P = K / N;
const FISHER = P * (1 - P) * (N / (N - 1)); // informação por sorteio sobre log w_d
const LOG_UNIFORME = Math.log(comb(N, K));

// Grade fixada antes de medir o desempenho. NÃO ajustar olhando o resultado.
const MEIAS_VIDAS = [Infinity, 1000, 300, 100]; // concursos
const DESVIOS = [0.025, 0.05, 0.1]; // tamanho a priori do vício das dezenas
const BETAS_ATRASO = [-0.05, -0.025, 0.025, 0.05];
const BETAS_REPETICAO = [-0.1, -0.05, 0.05, 0.1];
const RIDGES = [100, 1000];

/** Polinômios simétricos elementares e_0..e_K dos pesos. */
function simetricos(w) {
  const e = new Float64Array(K + 1);
  e[0] = 1;
  for (const x of w) for (let k = K; k > 0; k--) e[k] += x * e[k - 1];
  return e;
}

/** Resolve A x = b (A simétrica definida positiva, pequena). */
function resolver(A, b) {
  const m = A.map((l, i) => [...l, b[i]]);
  const n = b.length;
  for (let i = 0; i < n; i++)
    for (let j = i + 1; j < n; j++) {
      const f = m[j][i] / m[i][i];
      for (let k = i; k <= n; k++) m[j][k] -= f * m[i][k];
    }
  const x = new Array(n).fill(0);
  for (let i = n - 1; i >= 0; i--) {
    let s = m[i][n];
    for (let k = i + 1; k < n; k++) s -= m[i][k] * x[k];
    x[i] = s / m[i][i];
  }
  return x;
}

export class Previsor {
  constructor() {
    this.n = 0;
    this.memorias = MEIAS_VIDAS.map((mv) => ({ fator: 0.5 ** (1 / mv), total: 0, f: new Float64Array(N) }));
    this.ultimo = new Array(N).fill(0);
    this.A = Array.from({ length: 4 }, () => new Array(4).fill(0));
    this.b = new Array(4).fill(0);
    this.nomes = ['uniforme'];
    for (const mv of MEIAS_VIDAS) for (const s of DESVIOS) this.nomes.push(`vicio mv=${mv} dp=${s}`);
    for (const b of BETAS_ATRASO) this.nomes.push(`atraso ${b}`);
    for (const b of BETAS_REPETICAO) this.nomes.push(`repeticao ${b}`);
    for (const r of RIDGES) this.nomes.push(`regressao ridge=${r}`);
    const outros = this.nomes.length - 1;
    // Metade da crença inicial no sorteio justo; o resto dividido entre os rivais.
    this.logPeso = this.nomes.map((_, i) => Math.log(i ? 0.5 / outros : 0.5));
    this.logRazao = new Array(this.nomes.length).fill(0); // evidência acumulada vs. uniforme
  }

  /** Quatro características por dezena, centradas: frequência, recência, atraso, repetição. */
  #caracteristicas() {
    const z = (m) => {
      const dp = Math.sqrt(m.total * P * (1 - P)) || 1;
      return Array.from(m.f, (x) => (x - P * m.total) / dp);
    };
    const atraso = this.ultimo.map((u) => Math.min(3, (this.n - u - 9) / 9.49));
    const repetiu = this.ultimo.map((u) => (this.n && u === this.n ? 1 : 0));
    return [z(this.memorias[0]), z(this.memorias[3]), atraso, repetiu].map((v) => {
      const media = v.reduce((a, b) => a + b, 0) / N;
      return v.map((x) => x - media);
    });
  }

  /** Modelos para o próximo concurso: log-pesos por dezena já normalizados. */
  modelos() {
    if (this.cache) return this.cache;
    const X = this.#caracteristicas();
    const thetas = [new Array(N).fill(0)];
    for (const m of this.memorias)
      for (const dp of DESVIOS)
        thetas.push(Array.from(m.f, (x) => (x - P * m.total) / (m.total * FISHER + 1 / dp ** 2)));
    for (const b of BETAS_ATRASO) thetas.push(X[2].map((x) => b * x));
    for (const b of BETAS_REPETICAO) thetas.push(X[3].map((x) => b * x));
    for (const r of RIDGES) {
      const beta = resolver(this.A.map((l, i) => l.map((v, j) => v + (i === j ? r : 0))), this.b);
      thetas.push(X[0].map((_, d) => beta.reduce((a, c, i) => a + c * X[i][d], 0)));
    }
    const lista = thetas.map((theta) => {
      const w = theta.map(Math.exp);
      const e = simetricos(w);
      return { theta, w, e, logC: LOG_UNIFORME - Math.log(e[K]) };
    });
    return (this.cache = { X, lista });
  }

  /** Pesos a posteriori dos modelos (somam 1). */
  pesos() {
    if (this.cachePesos) return this.cachePesos;
    const m = Math.max(...this.logPeso);
    const w = this.logPeso.map((l) => Math.exp(l - m));
    const s = w.reduce((a, b) => a + b, 0);
    return (this.cachePesos = w.map((x) => x / s));
  }

  /** Quantas vezes o jogo é mais provável que num sorteio justo (1 = igual). */
  razao(jogo) {
    const p = this.pesos();
    return this.modelos().lista.reduce(
      (a, m, i) => a + p[i] * Math.exp(m.logC + jogo.reduce((s, d) => s + m.theta[d - 1], 0)),
      0,
    );
  }

  /** Probabilidade de cada dezena sair no próximo concurso (soma 6; justo = 0,1). */
  probabilidades() {
    const p = this.pesos();
    const r = new Array(N).fill(0);
    this.modelos().lista.forEach(({ w, e }, i) => {
      for (let d = 0; d < N; d++) {
        let sem = 1; // e_k dos pesos sem a dezena d
        for (let k = 1; k < K; k++) sem = e[k] - w[d] * sem;
        r[d] += (p[i] * w[d] * sem) / e[K];
      }
    });
    return r;
  }

  /** Avalia os modelos no sorteio observado e só então aprende com ele. */
  adicionar(dezenas) {
    const { X, lista } = this.modelos();
    lista.forEach((m, i) => {
      const l = m.logC + dezenas.reduce((s, d) => s + m.theta[d - 1], 0);
      this.logRazao[i] += l;
      this.logPeso[i] += l;
    });
    for (let i = 0; i < 4; i++) {
      this.b[i] += dezenas.reduce((s, d) => s + X[i][d - 1], 0);
      for (let j = 0; j < 4; j++) {
        let s = 0;
        for (let d = 0; d < N; d++) s += X[i][d] * X[j][d];
        this.A[i][j] += FISHER * s;
      }
    }
    this.n++;
    for (const m of this.memorias) {
      m.total = m.total * m.fator + 1;
      for (let d = 0; d < N; d++) m.f[d] *= m.fator;
      for (const d of dezenas) m.f[d - 1]++;
    }
    for (const d of dezenas) this.ultimo[d - 1] = this.n;
    this.cache = this.cachePesos = null;
  }

  /** log da evidência da mistura inteira contra o sorteio justo. */
  logEvidencia() {
    const m = Math.max(...this.logPeso);
    return m + Math.log(this.logPeso.reduce((a, l) => a + Math.exp(l - m), 0));
  }

  static de(sorteios) {
    const p = new Previsor();
    for (const s of sorteios) p.adicionar(s);
    return p;
  }
}

// Dezenas até 12 são as mais apostadas: limitar a uma por jogo reduz a divisão do
// prêmio, sem custo na chance de acerto (medição em docs/METODOLOGIA.md).
const baixa = (d) => d <= 12;

function validar(quantidade) {
  if (!Number.isInteger(quantidade) || quantidade < 1 || quantidade > 5)
    throw new RangeError('quantidade deve ser um inteiro de 1 a 5');
}

/** Dezenas da mais para a menos provável segundo o modelo. */
const ordenar = (previsor) =>
  previsor
    .probabilidades()
    .map((p, i) => ({ d: i + 1, p }))
    .sort((a, b) => b.p - a.p || a.d - b.d)
    .map((x) => x.d);

/**
 * Jogos sem dezenas repetidas entre si, com as dezenas mais prováveis segundo o modelo.
 * Determinístico: o mesmo histórico gera sempre os mesmos jogos.
 */
export function jogosOtimizados(previsor, quantidade = 5) {
  validar(quantidade);
  const jogos = Array.from({ length: quantidade }, () => []);
  // Juntar as mais prováveis no mesmo jogo maximiza a soma das chances de sena.
  for (const d of ordenar(previsor))
    jogos.find((j) => j.length < K && !(baixa(d) && j.some(baixa)))?.push(d);
  return jogos.map((j) => {
    const dezenas = j.sort((a, b) => a - b);
    return { dezenas, razao: previsor.razao(dezenas) };
  });
}

const combinar = (v, k) =>
  k === 0 ? [[]] : v.flatMap((x, i) => combinar(v.slice(i + 1), k - 1).map((c) => [x, ...c]));

/**
 * As combinações mais prováveis segundo o modelo, mesmo repetindo dezenas entre si.
 * Maximiza a chance estimada de sena, mas reduz a de sair ao menos uma quadra.
 */
export function jogosConcentrados(previsor, quantidade = 5) {
  validar(quantidade);
  const ordem = ordenar(previsor);
  // Fora deste grupo, toda dezena teria ao menos `quantidade` substitutas mais prováveis.
  const altas = ordem.filter((d) => !baixa(d)).slice(0, K + quantidade - 1);
  const baixas = ordem.filter(baixa).slice(0, quantidade);
  const quinas = combinar(altas, K - 1);
  return [...combinar(altas, K), ...baixas.flatMap((b) => quinas.map((q) => [b, ...q]))]
    .map((j) => ({ dezenas: j, razao: previsor.razao(j) }))
    .sort((a, b) => b.razao - a.razao)
    .slice(0, quantidade)
    .map(({ dezenas, razao }) => ({ dezenas: dezenas.sort((a, b) => a - b), razao }));
}
