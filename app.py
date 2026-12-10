
import streamlit as st
import sqlite3
import hashlib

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

        if not name or not email or not password:
            st.error("Please fill all required fields")

        elif gender == "Select":
            st.error("Please select your gender")

        elif password != confirm_password:
            st.error("Passwords do not match")

        else:
            try:
                conn = sqlite3.connect("health.db")
                cursor = conn.cursor()

                hashed_password = hashlib.sha256(
                    password.encode()
                ).hexdigest()

                cursor.execute("""
                    INSERT INTO users
                    (name, age, gender, email, password)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    name,
                    age,
                    gender,
                    email,
                    hashed_password
                ))

                conn.commit()
                conn.close()

                st.success("Registration Successful!")
                st.balloons()

            except sqlite3.IntegrityError:
                st.error("Email already registered!")

            except sqlite3.Error as e:
                st.error(f"Database Error: {e}")


