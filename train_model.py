import os
import cv2
import numpy as np
import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

dataset_path = "dataset"

data = []
labels = []

print("Loading dataset...")

# Read dataset
for disease_folder in os.listdir(dataset_path):

    disease_path = os.path.join(dataset_path, disease_folder)

    if not os.path.isdir(disease_path):
        continue

    for subfolder in os.listdir(disease_path):

        sub_path = os.path.join(disease_path, subfolder)

        if not os.path.isdir(sub_path):
            continue

        for img_file in os.listdir(sub_path):

            img_path = os.path.join(sub_path, img_file)

            img = cv2.imread(img_path)

            if img is None:
                print("Skipping:", img_path)
                continue

            img = cv2.resize(img, (64,64))

            feature = img.flatten()

            data.append(feature)
            labels.append(disease_folder)

print("Total images loaded:", len(data))

# Convert to numpy
data = np.array(data)
labels = np.array(labels)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    data, labels, test_size=0.2, random_state=42
)

print("Training model...")

# Train model
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)

print("Accuracy:", accuracy)

# Ensure models directory exists
os.makedirs("models", exist_ok=True)

# Save model
model_path = os.path.join("models", "plant_model.pkl")

with open(model_path, "wb") as f:
    pickle.dump(model, f)

print("Model saved successfully at:", model_path)