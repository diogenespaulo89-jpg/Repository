// Atualiza dados/megasena.json com os concursos que faltam.
// 1º: API da Caixa (oficial; recusa alguns servidores em nuvem com HTTP 403).
// 2º: dataset aberto do ValorFinal (CC BY 4.0, https://valorfinal.com.br/dados/loteria-megasena).
import { readFile, writeFile } from 'node:fs/promises';
import { validarHistorico } from '../src/mega.js';

const API = 'https://servicebus2.caixa.gov.br/portaldeloterias/api/megasena';
const ESPELHO = 'https://valorfinal.com.br/data/megasena-historico.json';
const ARQ = new URL('../dados/megasena.json', import.meta.url);

async function buscar(n = '') {
  for (let t = 0; ; t++) {
    try {
      const r = await fetch(n ? `${API}/${n}` : API, { signal: AbortSignal.timeout(20000) });
      if (!r.ok) throw new Error(`HTTP ${r.status}`);
      const j = await r.json();
      return { concurso: j.numero, data: j.dataApuracao.split('/').reverse().join('-'), dezenas: j.listaDezenas.map(Number).sort((a, b) => a - b) };
    } catch (erro) {
      if (t >= 4 || erro.message === 'HTTP 403') throw new Error(`concurso ${n || 'mais recente'}: ${erro.message}`, { cause: erro });
      await new Promise((ok) => setTimeout(ok, 1000 * 2 ** t));
    }
  }
}

const dados = await readFile(ARQ, 'utf8').then(JSON.parse, (e) => {
  if (e.code === 'ENOENT') return [];
  throw e;
});
const salvar = () =>
  writeFile(ARQ, '[\n' + validarHistorico(dados).map((c) => JSON.stringify(c)).join(',\n') + '\n]\n');

async function pelaCaixa() {
  const ultimo = (await buscar()).concurso;
  while (dados.length < ultimo) {
    const de = dados.length + 1;
    const lote = Array.from({ length: Math.min(5, ultimo - dados.length) }, (_, i) => buscar(de + i));
    dados.push(...(await Promise.all(lote)));
    if (dados.length % 100 < 5) await salvar(); // progresso retomável
  }
}

async function peloEspelho() {
  const r = await fetch(ESPELHO, { signal: AbortSignal.timeout(60000) });
  if (!r.ok) throw new Error(`espelho: HTTP ${r.status}`);
  const { concursos } = await r.json();
  const novos = concursos.map(([concurso, data, dezenas]) => ({ concurso, data, dezenas }));
  // O que já temos precisa bater com o espelho; divergência exige revisão humana.
  for (const c of dados) {
    const n = novos[c.concurso - 1];
    if (n && String(n.dezenas) !== String(c.dezenas)) throw new Error(`divergência no concurso ${c.concurso}`);
  }
  dados.push(...novos.slice(dados.length));
}

try {
  await pelaCaixa();
} catch (erro) {
  console.warn(`API da Caixa indisponível (${erro.message}); usando o ValorFinal.`);
  await peloEspelho();
}
await salvar();
console.log(`${dados.length} concursos; último em ${dados.at(-1).data}`);
