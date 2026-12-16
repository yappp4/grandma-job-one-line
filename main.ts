// SPDX-License-Identifier: MIT
// Explain Your Job to Grandma in One Line — make.fun entry.
// One sentence, at most 25 words, written to /output/entry.txt.
import { mkdirSync, writeFileSync, chmodSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const SENTENCE =
  "Grandma, I'm a UX designer: I move one blue button 12 pixels so 2 million strangers stop calling their grandchildren for help.";

const words = SENTENCE.trim().split(/\s+/).length;
if (words > 25) {
  throw new Error(`sentence has ${words} words, cap is 25`);
}
if (SENTENCE.length > 200) {
  throw new Error(`sentence has ${SENTENCE.length} characters, cap is 200`);
}

// Resolve paths from this file's location, never from process.cwd():
// the grader runs with cwd / and the repository at /bot.
const here = dirname(fileURLToPath(import.meta.url));
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(outputDir, { recursive: true });
const outFile = join(outputDir, "entry.txt");
writeFileSync(outFile, SENTENCE + "\n", "utf8");
chmodSync(outFile, 0o644);

console.log(`wrote ${words}-word sentence from ${here} to ${outFile}`);
