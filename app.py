import streamlit as st
from PIL import Image

from backend.caption_generator import generate_caption

# IMPORTANT: use page_title, not title
st.set_page_config(page_title="Image Caption Generator", page_icon="🖼")

st.title("🖼 Image Caption Generator")
st.write(
    "Upload an image, preview it, and generate "
    "an automatic caption using a pre-trained vision-language model."
)

uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Preview of uploaded image", use_column_width=True)

    if st.button("Generate Caption"):
        with st.spinner("Generating caption..."):
            caption = generate_caption(image)
        st.success("Generated Caption:")
        st.write(f"{caption}")
else:
    st.info("👆 Upload an image above to get started.")