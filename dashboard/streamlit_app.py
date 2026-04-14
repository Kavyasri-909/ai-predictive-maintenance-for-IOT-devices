import streamlit as st
import requests

st.title("AI Predictive Maintenance System")

temp = st.number_input("Temperature", value=50)
vibration = st.number_input("Vibration", value=2)
current = st.number_input("Current", value=5)

if st.button("Predict Failure"):

    try:
        response = requests.post(
            "http://127.0.0.1:5000/predict",
            json={
                "temperature": temp,
                "vibration": vibration,
                "current": current
            },
            timeout=5
        )

        st.success(response.json()["Prediction"])

    except Exception as e:
        st.error(f"API Error: {e}")