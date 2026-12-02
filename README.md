
# Image Caption Generator – Full Project (Streamlit + Backend)

This is a **fully working image caption generator project** with a clean separation of:
- **Frontend**: Streamlit app (`app.py`)
- **Backend**: Model loading and caption generation (`backend/` package)

The app uses a pre-trained **ViT-GPT2 image captioning model** from Hugging Face and lets you:
- Upload an image
- See a preview
- Generate a natural-language caption


## 1. Project Structure

```text
image_caption_full_project/
├── app.py                 # Streamlit frontend
├── backend/
│   ├── __init__.py
│   ├── model_loader.py    # Loads the pre-trained model
│   └── caption_generator.py  # Uses the model to generate captions
├── requirements.txt
└── README.md
```

---

## 2. How to run this in VS Code

### Step 1: Extract the ZIP

1. Download the ZIP file.
2. Extract it to a folder, for example:
   - Windows: `C:/Users/YourName/image_caption_full_project`
   - Linux/macOS: `/home/yourname/image_caption_full_project`

### Step 2: Open the project in VS Code

1. Open **VS Code**.
2. Go to **File → Open Folder...**
3. Select the extracted `image_caption_full_project` folder.

### Step 3: Create and activate a virtual environment

Open a terminal in VS Code (**Terminal → New Terminal**) and run:

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS / Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

You should see `(venv)` at the beginning of the terminal line after activation.

### Step 4: Install dependencies

With the virtual environment **activated**, run:

```bash
pip install -r requirements.txt
```

> 💡 The first time you run the app, it will download the pre-trained model
> `nlpconnect/vit-gpt2-image-captioning` from Hugging Face. This requires an internet connection once.

### Step 5: Run the app

In the same terminal (with `(venv)` active), run:

```bash
streamlit run app.py
```

Streamlit will show a local URL in the terminal, typically:

```text
Local URL: http://localhost:8501
```

Press **Ctrl + Click** on that link or copy it into your browser.

---

## 3. How the app works (functionally)

1. **Frontend (`app.py`)**
   - Uses Streamlit to create a simple web interface.
   - Lets the user upload an image.
   - Shows a preview of the uploaded image.
   - Calls `backend.caption_generator.generate_caption(image)` when the button is clicked.

2. **Backend (`backend/`)**
   - `model_loader.py`:
     - Downloads and loads the pre-trained ViT-GPT2 image captioning model.
     - Keeps the model in memory so it does **not reload** on every request.
   - `caption_generator.py`:
     - Accepts a PIL `Image` object.
     - Preprocesses it, runs it through the model, and returns the generated caption as a string.

---

## 4. Viva / Documentation Points

- Uses **transfer learning** via a pre-trained Transformer-based vision-language model.
- Reads input image, preprocesses to tensors, and uses **beam search decoding** to generate text.
- Simple **client-server style separation**: UI (Streamlit) + backend logic (Python package).
- Can be extended easily:
  - Save captions to a database.
  - Add history of uploads.
  - Add multiple caption samples (varying beams/temperature).

---

You can now use this as a **complete mini-project**: just run it and show upload → preview → caption generation end-to-end.
