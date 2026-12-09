
import streamlit as st

def register_page():
    st.title("👤 User Registration")

    name = st.text_input("Enter Your Name")

    age = st.number_input("Enter Your Age", 1, 120)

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
            st.success("Registration Successful!")
            st.balloons()
