
import streamlit as st
import sqlite3
from database import DB_PATH

def profile_page():

    st.title("👤 User Profile")

    if not st.session_state.get("logged_in", False):
        st.warning("Please login to view your profile.")
        return

    user_id = st.session_state["user_id"]

    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, name, age, gender, email
            FROM users
            WHERE id = ?
        """, (user_id,))

        user = cursor.fetchone()

    if user:
        st.subheader("My Details")

        st.write("User ID:", user[0])
        st.write("Name:", user[1])
        st.write("Age:", user[2])
        st.write("Gender:", user[3])
        st.write("Email:", user[4])

    else:
        st.error("User profile not found.")
