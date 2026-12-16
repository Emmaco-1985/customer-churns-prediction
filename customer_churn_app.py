import streamlit as st
import pandas as pd
import joblib

#page configuration
st.set_page_config(page_title="Customer Churn Prediction",
                    page_icon="bar chart", layout="centered"
                    )
                                                                                                                                    
# Load the trained model
model = joblib.load('customer_churn_model.pkl')

#Application title
st.title("Customer Churn Prediction")
st.write("Predict whether a customer is likely to leave your service.")
st.divider()

#Customer information
st.subheader("Enter Customer Details")
tenure = st.number_input("Tenure (in months)", 
                         min_value=0,
                         max_value=100,
                         value=12)

monthly_charges = st.number_input("Monthly_Charges", min_value=0.0, max_value=1000.0, value=50.0)
total_charges = st.number_input("Total_Charges", min_value=0.0, value=840.0)
contract = st.selectbox("Contract_Type", ["Month-to-month", "One year", "Two year"])
internet_service = st.selectbox("Internet_Service", ["DLS", "Fiber optics", "No"])
payment_method = st.selectbox("Payment_Method", 
                              ["Electronic check", 
                               "Mailed check", 
                               "Bank transfer(automatic)", 
                               "Credit card (automatic)"])
#PREDICTION BUTTON
senior_citizen = st.selectbox(
    "Senior Citizen", [0, 1]
)

partner = st.selectbox(
    "Partner", ["Yes", "No"]
)

dependents = st.selectbox(
    "Dependents", ["Yes", "No"]
)

phone_service = st.selectbox(
    "Phone Service", ["Yes", "No"]
)

multiple_lines = st.selectbox(
    "Multiple Lines", 
    ["Yes", "No", "No phone service"]
)

online_security = st.selectbox(
    "Online Security", 
    ["Yes", "No", "No internet service"]
)

online_backup = st.selectbox(
    "Online Backup",
    ["Yes", "No", "No internet service"]
)

tech_support = st.selectbox(
    "Tech Support",
    ["Yes", "No", "No internet service"]
)

streaming_tv = st.selectbox(
    "Streaming TV",
    ["Yes", "No", "No internet service"]
)

streaming_movies = st.selectbox(
    "Streaming Movies",
    ["Yes", "No", "No internet service"]
)

device_protection = st.selectbox(
    "Device Protection",
    ["Yes", "No", "No internet service"]
)

paperless_billing = st.selectbox(
    "Paperless Billing", ["Yes", "No"]
)
gender = st.selectbox( "Gender", ["Male", "Female"])
if st.button("Predict Churn"):
    customer = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": senior_citizen,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone_service,
        "MultipleLines": multiple_lines,
        "InternetService": internet_service,
        "OnlineSecurity": online_security,
        "OnlineBackup": online_backup,
        "DeviceProtection": device_protection,
        "TechSupport": tech_support,
        "StreamingTV": streaming_tv,
        "StreamingMovies": streaming_movies,
        "Contract": contract,
        "PaperlessBilling": paperless_billing,
        "PaymentMethod": payment_method,
        "MonthlyCharges": monthly_charges,
        "TotalCharges": total_charges
    }])
    Prediction = model.predict(customer)
    if Prediction[0] == 1:
        st.error("The customer is likely to churn.")
    else:
        st.success("The customer is likely to stay.")


