
import streamlit as st
import sqlite3
import hashlib
from database import DB_PATH

def login_page():

    st.title("🔐 User Login")

    if st.session_state.get("logged_in", False):
        st.success(
            "Welcome " + st.session_state["user_name"]
        )
        st.info("You are already logged in.")
        return

    st.write("Login to access your health monitoring account.")

    email = st.text_input("Enter Email")

    password = st.text_input(
        "Enter Password",
        type="password"
    )

    if st.button("Login"):

        if not email.strip() or not password:
            st.error("Please enter email and password")

        else:
            try:
                with sqlite3.connect(DB_PATH) as conn:

                    cursor = conn.cursor()

                    hashed_password = hashlib.sha256(
                        password.encode()
                    ).hexdigest()

                    cursor.execute("""
                        SELECT id, name, email
                        FROM users
                        WHERE email = ? AND password = ?
                    """, (
                        email.strip().lower(),
                        hashed_password
                    ))

                    user = cursor.fetchone()

                if user:
                    st.session_state["logged_in"] = True
                    st.session_state["user_id"] = user[0]
                    st.session_state["user_name"] = user[1]
                    st.session_state["user_email"] = user[2]

                    st.success(
                        "Login Successful! Welcome " + user[1]
                    )
                    st.balloons()

                else:
                    st.error("Invalid Email or Password")

            except sqlite3.Error as e:
                st.error(f"Database Error: {e}")
