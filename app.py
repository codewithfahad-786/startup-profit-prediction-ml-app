import streamlit as st
import requests

st.set_page_config(
    page_title="Startup Profit Prediction",
    page_icon="📊",
    layout="centered"
)

st.title("📊 Startup Profit Prediction App")
st.write("Enter the startup details below to predict the profit.")

# Input fields
rd = st.number_input("R&D Spend", min_value=0.0, step=1000.0)
admin = st.number_input("Administration", min_value=0.0, step=1000.0)
marketing = st.number_input("Marketing Spend", min_value=0.0, step=1000.0)

state = st.selectbox(
    "State",
    ["California", "Florida", "New York"]
)

# Predict button
if st.button("Predict Profit"):

    data = {
        "rd_spend": rd,
        "administration": admin,
        "marketing_spend": marketing,
        "state": state
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=data
        )

        if response.status_code == 200:
            result = response.json()
            st.success(
                f"💰 Predicted Profit: {result['Predicted Profit']:.2f}"
            )
        else:
            st.error("Prediction failed.")

    except requests.exceptions.ConnectionError:
        st.error("❌ FastAPI server is not running. Please start the backend first.")