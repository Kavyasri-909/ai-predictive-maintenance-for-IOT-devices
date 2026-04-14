# src/train_model.py

import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# -----------------------------
# Load dataset
# -----------------------------
DATA_PATH = "data/raw/iot_sensor_data.csv"

if not os.path.exists(DATA_PATH):
    raise FileNotFoundError("Dataset not found. Run data_sim.py first.")

df = pd.read_csv(DATA_PATH)

# Features & target
X = df[["temperature", "vibration", "current"]]
y = df["failure"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -----------------------------
# Train model
# -----------------------------
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# -----------------------------
# Evaluate
# -----------------------------
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)

print(f"Accuracy: {acc:.2f}")

# -----------------------------
# Save model (IMPORTANT FIX)
# -----------------------------
os.makedirs("models", exist_ok=True)

MODEL_PATH = "models/predictive_model.pkl"
joblib.dump(model, MODEL_PATH)

print(f"Model saved at: {MODEL_PATH}")