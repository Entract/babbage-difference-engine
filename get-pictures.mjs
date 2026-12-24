// Fetches the five pictures of Babbage's drawings that the pages show. They are the Science Museum's, so they aren't kept here.
// node get-pictures.mjs        needs Node 18 or later; writes site/img/
import { writeFile } from 'node:fs/promises';
const from = 'https://guyentract.com/babbage/img/';
await Promise.all(['a163.jpg', 'a170-cams.webp', 'a171-adder.webp', 'a171-gaps.webp', 'a171-racks.webp'].map(async name => {
  const r = await fetch(from + name); if (!r.ok) throw new Error(`${r.status} for ${from + name}`);
  await writeFile(new URL('site/img/' + name, import.meta.url), Buffer.from(await r.arrayBuffer())); console.log('site/img/' + name);
}));
console.log('Images © The Board of Trustees of the Science Museum, CC BY-NC-SA 4.0. On the a171 pictures, the outlines are added.');
