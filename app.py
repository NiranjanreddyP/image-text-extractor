"""Upload an image -> extract its text with EasyOCR (CNN-based text detection + recognition)."""
import os

import gradio as gr
import numpy as np
import torch

_reader = None


def get_reader():
    """Load EasyOCR once. First run downloads its models from GitHub."""
    global _reader
    if _reader is None:
        import easyocr
        _reader = easyocr.Reader(["en"], gpu=torch.cuda.is_available())
    return _reader


def extract_text(image):
    if image is None:
        return "Please upload an image."
    results = get_reader().readtext(np.array(image.convert("RGB")))
    lines = [text for _, text, conf in results if conf > 0.2]
    return "\n".join(lines) or "(no text found)"


demo = gr.Interface(
    fn=extract_text,
    inputs=gr.Image(type="pil", label="Upload an image"),
    outputs=gr.Textbox(label="Extracted text", lines=10),
    title="Image Text Extractor",
    description="Upload an image to extract the text in it.",
    flagging_mode="never",
)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))
