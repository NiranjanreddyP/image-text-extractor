# Image Text Extractor

Upload an image and get the text in it.

## Web app (GitHub Pages)
**Live site:** https://niranjanreddyp.github.io/image-text-extractor/

`index.html` is a static page that runs OCR inside the user's browser with [Tesseract.js](https://github.com/naptha/tesseract.js), an open-source OCR engine compiled to WebAssembly. Images are never uploaded to a server. GitHub Pages serves the page from the `main` branch, so every push to `main` updates the site.

Supported languages in the dropdown: English, Hindi, Telugu, Tamil, Kannada, French, German, Spanish. The language model downloads from a CDN the first time it is used.

## Python version (optional, runs on your own machine)
`app.py` is a Gradio app that uses EasyOCR (CNN text detector + CNN/LSTM recognizer). GitHub Pages can't run Python, so this version is for local use or a Docker host.
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py        # http://localhost:7860
```
Docker: `docker build -t ocr-app . && docker run -p 7860:7860 ocr-app`
