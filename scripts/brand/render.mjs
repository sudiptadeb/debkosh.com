// Renders the PNG sizes of each exported icon: node scripts/brand/render.mjs <out dir>
import { readFile, writeFile, readdir } from 'node:fs/promises';
import { Resvg } from '@resvg/resvg-js';

const out = process.argv[2];
if (!out) throw new Error('usage: render.mjs <out dir from export.py>');
for (const project of await readdir(out)) {
  const svg = await readFile(`${out}/${project}/icon.svg`, 'utf8');
  for (const size of [512, 180, 64, 32]) {
    const png = new Resvg(svg, { fitTo: { mode: 'width', value: size } }).render().asPng();
    await writeFile(`${out}/${project}/icon-${size}.png`, png);
  }
  console.log(project);
}
