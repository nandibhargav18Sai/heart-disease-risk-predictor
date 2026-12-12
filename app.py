from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI()
model = joblib.load("heart_model.joblib")
COLS = ["age", "sex", "cp", "trtbps", "chol", "fbs", "restecg", "thalachh", "exng", "oldpeak", "slp", "caa", "thall"]


@app.post("/predict")
def predict(patient: dict):
    row = pd.DataFrame([patient])[COLS]
    pred = int(model.predict(row)[0])
    prob = float(model.predict_proba(row)[0][1])
    return {"prediction": pred, "risk_probability": round(prob, 4)}

@app.get("/health")
def health():
    return {"status": "ok"}
