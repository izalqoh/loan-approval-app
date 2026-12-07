import streamlit as st
import pickle

@st.cache_resource
def load_model():
    with open("my_model.pkl", "rb") as file:
        model = pickle.load(file)
    return model

model = load_model()

st.title("Loan Approval Prediction")

st.write("This app uses a Decision Tree model to analyze loan approval.")

st.success("Model loaded successfully!")

st.write("Model type:", type(model).__name__)