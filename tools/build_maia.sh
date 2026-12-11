#!/usr/bin/env bash
# Rebuilds postpartita/maia/ from npm, without running any install script.
#   bash tools/build_maia.sh        (needs node + npm)
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
work="$(mktemp -d)"
cd "$work"
npm init -y >/dev/null
npm install --ignore-scripts --no-fund maia3-js@0.2.0 onnxruntime-web@1.31.1 esbuild@0.25.12
npm audit --omit=dev || true
echo 'export { Maia3 } from "maia3-js/web";' > entry.mjs
npx esbuild entry.mjs --bundle --format=esm --platform=browser --target=es2020 --minify \
  --legal-comments=eof --alias:onnxruntime-web=onnxruntime-web/wasm \
  --outfile="$here/postpartita/maia/maia3.bundle.mjs"
cp node_modules/maia3-js/models/maia3_5m.onnx "$here/postpartita/maia/"
cp node_modules/onnxruntime-web/dist/ort-wasm-simd-threaded.wasm \
   node_modules/onnxruntime-web/dist/ort-wasm-simd-threaded.mjs "$here/postpartita/maia/"
cd "$here/postpartita/maia" && sha256sum maia3_5m.onnx maia3.bundle.mjs ort-wasm-simd-threaded.*
