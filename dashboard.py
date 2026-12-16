
import streamlit as st
import sqlite3
from database import DB_PATH

def dashboard_page():

    st.title("📊 Health Dashboard")

    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()

            cursor.execute("SELECT COUNT(*) FROM users")
            total_users = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM health_records")
            total_records = cursor.fetchone()[0]

            cursor.execute("""
                SELECT COUNT(*) FROM health_records
                WHERE temperature >= 38 OR heart_rate > 100
            """)
            warning_records = cursor.fetchone()[0]

            normal_records = total_records - warning_records

        col1, col2 = st.columns(2)

        col1.metric("Total Users", total_users)
        col2.metric("Total Health Records", total_records)

        col3, col4 = st.columns(2)

        col3.metric("Warning Records", warning_records)
        col4.metric("Other Records", normal_records)

    except sqlite3.Error as e:
        st.error(f"Database Error: {e}")

