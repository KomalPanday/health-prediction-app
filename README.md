# Health Prediction App

A Streamlit-based health prediction application that stores patient records in SQLite, predicts diabetes risk using a machine learning model, and generates short health remarks using an AI helper.

## Features

- Patient CRUD Operations (Create, Read, Update, Delete)
- Input Validation
- SQLite Database Storage
- Machine Learning Based Diabetes Prediction
- AI Health Analysis using Gemini API
- Streamlit Web Interface
- Persistent Patient Records

## Technology Stack

- Python
- Streamlit
- Pandas
- Scikit-Learn
- SQLite
- Joblib
- Google Gemini API

## Project Structure

```text
Health Prediction App/
├── app.py
├── ai_helper.py
├── database.py
├── validation.py
├── train_model.py
├── diabetes.csv
├── model.pkl
├── patients.db
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or later
- pip

Install dependencies:

```powershell
pip install -r requirements.txt
```

## Train the Model

If `model.pkl` is missing or you want to retrain the model, run:

```powershell
python train_model.py
```

This reads `diabetes.csv`, trains a Random Forest classifier, and saves the trained model as `model.pkl`.

## Run the App

Start the Streamlit application:

```powershell
streamlit run app.py
```

Then open the local URL shown in the terminal.

## Database

The app uses SQLite and stores patient records in:

```text
patients.db
```

The database table is created automatically when the app starts.

## AI Helper

`ai_helper.py` uses the Gemini API to generate short health analysis text. For better security, keep API keys out of source code and load them from environment variables or a `.env` file.

Example:

```powershell
$env:GEMINI_API_KEY="your_api_key_here"
```

## Important Note

This application is for learning and demonstration purposes only. It should not be used as a replacement for professional medical advice, diagnosis, or treatment.
