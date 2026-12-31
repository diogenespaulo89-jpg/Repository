// Uso: npm run conferir -- 1 2 3 4 5 6   (dezenas sorteadas no concurso-alvo)
import { readFile } from 'node:fs/promises';

const sorteio = process.argv.slice(2).map(Number);
if (sorteio.length !== 6 || new Set(sorteio).size !== 6 || sorteio.some((d) => !Number.isInteger(d) || d < 1 || d > 60)) {
  console.error('Informe as 6 dezenas sorteadas, distintas, de 1 a 60.');
  process.exit(1);
}
const p = JSON.parse(await readFile(new URL('../dados/projecao.json', import.meta.url), 'utf8'));
console.log(`Concurso ${p.concursoAlvo}`);
for (const [metodo, jogos] of Object.entries(p.conjuntos)) {
  let total = 0;
  console.log(`\n${metodo}`);
  for (const { dezenas } of jogos) {
    const certas = dezenas.filter((d) => sorteio.includes(d));
    total += certas.length;
    console.log(`  ${dezenas.join(' ')} -> ${certas.length} acerto(s) ${certas.join(' ')}`);
  }
  console.log(`  Total: ${total} (esperado ao acaso: 3)`);
}
