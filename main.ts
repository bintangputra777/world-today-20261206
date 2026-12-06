// The World Today — 6 December 2026
// Entry for make.fun bounty news-image-20261206:
// "Sum up 6 December's world news in one image".
//
// The image is prebuilt at assets/entry.png by scripts/render.py.
// This program only copies it to /output/entry.png. It never renders
// at judge time and never writes into the repository, so it runs the
// same on a read-only checkout and both runs write identical bytes.

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "assets", "entry.png");
const target = "/output/entry.png";

// Fail loudly rather than submit a broken image: the prebuilt file
// must be a whole 1024x1024 PNG before it is copied anywhere.
const bytes = readFileSync(source);
const pngSignature = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
for (let i = 0; i < pngSignature.length; i++) {
  if (bytes[i] !== pngSignature[i]) throw new Error("entry.png is not a PNG");
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png is ${width}x${height}, expected 1024x1024`);
}
if (bytes.length > 1024 * 1024) throw new Error("entry.png exceeds 1 MiB");

mkdirSync(dirname(target), { recursive: true });
copyFileSync(source, target);
console.log(`wrote ${target}`);
