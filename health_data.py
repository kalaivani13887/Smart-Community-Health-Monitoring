
import streamlit as st

def health_monitoring_page():

    st.title("🏥 Health Monitoring")

    st.write("Enter your health details below.")

    name = st.text_input("Enter Your Name")

    age = st.number_input(
        "Enter Your Age",
        min_value=1,
        max_value=120,
        value=20
    )

    temperature = st.number_input(
        "Body Temperature (°C)",
        min_value=30.0,
        max_value=45.0,
        value=37.0
    )

    heart_rate = st.number_input(
        "Heart Rate (BPM)",
        min_value=30,
        max_value=200,
        value=72
    )

    blood_pressure = st.text_input(
        "Blood Pressure (Example: 120/80)"
    )

    symptoms = st.multiselect(
        "Select Your Symptoms",
        ["Fever", "Cough", "Headache", "Cold", "Fatigue", "Body Pain"]
    )

    if st.button("Submit Health Details"):

        if not name or not blood_pressure:
            st.error("Please fill all required fields")

        else:
            st.success("Health Details Submitted Successfully!")

            st.write("### Your Health Details")
            st.write("Name:", name)
            st.write("Age:", age)
            st.write("Temperature:", temperature, "°C")
            st.write("Heart Rate:", heart_rate, "BPM")
            st.write("Blood Pressure:", blood_pressure)
            st.write("Symptoms:", symptoms)

