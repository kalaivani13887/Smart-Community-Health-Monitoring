
import streamlit as st
import sqlite3
from datetime import datetime
from database import DB_PATH


def health_monitoring_page():

    st.title("🏥 Health Monitoring")

    st.write(
        "Enter your health details below."
    )

    name = st.text_input(
        "Enter Your Name"
    )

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
        [
            "Fever",
            "Cough",
            "Headache",
            "Cold",
            "Fatigue",
            "Body Pain"
        ]
    )

    if st.button("Submit Health Details"):

        if not name.strip() or not blood_pressure.strip():

            st.error(
                "Please fill all required fields"
            )

        else:

            try:

                # AUTOMATIC DATE AND TIME
                current_datetime = datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

                with sqlite3.connect(DB_PATH) as conn:

                    cursor = conn.cursor()

                    cursor.execute("""
                        INSERT INTO health_records
                        (
                            name,
                            age,
                            temperature,
                            heart_rate,
                            blood_pressure,
                            symptoms,
                            created_at
                        )
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                    """, (
                        name.strip(),
                        age,
                        temperature,
                        heart_rate,
                        blood_pressure.strip(),
                        ", ".join(symptoms),
                        current_datetime
                    ))

                    conn.commit()

                st.success(
                    "Health Details Saved Successfully!"
                )

                st.info(
                    "📅 Record Date & Time: "
                    + current_datetime
                )

                # EARLY WARNING ALERTS

                st.subheader(
                    "🚨 Early Warning Alerts"
                )

                warning_found = False

                if temperature >= 38:

                    st.warning(
                        "High Temperature Detected!"
                    )

                    warning_found = True

                if heart_rate > 100:

                    st.warning(
                        "High Heart Rate Detected!"
                    )

                    warning_found = True

                if symptoms:

                    st.info(
                        "Symptoms Detected: "
                        + ", ".join(symptoms)
                    )

                    warning_found = True

                if not warning_found:

                    st.success(
                        "No Warning Detected!"
                    )

                st.balloons()

            except sqlite3.Error as e:

                st.error(
                    f"Database Error: {e}"
                )

