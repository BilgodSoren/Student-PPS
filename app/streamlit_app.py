import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from src.train_model import train_model


import pandas as pd

from src.predict import predict_student
from src.chatbot import explain_prediction

st.set_page_config(page_title="AI Student Dashboard", layout="wide")

# 🎨 PREMIUM UI
st.markdown("""
<style>
.main {
    background-color: #0E1117;
    color: white;
}
.stButton>button {
    background-color: #4CAF50;
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# SIDEBAR
st.sidebar.title("🚀 AI Dashboard")
section = st.sidebar.radio("", ["Upload & Train", "Dashboard", "Prediction + AI"])

#  UPLOAD 
if section == "Upload & Train":

    st.title("📂 Upload Kaggle Dataset")

    file = st.file_uploader("Upload CSV", type=["csv"])

    if file:
        df = pd.read_csv(file)
        st.success("Dataset Loaded ✅")
        st.dataframe(df.head())

        if st.button("Train Model"):
            r2 = train_model(df)
            st.success(f"Model Trained! R² Score: {r2}")

# DASHBOARD
elif section == "Dashboard":

    st.title("📊 Data Dashboard")

    file = st.file_uploader("Upload CSV for Dashboard", type=["csv"])

    if file:
        df = pd.read_csv(file)

        col1, col2 = st.columns(2)

        col1.metric("Total Students", len(df))
        col2.metric("Avg Math Score", round(df["math_score"].mean(), 2))

        st.subheader("📈 Score Distribution")
        st.bar_chart(df["math_score"])

        st.subheader("📊 Subject Comparison")
        st.line_chart(df[["reading_score", "writing_score", "math_score"]])

        st.subheader("📋 Data Preview")
        st.dataframe(df)

elif section == "Prediction + AI":

    st.title("🔮 Predict + AI Explanation")

    reading = st.slider("Reading Score", 0, 100, 50)
    writing = st.slider("Writing Score", 0, 100, 50)

    input_data = {
        "reading_score": reading,
        "writing_score": writing
    }

    if st.button("Predict"):

        try:
            prediction = predict_student(input_data)

            st.success(f"🎯 Predicted Math Score: {prediction}")

            explanation = explain_prediction(input_data, prediction)

            st.subheader("🤖 AI Explanation")
            st.info(explanation)

        except:
            st.error("⚠️ Train the model first!")