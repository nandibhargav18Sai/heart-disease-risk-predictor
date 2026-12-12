# Heart Disease Risk Prediction System

An end-to-end Machine Learning project that predicts the likelihood of heart disease using clinical health parameters. The system uses a trained classification model, a FastAPI backend for REST API-based predictions, and a Streamlit interface for user interaction.

## Project Overview

The project consists of three main components:

- **Machine Learning Model:** Data preprocessing, model training, evaluation, feature importance analysis, and model serialization.
- **FastAPI Backend:** Provides REST API endpoints for health checks and heart disease predictions, with interactive Swagger documentation.
- **Streamlit Frontend:** Provides a user-friendly interface for entering clinical parameters and viewing prediction results.

## Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn, Pandas |
| Backend | FastAPI, Uvicorn |
| Frontend | Streamlit |
| Model Serialization | Joblib |
| Development | Jupyter Notebook |
| Version Control | Git, GitHub |

## Repository Structure

```text
Heart-Disease-Risk-Prediction-System/
│
├── Heart_disease_notebook.ipynb   # Model development and evaluation
├── heart.csv                      # Heart disease dataset
├── heart_model.joblib             # Trained ML model
├── app.py                         # FastAPI backend
├── streamlit_app.py               # Streamlit frontend
├── .gitignore                     # Git ignored files
└── README.md                      # Project documentation
```

## Dataset Features

The model uses 13 clinical input features.

### 1. Basic Information and Vitals

| Feature | Description |
|---|---|
| `age` | Age in years |
| `sex` | Biological sex (0 = Female, 1 = Male) |
| `trtbps` | Resting blood pressure (mm Hg) |
| `chol` | Serum cholesterol (mg/dl) |
| `fbs` | Fasting blood sugar above 120 mg/dl |
| `thalachh` | Maximum heart rate achieved |
| `oldpeak` | Exercise-induced ST depression |

### 2. Chest Pain, ECG and Exercise Test

| Feature | Description |
|---|---|
| `cp` | Chest pain type (0–3) |
| `restecg` | Resting ECG results (0–2) |
| `exng` | Exercise-induced angina (0 = No, 1 = Yes) |
| `slp` | Slope of peak exercise ST segment (0–2) |
| `caa` | Number of major vessels colored by fluoroscopy |
| `thall` | Thalassemia test result (0–3) |

*Note: Categorical feature encodings follow the dataset's conventions.*

## Installation and Setup

### 1. Navigate to the Project Directory

```bash
cd "<your-project-folder>"
```

### 2. Install Dependencies

```bash
python -m pip install fastapi uvicorn joblib pandas scikit-learn streamlit
```

### 3. Run the Streamlit Application

```bash
python -m streamlit run streamlit_app.py
```

Open the following URL in your browser:

`http://localhost:8501`

Enter the required clinical parameters and click **Predict** to view the result.

### 4. Run the FastAPI Backend

Open another terminal in the project directory:

```bash
python -m uvicorn app:app --reload
```

The API will be available at:

- **API Base URL:** `http://127.0.0.1:8000`
- **Swagger Documentation:** `http://127.0.0.1:8000/docs`
- **Health Check:** `GET /health`
- **Prediction:** `POST /predict`

### Sample Prediction Request

```json
{
  "age": 54,
  "sex": 1,
  "cp": 0,
  "trtbps": 130,
  "chol": 240,
  "fbs": 0,
  "restecg": 1,
  "thalachh": 150,
  "exng": 0,
  "oldpeak": 1.2,
  "slp": 1,
  "caa": 0,
  "thall": 2
}
```

## GitHub Setup

### Push the Project to GitHub

```bash
cd "<your-project-folder>"

git init
git branch -M main

git remote add origin https://github.com/nandibhargav18Sai/Heart-Disease-Risk-Prediction-System.git

git add .
git commit -m "Initial commit: Heart Disease Risk Prediction System"

git push -u origin main
```

### Push Future Updates

```bash
git status
git add .
git commit -m "Update project"
git push origin main
```

## Disclaimer

This project is developed for educational and demonstration purposes only. Its predictions are based on the dataset and trained machine learning model and must not be considered medical advice, a clinical diagnosis, or a substitute for professional healthcare assessment.

## Author

**Bhargav Shanmukha Sai**

[GitHub](https://github.com/nandibhargav18Sai)
