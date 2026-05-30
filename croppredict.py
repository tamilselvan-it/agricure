import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np
import json
import sys
import os
from remedy import remedy_mapping  # <-- import remedies

# === Check for argument ===
if len(sys.argv) != 2:
    print("❌ Usage: python croppredict.py <path_to_image>")
    sys.exit(1)

img_path = sys.argv[1]

if not os.path.exists(img_path):
    print(f"❌ Image file not found: {img_path}")
    sys.exit(1)

# === Load model and class mapping ===
model = tf.keras.models.load_model("crop_disease_model.h5")

with open("class_mapping.json", "r") as f:
    class_names = json.load(f)

# === Preprocess image ===
img = image.load_img(img_path, target_size=(224, 224))
img_array = image.img_to_array(img) / 255.0
img_array = np.expand_dims(img_array, axis=0)

# === Predict ===
predictions = model.predict(img_array)
predicted_class = np.argmax(predictions[0])
class_label = class_names[str(predicted_class)]

# === Output ===
print("🧠 Predicted Disease:", class_label)

remedy = remedy_mapping.get(class_label, "No remedy found for this class.")
print("💊 Suggested Remedy:", remedy)
