import streamlit as st
import pandas as pd
import sqlite3

from utils.database import (
    total_users,
    total_resumes,
    total_interviews,
    average_resume_score,
    average_ats_score,
    average_interview_score
)


def get_users():

    conn = sqlite3.connect("database/career_portal.db")

    df = pd.read_sql_query(
        "SELECT id, name, email, role FROM users",
        conn
    )

    conn.close()

    return df


def show_admin_panel():

    st.title("⚙ Admin Panel")

    st.markdown("---")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("👤 Total Users", total_users())

    with c2:
        st.metric("📄 Total Resumes", total_resumes())

    with c3:
        st.metric("🎤 Interviews", total_interviews())

    st.markdown("---")

    c4, c5, c6 = st.columns(3)

    with c4:
        st.metric(
            "Resume Score",
            f"{average_resume_score()}%"
        )

    with c5:
        st.metric(
            "ATS Score",
            f"{average_ats_score()}%"
        )

    with c6:
        st.metric(
            "Interview Score",
            f"{average_interview_score()}%"
        )

    st.markdown("---")

    st.subheader("👥 Registered Users")

    users = get_users()

    if users.empty:

        st.warning("No users found.")

    else:

        st.dataframe(
            users,
            use_container_width=True,
            hide_index=True
        )

    st.markdown("---")

    if st.button("🔄 Refresh"):

        st.rerun()