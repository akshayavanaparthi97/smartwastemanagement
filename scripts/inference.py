
import tensorflow as tf
from PIL import Image
import numpy as np
import os

# --- Load model ---
base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
model_path = os.path.join(base_dir, "model", "trained_model.h5")
model = tf.keras.models.load_model(model_path)

# --- Class names (match training folders) ---
class_names = [
    'cardboard',
    'food_organics',
    'glass',
    'metal',
    'misc_trash',
    'paper',
    'plastic',
    'textile_trash',
    'vegetation'
]

def predict_image(img_path):
    img = Image.open(img_path).convert("RGB").resize((128, 128))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)
    predicted_index = np.argmax(prediction)
    predicted_label = class_names[predicted_index]
    confidence = float(prediction[0][predicted_index])

    return predicted_label, confidence
