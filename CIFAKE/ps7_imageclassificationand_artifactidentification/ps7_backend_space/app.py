import os
import threading

import gradio as gr
import numpy as np
from PIL import Image

MODEL_FILENAME = os.getenv("MODEL_FILENAME", "final_inception_model.h5")
MODEL_PATH = os.getenv("MODEL_PATH", MODEL_FILENAME)

tf = None
model = None
model_error = None
model_lock = threading.Lock()


def get_tf():
    global tf
    if tf is None:
        os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"
        import tensorflow as tf_module

        tf = tf_module
    return tf


def resolve_local_model_path(path: str) -> str:
    if os.path.exists(path):
        return path

    for filename in os.listdir("."):
        if filename.endswith(".h5"):
            return filename

    raise FileNotFoundError(
        "Model file not found in Space files. Upload final_inception_model.h5 "
        "or set MODEL_PATH to an existing local file."
    )


def get_model():
    global model, model_error
    if model is not None:
        return model

    with model_lock:
        if model is not None:
            return model

        try:
            resolved_model_path = resolve_local_model_path(MODEL_PATH)
            tf_local = get_tf()
            model = tf_local.keras.models.load_model(resolved_model_path, compile=False)
            model_error = None
            return model
        except Exception as exc:
            model_error = str(exc)
            raise


def preprocess_image(image: Image.Image, target_size=(299, 299)):
    tf_local = get_tf()

    if image.mode != "RGB":
        image = image.convert("RGB")

    image = image.resize(target_size)
    img_array = np.array(image, dtype=np.float32)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = tf_local.keras.applications.inception_v3.preprocess_input(img_array)
    return img_array


def predict(image: Image.Image):
    if image is None:
        return "No image provided", None, {"success": False, "error": "No image provided"}

    try:
        loaded_model = get_model()
        processed = preprocess_image(image)
        prediction = loaded_model.predict(processed, verbose=0)

        if len(prediction.shape) == 2 and prediction.shape[1] == 1:
            score = float(prediction[0][0])
            confidence = max(score, 1 - score)
            label = "Real Image" if score > 0.5 else "AI Generated"
            details = {
                "success": True,
                "raw_score": score,
                "confidence": round(confidence * 100, 2),
            }
            return label, details["confidence"], details

        return "Prediction complete", None, {"success": True, "prediction": prediction.tolist()}

    except Exception as exc:
        return "Model unavailable", None, {"success": False, "error": str(exc), "model_error": model_error}


with gr.Blocks(title="PS7 Backend - AI Image Detection") as demo:
    gr.Markdown("# PS7 AI Image Detection")
    gr.Markdown(
        "Upload an image to predict whether it is real or AI-generated. "
        "This Space loads model files directly from this repository."
    )

    with gr.Row():
        image_input = gr.Image(type="pil", label="Image")
        with gr.Column():
            run_button = gr.Button("Analyze", variant="primary")
            prediction_output = gr.Textbox(label="Prediction")
            confidence_output = gr.Number(label="Confidence (%)")
            details_output = gr.JSON(label="Details")

    run_button.click(
        predict,
        inputs=[image_input],
        outputs=[prediction_output, confidence_output, details_output],
    )


if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
