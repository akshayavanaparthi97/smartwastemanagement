import streamlit as st
from scripts.inference import predict_image
import os
import uuid
from PIL import Image

# --- Restrict access ---
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.error("⛔ Access Denied. Please log in from the main page.")
    st.stop()

st.title("🖼️ Upload and Predict Waste Type")

uploaded_file = st.file_uploader("Upload an image of waste", type=["jpg", "jpeg", "png"])

if uploaded_file:
    st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)

    # Save uploaded image temporarily
    temp_dir = "temp_uploads"
    os.makedirs(temp_dir, exist_ok=True)
    temp_path = os.path.join(temp_dir, f"{uuid.uuid4()}.jpg")
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Predict
    label, confidence = predict_image(temp_path)
    st.success(f"🧠 Predicted: **{label}**")
    st.info(f"Confidence: {confidence:.2%}")
