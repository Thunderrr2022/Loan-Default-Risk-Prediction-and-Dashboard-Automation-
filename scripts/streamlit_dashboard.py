import streamlit as st
import pandas as pd
# from joblib import load

st.title("Loan Default Risk Prediction Dashboard")

st.write("Upload customer data to predict default risk.")

uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
    st.write("Data Preview:", data.head())
    # model = load('models/best_model.joblib')
    # predictions = model.predict(data)
    # st.write("Predictions:", predictions)
else:
    st.info("Awaiting CSV file upload.") 