import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Heart Disease Risk Predictor", page_icon="❤️", layout="centered")

st.title("❤️ Heart Disease Risk Predictor")
st.write("Enter values using the everyday name, dataset code, and typical range shown on each field. *(Demo ML tool — not medical advice.)*")

model = joblib.load("heart_model.joblib")
COLS = ["age", "sex", "cp", "trtbps", "chol", "fbs", "restecg", "thalachh", "exng", "oldpeak", "slp", "caa", "thall"]

st.subheader("1. Basic & Vitals")
col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age (age) [25 to 80 years]", min_value=1, max_value=120, value=54, step=1)
    trtbps = st.number_input("Resting Blood Pressure (trtbps) [90 to 200 mm Hg]", min_value=50, max_value=250, value=130, step=1)
    chol = st.number_input("Cholesterol (chol) [120 to 570 mg/dl]", min_value=80, max_value=650, value=240, step=1)
    fbs = st.number_input("Fasting Blood Sugar > 120 mg/dl (fbs) [0 to 1: 0=No, 1=Yes]", min_value=0, max_value=1, value=0, step=1)

with col2:
    sex = st.number_input("Sex (sex) [0 to 1: 0=Female, 1=Male]", min_value=0, max_value=1, value=1, step=1)
    thalachh = st.number_input("Max Heart Rate (thalachh) [70 to 210 bpm]", min_value=40, max_value=240, value=150, step=1)
    oldpeak = st.number_input("ST Depression (oldpeak) [0.0 to 6.5, common 0.1 to 1.0]", min_value=0.0, max_value=10.0, value=1.2, step=0.1)

st.subheader("2. Chest Pain, ECG & Exercise Test")
col3, col4 = st.columns(2)

with col3:
    cp = st.number_input("Chest Pain Type (cp) [0 to 3]", min_value=0, max_value=3, value=0, step=1)
    restecg = st.number_input("Resting ECG (restecg) [0 to 2]", min_value=0, max_value=2, value=1, step=1)
    exng = st.number_input("Exercise Chest Pain (exng) [0 to 1: 0=No, 1=Yes]", min_value=0, max_value=1, value=0, step=1)

with col4:
    slp = st.number_input("ST Slope (slp) [0 to 2]", min_value=0, max_value=2, value=1, step=1)
    caa = st.number_input("Major Vessels Colored (caa) [0 to 4]", min_value=0, max_value=4, value=0, step=1)
    thall = st.number_input("Thalassemia Test (thall) [0 to 3]", min_value=0, max_value=3, value=2, step=1)

st.divider()

if st.button("Predict", type="primary", use_container_width=True):
    values = {
        "age": age,
        "sex": sex,
        "cp": cp,
        "trtbps": trtbps,
        "chol": chol,
        "fbs": fbs,
        "restecg": restecg,
        "thalachh": thalachh,
        "exng": exng,
        "oldpeak": oldpeak,
        "slp": slp,
        "caa": caa,
        "thall": thall,
    }
    row = pd.DataFrame([values])[COLS]
    pred = int(model.predict(row)[0])
    prob = float(model.predict_proba(row)[0][1])

    m1, m2, m3 = st.columns(3)
    m1.metric("Prediction", f"{pred}")
    m2.metric("Risk Status", "Higher Risk" if pred == 1 else "Lower Risk")
    m3.metric("Risk Probability", f"{prob:.4f}")

    st.success(f"Prediction: {pred} | Risk Probability: {prob:.4f}")
