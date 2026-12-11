Maia-3 in PostPartita
=====================

These files let PostPartita play like a human of a chosen rating (600-2600), entirely
inside the app page (PC and phone), with no extra program and no internet connection.

  maia3_5m.onnx                 Maia-3 5M model (CSSLab, University of Toronto), ONNX export
                                shipped in the npm package maia3-js 0.2.0
  maia3.bundle.mjs              maia3-js 0.2.0 (MIT) + chess.js 1.4.0 (BSD-2-Clause)
                                + onnxruntime-web 1.31.1 "wasm" build (MIT, Microsoft),
                                bundled with esbuild 0.25.12 by tools/build_maia.sh
  ort-wasm-simd-threaded.wasm   ONNX Runtime WebAssembly engine (onnxruntime-web 1.31.1, MIT)
  ort-wasm-simd-threaded.mjs    its loader

SHA-256
  f7bd01b3e41dceb5e93eb9f4c61e9c4db8b35411effd1d8c984b006cd74bb804  maia3_5m.onnx
  9a2378d60061e1c79c7c2133d8f05f953c48797b2e6636a901dc17c79687667a  maia3.bundle.mjs
  4b884c203b0fa48d057be3332c65513ff85aa3c5bddd6946acc0fab7ecda001d  ort-wasm-simd-threaded.wasm
  30ed0b5cd1182ede931fea448afb567d4dc705ec957af09f108a2be5f770dac3  ort-wasm-simd-threaded.mjs

Checks done before including them (December 2026)
  - The model contains only standard ONNX operators (MatMul, Softmax, LayerNormalization...),
    no custom operators or functions, no external data: it cannot run code.
  - The model's SHA-256 matches the one declared by maia3-js.
  - maia3-js code read in full where it loads or downloads files: no telemetry, no eval,
    network only to download larger models (not used here: the model is loaded locally).
  - npm audit of all 37 dependencies: 0 known vulnerabilities. Install scripts not run.
  - The GitHub workflow "Verifica Maia-3" compares this model with the official PyTorch
    checkpoint UofTCSSLab/Maia3-5M and scans every file with ClamAV.

Licenses: Maia-3 (https://github.com/CSSLab/maia3) is released by its authors as free and
open source software (code under AGPL-3.0); maia3-js and onnxruntime-web are MIT; chess.js is
BSD-2-Clause. PostPartita itself is GPL-3.0-or-later.
