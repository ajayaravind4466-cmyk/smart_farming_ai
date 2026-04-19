from flask import Flask, request
import pickle
import cv2
import numpy as np
import os
from waitress import serve

app = Flask(__name__)

MODEL_PATH = "models/plant_model.pkl"

# Load model safely
model = None
if os.path.exists(MODEL_PATH):
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
    print("Model loaded successfully")
else:
    print("Model file not found. Run train_model.py first.")


def predict_disease(image_path):

    if model is None:
        return "Model not loaded"

    img = cv2.imread(image_path)

    if img is None:
        return "Invalid image"

    img = cv2.resize(img, (64,64))

    feature = img.flatten().reshape(1,-1)

    prediction = model.predict(feature)

    return prediction[0]


@app.route("/", methods=["GET","POST"])
def home():

    result = "Upload a leaf image"

    if request.method == "POST":

        if "leaf" not in request.files:
            result = "No file uploaded"

        else:
            file = request.files["leaf"]

            if file.filename == "":
                result = "Please choose an image"

            else:
                path = "temp.jpg"

                try:
                    file.save(path)
                    result = predict_disease(path)

                finally:
                    if os.path.exists(path):
                        os.remove(path)

    return f"""
    <html>
    <head>
        <title>Smart Farming AI</title>
    </head>

    <body style="font-family:Arial;text-align:center;margin-top:50px">

    <h1>🌾 Smart Farming AI System</h1>

    <h2>Disease Detection Result</h2>
    <h3>{result}</h3>

    <form method="POST" enctype="multipart/form-data">
        <input type="file" name="leaf" required>
        <br><br>
        <input type="submit" value="Predict Disease">
    </form>

    </body>
    </html>
    """


if __name__ == "__main__":
    serve(app, host="0.0.0.0", port=5000)