from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np
import pandas as pd
import os

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Define paths
MODEL_PATH = os.path.join("model", "parkinsons_model.pkl")
SCALER_PATH = os.path.join("model", "scaler.pkl")
FEATURE_MEANS_PATH = os.path.join("model", "feature_means.pkl")

print("Loading the trained model, scaler, and feature means...")

# Load model
try:
    model = joblib.load(MODEL_PATH)
    print("Model loaded successfully.")
except FileNotFoundError:
    print(f"Error: The model file was not found at {MODEL_PATH}")
    model = None

# Load scaler
try:
    scaler = joblib.load(SCALER_PATH)
    print("Scaler loaded successfully.")
except FileNotFoundError:
    print(f"Error: The scaler file was not found at {SCALER_PATH}")
    scaler = None

# Load feature means
try:
    feature_means = joblib.load(FEATURE_MEANS_PATH)
    print("Feature means loaded successfully.")
except FileNotFoundError:
    print(f"Error: Feature means file not found at {FEATURE_MEANS_PATH}")
    feature_means = None

# Prediction endpoint
@app.route('/predict', methods=['POST'])
def predict():
    if not model or not scaler or not feature_means:
        return jsonify({"error": "Model, scaler, or feature means not loaded"}), 500

    try:
        # Get JSON data
        data = request.get_json(force=True)

        if 'features' not in data or not isinstance(data['features'], list):
            return jsonify({"error": "Invalid input format. Expected a JSON with a 'features' list."}), 400

        # Map frontend values to actual feature names (only 3 are sent now)
        provided_keys = ["MDVP:Fo(Hz)", "MDVP:Fhi(Hz)", "D2"]
        provided_values = data['features']

        # Start with mean values
        input_data = feature_means.copy()

        # Overwrite with provided values
        for k, v in zip(provided_keys, provided_values):
            input_data[k] = v

        # Create DataFrame in correct order
        columns = list(feature_means.keys())
        features_df = pd.DataFrame([input_data], columns=columns)

        # Scale features
        features_scaled = scaler.transform(features_df)

        # Predict
        prediction = model.predict(features_scaled)
        result = int(prediction[0])

        status = "Parkinson's Detected" if result == 1 else "Healthy"

        return jsonify({
            "prediction": result,
            "status": status,
            "message": "Prediction successful"
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Run the app
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
