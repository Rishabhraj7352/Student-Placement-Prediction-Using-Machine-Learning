import streamlit as st
import joblib
import pandas as pd

model = joblib.load("placement_model.pkl")
columns = joblib.load("placement_columns.pkl")

st.set_page_config(page_title="Student Placement Prediction", page_icon="🎓", layout="centered")

st.title("🎓 Student Placement Prediction System")
st.write("Enter student details below to predict placement.")

st.divider()

student_data = {}

for col in columns:
    student_data[col] = st.number_input(
        f"Enter {col}",
        value=0.0
    )

if st.button("Predict Placement"):
    student = pd.DataFrame([student_data], columns=columns)
    prediction = model.predict(student)[0]

    if prediction == 1:
        st.success("🎉 Student is likely to get placed!")
    else:
        st.warning("Student is likely not to get placed!")