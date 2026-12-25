---
title: Image Text Extractor
emoji: 🖼️
sdk: gradio
sdk_version: 6.34.0
app_file: app.py
pinned: false
---

# Image Text Extractor

Upload an image and get the text in it. Text extraction uses EasyOCR, an open-source OCR library. It finds text regions with a CNN detector (CRAFT) and reads them with a CNN + LSTM recognizer (CRNN).

## Run locally
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py        # http://localhost:7860
```
The first run downloads EasyOCR's models (about 100 MB) from GitHub.

## Deploy
GitHub Pages only hosts static files, so it cannot run a Python model. Keep the code on GitHub and host the app elsewhere:

**Hugging Face Spaces (free)**
1. Create a Space at huggingface.co/new-space, SDK = Gradio.
2. Push this repo to GitHub.
3. In the GitHub repo, add secret `HF_TOKEN` (a write token) and variable `HF_SPACE` (`username/space-name`). `.github/workflows/ci.yml` then deploys on every push to `main`.

**Docker (Render, Fly.io, Cloud Run, etc.)**
```bash
docker build -t ocr-app . && docker run -p 7860:7860 ocr-app
```
