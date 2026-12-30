
import streamlit as st
import sqlite3
import pandas as pd
from database import DB_PATH


def health_history_page():

    st.title("📋 Health History")
    st.write("View your previous health records.")

    try:
        with sqlite3.connect(DB_PATH) as conn:

            cursor = conn.cursor()

            cursor.execute("""
                SELECT id, name, age, temperature,
                       heart_rate, blood_pressure,
                       symptoms, created_at
                FROM health_records
                ORDER BY id DESC
            """)

            records = cursor.fetchall()

        if records:

            st.success(f"Total Records: {len(records)}")

            df = pd.DataFrame(
                records,
                columns=[
                    "Record ID",
                    "Name",
                    "Age",
                    "Temperature (°C)",
                    "Heart Rate (BPM)",
                    "Blood Pressure",
                    "Symptoms",
                    "Date & Time"
                ]
            )

            df["Date & Time"] = df["Date & Time"].fillna("Not Available")

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info(
                "No health history available. "
                "Please submit health details first."
            )

    except sqlite3.Error as e:
        st.error(f"Database Error: {e}")

