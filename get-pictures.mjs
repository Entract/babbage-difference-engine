// Fetches the twelve pictures of Babbage's drawings that the pages show. They are the Science Museum's, so they aren't kept here.
// node get-pictures.mjs        needs Node 18 or later; writes site/img/ and site/vr/
import { writeFile } from 'node:fs/promises';
const from = 'https://guyentract.com/babbage/';
await Promise.all(['img/a163.jpg', 'img/a170-cams.webp', 'img/a171-adder.webp', 'img/a171-gaps.webp', 'img/a171-racks.webp', ...['a159', 'a163', 'a171', 'a172', 'a176', 'a178', 'gaps'].map(n => `vr/hang-${n}.webp`)].map(async name => {
  const r = await fetch(`${from}${name}?${Date.now()}`); if (!r.ok) throw new Error(`${r.status} for ${from + name}`);
  await writeFile(new URL('site/' + name, import.meta.url), Buffer.from(await r.arrayBuffer())); console.log('site/' + name);
}));
console.log('Images © The Board of Trustees of the Science Museum, CC BY-NC-SA 4.0. The drawings are cleaned, and most of those for the walls have darker, slightly thicker lines. On the a171 pictures in site/img and on hang-gaps, shapes or outlines are added.');
