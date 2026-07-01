import streamlit as st
import os

from utils.certificate_ocr import extract_certificate_text
from utils.gemini_api import ask_gemini

UPLOAD_FOLDER = "certificates"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def show_certificate_verification():

    st.title("🏅 Certificate Verification")

    uploaded = st.file_uploader(
        "Upload Certificate",
        type=["png", "jpg", "jpeg", "pdf"]
    )

    if uploaded:

        path = os.path.join(
            UPLOAD_FOLDER,
            uploaded.name
        )

        with open(path, "wb") as f:
            f.write(uploaded.getbuffer())

        st.success("Certificate Uploaded Successfully")

        if uploaded.type.startswith("image"):

            text = extract_certificate_text(path)

            st.subheader("Extracted Text")

            st.text_area(
                "",
                text,
                height=250
            )

            if st.button("Verify Certificate"):

                prompt = f"""
You are a certificate verification expert.

Extract

1. Certificate Name

2. Organization

3. Issue Date

4. Skills

5. Is it likely genuine?

Certificate Text

{text}
"""

                result = ask_gemini(prompt)

                st.subheader("AI Verification")

                st.write(result)

        else:

            st.warning(
                "PDF OCR support will be added in the next version."
            )