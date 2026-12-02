from transformers import VisionEncoderDecoderModel, ViTImageProcessor, AutoTokenizer
import torch

_model = None
_processor = None
_tokenizer = None
_device = None

def load_model():
    global _model, _processor, _tokenizer, _device

    if _model is not None:
        return _model, _processor, _tokenizer, _device

    print("Loading model (one-time)...")

    _device = "cuda" if torch.cuda.is_available() else "cpu"
    model_name = "nlpconnect/vit-gpt2-image-captioning"

    _model = VisionEncoderDecoderModel.from_pretrained(model_name)
    _processor = ViTImageProcessor.from_pretrained(model_name)
    _tokenizer = AutoTokenizer.from_pretrained(model_name)

    _model.to(_device)

    print("Model loaded on:", _device)
    return _model, _processor, _tokenizer, _device