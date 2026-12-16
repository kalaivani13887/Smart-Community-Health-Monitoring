

import streamlit as st
import sqlite3
import hashlib
from database import DB_PATH

def register_page():

    st.title("👤 User Registration")

    name = st.text_input("Enter Your Name")

    age = st.number_input(
        "Enter Your Age",
        min_value=1,
        max_value=120,
        value=20
    )

    gender = st.selectbox(
        "Select Gender",
        ["Select", "Male", "Female", "Other"]
    )

    email = st.text_input("Enter Email")

    password = st.text_input(
        "Create Password",
        type="password"
    )

    confirm_password = st.text_input(
        "Confirm Password",
        type="password"
    )

    if st.button("Register"):

        if not name.strip() or not email.strip() or not password:
            st.error("Please fill all required fields")

        elif gender == "Select":
            st.error("Please select your gender")

        elif password != confirm_password:
            st.error("Passwords do not match")

        else:
            conn = None

            try:
                conn = sqlite3.connect(DB_PATH)
                cursor = conn.cursor()

                hashed_password = hashlib.sha256(
                    password.encode()
                ).hexdigest()

                cursor.execute("""
                    INSERT INTO users
                    (name, age, gender, email, password)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    name.strip(),
                    int(age),
                    gender,
                    email.strip().lower(),
                    hashed_password
                ))

                conn.commit()

                st.success("Registration Successful!")
                st.write("Database:", DB_PATH)
                st.balloons()

            except sqlite3.IntegrityError:
                st.error("Email already registered!")

            except sqlite3.Error as e:
                st.error(f"Database Error: {e}")

            finally:
                if conn:
                    conn.close()
