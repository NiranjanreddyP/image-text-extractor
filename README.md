# Image Text Extractor

Upload an image and get the text in it. Works on photos (signs, number plates, product labels), screenshots and documents.

## Web app (GitHub Pages)
**Live site:** https://niranjanreddyp.github.io/image-text-extractor/

`index.html` is a static page. OCR runs in the user's browser, and images are never uploaded.

How it works:
1. **Text detection:** the PaddleOCR PP-OCRv5 mobile detector, a CNN (DBNet), finds where text is in the image.
2. **Text recognition:** the PP-OCRv5 mobile recognizer, a CNN-based CTC model, reads each detected region.
3. Results with confidence below 0.5 are dropped. The rest are grouped into lines, top to bottom and left to right, and boxes are drawn on the preview.

Supported text: English, Chinese, Japanese.

Everything is served from this repo, so the site doesn't depend on outside servers:
| Path | What it is |
|---|---|
| `models/*.tar` | PP-OCRv5 ONNX models (Apache-2.0), from PaddleOCR's official model store |
| `vendor/paddleocr.bundle.mjs` | [`@paddleocr/paddleocr-js`](https://www.npmjs.com/package/@paddleocr/paddleocr-js) 0.4.2 with OpenCV.js and ONNX Runtime Web, bundled with esbuild |
| `vendor/ort/` | ONNX Runtime Web 1.31.1 WebAssembly files |

To rebuild the bundle:
```bash
npm install @paddleocr/paddleocr-js esbuild
echo 'export { PaddleOCR } from "@paddleocr/paddleocr-js";' > entry.mjs
npx esbuild entry.mjs --bundle --format=esm --minify --platform=browser \
  --external:fs --external:path --external:crypto --outfile=vendor/paddleocr.bundle.mjs
cp node_modules/onnxruntime-web/dist/ort-wasm-simd-threaded.jsep.{wasm,mjs} vendor/ort/
```

## Python version (optional, runs on your own machine)
`app.py` is a Gradio app that uses EasyOCR (CNN text detector + CNN/LSTM recognizer). GitHub Pages can't run Python, so this version is for local use or a Docker host.
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py        # http://localhost:7860
```
Docker: `docker build -t ocr-app . && docker run -p 7860:7860 ocr-app`
