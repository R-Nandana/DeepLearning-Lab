import io

import numpy as np
import streamlit as st  # pyright: ignore[reportMissingImports]
from PIL import Image, ImageEnhance, ImageFilter, ImageOps


st.set_page_config(page_title="Digital Image Processing Simulator", layout="wide")
st.title("Digital Image Processing Simulator")

uploaded_file = st.file_uploader("Choose an image", type=["bmp", "jpg", "jpeg", "png", "webp"])

if uploaded_file is None:
    st.info("Upload an image to start processing.")
else:
    source = Image.open(uploaded_file).convert("RGB")

    with st.sidebar:
        operation = st.selectbox(
            "Operation",
            ["Original", "Grayscale", "Invert", "Brightness", "Contrast", "Gaussian Blur", "Threshold"],
        )

        if operation == "Brightness":
            value = st.slider("Brightness", 0.0, 2.0, 1.0, 0.05)
        elif operation == "Contrast":
            value = st.slider("Contrast", 0.0, 2.0, 1.0, 0.05)
        elif operation == "Gaussian Blur":
            value = st.slider("Radius", 0.0, 20.0, 3.0, 0.5)
        elif operation == "Threshold":
            value = st.slider("Threshold", 0, 255, 128)

    if operation == "Original":
        result = source
    elif operation == "Grayscale":
        result = ImageOps.grayscale(source).convert("RGB")
    elif operation == "Invert":
        result = ImageOps.invert(source)
    elif operation == "Brightness":
        result = ImageEnhance.Brightness(source).enhance(value)
    elif operation == "Contrast":
        result = ImageEnhance.Contrast(source).enhance(value)
    elif operation == "Gaussian Blur":
        result = source.filter(ImageFilter.GaussianBlur(value))
    else:
        gray = np.asarray(ImageOps.grayscale(source))
        thresholded = np.where(gray >= value, 255, 0).astype(np.uint8)
        result = Image.fromarray(thresholded).convert("RGB")

    left, right = st.columns(2)
    with left:
        st.subheader("Original")
        st.image(source, use_container_width=True)
    with right:
        st.subheader(operation)
        st.image(result, use_container_width=True)

    buffer = io.BytesIO()
    result.save(buffer, format="PNG")
    st.download_button(
        "Download result",
        data=buffer.getvalue(),
        file_name="processed-image.png",
        mime="image/png",
    )