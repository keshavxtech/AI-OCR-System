import streamlit as st 
import pytesseract

from PIL import Image
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

st.set_page_config(
    page_title="AI OCR System",
    page_icon="📄"
)

st.title("AI OCR Text Extraction")

uploaded_file=st.file_uploader(
    "Upload an Image",
    type=["png","jpg","jpeg"]
)
if uploaded_file:
    image=Image.open(uploaded_file)

    st.image(
        image,
        caption="Uploaded Image"
    )
    extracted_text=pytesseract.image_to_string(
        image
    )

    st.subheader("Extracted Text")

    st.text_area(
        "",
        extracted_text,
        height=250
    )