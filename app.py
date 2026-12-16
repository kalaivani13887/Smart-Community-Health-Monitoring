
import streamlit as st
import sqlite3

from register import register_page
from login import login_page
from health_data import health_monitoring_page
from dashboard import dashboard_page
from history_page import health_history_page
from profile import profile_page
from database import create_database, DB_PATH

st.set_page_config(
    page_title="Smart Community Health Monitoring"
)

create_database()

st.title("🏥 Smart Community Health Monitoring")

# Logged-in User
if st.session_state.get("logged_in", False):
    st.sidebar.success(
        "Welcome " + st.session_state["user_name"]
    )

# Sidebar Menu
menu = st.sidebar.selectbox(
    "Choose an Option",
    [
        "Home",
        "Dashboard",
        "Profile",
        "Register",
        "Login",
        "Health Monitoring",
        "Health History",
        "Alerts",
        "Logout"
    ],
    key="main_menu"
)

if menu == "Home":

    st.write("Welcome to our Health Monitoring System.")
    st.write("Monitor your health and receive early warnings.")

elif menu == "Dashboard":

    dashboard_page()

elif menu == "Profile":

    profile_page()

elif menu == "Register":

    register_page()

elif menu == "Login":

    login_page()

elif menu == "Health Monitoring":

    health_monitoring_page()

elif menu == "Health History":

    health_history_page()

elif menu == "Logout":

    st.header("🚪 Logout")

    if st.session_state.get("logged_in", False):

        st.write(
            "Are you sure you want to logout, "
            + st.session_state["user_name"] + "?"
        )

        if st.button("Confirm Logout"):

            for key in [
                "logged_in",
                "user_id",
                "user_name",
                "user_email"
            ]:
                st.session_state.pop(key, None)

            st.success("Logged out successfully!")
            st.rerun()

    else:

        st.info("You are not logged in.")

elif menu == "Alerts":

    st.header("🚨 Early Warning Alerts")

    try:
        with sqlite3.connect(DB_PATH) as conn:

            cursor = conn.cursor()

            cursor.execute("""
                SELECT name, age, temperature, heart_rate,
                       blood_pressure, symptoms
                FROM health_records
                ORDER BY id DESC
                LIMIT 1
            """)

            record = cursor.fetchone()

        if record is None:

            st.info(
                "No health records available. "
                "Please submit your health details first."
            )

        else:

            name, age, temperature, heart_rate, bp, symptoms = record

            st.subheader("Latest Health Report")

            st.write("Name:", name)
            st.write("Age:", age)
            st.write("Temperature:", temperature, "°C")
            st.write("Heart Rate:", heart_rate, "BPM")
            st.write("Blood Pressure:", bp)
            st.write("Symptoms:", symptoms or "None")

            st.subheader("Health Alerts")

            alerts = []

            if temperature >= 38:
                alerts.append("High body temperature detected.")

            if heart_rate > 100:
                alerts.append("Heart rate is above the selected limit.")

            elif heart_rate < 60:
                alerts.append("Heart rate is below the selected limit.")

            try:
                systolic, diastolic = map(int, bp.split("/"))

                if systolic >= 140 or diastolic >= 90:
                    alerts.append("Blood pressure is elevated.")

                elif systolic < 90 or diastolic < 60:
                    alerts.append("Blood pressure is low.")

            except (ValueError, AttributeError):
                alerts.append("Please check the blood pressure format.")

            if symptoms:
                alerts.append("Symptoms reported: " + symptoms)

            if alerts:

                for alert in alerts:
                    st.warning("⚠️ " + alert)

            else:

                st.success(
                    "No warning detected based on these basic checks."
                )

            st.caption(
                "These are basic project alerts, not medical diagnoses. "
                "Consult a healthcare professional for medical concerns."
            )

    except sqlite3.Error as e:

        st.error(f"Database Error: {e}")


