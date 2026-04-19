import cv2
import numpy as np
import pickle

with open("models/plant_model.pkl", "rb") as f:
    model = pickle.load(f)

def predict_disease(image_path):

    img = cv2.imread(image_path)

    img = cv2.resize(img,(64,64))

    feature = img.flatten().reshape(1,-1)

    prediction = model.predict(feature)

    return prediction[0]