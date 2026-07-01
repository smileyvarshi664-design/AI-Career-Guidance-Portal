import streamlit as st
from utils.gemini_api import ask_gemini


def show_mock_interview():

    st.title("🎤 AI Mock Interview")

    job = st.selectbox(
        "Select Job Role",
        [
            "AI Engineer",
            "Machine Learning Engineer",
            "Python Developer",
            "Data Scientist",
            "Full Stack Developer"
        ]
    )

    if st.button("Generate Interview Questions"):

        prompt = f"""
Generate five interview questions for a {job}.

Return only numbered questions.
"""

        result = ask_gemini(prompt)

        st.session_state.questions = result

    if "questions" in st.session_state:

        st.subheader("Interview Questions")

        st.write(st.session_state.questions)

        answer = st.text_area(
            "Write your Answer"
        )

        if st.button("Evaluate Answer"):

            prompt = f"""
You are an AI Interviewer.

Interview Questions:

{st.session_state.questions}

Candidate Answer:

{answer}

Evaluate this answer.

Return:

Score out of 10

Strengths

Weaknesses

Correct Answer

Suggestions
"""

            feedback = ask_gemini(prompt)

            st.subheader("Evaluation")

            st.write(feedback)