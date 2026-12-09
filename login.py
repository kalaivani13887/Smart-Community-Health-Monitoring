
import streamlit as st

def login_page():

    st.title("🔐 User Login")

    st.write("Login to access your health monitoring account.")

    email = st.text_input("Enter Email")

    password = st.text_input(
        "Enter Password",
        type="password"
    )

    if st.button("Login"):

        if not email or not password:
            st.error("Please enter email and password")

        else:
            st.success("Login form submitted successfully!")
