
import streamlit as st
import pandas as pd
import joblib

# Load trained model
@st.cache_resource
def load_model():
    return joblib.load("best_model.pkl")

model = load_model()

# Application title
st.title("Engine Predictive Maintenance")
st.write("Predict engine condition using sensor readings.")

st.divider()

# Sensor inputs
st.subheader("Enter Engine Sensor Readings")

col1, col2 = st.columns(2)

with col1:
    engine_rpm = st.number_input("Engine rpm", value=1500.0)
    lub_oil_pressure = st.number_input("Lub oil pressure", value=3.0)
    fuel_pressure = st.number_input("Fuel pressure", value=5.0)

with col2:
    coolant_pressure = st.number_input("Coolant pressure", value=2.0)
    lub_oil_temp = st.number_input("lub oil temp", value=75.0)
    coolant_temp = st.number_input("Coolant temp", value=80.0)

# Prediction
if st.button("Predict Engine Condition"):

    # Create input DataFrame
    input_data = pd.DataFrame([[
        engine_rpm,
        lub_oil_pressure,
        fuel_pressure,
        coolant_pressure,
        lub_oil_temp,
        coolant_temp
    ]], columns=[
        "Engine rpm",
        "Lub oil pressure",
        "Fuel pressure",
        "Coolant pressure",
        "lub oil temp",
        "Coolant temp"
    ])

    # Predict engine condition
    prediction = model.predict(input_data)

    # Display result
    st.subheader("Prediction Result")

    if int(prediction[0]) == 1:
        st.success("Predicted Engine Condition: 1")
    else:
        st.warning("Predicted Engine Condition: 0")

    # Display input readings
    st.subheader("Input Sensor Readings")
    st.dataframe(input_data)
