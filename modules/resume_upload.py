import streamlit as st
import os

from utils.resume_parser import (
    extract_text,
    extract_email,
    extract_phone,
    extract_name,
    extract_skills,
    extract_section
)

from utils.ats import calculate_ats
from utils.job_recommender import recommend_jobs
from utils.skill_gap import analyze_skill_gap

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def show_resume_upload():

    st.title("📄 Resume Upload")

    uploaded_file = st.file_uploader(
        "Upload Your Resume (PDF)",
        type=["pdf"]
    )

    if uploaded_file is not None:

        file_path = os.path.join(
            UPLOAD_FOLDER,
            uploaded_file.name
        )

        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.success("✅ Resume Uploaded Successfully!")

        # ===============================
        # Resume Parsing
        # ===============================

        text = extract_text(file_path)

        name = extract_name(text)
        email = extract_email(text)
        phone = extract_phone(text)
        skills = extract_skills(text)

        education = extract_section(
            text,
            ["Education", "Academic"]
        )

        projects = extract_section(
            text,
            ["Projects", "Project"]
        )

        certifications = extract_section(
            text,
            ["Certification", "Certifications"]
        )

        # ===============================
        # Resume Details
        # ===============================

        st.markdown("---")
        st.header("📋 Resume Details")

        st.write("👤 Name :", name)
        st.write("📧 Email :", email)
        st.write("📱 Phone :", phone)

        st.subheader("💻 Skills")

        if skills:
            cols = st.columns(3)

            for i, skill in enumerate(skills):
                cols[i % 3].success(skill)
        else:
            st.warning("No Skills Found")

        # ===============================
        # ATS SCORE
        # ===============================

        score, missing = calculate_ats(skills)

        st.markdown("---")

        st.header("📊 ATS Score")

        st.progress(score / 100)

        st.metric(
            "ATS Score",
            f"{score}%"
        )

        # ===============================
        # Missing Skills
        # ===============================

        st.markdown("---")

        st.header("❌ Missing Skills")

        if missing:

            for skill in missing:
                st.warning(skill)

        else:

            st.success("Excellent Resume")

        # ===============================
        # Resume Analysis
        # ===============================

        st.markdown("---")

        st.header("📄 Resume Analysis")

        st.subheader("🎓 Education")

        if education != "Not Found":
            st.info(education)
        else:
            st.warning("Education Section Not Found")

        st.subheader("💼 Projects")

        if projects != "Not Found":
            st.info(projects)
        else:
            st.warning("Projects Section Not Found")

        st.subheader("📜 Certifications")

        if certifications != "Not Found":
            st.info(certifications)
        else:
            st.warning("Certification Section Not Found")

        # ===============================
        # Resume Strength
        # ===============================

        strength = 0

        if name != "Not Found":
            strength += 20

        if email != "Not Found":
            strength += 20

        if phone != "Not Found":
            strength += 20

        if len(skills) >= 5:
            strength += 20

        if education != "Not Found":
            strength += 20

        st.markdown("---")

        st.header("⭐ Resume Strength")

        st.progress(strength / 100)

        st.metric(
            "Resume Strength",
            f"{strength}%"
        )

        # ===============================
        # AI Suggestions
        # ===============================

        st.markdown("---")

        st.header("🤖 AI Suggestions")

        suggestions = []

        if education == "Not Found":
            suggestions.append("Add Education section.")

        if projects == "Not Found":
            suggestions.append("Add Final Year Project.")

        if certifications == "Not Found":
            suggestions.append("Mention Certifications.")

        if len(skills) < 8:
            suggestions.append("Add More Technical Skills.")

        if "Git" not in skills:
            suggestions.append("Learn and add Git.")

        if "Docker" not in skills:
            suggestions.append("Learn Docker.")

        if "TensorFlow" not in skills:
            suggestions.append("Learn TensorFlow.")

        if "Power BI" not in skills:
            suggestions.append("Learn Power BI.")

        suggestions.append("Add GitHub Profile.")

        suggestions.append("Add LinkedIn Profile.")

        suggestions.append("Use ATS Friendly Resume.")

        for item in suggestions:
            st.info(item)

        # ===============================
        # Job Recommendation
        # ===============================

        st.markdown("---")

        st.header("💼 AI Job Recommendations")

        jobs = recommend_jobs(skills)

        for job, match in jobs[:5]:

            st.subheader(job)

            st.progress(match / 100)

            st.write(f"Match Score : {match}%")

        # ===============================
        # Skill Gap Analysis
        # ===============================

        st.markdown("---")

        st.header("📈 Skill Gap Analysis")

        dream_job = st.selectbox(
            "Choose Your Dream Job",
            [
                "AI Engineer",
                "Data Scientist",
                "Python Developer",
                "Full Stack Developer"
            ]
        )

        readiness, gap = analyze_skill_gap(
            skills,
            dream_job
        )

        st.metric(
            "Career Readiness",
            f"{readiness}%"
        )

        st.progress(readiness / 100)

        st.subheader("Missing Skills")

        if gap:

            for skill in gap:
                st.error(skill)

        else:

            st.success("No Skill Gap Found")

        # ===============================
        # Learning Roadmap
        # ===============================

        st.markdown("---")

        st.header("📚 Learning Roadmap")

        if gap:

            for i, skill in enumerate(gap):
                st.info(f"Week {i+1}: Learn {skill}")

        else:

            st.success("You are ready for this role!")

        # ===============================
        # Learning Resources
        # ===============================

        resources = {

            "Git": "https://git-scm.com/doc",

            "Docker": "https://docs.docker.com",

            "TensorFlow": "https://www.tensorflow.org/tutorials",

            "Machine Learning": "https://www.coursera.org/learn/machine-learning",

            "Deep Learning": "https://www.deeplearning.ai",

            "Power BI": "https://learn.microsoft.com/power-bi/",

            "React": "https://react.dev",

            "JavaScript": "https://developer.mozilla.org"
        }

        st.markdown("---")

        st.header("🎓 Learning Resources")

        if gap:

            for skill in gap:

                if skill in resources:

                    st.markdown(f"### {skill}")
                    st.write(resources[skill])

        st.success("🎉 Resume Analysis Completed Successfully!")