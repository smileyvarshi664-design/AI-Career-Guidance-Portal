import streamlit as st
import pandas as pd
import os

from utils.ranking_utils import rank_resume

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def show_ranking():

    st.title("🏆 Resume Ranking")

    uploaded_files = st.file_uploader(
        "Upload Multiple Resumes",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:

        results = []

        for file in uploaded_files:

            path = os.path.join(
                UPLOAD_FOLDER,
                file.name
            )

            with open(path, "wb") as f:
                f.write(file.getbuffer())

            data = rank_resume(path)

            results.append(data)

        df = pd.DataFrame(results)

        df = df.sort_values(
            by="Total",
            ascending=False
        )

        df.insert(
            0,
            "Rank",
            range(1, len(df)+1)
        )

        st.success("Ranking Completed Successfully")

        st.dataframe(
            df,
            use_container_width=True
        )

        st.bar_chart(
            df.set_index("Name")["Total"]
        )

        winner = df.iloc[0]

        st.balloons()

        st.success(
            f"🥇 Top Candidate : {winner['Name']} ({winner['Total']}%)"
        )

        csv = df.to_csv(index=False)

        st.download_button(
            "📥 Download Ranking",
            csv,
            "resume_ranking.csv",
            "text/csv"
        )