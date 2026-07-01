import streamlit as st
from utils.database import register_user

def show_register():

    st.subheader("📝 Create New Account")

    name = st.text_input("Full Name")

    email = st.text_input("Email")

    password = st.text_input(
        "Password",
        type="password"
    )

    confirm = st.text_input(
        "Confirm Password",
        type="password"
    )

    if st.button("Register"):

        if name == "" or email == "" or password == "":
            st.error("Please fill all fields.")

        elif password != confirm:
            st.error("Passwords do not match.")

        else:

            if register_user(name, email, password):
                st.success("Registration Successful!")
            else:
                st.error("Email already exists.")