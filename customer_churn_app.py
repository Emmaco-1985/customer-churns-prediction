import streamlit as st
import pandas as pd
import joblib
import os

# Load trained model
model_path = os.path.join(
    os.path.dirname(__file__),
    "random_forest_churn_model.pkl"
)

model = joblib.load(model_path)

#page configuration
st.set_page_config(page_title="Customer Churn Prediction",
                   page_icon="📊", layout="centered"
                   )

#Load trained model
model = joblib.load("random_forest_churn_model.pk1"):

#Application title
st.title("📊 Customer Churn Prediction")
st.write("predict whether a customer is likely to leave your service.")
st.divider()

#Customer information
st.subheader("Enter Customer Details")
tenure = st.number_input("Tenure (Months)",
                         min_value=0,
                         max_value=100,
                         value=12)
                         
monthly_charges= st.number_input("monthly_charges", min_value=0.0, max_value=1000.0, value=70.0)
total_charges = st.number_input("Total_Charges", min_value=0.0, value=840.0)
contract=st.selectbox("Contract_Type", ["Month-to-month", "one year", "two year"])
internet_service = st.selectbox("Internet Service", ["DLS", "Fiber optics", "No"])
payment_method = st.selectbox("Payment Method",
                              ["Electronic check", 
                               "Mailed check",
                               "Bank transfer( automatic)",
                               "Credit card (automatic)"])
#PREDICTION BUTTON
if st.button("Predict Churn"):
    customer = pd.DataFrame([{"tenure": tenure, 
                              "MonthlyCharges": monthly_charges,
                              "TotalCharges": total_charges,
                              "Contract":contract,
                              "InternetService": internet_service,
                              "paymentmethod": payment_method
                              }]) 
    customer['gender'] = 0
    customer['phoneService'] = 0
    customer['onlineBackup'] = 0
    customer['StreamingMovies'] = 0
    customer['DeviceProtection'] = 0
    customer['PapperlessBilling'] = 0
    customer['PaymentMethod'] = 0
    customer['Partner'] = 0
    customer['StreamingTV'] = 0
    customer['SenoirCitizen'] = 0
    Prediction = model.predict(customer)
    if Prediction[0]==1:
        st.error("⚠️ This customer is likely to churn.")
    else:
        st.success("☑️ This customer is likely to stay.")
