from PIL import Image
import torch
from .model_loader import load_model

def generate_caption(image: Image.Image):
    try:
        model, processor, tokenizer, device = load_model()

        # Make image RGB
        if image.mode != "RGB":
            image = image.convert("RGB")

        # Preprocess image
        inputs = processor(images=[image], return_tensors="pt")
        pixel_values = inputs.pixel_values.to(device)

        model.eval()
        with torch.no_grad():
            output_ids = model.generate(
                pixel_values,
                max_length=15,     # faster
                num_beams=2,       # faster
                early_stopping=True
            )

        caption = tokenizer.decode(output_ids[0], skip_special_tokens=True)
        return caption if caption else "No caption generated."

    except Exception as e:
        print("Error:", e)
        return "Could not generate caption. (Fallback response)"