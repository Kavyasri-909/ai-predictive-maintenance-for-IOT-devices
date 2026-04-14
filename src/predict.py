import joblib
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models/predictive_model.pkl")

model = joblib.load(MODEL_PATH)

def predict(temp, vib, curr):
    data = np.array([[temp, vib, curr]])
    pred = model.predict(data)[0]
    return "FAILURE RISK" if pred == 1 else "NORMAL"

print(predict(85, 6, 15))
print(predict(60, 2, 9))