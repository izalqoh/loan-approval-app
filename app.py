import streamlit as st
import pandas as pd
import pickle

# Load saved model
with open("my_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("Loan Approval Prediction")
st.write("Enter the applicant's information to predict loan approval using a Decision Tree model.")

st.subheader("Applicant Information")

loan = st.number_input("Requested Loan Amount ($)", min_value=0, value=10000)
fico = st.number_input("FICO Score", min_value=300, max_value=850, value=720)
income = st.number_input("Monthly Gross Income ($)", min_value=0, value=5000)
housing = st.number_input("Monthly Housing Payment ($)", min_value=0, value=1200)

bankruptcy = st.selectbox("Previous Bankruptcy or Foreclosure", ["No", "Yes"])

reason = st.selectbox("Loan Reason", [
    "Credit Card Refinancing",
    "Debt Consolidation",
    "Home Improvement",
    "Major Purchase",
    "Other"
])

employment = st.selectbox("Employment Status", [
    "Full Time", "Part Time", "Unemployed"
])

sector = st.selectbox("Employment Sector", [
    "Communication Services",
    "Consumer Discretionary",
    "Consumer Staples",
    "Energy",
    "Financials",
    "Health Care",
    "Industrials",
    "Information Technology",
    "Materials",
    "Real Estate",
    "Utilities"
])

lender = st.selectbox("Lender", ["A", "B", "C"])

# Prepare model inputs
data = pd.DataFrame(0, index=[0], columns=model.feature_names_in_)

data["Requested_Loan_Amount"] = loan
data["FICO_score"] = fico
data["Monthly_Gross_Income"] = income
data["Monthly_Housing_Payment"] = housing
data["Ever_Bankrupt_or_Foreclose"] = int(bankruptcy == "Yes")

# Encode categorical inputs
for feature, value in [
    ("Reason", reason),
    ("Employment_Status", employment),
    ("Employment_Sector", sector)
]:
    column = feature + "_" + value.lower().replace(" ", "_")
    if column in data.columns:
        data[column] = 1

if lender != "A":
    data["Lender_" + lender] = 1

# Generate prediction
if st.button("Predict Loan Approval"):
    prediction = model.predict(data)[0]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.success("Predicted Outcome: Approved")
    else:
        st.warning("Predicted Outcome: Denied")

st.caption("Educational demonstration only.")
