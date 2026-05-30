from flask import Flask, send_file, jsonify, request
import os
import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np
import json
import pandas as pd
from remedy import remedy_mapping

# Initialize Flask app
app = Flask(__name__)

# ===== PATHS =====
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
MODEL_PATH = os.path.join(BASE_DIR, "crop_disease_model.h5")
CLASS_MAPPING_PATH = os.path.join(BASE_DIR, "class_mapping.json")
EXCEL_PATH = os.path.join(BASE_DIR, "India_Plant_Disease_Diagnostic_Contacts.xlsx")

# ===== SETUP =====
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

print("🧠 Loading model and mappings...")
model = tf.keras.models.load_model(MODEL_PATH)
with open(CLASS_MAPPING_PATH, "r") as f:
    class_names = json.load(f)
print("✅ Model and mappings loaded successfully!")

# ===== LOAD EXCEL =====
try:
    referral_df = pd.read_excel(EXCEL_PATH)
    print("📘 Excel loaded successfully!")
except Exception as e:
    referral_df = None
    print(f"⚠️ Could not load Excel file: {e}")

# ===== ROUTES =====
@app.route('/')
def home():
    return send_file(os.path.join(BASE_DIR, "web.html"))

@app.route('/diagnose')
def diagnose():
    return send_file(os.path.join(BASE_DIR, "disease_diagnostics.html"))

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "Empty filename"}), 400

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    try:
        # Preprocess image
        img = image.load_img(filepath, target_size=(224, 224))
        img_array = image.img_to_array(img) / 255.0
        img_array = np.expand_dims(img_array, axis=0)

        # Predict
        predictions = model.predict(img_array)
        predicted_class = np.argmax(predictions[0])
        disease_name = class_names[str(predicted_class)]

        # Remedy lookup
        remedy_text = remedy_mapping.get(disease_name, "No remedy available for this crop.")

        return jsonify({
            "disease": disease_name,
            "remedy": remedy_text
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if os.path.exists(filepath):
            os.remove(filepath)

# ===== CHATBOT ROUTE =====
@app.route('/chatbot', methods=['POST'])
def chatbot():
    try:
        data = request.get_json()
        user_msg = data.get("message", "").strip().lower()

        # --- Friendly Replies ---
        if any(word in user_msg for word in ["hello", "hi", "hey"]):
            return jsonify({"reply": "👋 Hello there! How can I help your crops today?"})
        if "thank" in user_msg:
            return jsonify({"reply": "😊 You're welcome! Happy farming!"})
        if "how are you" in user_msg:
            return jsonify({"reply": "🌿 I'm great and ready to help you with your crops!"})

        # --- Remedy Lookup ---
        for disease, remedy in remedy_mapping.items():
            if disease.lower().split("___")[-1].replace("_", " ") in user_msg:
                reply = f"🩺 **Remedy for {disease.replace('___', ' ')}:**\n{remedy}"
                return jsonify({"reply": reply})

        if "remedy" in user_msg:
            return jsonify({"reply": "💊 Please mention the crop disease name to get a proper remedy!"})

        # --- Referral Links (from Excel) ---
        if referral_df is not None:
            for state in referral_df.iloc[:, 0].astype(str).tolist():
                if state.lower() in user_msg:
                    link = referral_df.loc[
                        referral_df.iloc[:, 0].astype(str).str.lower() == state.lower()
                    ].iloc[0, -1]
                    return jsonify({"reply": f"📍 Contact your local plant diagnostic center in {state}: \n🔗 {link}"})

        # --- Default fallback ---
        return jsonify({
            "reply": "🤖 I'm still learning! Try asking about a crop disease or state for referrals."
        })

    except Exception as e:
        print("❌ Chatbot error:", e)
        return jsonify({"reply": "⚠️ Sorry, an internal error occurred."}), 500


# ===== RUN SERVER =====
if __name__ == '__main__':
    app.run(debug=True)
