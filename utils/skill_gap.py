def analyze_skill_gap(skills, target_job):

    jobs = {

        "AI Engineer": [
            "Python",
            "Machine Learning",
            "Deep Learning",
            "TensorFlow",
            "Git",
            "Docker"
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
            "SQL",
            "Git"
        ],

        "Full Stack Developer": [
            "HTML",
            "CSS",
            "JavaScript",
            "React",
            "Git"
        ]
    }

    required = jobs.get(target_job, [])

    missing = []

    for skill in required:

        if skill not in skills:
            missing.append(skill)

    score = int(((len(required)-len(missing))/len(required))*100)

    return score, missing