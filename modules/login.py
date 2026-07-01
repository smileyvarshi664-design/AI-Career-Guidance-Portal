import streamlit as st
from utils.database import login_user

def show_login():

    st.subheader("🔐 Login")

    email = st.text_input("Email")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        user = login_user(email, password)

        if user:

            st.session_state.logged_in = True
            st.session_state.user_name = user[1]

            st.success("Login Successful!")

            st.rerun()

        else:

            st.error("Invalid Email or Password")