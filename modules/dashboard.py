import streamlit as st

from modules.resume_upload import show_resume_upload
from modules.mock_interview import show_mock_interview
from modules.ranking import show_ranking
from modules.certificate_verification import show_certificate_verification
from modules.analytics import show_analytics


def show_dashboard():

    st.sidebar.title("🎓 Student Dashboard")

    menu = st.sidebar.radio(
        "Select Module",
        [
            "🏠 Home",
            "📄 Resume Upload",
            "📊 Resume Analysis",
            "📈 ATS Score",
            "💼 Job Recommendation",
            "📚 Skill Gap Analysis",
            "🎤 AI Mock Interview",
            "🏆 Resume Ranking",
            "🏅 Certificate Verification",
            "📋 Analytics",
            "🚪 Logout"
        ]
    )

    # ======================================
    # HOME
    # ======================================

    if menu == "🏠 Home":

        st.title("🎓 AI Career Guidance Portal")

        st.success(f"Welcome, {st.session_state.user_name} 👋")

        st.markdown("---")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Resume Score", "0%")

        with col2:
            st.metric("ATS Score", "0%")

        with col3:
            st.metric("Career Readiness", "0%")

        st.markdown("---")

        st.subheader("📌 Project Modules")

        st.write("✅ Resume Upload")
        st.write("✅ Resume Parsing")
        st.write("✅ ATS Score Prediction")
        st.write("✅ Resume Analysis")
        st.write("✅ AI Job Recommendation")
        st.write("✅ Skill Gap Analysis")
        st.write("✅ AI Mock Interview")
        st.write("✅ Resume Ranking")
        st.write("✅ Certificate Verification")
        st.write("✅ Analytics Dashboard")

    # ======================================
    # Resume Upload
    # ======================================

    elif menu == "📄 Resume Upload":

        show_resume_upload()

    # ======================================
    # Resume Analysis
    # ======================================

    elif menu == "📊 Resume Analysis":

        st.title("📊 Resume Analysis")

        st.info(
            "Please upload your resume from the Resume Upload module."
        )

    # ======================================
    # ATS Score
    # ======================================

    elif menu == "📈 ATS Score":

        st.title("📈 ATS Score")

        st.info(
            "ATS Score will be displayed after uploading your resume."
        )

    # ======================================
    # Job Recommendation
    # ======================================

    elif menu == "💼 Job Recommendation":

        st.title("💼 AI Job Recommendation")

        st.info(
            "Upload your resume to receive AI-based job recommendations."
        )

    # ======================================
    # Skill Gap Analysis
    # ======================================

    elif menu == "📚 Skill Gap Analysis":

        st.title("📚 Skill Gap Analysis")

        st.info(
            "Upload your resume to view your skill gap analysis."
        )

    # ======================================
    # AI Mock Interview
    # ======================================

    elif menu == "🎤 AI Mock Interview":

        show_mock_interview()

    # ======================================
    # Resume Ranking
    # ======================================

    elif menu == "🏆 Resume Ranking":

        show_ranking()

    # ======================================
    # Certificate Verification
    # ======================================

    elif menu == "🏅 Certificate Verification":

        show_certificate_verification()

    # ======================================
    # Analytics Dashboard
    # ======================================

    elif menu == "📋 Analytics":

        show_analytics()

    # ======================================
    # Logout
    # ======================================

    elif menu == "🚪 Logout":

        st.session_state.logged_in = False
        st.session_state.user_name = ""

        st.success("Logged out Successfully!")

        st.rerun()