import os
import json
from PIL import Image

import numpy as np
import streamlit as st


WORKING_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(
    WORKING_DIR, "trained_model", "plant_disease_prediction_model.h5"
)

with open(os.path.join(WORKING_DIR, "class_indices.json"), encoding="utf-8") as file:
    class_indices = json.load(file)


@st.cache_resource
def load_model():
    if not os.path.isfile(MODEL_PATH):
        raise FileNotFoundError(MODEL_PATH)

    import tensorflow as tf

    return tf.keras.models.load_model(MODEL_PATH)


def load_and_preprocess_image(image, target_size):
    img = image.resize(target_size)
    img_array = np.array(img, dtype="float32")
    img_array = np.expand_dims(img_array, axis=0)
    img_array /= 255.0
    return img_array


def predict_image_class(model, image, class_indices):
    input_shape = model.input_shape
    input_height, input_width = input_shape[1:3]
    if input_height is None or input_width is None:
        raise ValueError("The model must have fixed input image dimensions.")

    preprocessed_img = load_and_preprocess_image(
        image, target_size=(input_width, input_height)
    )
    predictions = model.predict(preprocessed_img)
    if predictions.shape[-1] != len(class_indices):
        raise ValueError("The model output does not match the available class labels.")
    predicted_class_index = np.argmax(predictions, axis=1)[0]
    predicted_class_name = class_indices[str(predicted_class_index)]
    return predicted_class_name


st.title("🌿 Plant Disease Classifier")

uploaded_image = st.file_uploader("Upload an image...", type=["jpg", "jpeg", "png"])

if uploaded_image is not None:
    image = Image.open(uploaded_image).convert("RGB")
    col1, col2 = st.columns(2)

    with col1:
        st.image(image.resize((150, 150)))

    with col2:
        if st.button("Classify"):
            try:
                model = load_model()
            except FileNotFoundError:
                st.error(
                    "The trained model is missing. Download it from the link in "
                    "README.md and save it as "
                    "`app/trained_model/plant_disease_prediction_model.h5`."
                )
            except ModuleNotFoundError as error:
                if error.name != "tensorflow":
                    raise
                st.error(
                    "TensorFlow is not installed. Install the dependencies with "
                    "`python -m pip install -r app/requirements.txt`."
                )
            else:
                prediction = predict_image_class(model, image, class_indices)
                st.success(f"Prediction: {prediction}")
