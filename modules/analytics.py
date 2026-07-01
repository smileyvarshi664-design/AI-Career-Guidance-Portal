import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from utils.database import (
    total_users,
    total_resumes,
    total_interviews,
    average_resume_score,
    average_ats_score,
    average_interview_score
)


def show_analytics():

    st.title("📊 Analytics Dashboard")

    st.markdown("---")

    # ===================================
    # Load Database Values
    # ===================================

    users = total_users()
    resumes = total_resumes()
    interviews = total_interviews()

    resume_score = average_resume_score()
    ats_score = average_ats_score()
    interview_score = average_interview_score()

    career_score = round(
        (resume_score + ats_score + interview_score) / 3,
        2
    )

    # ===================================
    # Top Metrics
    # ===================================

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("👤 Total Users", users)

    with c2:
        st.metric("📄 Total Resumes", resumes)

    with c3:
        st.metric("🎤 Interviews", interviews)

    st.markdown("---")

    c4, c5, c6 = st.columns(3)

    with c4:
        st.metric("Resume Score", f"{resume_score}%")

    with c5:
        st.metric("ATS Score", f"{ats_score}%")

    with c6:
        st.metric("Interview Score", f"{interview_score}%")

    st.markdown("---")

    # ===================================
    # Gauge Chart
    # ===================================

    fig = go.Figure(go.Indicator(

        mode="gauge+number",

        value=career_score,

        title={"text": "Career Readiness"},

        gauge={

            "axis": {"range": [0, 100]},

            "bar": {"color": "green"}

        }

    ))

    st.plotly_chart(fig, use_container_width=True)

    # ===================================
    # Performance Chart
    # ===================================

    performance = pd.DataFrame({

        "Category": [

            "Resume",

            "ATS",

            "Interview",

            "Career"

        ],

        "Score": [

            resume_score,

            ats_score,

            interview_score,

            career_score

        ]

    })

    fig = px.bar(

        performance,

        x="Category",

        y="Score",

        text="Score",

        title="Overall Performance"

    )

    st.plotly_chart(fig, use_container_width=True)

    # ===================================
    # Resume Growth
    # ===================================

    growth = pd.DataFrame({

        "Month": [

            "Jan",

            "Feb",

            "Mar",

            "Apr",

            "May",

            "Jun"

        ],

        "Progress": [

            20,

            35,

            50,

            65,

            80,

            career_score

        ]

    })

    fig = px.line(

        growth,

        x="Month",

        y="Progress",

        markers=True,

        title="Career Progress"

    )

    st.plotly_chart(fig, use_container_width=True)

    # ===================================
    # Skill Pie Chart
    # ===================================

    skills = pd.DataFrame({

        "Skill": [

            "Python",

            "SQL",

            "Machine Learning",

            "HTML",

            "CSS"

        ],

        "Value": [

            30,

            20,

            20,

            15,

            15

        ]

    })

    fig = px.pie(

        skills,

        names="Skill",

        values="Value",

        title="Skill Distribution"

    )

    st.plotly_chart(fig, use_container_width=True)

    # ===================================
    # Recommended Jobs
    # ===================================

    st.subheader("💼 Recommended Jobs")

    jobs = pd.DataFrame({

        "Job Role": [

            "AI Engineer",

            "Machine Learning Engineer",

            "Python Developer",

            "Data Scientist",

            "Software Engineer"

        ],

        "Match %": [

            95,

            90,

            88,

            84,

            82

        ]

    })

    st.dataframe(

        jobs,

        use_container_width=True,

        hide_index=True

    )

    # ===================================
    # Summary
    # ===================================

    st.markdown("---")

    st.success("Analytics Dashboard Loaded Successfully.")