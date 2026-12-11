// Reads [{fen, elo}] on stdin and prints the most probable move of the Maia-3 model shipped
// with PostPartita (postpartita/maia/maia3_5m.onnx), computed with maia3-js + onnxruntime-node.
import { Maia3 } from "maia3-js";
import { readFileSync } from "node:fs";
const [, , modelPath] = process.argv;
const items = JSON.parse(readFileSync(0, "utf8"));
const maia = new Maia3({ variant: "5m", modelPath });
await maia.load();
const out = [];
for (const it of items) {
  const p = await maia.predict({ fen: it.fen, selfElo: it.elo, oppoElo: it.elo });
  out.push({ best: p.bestMove, top: p.candidates.slice(0, 3).map(c => [c.uci, +c.probability.toFixed(4)]) });
}
process.stdout.write(JSON.stringify(out));
