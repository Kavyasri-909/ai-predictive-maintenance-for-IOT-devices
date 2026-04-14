from flask import Flask, request, jsonify
import joblib
import numpy as np
import os

app = Flask(__name__)

# FIXED MODEL PATH (critical)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "predictive_model.pkl")

print("Loading model from:", MODEL_PATH)

try:
    model = joblib.load(MODEL_PATH)
    print("Model loaded successfully")
except Exception as e:
    print("MODEL LOAD FAILED:", e)
    model = None


@app.route("/predict", methods=["POST"])
def predict():
    if model is None:
        return jsonify({"error": "Model not loaded"}), 500

    try:
        data = request.get_json()

        features = np.array([[
            data["temperature"],
            data["vibration"],
            data["current"]
        ]])

        pred = model.predict(features)[0]

        return jsonify({
            "Prediction": "Machine Failure Predicted" if pred == 1 else "Machine Running Normally"
        })

    except Exception as e:
        return jsonify({"error": str(e)})


if __name__ == "__main__":
    print("Starting Flask API...")
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )