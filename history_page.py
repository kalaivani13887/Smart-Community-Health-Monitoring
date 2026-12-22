
import streamlit as st
import sqlite3
from database import DB_PATH

def health_history_page():

    st.title("📋 Health History")
    st.write("View your previous health records.")

    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()

            cursor.execute("""
                SELECT id, name, age, temperature,
                       heart_rate, blood_pressure, symptoms
                FROM health_records
                ORDER BY id DESC
            """)

            records = cursor.fetchall()

        if records:
            st.success(f"Total Records: {len(records)}")

            st.dataframe(
                records,
                column_config=None,
                use_container_width=True
            )

        else:
            st.info(
                "No health history available. "
                "Please submit health details first."
            )

    except sqlite3.Error as e:
        st.error(f"Database Error: {e}")
