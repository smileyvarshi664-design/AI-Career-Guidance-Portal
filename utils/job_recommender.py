def recommend_jobs(skills):

    jobs = {

        "AI Engineer": [
            "Python",
            "Machine Learning",
            "Deep Learning",
            "TensorFlow",
            "Git"
        ],

        "Machine Learning Engineer": [
            "Python",
            "Machine Learning",
            "SQL",
            "Git"
        ],

        "Data Scientist": [
            "Python",
            "SQL",
            "Machine Learning",
            "Power BI",
            "Excel"
        ],

        "Python Developer": [
            "Python",
            "Git",
            "SQL"
        ],

        "Full Stack Developer": [
            "HTML",
            "CSS",
            "JavaScript",
            "React",
            "Python"
        ],

        "Data Analyst": [
            "SQL",
            "Excel",
            "Power BI"
        ]
    }

    recommendations = []

    for job, required in jobs.items():

        matched = len(set(skills) & set(required))

        percentage = int((matched / len(required)) * 100)

        recommendations.append((job, percentage))

    recommendations.sort(
        key=lambda x: x[1],
        reverse=True
    )

    return recommendations