AI-Powered Predictive Maintenance for IoT Devices
🚀 Overview

This project is an end-to-end machine learning system that predicts potential equipment failure using IoT sensor data such as temperature, vibration, and current.

It combines:

Machine Learning model (Random Forest)
Flask API for serving predictions
Streamlit dashboard for real-time interaction
Synthetic IoT data simulation for testing

The goal is to demonstrate how AI can be used in industrial predictive maintenance systems to reduce downtime and prevent failures.

⚙️ Problem Statement

Industrial machines often fail without early warning, causing:

Unexpected downtime
High maintenance costs
Production loss

This system predicts machine failure before it happens using sensor data.

🧠 Machine Learning Approach
Model Used:
Random Forest Classifier
Input Features:
Temperature
Vibration
Current
Output:
0 → Normal Operation
1 → Machine Failure Predicted
📁 Project Structure
AI predictive maintenance for iot devices/
│
├── api/
│   └── app.py                  # Flask API for prediction
│
├── dashboard/
│   └── streamlit_app.py       # Streamlit web interface
│
├── data/
│   ├── raw/                   # Raw/generated datasets
│
├── models/
│   └── predictive_model.pkl   # Trained ML model
│
├── src/
│   ├── data_sim.py            # Synthetic IoT data generator
│   ├── train_model.py         # Model training script
│
├── notebooks/                 # Jupyter notebooks (EDA/training)
│
├── requirements.txt
└── README.md
🔄 System Workflow
Generate synthetic IoT sensor data
Train ML model using historical data
Save trained model (.pkl)
Flask API loads model and serves predictions
Streamlit dashboard sends sensor data to API
API returns prediction in real-time
▶️ How to Run the Project
1️⃣ Install Dependencies
pip install -r requirements.txt
2️⃣ Generate Dataset
python src/data_sim.py
3️⃣ Train Model
python src/train_model.py
4️⃣ Start Flask API
python api/app.py

API runs at:

http://127.0.0.1:5000
5️⃣ Run Streamlit Dashboard

Open a new terminal:

streamlit run dashboard/streamlit_app.py

Dashboard runs at:

http://localhost:8501
📡 API Endpoint
POST /predict

Request:

{
  "temperature": 80,
  "vibration": 6,
  "current": 15
}

Response:

{
  "Prediction": "Machine Failure Predicted"
}
🧪 Example Use Case
IoT sensors collect real-time machine data
Data is sent to ML model via API
System predicts:
Normal operation OR
Potential failure
Maintenance team gets early warning
📊 Tech Stack
Python 🐍
Scikit-learn 🤖
Flask 🔥
Streamlit 📊
Pandas & NumPy 📦
⚠️ Known Limitations
Uses synthetic dataset (not real industrial data)
Flask runs on development server (not production-ready)
No authentication/security layer in API
No database integration yet
🚀 Future Improvements
Replace Flask with FastAPI (better performance)
Add real-time IoT streaming (MQTT/Kafka)
Deploy using Docker + cloud (AWS/GCP)
Add model monitoring & retraining pipeline
Store logs in database (PostgreSQL/MongoDB)
👩‍💻 Author

Kavya Sri
AI/ML Enthusiast | IoT + Predictive Systems

⭐ If you like this project

Give it a star ⭐ and connect for collaboration.