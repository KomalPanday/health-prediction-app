import streamlit as st
import pandas as pd
import joblib
import sqlite3

from validation import *
from database import *

from ai_helper import generate_health_remark

# Create table if not exists
create_table()

# Load ML model
model = joblib.load("model.pkl")

st.set_page_config(
    page_title="Health Prediction Application",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Health Prediction Application")

# Sidebar Menu
menu = st.sidebar.selectbox(
    "Menu",
    [
        "Create Patient",
        "View Patients",
        "Update Patient",
        "Delete Patient"
    ]
)

# =========================
# CREATE PATIENT
# =========================

if menu == "Create Patient":

    st.subheader("Create Patient Record")

    name = st.text_input("Full Name")

    dob = st.date_input("Date of Birth")

    email = st.text_input("Email")

    glucose = st.number_input(
        "Glucose",
        min_value=50.0,
        max_value=300.0,
        value=100.0
    )

    haemoglobin = st.number_input(
        "Haemoglobin",
        min_value=5.0,
        max_value=20.0,
        value=13.5
    )

    cholesterol = st.number_input(
        "Cholesterol",
        min_value=100.0,
        max_value=400.0,
        value=180.0
    )

    if st.button("Predict & Save"):

        # Validation

        if not validate_name(name):
            st.error("Name must be at least 3 characters")

        elif not validate_email(email):
            st.error("Invalid Email Address")

        elif not validate_dob(dob):
            st.error("DOB cannot be a future date")

        else:

            # ML Prediction

            prediction = model.predict([[
                1,              # Pregnancies
                glucose,
                70,             # BloodPressure
                20,             # SkinThickness
                80,             # Insulin
                25,             # BMI
                0.5,            # DiabetesPedigreeFunction
                30              # Age
            ]])

            if prediction[0] == 1:
                ml_prediction = "High Diabetes Risk"
            else:
                ml_prediction = "Low Diabetes Risk"
            
            # Call Gemini API

            ai_remark = generate_health_remark(
               glucose,haemoglobin,cholesterol,ml_prediction
            )
            
            remarks = f"""
            Prediction:
            {ml_prediction}

            AI Analysis:
            {ai_remark}
            """ 
            
            # Additional Health Rules

            if haemoglobin < 12:
                remarks += " | Possible Anemia"

            if cholesterol > 240:
                remarks += " | High Cholesterol Risk"

            # Save to Database

            add_patient(
                name,
                str(dob),
                email,
                glucose,
                haemoglobin,
                cholesterol,
                remarks
            )

            st.success("Patient Saved Successfully")

            st.info(f"Prediction: {remarks}")

# =========================
# VIEW PATIENTS
# =========================

elif menu == "View Patients":

    st.subheader("Patient Records")

    data = get_patients()

    if data:

        df = pd.DataFrame(
            data,
            columns=[
                "ID",
                "Name",
                "DOB",
                "Email",
                "Glucose",
                "Haemoglobin",
                "Cholesterol",
                "Remarks"
            ]
        )

        st.dataframe(df)

    else:
        st.warning("No records found")

# =========================
# UPDATE PATIENT
# =========================

elif menu == "Update Patient":

    st.subheader("Update Patient")

    patient_id = st.number_input(
        "Patient ID",
        min_value=1,
        step=1
    )

    new_name = st.text_input("New Name")

    new_email = st.text_input("New Email")

    if st.button("Update"):

        update_patient(
            patient_id,
            new_name,
            new_email
        )

        st.success("Patient Updated Successfully")

# =========================
# DELETE PATIENT
# =========================

elif menu == "Delete Patient":

    st.subheader("Delete Patient")

    patient_id = st.number_input(
        "Patient ID",
        min_value=1,
        step=1
    )

    if st.button("Delete"):

        delete_patient(patient_id)

        st.success("Patient Deleted Successfully")
        
        st.info(f" {ml_prediction}")
        st.write("### AI Health Analysis")
        st.write(ai_remark)