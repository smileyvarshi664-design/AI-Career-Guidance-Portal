import streamlit as st

from utils.database import create_tables
from modules.register import show_register
from modules.login import show_login
from modules.dashboard import show_dashboard

# Create database tables
create_tables()

# Page configuration
st.set_page_config(
    page_title="AI Career Guidance Portal",
    page_icon="🎓",
    layout="wide"
)

# Initialize session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_name" not in st.session_state:
    st.session_state.user_name = ""

# Title
st.title("🎓 AI Career Guidance Portal")

# -----------------------------
# If user is logged in
# -----------------------------
if st.session_state.logged_in:

    show_dashboard()

# -----------------------------
# If user is NOT logged in
# -----------------------------
else:

    menu = st.sidebar.selectbox(
        "Navigation",
        [
            "Home",
            "Register",
            "Login"
        ]
    )

    if menu == "Home":

        st.header("🏠 Welcome")

        st.write("""
Welcome to the **AI Career Guidance Portal**.

This application helps students with:

- 📄 Resume Analysis
- 📊 ATS Score Prediction
- 🏆 Resume Ranking
- 💼 Job Recommendation
- 📈 Skill Gap Analysis
- 🎤 AI Mock Interview
- 🏅 Certificate Verification
- 📋 Career Dashboard
        """)

    elif menu == "Register":

        show_register()

    elif menu == "Login":

        show_login()